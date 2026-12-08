#!/usr/bin/env python3
"""
Dual-Architecture Daemon Dynamic Offset Extraction Utility (32-bit + 64-bit)
============================================================================
Automatically analyzes versioned daemon binaries — both 64-bit AArch64
(sock64b / sock64) and 32-bit ARMv7a (sock / sockb) — or password-protected
payload archives (xalldatq-*.zip / doomsocks-*.zip) to extract all UE4 base
pointers, character state offsets, weapon attributes, component offsets, and
skeletal bone tables.

Outputs human-readable tables and ready-to-paste dual-architecture C++
definitions for 'sock64b-project/include/Offsets.h' into 'generated_offsets/'.
"""

import os
import sys
import struct
import zipfile
import hashlib
import datetime
import argparse
import subprocess
import shutil
from pathlib import Path

DEFAULT_ZIP_PASS = b"d71e173b5e7w5f424kd3a1d1b302029"

# 64-bit ELF64 `.data` table sentinel: 0xFFFFFFFFFFFFFFFF + 16 zero bytes
TABLE_SIGNATURE_64 = (
    b"\xff\xff\xff\xff\xff\xff\xff\xff"
    b"\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00\x00\x00\x00\x00"
)

# 32-bit ARMv7a syscall trailer immediately following the `.data` offset table:
# __NR_process_vm_readv (376 = 0x178), __NR_process_vm_writev (377 = 0x179)
SYSCALL_TRAILER_32 = struct.pack("<II", 376, 377)

GAME_KEYS = [
    ("Global", "com.tencent.ig", "GAME_GLOBAL"),
    ("BGMI", "com.pubg.imobile", "GAME_BGMI"),
    ("Vietnam", "com.vng.pubgmobile", "GAME_VIETNAM"),
    ("Korea", "com.pubg.krmobile", "GAME_KOREA"),
    ("Taiwan", "com.rekoo.pubgm", "GAME_TAIWAN"),
    ("PUBG FLASH", "com.tencent.igfit", "GAME_PUBG_FLASH"),
    ("BGMI AIR", "com.krafton.bgmilite", "GAME_BGMI_AIR"),
]

BONE_NAMES = [
    "Head", "Neck", "Chest", "Pelvis",
    "L_Shoulder", "R_Shoulder", "L_Elbow", "R_Elbow",
]


def calculate_sha256(data_bytes: bytes) -> str:
    h = hashlib.sha256()
    h.update(data_bytes)
    return h.hexdigest()


def detect_elf_bits(data: bytes) -> int:
    """Returns 32 for ELFCLASS32, 64 for ELFCLASS64, or raises ValueError."""
    if len(data) < 16 or data[:4] != b"\x7fELF":
        raise ValueError("Input binary is not a valid ELF file.")
    ei_class = data[4]
    if ei_class == 1:
        return 32
    if ei_class == 2:
        return 64
    raise ValueError(f"Unsupported ELF class: {ei_class}")


def _read_zip_member(zip_path: str, member_name: str, password: bytes) -> bytes:
    """Reads a single member from an encrypted zip (PKZIP or AES-256 via 7zz/7z/unzip)."""
    pwd_bytes = password if isinstance(password, bytes) else password.encode("utf-8")
    pwd_str = password.decode("utf-8") if isinstance(password, bytes) else password

    # Attempt 1: Standard Python zipfile (PKZIP stream cipher, e.g. v4.7)
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.setpassword(pwd_bytes)
            if member_name in zf.namelist():
                data = zf.read(member_name)
                if len(data) > 1000 and data[:4] == b"\x7fELF":
                    return data
    except Exception:
        pass

    # Attempt 2: 7zz / 7z / 7za (WinZip AES-256, e.g. v4.6)
    for cmd in ["7zz", "7z", "7za"]:
        if shutil.which(cmd):
            try:
                out = subprocess.check_output(
                    [cmd, "e", "-so", f"-p{pwd_str}", zip_path, member_name],
                    stderr=subprocess.DEVNULL,
                )
                if len(out) > 1000 and out[:4] == b"\x7fELF":
                    return out
            except Exception:
                pass

    # Attempt 3: Info-ZIP unzip fallback
    if shutil.which("unzip"):
        try:
            out = subprocess.check_output(
                ["unzip", "-P", pwd_str, "-p", zip_path, member_name],
                stderr=subprocess.DEVNULL,
            )
            if len(out) > 1000 and out[:4] == b"\x7fELF":
                return out
        except Exception:
            pass

    return None


