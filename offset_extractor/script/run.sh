#!/bin/bash
# ==============================================================================
# Omega-REA Automated Dual-Architecture Offset Extractor Runner (32-bit + 64-bit)
# Usage:
#   ./run.sh                             (Auto-discovers zips, daemons & libUE4*.so for BOTH 32-bit & 64-bit)
#   ./run.sh --arch 32|64|both           (Batch daemon extraction restricted to selected arch)
#   ./run.sh <file_or_zip> [extra opts]  (Auto-detects target type & extracts offsets)
#
# Examples:
#   ./run.sh ../original_files/xalldatq-v4_7.zip
#   ./run.sh ../original_files/xalldatq-v4_7.zip --arch 32
#   ./run.sh /path/to/sock               (32-bit standalone daemon)
#   ./run.sh /path/to/sock64b            (64-bit standalone daemon)
#   ./run.sh /path/to/libUE4.so --edition BGMI
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOCK_EXTRACTOR="$SCRIPT_DIR/extract_offsets.py"
LIBUE4_EXTRACTOR="$SCRIPT_DIR/extract_from_libue4.py"
WORKSPACE_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"

if [ ! -f "$SOCK_EXTRACTOR" ] || [ ! -f "$LIBUE4_EXTRACTOR" ]; then
    echo "[!] Error: Required extraction scripts not found in $SCRIPT_DIR"
    exit 1
fi

# Check if invoked in batch mode (no positional file argument, e.g. `./run.sh` or `./run.sh --arch 32`)
if [ "$#" -eq 0 ] || [[ "$1" == -* ]]; then
    echo "================================================================================"
    echo " OMEGA-REA DUAL-ARCH OFFSET EXTRACTION (32-BIT + 64-BIT): BATCH DISCOVERY MODE"
    echo "================================================================================"

    # 1. Run dual-arch daemon extraction (sock / sockb + sock64 / sock64b) if archives/daemons exist
    HAVE_DAEMON=0
    for cand in "$SCRIPT_DIR/../original_files"/*.zip "$SCRIPT_DIR/../original_files"/sock*; do
        if [ -f "$cand" ]; then
            HAVE_DAEMON=1
            break
        fi
    done

    if [ "$HAVE_DAEMON" -eq 1 ]; then
        echo ""
        echo "[*] Phase 1: Scanning daemon payloads (32-bit sock/sockb + 64-bit sock64/sock64b)..."
        python3 "$SOCK_EXTRACTOR" "$@"
    else
        echo ""
        echo "[i] Phase 1 Skipped: No daemon archives (xalldatq-*.zip / doomsocks-*.zip) found in original_files/."
        echo "    Operating in standalone direct libUE4.so analysis mode."
    fi

    # 2. Run libUE4.so extraction (auto-detects 32-bit ELF32 & 64-bit ELF64) if present
    echo ""
    echo "[*] Phase 2: Scanning reconstructed game libraries (32-bit & 64-bit libUE4*.so)..."
    FOUND_SO=0
    for cand in "$WORKSPACE_ROOT/Originals"/libUE4*.so "$SCRIPT_DIR/../original_files"/libUE4*.so; do
        if [ -f "$cand" ]; then
            FOUND_SO=1
            echo "[*] Found reconstructed game library: $cand"
            python3 "$LIBUE4_EXTRACTOR" "$cand"
        fi
    done

    if [ "$FOUND_SO" -eq 0 ]; then
        echo "[i] Note: No libUE4*.so files found in Originals/ or original_files/."
        echo "    To extract directly from the game library, dump it with UE4Dumper (32-bit or 64-bit) and place in Originals/."
    fi

    echo ""
    echo "[+] Extraction run complete. Output reports saved in 'generated_offsets/'."
else
    TARGET="$1"
    shift
    if [ ! -f "$TARGET" ]; then
        echo "[!] Error: Target file does not exist: $TARGET"
        exit 1
    fi

    echo "[*] Running dual-arch extraction on target: $TARGET"
    FILENAME=$(basename "$TARGET")

    # Routing based on file type / name
    if [[ "$FILENAME" == *.so* ]] || [[ "$FILENAME" == *libUE4* ]]; then
        echo "[*] Routing to libUE4.so Dual-Arch Direct Extractor (auto-detects 32-bit / 64-bit)..."
        python3 "$LIBUE4_EXTRACTOR" "$TARGET" "$@"
    elif [[ "$FILENAME" == *.zip* ]] || [[ "$FILENAME" == *sock* ]]; then
        echo "[*] Routing to Dual-Arch Daemon Table Extractor (32-bit + 64-bit)..."
        python3 "$SOCK_EXTRACTOR" "$TARGET" "$@"
    else
        # Inspect ELF / archive header
        MAGIC=$(head -c 4 "$TARGET")
        if [ "$MAGIC" = "PK"$'\x03'$'\x04' ]; then
            echo "[*] Target identified as ZIP archive. Routing to Dual-Arch Daemon Extractor..."
            python3 "$SOCK_EXTRACTOR" "$TARGET" "$@"
        elif [ "$MAGIC" = $'\x7f'"ELF" ]; then
            # Check size: libUE4 is typically > 50 MB, daemon is < 5 MB
            FSIZE=$(stat -c%s "$TARGET")
            if [ "$FSIZE" -gt 10000000 ]; then
                echo "[*] Target identified as large ELF (>10MB). Routing to libUE4.so Direct Extractor..."
                python3 "$LIBUE4_EXTRACTOR" "$TARGET" "$@"
            else
                echo "[*] Target identified as daemon ELF (<10MB). Routing to Dual-Arch Daemon Extractor..."
                python3 "$SOCK_EXTRACTOR" "$TARGET" "$@"
            fi
        else
            echo "[!] Unrecognized target format. Defaulting to Dual-Arch Daemon Extractor..."
            python3 "$SOCK_EXTRACTOR" "$TARGET" "$@"
        fi
    fi
fi
