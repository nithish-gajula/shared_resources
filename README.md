# `shared_resources` — Tester Distribution & Release Artifacts

The dedicated distribution and release repository for external testers, quality assurance (QA) engineers, and security auditors evaluating the Omega / Doom runtime architecture.

This repository provides pre-built, production-ready debug APKs and test resources, allowing testers to install and evaluate the latest features without requiring a full local compilation pipeline.

---

## Release Artifacts Catalog

| Artifact | Version | Release Date | Architecture | Key Features / Changelog |
| :--- | :--- | :--- | :--- | :--- |
| [**`app-debug-refined-v4.23.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.23.apk) | **v4.23** | **2026-11-30** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Med Kit (MedicineBox) Low/High keyword discrimination without Level dependencies; complete removal of Lucky Egg code and configs; Blueprint signature discrimination (`BP_Map_Pickup_C` vs `BP_MapA_*` map containers); 4-tier Supply Crates (Low, Medium, High, Yellow) aligned grid; 3-tier Equipment Box (Low, Medium, High); Metro Level (Lv1..Lv5) & Tier (High/Med/Low) intersection filters; 100% offline execution. |
| [**`app-debug-unified-v3.18.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.18.apk) | **v3.18** | **2026-11-30** | `arm64-v8a` (AArch64) | **Unified Omega Monorepo (`com.ghost.omega`)**: Med Kit Low/High keyword discrimination; complete removal of Lucky Egg code and configs; Blueprint signature discrimination (`BP_Map_Pickup_C`); 4-tier Supply Crates; 3-tier Equipment Box; unified internal storage logging (2-second interval, mode switches, precise distance); 100% offline execution. |
| [**`app-debug-v3.2.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.2.apk) | **v3.2** | **2026-11-30** | `arm64-v8a` (AArch64) | **Omega Standalone Framework (`com.ghost.omega`)**: Med Kit Low/High discrimination; complete removal of Lucky Egg code/configs; Blueprint signature discrimination; 4-tier Supply Crates; 3-tier Equipment Box; full Metro feature alignment. |
| [**`app-debug-refined-v4.22.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.22.apk) | **v4.22** | 2026-11-30 | `arm64-v8a` (AArch64) | Blueprint signature discrimination (`(BP_Map_ || Map_Pickup) && !MapA && !MapB`), renamed UI checkbox to "Blueprint". |
| [**`app-debug-unified-v3.17.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.17.apk) | **v3.17** | 2026-11-30 | `arm64-v8a` (AArch64) | Blueprint signature discrimination and checkbox rename to "Blueprint" in unified monorepo. |
| [**`app-debug-v3.1.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.1.apk) | **v3.1** | 2026-11-30 | `arm64-v8a` (AArch64) | Blueprint signature discrimination and checkbox rename to "Blueprint" in standalone project. |
| [**`app-debug-refined-v4.21.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.21.apk) | **v4.21** | 2026-11-30 | `arm64-v8a` (AArch64) | 4-tier Supply Crates (Low, Medium, High, Yellow) with prefix sanitization and aligned 2-column grid. |
| [**`app-debug-unified-v3.16.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.16.apk) | **v3.16** | 2026-11-30 | `arm64-v8a` (AArch64) | 4-tier Supply Crates with aligned 2-column layout in unified monorepo. |
| [**`app-debug-v3.0.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.0.apk) | **v3.0** | 2026-11-30 | `arm64-v8a` (AArch64) | 4-tier Supply Crates in standalone project. |
| [**`app-debug-refined-v4.20.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.20.apk) | **v4.20** | 2026-11-30 | `arm64-v8a` (AArch64) | 3-tier Equipment Box (Low, Medium, High) with prefix sanitization (`HighLevel` stripping). |
| [**`app-debug-unified-v3.15.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.15.apk) | **v3.15** | 2026-11-30 | `arm64-v8a` (AArch64) | 3-tier Equipment Box and unified internal storage logging implementation. |
| [**`app-debug-v2.9.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v2.9.apk) | **v2.9** | 2026-11-30 | `arm64-v8a` (AArch64) | 3-tier Equipment Box and storage logging in standalone project. |