def extract_binaries_from_zip(
    zip_path: str,
    password: bytes = DEFAULT_ZIP_PASS,
    arch_mode: str = "both",
) -> dict:
    """
    Extracts available 64-bit and/or 32-bit daemon ELF binaries from an encrypted zip archive.
    Returns dict mapping bits (64 / 32) -> (member_name, raw_bytes).
    """
    found = {}

    if arch_mode in ("both", "64"):
        for cand in ["sock64b", "sock64"]:
            data = _read_zip_member(zip_path, cand, password)
            if data and len(data) > 16 and data[4] == 2:
                found[64] = (cand, data)
                break

    if arch_mode in ("both", "32"):
        for cand in ["sock", "sockb"]:
            data = _read_zip_member(zip_path, cand, password)
            if data and len(data) > 16 and data[4] == 1:
                found[32] = (cand, data)
                break

    if not found:
        raise ValueError(
            f"Failed to decrypt/extract matching ({arch_mode}) daemon binaries from archive: {zip_path}"
        )

    return found


def _validate_base_pairs_32(data: bytes, offset: int) -> bool:
    """Validates that `offset` holds 5 plausible 32-bit (vMatrix, GNames) pairs."""
    if offset < 0 or offset + 40 > len(data):
        return False
    for i in range(5):
        vm, gn = struct.unpack_from("<II", data, offset + i * 8)
        if not (0x01000000 <= gn < vm <= 0x30000000):
            return False
    return True


def _locate_table_32(data: bytes, source_name: str) -> int:
    """
    Locates the `.data` offset table inside a 32-bit ARMv7a daemon (`sock` / `sockb`).
    Strategy 1: 0xFFFFFFFF sentinel + 4B word + 0x00000000 followed by 5 valid (vMatrix, GNames) pairs.
    Strategy 2: ARMv7a syscall trailer (376, 377) walking backward 176 bytes (0xB0) to the base table.
    """
    # Strategy 1: Sentinel scan (0xFFFFFFFF, any 4B word, 0x00000000)
    search_pos = 0
    while True:
        pos = data.find(b"\xff\xff\xff\xff", search_pos)
        if pos == -1:
            break
        if pos + 52 <= len(data):
            zero_word = struct.unpack_from("<I", data, pos + 8)[0]
            cand_start = pos + 12
            if zero_word == 0 and _validate_base_pairs_32(data, cand_start):
                return cand_start
            # Also check immediately after 0xFFFFFFFF + 0x00000000 + 0x00000000
            if struct.unpack_from("<I", data, pos + 4)[0] == 0 and zero_word == 0 and _validate_base_pairs_32(data, cand_start):
                return cand_start
        search_pos = pos + 4

    # Strategy 2: Walk backward from ARMv7a syscall trailer (376, 377)
    search_pos = 0
    while True:
        pos = data.find(SYSCALL_TRAILER_32, search_pos)
        if pos == -1:
            break
        # Standard distance from base table start to syscall trailer:
        # 5-edition table (v4.6/v4.7): 44 DWORDs; 7-edition table (Birthday): 47-48 DWORDs
        for delta_dwords in (47, 48, 44, 45, 49, 43, 46, 50):
            cand_start = pos - delta_dwords * 4
            if _validate_base_pairs_32(data, cand_start):
                return cand_start
        search_pos = pos + 4

    raise ValueError(
        f"32-bit .data offset table signature not found in binary: {source_name}"
    )


