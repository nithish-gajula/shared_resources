# Omega-REA Automated Dual-Architecture Offset Extractor (32-Bit + 64-Bit)

## 1. Overview & Purpose
This utility is an automated reverse engineering and static analysis toolchain designed to extract all required **32-bit ARMv7a** (`sock` / `sockb`) and **64-bit AArch64** (`sock64` / `sock64b`) UE4 memory pointers, actor attributes, weapon structures, component offsets, and skeletal bone tables for [`include/Offsets.h`](file:///home/icps1101/Desktop/Omega-REA/sock64b-project/include/Offsets.h) across all 3 projects (`sock64b-project`, `omega-unified/sock64b-project`, and `omega-refined/sock64b-project`).

The toolchain provides **two independent, complementary dual-architecture workflows**:

1. **Workflow A: Daemon Payload Extraction ([`extract_offsets.py`](file:///home/icps1101/Desktop/Omega-REA/shared_resources/offset_extractor/script/extract_offsets.py))**:
   - Inspects **both 32-bit ARMv7a (`sock` / `sockb`, ELF32) and 64-bit AArch64 (`sock64b` / `sock64`, ELF64)** standalone daemon binaries or password-protected payload archives (`xalldatq-*.zip` / `doomsocks-*.zip`).
   - Automatically detects ELF class (`ELFCLASS32` vs `ELFCLASS64`), auto-detects **5-edition** (v4.6/v4.7) vs **7-edition** (Birthday Edition: adds `PUBG FLASH` & `BGMI AIR`) `.data` base tables, detects structural layout shifts (`0x08` `FNameID` shift), and outputs a **single ready-to-paste dual-architecture C++ block** containing:
     - **SECTION 1 (32-bit)**: `#if defined(__arm__) && !defined(__aarch64__)`
     - **SECTION 2 (64-bit)**: `#else`
2. **Workflow B: Direct Game Library Extraction ([`extract_from_libue4.py`](file:///home/icps1101/Desktop/Omega-REA/shared_resources/offset_extractor/script/extract_from_libue4.py))**:
   - Inspects reconstructed Unreal Engine 4 shared libraries (**32-bit `armeabi-v7a` `libUE4.so`** or **64-bit `arm64-v8a` `libUE4.so`**) dumped directly from a live game process using `UE4Dumper` (`ue4dumper32` via Syscall 376 or `ue4dumper64` via Syscall 270).
   - Auto-detects ELF32 vs ELF64 program headers and extracts `GNames`, `GWorld` / `vMatrix`, character state (`TeamID`, `bIsAI`, `Health`, `HealthMax`, `bDead`, `CurrentWeapon`, `PlayerName`), weapon structs (`WeaponEntity`, `WeaponID`, `CurBulletNum`), and actor component offsets directly from UE4 reflection metadata and machine code.
   - Annotates each generated report with the exact target section in `include/Offsets.h` (**SECTION 1** for 32-bit or **SECTION 2** for 64-bit).

---

## 2. Directory Structure

```text
shared_resources/offset_extractor/
├── original_files/              # Reference encrypted zip archives (STRICTLY IMMUTABLE baselines)
│   ├── xalldatq-v4_6.zip        # v4.6 Reference payload (WinZip AES-256 encrypted, 32-bit + 64-bit)
│   └── xalldatq-v4_7.zip        # v4.7 Reference payload (PKZIP stream cipher encrypted, 32-bit + 64-bit)
├── generated_offsets/           # Auto-generated formatted offset reports & ready-to-paste C++ snippets
│   ├── offsets_v4_6.txt         # Dual-arch (32-bit + 64-bit) extracted offsets from v4.6 daemon archive
│   ├── offsets_v4_7.txt         # Dual-arch (32-bit + 64-bit) extracted offsets from v4.7 daemon archive
│   └── offsets_libUE4_v4_7.txt  # Direct 64-bit offsets extracted from reconstructed libUE4_v4_7.so
├── script/                      # Extraction engines and automation runner
│   ├── extract_offsets.py       # Dual-arch (32-bit + 64-bit) daemon / archive extractor
│   ├── extract_from_libue4.py   # Dual-arch (32-bit + 64-bit) direct libUE4.so extractor
│   └── run.sh                   # Unified executable shell runner wrapper
└── README.md                    # Setup, forensic mechanics & usage guide
```

> [!IMPORTANT]
> **Strict Immutability Policy**: Files inside `original_files/` and `Originals/` (`Originals/libUE4_v4_7.so`, etc.) serve as ground-truth reference baselines. They can be accessed freely for inspection and extraction, but **must never be modified, renamed, deleted, or overwritten**.

---

## 3. System Requirements & Setup

### Prerequisites
1. **Linux OS / Android Host / WSL2** (Tested on Ubuntu 20.04/22.04/24.04 LTS).
2. **Python 3.8+** (Standard library only; zero external `pip` dependencies required).
3. **7-Zip (`7zz` or `p7zip`) & `unzip`**: Required for decrypting WinZip AES-256 encrypted archives (e.g., `xalldatq-v4_6.zip`).

### Installation Commands (Debian / Ubuntu)
```bash
sudo apt-get update
sudo apt-get install -y python3 p7zip-full unzip
```

---

## 4. How to Use

### 4.1 Batch Auto-Discovery Mode (Recommended)
Automatically scans `original_files/` and `Originals/`, extracting **both 32-bit and 64-bit** offsets from every daemon archive/binary and every reconstructed `libUE4*.so`:

```bash
cd shared_resources/offset_extractor/script
./run.sh
```

Restrict batch daemon extraction to a single architecture if needed:
```bash
./run.sh --arch 32    # Extract 32-bit (sock / sockb) only -> offsets_<tag>_32bit.txt
./run.sh --arch 64    # Extract 64-bit (sock64 / sock64b) only -> offsets_<tag>_64bit.txt
./run.sh --arch both  # Extract BOTH 32-bit + 64-bit (default) -> offsets_<tag>.txt
```

### 4.2 Single Target Extraction

#### Option 1: Encrypted Daemon Archives (`xalldatq-*.zip` / `doomsocks-*.zip`)
Extracts **both 32-bit (`sock`) and 64-bit (`sock64b`)** by default into one combined report:
```bash
cd shared_resources/offset_extractor/script
./run.sh ../original_files/xalldatq-v4_7.zip
```
Or extract only one architecture from an archive:
```bash
./run.sh ../original_files/xalldatq-v4_7.zip --arch 32
./run.sh ../original_files/xalldatq-v4_7.zip --arch 64
```

#### Option 2: Standalone Daemon Executable (`sock`, `sockb`, `sock64`, or `sock64b`)
Architecture (`32-bit ELF32` vs `64-bit ELF64`) is auto-detected from the ELF header:
```bash
cd shared_resources/offset_extractor/script
./run.sh /path/to/sock       # Auto-detects 32-bit ARMv7a -> offsets_sock_32bit.txt
./run.sh /path/to/sock64b    # Auto-detects 64-bit AArch64 -> offsets_sock64b_64bit.txt
```

#### Option 3: Direct Extraction from Reconstructed `libUE4.so` (32-Bit or 64-Bit)
Architecture (`32-bit ELF32` vs `64-bit ELF64`) is auto-detected automatically. Use `--edition` (`GL`, `BGMI`, `KR`, `VN`, `TW`, `FLASH`, `BGMI_AIR`; default `BGMI`) to label the generated C++ snippet:
```bash
cd shared_resources/offset_extractor/script

# 64-bit libUE4.so (BGMI)
./run.sh /home/icps1101/Desktop/Omega-REA/Originals/libUE4_v4_7.so --edition BGMI

# 32-bit libUE4.so (Global)
./run.sh /home/icps1101/Desktop/Omega-REA/Originals/libUE4_32_v4_7.so --edition GL
```
*or directly with Python:*
```bash
python3 extract_from_libue4.py /path/to/libUE4.so --edition BGMI
```

---

## 5. Workflow for Future Game Releases (32-Bit + 64-Bit)

When a new game patch is released (e.g. **v4.8+**):

### Path A — From a New `xalldatq-v4_8.zip` Archive
1. Place the archive in `original_files/` (or pass its path directly).
2. Run:
   ```bash
   cd shared_resources/offset_extractor/script
   ./run.sh /path/to/xalldatq-v4_8.zip
   ```
3. Open `generated_offsets/offsets_v4_8.txt` — it already contains both **SECTION 1 (32-bit)** and **SECTION 2 (64-bit)** C++ definitions ready to copy into `include/Offsets.h`.

### Path B — Direct Extraction From Live Game Memory (`UE4Dumper`)
1. **Dump 64-bit `libUE4.so` (from a 64-bit game installation):**
   ```bash
   adb shell su -c "/data/local/tmp/ue4dumper64 --package com.pubg.imobile --lib --fast --output /data/local/tmp"
   adb pull /data/local/tmp/libUE4.so Originals/libUE4_v4_8.so
   ./run.sh /home/icps1101/Desktop/Omega-REA/Originals/libUE4_v4_8.so --edition BGMI
   ```
2. **Dump 32-bit `libUE4.so` (from a 32-bit game installation, if maintaining 32-bit parity):**
   ```bash
   adb shell su -c "/data/local/tmp/ue4dumper32 --package com.pubg.imobile --lib --fast --output /data/local/tmp"
   adb pull /data/local/tmp/libUE4.so Originals/libUE4_32_v4_8.so
   ./run.sh /home/icps1101/Desktop/Omega-REA/Originals/libUE4_32_v4_8.so --edition BGMI
   ```

### Updating `Offsets.h` & Rebuilding All 4 Daemons
1. Open `include/Offsets.h` in all 3 projects (`sock64b-project`, `omega-unified/sock64b-project`, `omega-refined/sock64b-project`):
   - Paste **32-bit** values into **`SECTION 1: 32-BIT ARMv7a OFFSETS`** (`#if defined(__arm__) && !defined(__aarch64__)`).
   - Paste **64-bit** values into **`SECTION 2: 64-BIT AArch64 OFFSETS`** (`#else`).
2. Recompile & package all 4 daemons (`sock64b`, `sock64`, `sockb`, `sock`):
   ```bash
   cd sock64b-project
   ./build.sh
   make pack
   ```

---

## 6. Technical Mechanisms & Forensic Analysis

### 6.1 Daemon `.data` Table Layout (`extract_offsets.py`)

Both 32-bit (`sock` / `sockb`) and 64-bit (`sock64` / `sock64b`) daemons share the **exact same logical slot order**, differing only in word size (4-byte DWORDs vs 8-byte QWORDs) and sentinel header:

| Property | 32-Bit ARMv7a (`sock` / `sockb`, ELF32) | 64-Bit AArch64 (`sock64` / `sock64b`, ELF64) |
| :--- | :--- | :--- |
| **Table Sentinel** | `0xFFFFFFFF` + 4B word + `0x00000000` (fallback: syscall trailer `376`, `377` = `0x178`, `0x179`) | `0xFFFFFFFFFFFFFFFF` + 16× `0x00` |
| **Regional Base Pairs (×5)** | 5 × `(uint32 vMatrix, uint32 GNames)` = 40 bytes | 5 × `(uint64 vMatrix, uint64 GNames)` = 80 bytes |
| **Member Offset Slots** | 34 × `uint32` DWORDs | 35 × `uint64` QWORDs |
| **Slot Mapping (`[0..23]`)** | `[0]` Role, `[1]` WeaponManager, `[2]` RootComponent, `[3]` ComponentToWorld, `[4]` RelativeLocation, `[5]` WeaponID, `[8]` Mesh, `[9]` BoneArray, `[10]` CameraCache, `[11]` PlayerName, `[12]` TeamID, `[13]` bIsAI, `[14]` Health (`+4` HealthMax), `[15]` bDead, `[17]` CurrentWeapon, `[20/21]` WeaponEntity, `[22/23]` CurBulletNum | Identical slot indices! |
| **`FNameID` Shift Detection** | If slot `[20] == 0x08`, `WeaponEntity` shifts to `[21]` & `CurBulletNum` to `[23]` | Same (`v4.6`: no shift; `v4.7+`: `0x08` at slot `[20]`) |
| **ZIP Master Password** | `d71e173b5e7w5f424kd3a1d1b302029` | `d71e173b5e7w5f424kd3a1d1b302029` |

### 6.2 `libUE4.so` Direct Extraction Mechanics (`extract_from_libue4.py`)

1. **ELF32 / ELF64 Auto-Detection**:
   - Inspects `EI_CLASS` (`ehdr[4]`): `1` → `Elf32_Phdr` (32-byte program headers, ARMv7a) or `2` → `Elf64_Phdr` (56-byte program headers, AArch64).
2. **GNames Resolution**:
   - **64-bit**: Cross-references UTF-16 `"Wait For Game"` via `ADRP` + `ADD` and decodes the immediately preceding `ADRP` + `LDR X0, [X8, #off]` (`0x0EDDC120` in v4.7 BGMI).
   - **32-bit**: Scans ARMv7a literal pools around `"Wait For Game"` references and validates live 4-byte aligned pointers in `.data` against regional anchors (`0x0A651F34` in v4.7 BGMI).
3. **GWorld & ViewMatrix Resolution**:
   - **64-bit**: Decodes the Meyer's singleton guard (`ADRP` + `ADD` + `LDARB` + `TBZ`), verifying the live pointer at `guard - 8` and preceding `90.0f` (`0x42B40000`) FOV float (`0x0F35CE70` in v4.7 BGMI).
   - **32-bit**: Scans `.data` for the `90.0f` (`0x42B40000`) FOV marker paired with a live 4-byte aligned `UWorld` pointer and initialized guard flag (`0x0AA4B720` in v4.7 BGMI).
4. **Reflection & Machine-Code Frequency Analysis**:
   - Resolves `TeamID`, `bIsAI`, and `ShootWeaponEntity` from `.rodata` `UProperty` tables (8-byte pointers on ELF64, 4-byte pointers on ELF32).
   - Scans `.text` load frequencies (`LDR St` / `LDRB Wt` on AArch64; `LDR Rt` / `LDRB Rt` on ARMv7a) to locate `Health`, `HealthMax`, and `bDead`.