---

## Tester Prerequisites & Device Compatibility

Before installing and testing the release APKs, verify the following device requirements:

1. **Android Operating System:**
   - Supported versions: **Android 9.0 (Pie / API 28) through Android 15.0 (Vanilla Ice Cream / API 35)**.
   - Target ABI: **64-bit ARM (`arm64-v8a` / AArch64)**. 32-bit devices are not supported.
2. **Superuser (Root) Access:**
   - A rooted Android environment is required to allow the background introspection engine (`sock64b`) to perform kernel `process_vm_readv` (Syscall 270) memory access.
   - Supported root managers:
     - **Magisk** (v24.0+)
     - **KernelSU** (v0.6.0+)
     - **APatch** (v10.7+)
3. **Computer with ADB (Android Debug Bridge):**
   - Required for sideloading APKs, inspecting real-time diagnostics, and capturing test reports.

---

## Environment Setup for Testing

### 🐧 Linux Platform Setup (Ubuntu / Debian / Fedora)

#### 1. Install ADB (Android Debug Bridge) & Git
```bash
sudo apt update
sudo apt install -y adb git
```

#### 2. Configure USB Permissions (udev rules)
```bash
# Add current user to plugdev group
sudo usermod -aG plugdev $USER

# Restart ADB server
adb kill-server
adb start-server
```

#### 3. Enable USB Debugging on Your Android Phone
- Open **Settings** > **About Phone**.
- Tap **Build Number** 7 times to enable **Developer Options**.
- Go to **Settings** > **Developer Options** and enable **USB Debugging**.
- Connect your phone via USB cable and verify detection:
  ```bash
  adb devices
  ```
  *(Accept the "Allow USB debugging?" prompt on your phone screen)*.

---

### 🪟 Windows Platform Setup (Windows 10 / 11)

#### 1. Install ADB (Android Debug Bridge)
- **Option A (Via Windows Package Manager — Quickest):**
  Open PowerShell and run:
  ```powershell
  winget install Google.PlatformTools
  ```