def _extract_member_dict(entries: list, arch_bits: int) -> tuple:
    """
    Maps the parsed table slots (DWORDs for 32-bit, QWORDs for 64-bit) into named
    UE4 member offsets and skeletal bone offsets.
    """
    has_fname_shift = len(entries) > 20 and entries[20] == 0x08

    members = {
        "Role": entries[0],
        "WeaponManager": entries[1],
        "RootComponent": entries[2],
        "ComponentToWorld": entries[3],
        "RelativeLocation": entries[4],
        "WeaponID": entries[5],
        "Mesh": entries[8],
        "BoneArray": entries[9],
        "CameraCache": entries[10],
        "PlayerName": entries[11],
        "TeamID": entries[12],
        "bIsAI": entries[13],
        "Health": entries[14],
        "HealthMax": entries[14] + 4,
        "bDead": entries[15],
        "CurrentWeapon": entries[17],
        "ShootWeaponEntity": entries[21] if has_fname_shift else entries[20],
        "CurBulletNum": entries[23] if has_fname_shift else entries[22],
    }

    bone_start = 27 if has_fname_shift else 26
    bones = {}
    for idx, bname in enumerate(BONE_NAMES):
        if bone_start + idx < len(entries):
            bones[bname] = entries[bone_start + idx]

    return has_fname_shift, members, bones


def parse_offsets_table_64(data: bytes, source_name: str) -> dict:
    """Parses 64-bit ELF64 `.data` table offsets from `sock64b` / `sock64`."""
    pos = data.find(TABLE_SIGNATURE_64)
    if pos == -1:
        raise ValueError(
            f"64-bit table signature (0xFFFFFFFFFFFFFFFF + 16x 0x00) not found in binary: {source_name}"
        )

    table_file_off = pos + len(TABLE_SIGNATURE_64)

    games = []
    curr = table_file_off
    # Always read the 5 core regional pairs, then dynamically detect additional pairs (e.g. PUBG FLASH & BGMI AIR in Birthday Edition)
    for idx, (label, pkg, edition) in enumerate(GAME_KEYS):
        if curr + 16 > len(data):
            break
        vm, gn = struct.unpack_from("<QQ", data, curr)
        if idx >= 5 and not (0x01000000 <= gn < vm <= 0x40000000):
            break
        games.append({
            "label": label,
            "package": pkg,
            "edition": edition,
            "vMatrix": vm,
            "GNames": gn,
        })
        curr += 16

    qwords = []
    raw_table_entries = []
    for _ in range(35):
        if curr + 8 > len(data):
            break
        val = struct.unpack_from("<Q", data, curr)[0]
        qwords.append(val)
        raw_table_entries.append((curr, val))
        curr += 8

    has_fname_shift, members, bones = _extract_member_dict(qwords, arch_bits=64)

    return {
        "arch_bits": 64,
        "arch_label": "64-bit AArch64 (ELF64)",
        "games": games,
        "table_offset": table_file_off,
        "has_fname_shift": has_fname_shift,
        "raw_entries": raw_table_entries,
        "members": members,
        "bones": bones,
    }


def parse_offsets_table_32(data: bytes, source_name: str) -> dict:
    """Parses 32-bit ELF32 `.data` table offsets from `sock` / `sockb`."""
    table_file_off = _locate_table_32(data, source_name)

    games = []
    curr = table_file_off
    # Always read the 5 core regional pairs, then dynamically detect additional pairs (e.g. PUBG FLASH & BGMI AIR in Birthday Edition)
    for idx, (label, pkg, edition) in enumerate(GAME_KEYS):
        if curr + 8 > len(data):
            break
        vm, gn = struct.unpack_from("<II", data, curr)
        if idx >= 5 and not (0x01000000 <= gn < vm <= 0x40000000):
            break
        games.append({
            "label": label,
            "package": pkg,
            "edition": edition,
            "vMatrix": vm,
            "GNames": gn,
        })
        curr += 8

    dwords = []
    raw_table_entries = []
    for _ in range(34):
        if curr + 4 > len(data):
            break
        val = struct.unpack_from("<I", data, curr)[0]
        dwords.append(val)
        raw_table_entries.append((curr, val))
        curr += 4

    has_fname_shift, members, bones = _extract_member_dict(dwords, arch_bits=32)

    return {
        "arch_bits": 32,
        "arch_label": "32-bit ARMv7a (ELF32)",
        "games": games,
        "table_offset": table_file_off,
        "has_fname_shift": has_fname_shift,
        "raw_entries": raw_table_entries,
        "members": members,
        "bones": bones,
    }


def parse_offsets_table(data: bytes, source_name: str) -> dict:
    """Auto-detects ELF32 vs ELF64 and dispatches to the matching `.data` table parser."""
    bits = detect_elf_bits(data)
    if bits == 32:
        return parse_offsets_table_32(data, source_name)
    return parse_offsets_table_64(data, source_name)


def _format_arch_tables(offsets: dict, member_name: str, file_size: int, sha256_hash: str) -> list:
    """Formats human-readable offset tables for one architecture (32-bit or 64-bit)."""
    bits = offsets["arch_bits"]
    members = offsets["members"]
    bones = offsets["bones"]
    games = offsets["games"]
    shift_status = (
        "Modern v4.7+ (0x08 FNameID shift detected)"
        if offsets["has_fname_shift"]
        else "Standard direct layout (no 0x08 FNameID shift)"
    )

    lines = []
    lines.append("=" * 80)
    lines.append(f" {bits}-BIT ARCHITECTURE REPORT ({offsets['arch_label']}) — Binary: {member_name}")
    lines.append("=" * 80)
    lines.append(f"Binary Size              : {file_size:,} bytes")
    lines.append(f"SHA-256 Hash             : {sha256_hash}")
    lines.append(f"Table Layout             : {shift_status}")
    lines.append(f"Data Table File Offset   : 0x{offsets['table_offset']:X}")
    lines.append("")

    lines.append(f"1. [{bits}-BIT] REGIONAL GAME BASE ADDRESSES (vMatrix & GNames)")
    lines.append("-" * 80)
    lines.append(f"{'Region / Game Package':<32} | {'Edition Tag':<15} | {'vMatrix Offset':<16} | {'GNames Offset'}")
    lines.append("-" * 80)
    for g in games:
        lines.append(
            f"{g['package'] + ' (' + g['label'] + ')':<32} | {g['edition']:<15} | 0x{g['vMatrix']:08X}       | 0x{g['GNames']:08X}"
        )
    lines.append("-" * 80)
    lines.append("")

    lines.append(f"2. [{bits}-BIT] CHARACTER STATE & ACTOR OFFSETS (ASTExtraCharacter / AActor)")
    lines.append("-" * 80)
    lines.append(f"{'Field / Attribute':<36} | {'Hex Offset':<16} | {'Decimal Value'}")
    lines.append("-" * 80)
    char_fields = [
        ("AActor_Role", "Role"),
        ("AActor_RootComponent", "RootComponent"),
        ("USceneComponent_ComponentToWorld", "ComponentToWorld"),
        ("USceneComponent_RelativeLocation", "RelativeLocation"),
        ("ACharacter_Mesh", "Mesh"),
        ("USkeletalMeshComponent_BoneArray", "BoneArray"),
        ("APlayerCameraManager_CameraCache", "CameraCache"),
        ("ASTExtraCharacter_PlayerName", "PlayerName"),
        ("ASTExtraCharacter_TeamID", "TeamID"),
        ("ASTExtraCharacter_bIsAI", "bIsAI"),
        ("ASTExtraCharacter_Health", "Health"),
        ("ASTExtraCharacter_HealthMax", "HealthMax"),
        ("ASTExtraCharacter_bDead", "bDead"),
        ("ASTExtraCharacter_CurrentWeapon", "CurrentWeapon"),
    ]
    for label, key in char_fields:
        val = members.get(key, 0)
        lines.append(f"{label:<36} | 0x{val:06X}         | {val}")
    lines.append("-" * 80)
    lines.append("")

    lines.append(f"3. [{bits}-BIT] WEAPON & EQUIPMENT OFFSETS (ASTExtraWeapon)")
    lines.append("-" * 80)
    lines.append(f"{'Field / Attribute':<36} | {'Hex Offset':<16} | {'Decimal Value'}")
    lines.append("-" * 80)
    for label, key in [
        ("ASTExtraWeapon_WeaponEntity", "ShootWeaponEntity"),
        ("ASTExtraWeapon_WeaponID", "WeaponID"),
        ("ASTExtraWeapon_CurBulletNum", "CurBulletNum"),
        ("ASTExtraWeapon_WeaponManager", "WeaponManager"),
    ]:
        val = members.get(key, 0)
        lines.append(f"{label:<36} | 0x{val:06X}         | {val}")
    lines.append("-" * 80)
    lines.append("")

    lines.append(f"4. [{bits}-BIT] SKELETAL BONE OFFSETS")
    lines.append("-" * 80)
    lines.append(f"{'Bone Node':<36} | {'Hex Offset':<16} | {'Decimal Value'}")
    lines.append("-" * 80)
    for bname, bval in bones.items():
        lines.append(f"Bone_{bname:<31} | 0x{bval:06X}         | {bval}")
    lines.append("-" * 80)
    lines.append("")
    return lines