- **Option B (Manual ZIP Download):**
  1. Download the [Android SDK Platform-Tools for Windows](https://dl.google.com/android/repository/platform-tools-latest-windows.zip).
  2. Extract to `C:\platform-tools`.
  3. Add `C:\platform-tools` to your user `Path` environment variable.

#### 2. Install USB OEM Drivers (If Phone is Not Detected)
- If your device does not appear in `adb devices`:
  - Install [Google USB Driver](https://developer.android.com/studio/run/win-usb) or your phone manufacturer's official driver (Samsung Smart Switch, Xiaomi Mi PC Suite, OnePlus USB Drivers).

#### 3. Verify Connection in PowerShell / Command Prompt
```powershell
adb devices
```
Expected output:
```text
List of devices attached
0123456789ABCDEF    device
```

---

## Installation & Deployment Process

### 1. Clone the `shared_resources` Repository

```bash
# Linux
git clone git@github.com:nithish-gajula/shared_resources.git
cd shared_resources

# Windows (PowerShell or Git Bash)
git clone https://github.com/nithish-gajula/shared_resources.git
cd shared_resources
```

### 2. Sideload the Latest Debug APK

Choose the desired package variant to install:

```bash
# Refined Doom Monorepo (v4.23 - Recommended)
adb install -r app-debug-refined-v4.23.apk

# Unified Omega Monorepo (v3.18)
adb install -r app-debug-unified-v3.18.apk

# Standalone Omega Project (v3.2)
adb install -r app-debug-v3.2.apk
```

---

## Application Testing & Verification Workflow

Follow these steps to conduct thorough end-to-end testing:

### Step 1: Launch Application & Grant Overlay Permissions
- Open the newly installed app (**Doom** or **Omega**) from your launcher.
- On first launch, the app prompts for **"Display over other apps"** (Overlay) permission. Enable it in the system settings dialog.

### Step 2: Configure & Start
- The application operates **100% offline** with zero server authentication gates.
- Tap **Continue** / **Start**.

### Step 3: Approve Superuser (Root) Request
- When prompted, approve the **Superuser Request** triggered by your root solution (Magisk / KernelSU / APatch).
- The application automatically unpacks the background introspection daemon, initializes the abstract socket IPC bridge, and launches the floating overlay widget.

### Step 4: In-Game Overlay Testing
1. Launch target game (e.g., BGMI, PUBG Mobile Global/KR/VN/TW).
2. Tap the floating logo to open the control menu.
3. Test toggles across each category:
   - **ESP View:** Player Box, Skeletons, Snaplines, Distance, Health, and **360° Warning Indicator**.
   - **Weapon View:** Weapon pickups, ammo, and attachments.
   - **Vehicle View:** Vehicle rendering (Buggy, UAZ, Dacia, Mirado, etc.).
   - **Metro View:**
     - **Treasure Boxes / Crates:** Med Kit (Low/High), Supply Crate (Low/Medium/High/Yellow), Equipment Box (Low/Medium/High), Safe (Decrypt), Desk Drawer, Locker, Storage Cabinet, Outdoor Dumpster, Sedan Trunk Lid, Luggage Bag, Suitcase, Wall Cabinet, Cardboard Box, Radiator Box, Blue Worker Outfit.
     - **Seal City Map Items:** Blueprint, Solid Gold Egg, Lens, Golden/Silver Treasure Seals, Adrenaline Syringe, Processor (GPU), Detector, Tablet PC, Military Battery/Circuit Board, Top Secret Information.
     - **Level & Tier Filters:** Combined intersection filtering (e.g. Lv3 + Lv4 + Lv5 with High tier).

---

## Capturing Logs & Diagnostic Reports

When reporting anomalies, crashes, or missing items, collect unified logs using the commands below:

### Linux Log Collection
```bash
# Capture full unified diagnostic trace to file
adb logcat -v time -s "Launcher:*" "OmegaNativeLoader:*" "OmegaLog:*" "ESPView:*" "sock64b:*" "DoomApp:*" "OmegaApp:*" > test_report_$(date +%Y%m%d_%H%M%S).txt
```

### Windows Log Collection (PowerShell)
```powershell
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
adb logcat -v time -s "Launcher:*" "OmegaNativeLoader:*" "OmegaLog:*" "ESPView:*" "sock64b:*" "DoomApp:*" "OmegaApp:*" | Out-File -Encoding utf8 "test_report_$timestamp.txt"
```

### Device Storage Log Files
In addition to logcat, the introspection engine writes persistent logs directly to device storage at 2-second intervals:
```text
/storage/emulated/0/Omega_log_YYYY-MM-DD_HH-MM-SS.txt
/storage/emulated/0/Doom_log_YYYY-MM-DD_HH-MM-SS.txt
```
Retrieve device logs via ADB:
```bash
adb pull /storage/emulated/0/Omega_log_*.txt .
adb pull /storage/emulated/0/Doom_log_*.txt .
```

---

## Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **"Cannot connect to IPC socket"** | Daemon failed to start or root was denied | Verify root access in Magisk/KernelSU. Check that `/data/local/tmp/sock64b` has execute permissions (`chmod 755`). |
| **"Floating overlay does not appear"** | Overlay permission was revoked | Go to Android Settings > Apps > Doom / Omega > "Display over other apps" and set to Allowed. |
| **"Items or Vehicles not showing in ESP"** | Entity filter mismatch | Verify item status in [`items_tracker.csv`](file:///home/icps1101/Desktop/Omega-REA/items_tracker.csv) and ensure the corresponding checkbox is enabled in the floating menu. |
| **"App crashes on launch"** | Incompatible ABI or architecture | Ensure testing on a 64-bit device (`arm64-v8a`). 32-bit (`armeabi-v7a`) is unsupported. |