def _format_cpp_block(offsets: dict, source_desc: str) -> list:
    """Formats ready-to-paste C++ definitions for one architecture inside include/Offsets.h."""
    bits = offsets["arch_bits"]
    members = offsets["members"]
    games = offsets["games"]

    # Order editions matching include/Offsets.h: Global, BGMI, Korea, Vietnam, Taiwan, PUBG FLASH, BGMI AIR
    order = [
        "GAME_GLOBAL", "GAME_BGMI", "GAME_KOREA", "GAME_VIETNAM",
        "GAME_TAIWAN", "GAME_PUBG_FLASH", "GAME_BGMI_AIR",
    ]
    by_ed = {g["edition"]: g for g in games}
    ordered_games = [by_ed[ed] for ed in order if ed in by_ed]

    lines = []
    lines.append("/**")
    lines.append(f" * Valid {bits}-bit UE4 Base Offsets extracted via REA inspection from {source_desc}:")
    for g in ordered_games:
        lines.append(f" * - {g['label']} ({g['package']}): vMatrix=0x{g['vMatrix']:08X}, GNames=0x{g['GNames']:08X}")
    lines.append(" */")
    lines.append("static const GameOffsets SUPPORTED_GAMES[] = {")
    for g in ordered_games:
        pkg_pad = max(1, 22 - len(g["package"]))
        ed_pad = max(1, 16 - len(g["edition"]))
        lines.append(
            f'    {{ "{g["package"]}",{" " * pkg_pad}{g["edition"]},'
            f'{" " * ed_pad}0x{g["vMatrix"]:08X}, 0x{g["GNames"]:08X}, 0x{g["vMatrix"]:08X} }},'
        )
    lines.append("};")
    lines.append("")
    lines.append("namespace UE4Offsets {")
    lines.append(f"    // Actor & Component Offsets ({bits}-bit)")
    lines.append(f"    constexpr uintptr_t AActor_Role                              = 0x{members['Role']:X};")
    lines.append(f"    constexpr uintptr_t AActor_RootComponent                     = 0x{members['RootComponent']:X};")
    lines.append(f"    constexpr uintptr_t USceneComponent_ComponentToWorld         = 0x{members['ComponentToWorld']:X};")
    lines.append(f"    constexpr uintptr_t USceneComponent_RelativeLocation         = 0x{members['RelativeLocation']:X};")
    lines.append(f"    constexpr uintptr_t ACharacter_Mesh                          = 0x{members['Mesh']:X};")
    lines.append(f"    constexpr uintptr_t USkeletalMeshComponent_BoneArray         = 0x{members['BoneArray']:X};")
    lines.append(f"    constexpr uintptr_t APlayerCameraManager_CameraCache         = 0x{members['CameraCache']:X};")
    lines.append("")
    lines.append(f"    // Player State, Health & Attributes ({bits}-bit)")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_PlayerName             = 0x{members['PlayerName']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_TeamID                 = 0x{members['TeamID']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_bIsAI                  = 0x{members['bIsAI']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_Health                 = 0x{members['Health']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_HealthMax              = 0x{members['HealthMax']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_bDead                  = 0x{members['bDead']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraCharacter_CurrentWeapon          = 0x{members['CurrentWeapon']:X};")
    lines.append("")
    lines.append(f"    // Weapon Structs ({bits}-bit)")
    lines.append(f"    constexpr uintptr_t ASTExtraWeapon_WeaponEntity              = 0x{members['ShootWeaponEntity']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraWeapon_WeaponID                  = 0x{members['WeaponID']:X};")
    lines.append(f"    constexpr uintptr_t ASTExtraWeapon_CurBulletNum              = 0x{members['CurBulletNum']:X};")
    lines.append("}")
    return lines


def generate_combined_report(arch_results: dict, source_name: str) -> str:
    """
    Formats extracted offsets (32-bit, 64-bit, or both) into human-readable tables
    and ready-to-paste dual-architecture C++ blocks for `include/Offsets.h`.
    `arch_results`: dict[int -> (member_name, offsets_dict, file_size, sha256_hash)]
    """
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    arches_present = sorted(arch_results.keys())
    arch_summary = " + ".join(f"{b}-bit" for b in arches_present)

    lines = []
    lines.append("=" * 80)
    lines.append(" OMEGA / DOOM DAEMON REA: DUAL-ARCHITECTURE EXTRACTED OFFSETS REPORT")
    lines.append("=" * 80)
    lines.append(f"Source Binary / Archive  : {source_name}")
    lines.append(f"Analysis Timestamp       : {now_str}")
    lines.append(f"Architectures Extracted  : {arch_summary}")
    lines.append("=" * 80)
    lines.append("")

    # Emit 32-bit report first (matches SECTION 1 in include/Offsets.h), then 64-bit (SECTION 2)
    for bits in (32, 64):
        if bits in arch_results:
            member_name, offsets, file_size, sha256_hash = arch_results[bits]
            lines.extend(_format_arch_tables(offsets, member_name, file_size, sha256_hash))

    lines.append("=" * 80)
    lines.append(" READY-TO-PASTE C++ SOURCE FOR sock64b-project/include/Offsets.h")
    lines.append("=" * 80)
    lines.append("")

    if 32 in arch_results and 64 in arch_results:
        m32, off32, _, _ = arch_results[32]
        m64, off64, _, _ = arch_results[64]
        lines.append("// ============================================================================")
        lines.append("// SECTION 1: 32-BIT ARMv7a OFFSETS  (Binaries: `sock` & `sockb`)")
        lines.append("// ============================================================================")
        lines.append("#if defined(__arm__) && !defined(__aarch64__)")
        lines.append("")
        lines.extend(_format_cpp_block(off32, f"{source_name}/{m32}"))
        lines.append("")
        lines.append("// ============================================================================")
        lines.append("// SECTION 2: 64-BIT AArch64 OFFSETS  (Binaries: `sock64` & `sock64b`)")
        lines.append("// ============================================================================")
        lines.append("#else")
        lines.append("")
        lines.extend(_format_cpp_block(off64, f"{source_name}/{m64}"))
        lines.append("")
        lines.append("#endif // END 32-BIT ARMv7a (#if __arm__) vs 64-BIT AArch64 (#else)")
    elif 32 in arch_results:
        m32, off32, _, _ = arch_results[32]
        lines.append("// Paste into SECTION 1 (32-BIT ARMv7a: `#if defined(__arm__) && !defined(__aarch64__)`)")
        lines.extend(_format_cpp_block(off32, f"{source_name}/{m32}"))
    elif 64 in arch_results:
        m64, off64, _, _ = arch_results[64]
        lines.append("// Paste into SECTION 2 (64-BIT AArch64: `#else`)")
        lines.extend(_format_cpp_block(off64, f"{source_name}/{m64}"))

    lines.append("")
    lines.append("=" * 80)
    lines.append(" END OF REPORT")
    lines.append("=" * 80)

    return "\n".join(lines)


def process_target(
    target_path: str,
    output_dir: str,
    password: bytes = DEFAULT_ZIP_PASS,
    arch_mode: str = "both",
) -> str:
    """Processes a single target (standalone ELF or zip archive), extracts offsets, writes report."""
    path_obj = Path(target_path)
    if not path_obj.exists():
        raise FileNotFoundError(f"Target path not found: {target_path}")

    arch_results = {}

    if path_obj.suffix.lower() == ".zip":
        print(f"[*] Decrypting and reading daemon binaries ({arch_mode}) from archive: {path_obj.name}")
        bins = extract_binaries_from_zip(str(path_obj), password, arch_mode=arch_mode)
        for bits, (member_name, data) in sorted(bins.items()):
            fsize = len(data)
            sha = calculate_sha256(data)
            print(f"    - [{bits}-bit] {member_name:<8}: {fsize:,} bytes | SHA-256: {sha[:16]}...")
            offsets = parse_offsets_table(data, f"{path_obj.name}/{member_name}")
            arch_results[bits] = (member_name, offsets, fsize, sha)

        version_tag = (
            path_obj.stem
            .replace("xalldatq-", "")
            .replace("xalldatq", "")
            .replace("doomsocks-", "")
            .replace("doomsocks", "")
        )
        if not version_tag or version_tag.startswith("-"):
            version_tag = "original"
        else:
            version_tag = version_tag.lstrip("-_")

        if arch_mode == "32":
            out_filename = f"offsets_{version_tag}_32bit.txt"
        elif arch_mode == "64":
            out_filename = f"offsets_{version_tag}_64bit.txt"
        else:
            out_filename = f"offsets_{version_tag}.txt"
    else:
        print(f"[*] Reading standalone ELF binary: {path_obj.name}")
        with open(target_path, "rb") as f:
            data = f.read()
        bits = detect_elf_bits(data)
        fsize = len(data)
        sha = calculate_sha256(data)
        print(f"    - Detected architecture : {bits}-bit ELF")
        print(f"    - Binary size           : {fsize:,} bytes")
        print(f"    - SHA-256 Checksum      : {sha}")
        offsets = parse_offsets_table(data, path_obj.name)
        arch_results[bits] = (path_obj.name, offsets, fsize, sha)
        out_filename = f"offsets_{path_obj.stem}_{bits}bit.txt"

    report_text = generate_combined_report(arch_results, path_obj.name)

    os.makedirs(output_dir, exist_ok=True)
    out_file_path = os.path.join(output_dir, out_filename)

    with open(out_file_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    print(f"[+] Output written to   : {out_file_path}")
    print("\n" + report_text)
    return out_file_path


def main():
    parser = argparse.ArgumentParser(
        description="Dual-Architecture (32-bit + 64-bit) Daemon Dynamic Offset Extraction Utility for Offsets.h"
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=None,
        help="Path to daemon binary (sock/sockb/sock64/sock64b) or xalldatq-*.zip archive. If omitted, scans 'original_files/'"
    )
    parser.add_argument(
        "--arch",
        choices=["both", "64", "32"],
        default="both",
        help="Architecture(s) to extract from zip archives: 'both' (default), '64', or '32'"
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to save generated offsets text files (default: ../generated_offsets)"
    )
    parser.add_argument(
        "--password",
        default="d71e173b5e7w5f424kd3a1d1b302029",
        help="Master decryption password for xalldatq / doomsocks zip archives"
    )

    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    base_dir = script_dir.parent
    default_original_dir = base_dir / "original_files"
    output_dir = Path(args.output_dir) if args.output_dir else (base_dir / "generated_offsets")
    output_dir.mkdir(parents=True, exist_ok=True)

    pwd = args.password.encode("utf-8")

    if args.target:
        process_target(args.target, str(output_dir), pwd, arch_mode=args.arch)
    else:
        print("=" * 80)
        print(f" Dual-Arch Daemon Offset Extraction Utility (Batch Mode | arch={args.arch})")
        print(f" Scanning directory: {default_original_dir}")
        print("=" * 80)

        targets = []
        if default_original_dir.exists():
            for f in sorted(default_original_dir.iterdir()):
                if f.is_file() and (f.suffix.lower() == ".zip" or f.name.lower().startswith("sock")):
                    targets.append(str(f))

        if not targets:
            print(f"[!] No archives or daemon binaries found in: {default_original_dir}")
            print("    Please provide a file directly: python3 extract_offsets.py <file>")
            sys.exit(1)

        print(f"[*] Found {len(targets)} target(s) to analyze:")
        for t in targets:
            print(f"    - {t}")
        print("")

        for t in targets:
            print("-" * 80)
            process_target(t, str(output_dir), pwd, arch_mode=args.arch)
            print("-" * 80 + "\n")

    print("[SUCCESS] All offset reports generated successfully!")


if __name__ == "__main__":
    main()
