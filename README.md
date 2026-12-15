# `shared_resources` — Tester Distribution & Release Artifacts

The dedicated distribution and release repository for external testers, quality assurance (QA) engineers, and security auditors evaluating the Omega / Doom runtime architecture.

This repository provides pre-built, production-ready debug APKs and test resources, allowing testers to install and evaluate the latest features without requiring a full local compilation pipeline.

---

## Release Artifacts Catalog

| Artifact | Version | Release Date | Architecture | Key Features / Changelog |
| :--- | :--- | :--- | :--- | :--- |
| [**`app-debug-refined-v4.63.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.63.apk) | **v4.63** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Expand `Unclassified Names` Exclusion List (6 More Actors)**: Added `BP_EliteAberrantStonebloom_LavaPool_C`, `BP_ClownBalloonActor_C`, `BP_ClownBalloonBunch_C`, `BP_Borderland_MissileCar_LV2_Lua_C`, `BPPawn_Escape_Zombie201_TplanPVE_TPlanX_C` *(Security Zombie)*, and `BPPawn_AberrantStonebloom_C` *(aberrant plant / plant guard)* to `UNCLASSIFIED_EXCLUDED_NAMES` in `ESPView.java` (with pooled-instance matching). |
| [**`app-debug-refined-v4.62.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.62.apk) | **v4.62** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Expand `Unclassified Names` Exclusion List (9 More Actors with Pooled-Suffix Normalization)**: Added `BPPawn_NurseZombie_C` *(Plague Zombie)*, `BPPawn_OsseousBat_C` *(Bone-Spike Bat Zombie)*, `BPPawn_EliteAberrantStonebloom_C` *(plant guard / Aberrant plant zombie)*, `BP_EliteAberrantStonebloom_WeakPoint_C`, `BP_SapperZombie_C` *(Aberrant steelworker zombie)*, `MobWeakPoint_SapperBarrel_C`, `BPPawn_Escape_Zombie6_TplanPVE_TPlanX_C` *(Exploding Zombie)*, `BP_ZombieSheild_Library_C`, and `BPActor_EliteHeavyGunnerTracer_C` to `UNCLASSIFIED_EXCLUDED_NAMES` in `ESPView.java` (base class names automatically match all runtime `_<hex>_<slot>_Pooled` instances via `contains()`). |
| [**`app-debug-refined-v4.61.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.61.apk) | **v4.61** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Expand `Unclassified Names` Exclusion List (7 More Actors with Inline Comments)**: Added `BPPawn_Escape_Zombie4_TplanPVE_TPlanX_C` *(Swiftwalker zombie)*, `BPPawn_Escape_Zombie2_TplanPVE_TPlanX_C` *(Venom Zombie)*, `PickUpListWrapperActor`, `BPPawn_Escape_Zombie3_TplanPVE_TPlanX_C` *(Shieldbearer Zombie)*, `BPPawn_Escape_Zombie199_TplanPVE_TPlanX_C` *(Lava Zombie)*, `BPPawn_Escape_Zombie10_TplanPVE_TPlanX_C` *(Zombie Brute)*, and `BPPawn_Escape_Zombie1_TplanPVE_TPlanX_C` *(Male Zombie)* to `UNCLASSIFIED_EXCLUDED_NAMES` in `ESPView.java`. |
| [**`app-debug-refined-v4.60.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.60.apk) | **v4.60** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Expand `Unclassified Names` Exclusion List (5 More Actors with Inline Comments)**: Added `BP_ScreenAppearanceActor_C`, `BP_DC_LairHighLevel_TDPve_Birdnest_LV3_Lua_C` *(Birdnest treasure crate)*, `BP_PlayerRifleBullet_C` *(matches all pooled instances e.g. `_79f76e6800_1_Pooled`)*, `BPPawn_Escape_Zombie8_TplanPVE_TPlanX_C` *(Zombie8: Zombie Dog)*, and `BPPawn_Escape_Zombie7_TplanPVE_TPlanX_C` *(Zombie7: zombie girl, matches all pooled instances e.g. `_79e508ef0`)* to `UNCLASSIFIED_EXCLUDED_NAMES` in `ESPView.java`. |
| [**`app-debug-refined-v4.59.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.59.apk) | **v4.59** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Expand `Unclassified Names` Exclusion List**: Added `TreasureChestInventoryBox_SearchBox_C`, `BP_PlayerRifleBulletImpact_C`, and `DropDownWeaponMag_C` to `UNCLASSIFIED_EXCLUDED_NAMES` in `ESPView.java`. |
| [**`app-debug-refined-v4.58.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.58.apk) | **v4.58** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — `Unclassified Names` Exclusion List**: Added dedicated `UNCLASSIFIED_EXCLUDED_NAMES` exclusion list (`isExcludedFromUnclassified()`) in `ESPView.java` initialized with `"TreasureChestPickUpListWrapper_SearchBox_C"` so it is suppressed from **`Unclassified Names`** (ready for additional exclusions later). |
| [**`app-debug-refined-v4.57.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.57.apk) | **v4.57** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Rename to `Unclassified Names` & Full Unclassified Actor/PvE/Weak-Point/Vehicle Discovery**: Renamed `@+id/metroUnclassifiedItems` → `@+id/metroUnclassifiedNames` (**`Unclassified Names`**) in `float_tab_metro.xml`; removed weak-point exclusions in `ESPView.getItemDisplayName()` and extended `getVehicleDisplayName()` with `classified` tracking so unclassified vehicles also render with raw real names + distance; wired 5th field (`showUnclassifiedNames`) in `doom_log_config.cfg` (`FloatLogo.saveLogConfigAsync()` → `sock64b` `main.cpp` → `UE4.cpp` `UpdateFrame()`), forwarding all on-screen unclassified UE4 actors, unmapped PvE zombies/elites, unmapped weak points, props, and abilities (`0.1m–300m`, closest-first, zero overhead when OFF) via freshly built dual-arch daemons (`doomsocks-20261215_082739.zip`, 28/28 REA parity PASS on both 64-bit & 32-bit). |
| [**`app-debug-refined-v4.56.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.56.apk) | **v4.56** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Metro `Unclassified Items` Discovery Checkbox**: Added a single **`Unclassified Items`** checkbox (`@+id/metroUnclassifiedItems`) under a new `Discovery` card at the bottom of `float_tab_metro.xml`; refactored `ESPView.getItemDisplayName()` with explicit `classified` tracking so enabling **`Unclassified Items`** renders every unmapped item/container forwarded by `sock64b` with its raw UE4 real name + distance (e.g. `BP_PaintBucket_Pickup_C (14m)`, `BP_MapA_VendingMachine_Lv2_Lua_C (22m)`) without leaking already-classified items whose own checkboxes are turned off, while preserving `Level & Tier Filters`. |
| [**`app-debug-refined-v4.55.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.55.apk) | **v4.55** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Move `Golden Mechanical Wristwatch` to Seal City Mythic (Red)**: Moved `@+id/metroGoldenMechanicalWristwatch` (`Golden Mechanical Wristwatch` / `BP_GoldenWatch_Pickup_C`) from `Seal City Loot → Special Items` into `Seal City Loot → Mythic Sellable Items` (Red) in `float_tab_metro.xml`. |
| [**`app-debug-refined-v4.54.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.54.apk) | **v4.54** | **2026-12-15** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Seal City `Gold Coin`, `Silver Coin`, `Golden Mechanical Wristwatch` & `Scavenger Bag`**: Added **`Silver Coin`** (`BP_370qianbi_2_Pickup_C`), **`Gold Coin`** (`BP_370qianbi_3_Pickup_C`), **`Golden Mechanical Wristwatch`** (`BP_GoldenWatch_Pickup_C`), and **`Scavenger Bag`** (`BP_DC_EliteScavenger_RewardPackChest_Lua_C`) under `Seal City Loot → Special Items` in `float_tab_metro.xml` & `ESPView.java`, with explicit `370qianbi_1` / `_2` / `_3` discrimination so Bronze, Silver, and Gold Coins never collide. |
| [**`app-debug-unified-v3.32.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.32.apk) | **v3.32** | **2026-12-14** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`) — Full Parity with Refined v4.53**: Ported the complete v4.39–v4.53 redesign and feature set from `omega-refined`: smooth zero-lag Birthday `FloatLogo` (6 tabs `ESP`/`Loot`/`Cars`/`Metro`/`UI`/`Logs`, lazy `ViewStub` inflation, VSync `Choreographer` dragging, scrollable tab rail, plain floating icon, DayNight `ThemeManager` sync, `All`/`None` pills, checked/unchecked Switch/Radio/CheckBox tints), segmented `32 Bit`/`64 Bit` pill selector & version pill in `MainActivity` (single theme switcher in `LauncherActivity`), 7 edition icons in `LoaderActivity`, `Hz` FPS pill, `Off`/`Corner`/`Filled` box modes, reordered Loot sections, **`Small military computer`**, **`Store Bus`**, **`Horse`**, **`Dual MP7`**, **`JS9`**, **`ASM Abakan`**, **`Panzerfaust`**, fixed `Gas Can` & `Shop Token`, Metro tab split into **`Metro Map Loot`** (without `Special Items`/`Supply Crate Opened`) & **`Seal City Loot`** (tier-colored Mythic/Legendary/Epic/Rare/Uncommon cards, `Radio`, `Spaghetti`, `Box of Matches`, `Gold Military Canteen`, `Heart of Gold Necklace`, `Carved Chess Piece`, `Castle Tape`, `Mecha Core` & `Lava Core` in Seal City `Special Items`, live peer checkbox sync for `Dog Tag` & `Epic Cash Crate`), and freshly compiled dual-arch daemons (`xalldatq-20261214_143437.zip`, 28/28 REA parity). |
| [**`app-debug-v3.16.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.16.apk) | **v3.16** | **2026-12-14** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`) — Full Parity with Refined v4.53**: Ported the complete v4.39–v4.53 redesign, smooth 6-tab Birthday `FloatLogo` (including `Logs` tab & `ic_keyboard`), DayNight `ThemeManager` service sync, segmented `32 Bit`/`64 Bit` selector & version pill in `MainActivity` (preserving `communityServer`/`officialWebsite`/`TITLECHECK` & `LauncherActivity` Server/Local/LibOmega controls), 7 edition icons in `LoaderActivity`, all new Loot/Vehicle/Metro/Seal City items (`Small military computer`, `Store Bus`, `Horse`, `Dual MP7`, `JS9`, `ASM Abakan`, `Panzerfaust`, `Radio`, `Spaghetti`, `Box of Matches`, `Gold Military Canteen`, `Heart of Gold Necklace`, `Carved Chess Piece`, `Castle Tape`, `Mecha Core`/`Lava Core` in Seal City `Special Items`), `Metro Map Loot` / `Seal City Loot` split with tier-colored cards, and freshly compiled dual-arch daemons (`xalldatq-20261214_143439.zip` + original `xalldatq.zip`, 28/28 REA parity). |
| [**`app-debug-refined-v4.53.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.53.apk) | **v4.53** | **2026-12-14** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Remove Metro Map `Special Items` (`Supply Crate Opened`)**: Removed the redundant `Special Items` section containing `@+id/metroSupplyCrateOpened` (`Supply Crate Opened`) under `Metro Map Loot` in `float_tab_metro.xml` along with its `TreasureChestPickUpListWrapper` matcher in `ESPView.java`; retained `Special Items` under `Seal City Loot` untouched. |
| [**`app-debug-refined-v4.52.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.52.apk) | **v4.52** | **2026-12-14** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Seal City Gold Military Canteen, Heart of Gold Necklace, Carved Chess Piece, Castle Tape & Core Relocation**: Added **`Gold Military Canteen`** (`BP_GoldenKettle_Pickup_C`, guarded against `Ornate Copper Vessel` `Kettle` collision) and **`Heart of Gold Necklace`** (`BP_GoldenNecklace_Pickup_C`, guarded against `Dog Tag` `Necklace` collision) under `Seal City Loot → Mythic Sellable Items`; added **`Carved Chess Piece`** (`BP_RomanChess_Pickup_C`) and restored **`Castle Tape`** (`BP_Tape_Pickup_C`) under `Seal City Loot → Legendary Sellable Items`; moved **`Mecha Core`** and **`Lava Core`** from `Epic Sellable Items` into `Seal City Loot → Special Items`. |
| [**`app-debug-refined-v4.51.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.51.apk) | **v4.51** | **2026-12-13** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Metro Tab Split (`Metro Map Loot` & `Seal City Loot`)**: Reorganized `float_tab_metro.xml` under two distinct headers (`Metro Map Loot` and `Seal City Loot`); replaced the flat `Seal City Map Items` card with rarity color-coded Sellable Item cards (`Mythic` Red, `Legendary` Pink, `Epic` Purple, `Rare` Blue, `Uncommon` Green) plus `Special Items`, `Treasure Boxes/Crates`, `Pawns / Zombies / Bosses`, and `Level & Tier Filters`; wired **`Radio`** (`BP_Radio_Pickup_C`), **`Spaghetti`** (`BP_Pasta_Pickup_C`), and **`Box of Matches`** (`BP_Matches_Pickup_C`) from Seal City logs; added peer-checkbox live sync in `FloatLogo.java` for shared items (`Dog Tag`, `Epic Cash Crate`) and full backward-compatible config aliases for polished labels (`Ornate Copper Vessel`, `Cassette Tape`, `Vintage Camera`, `Small Bottle of Cologne`, `Solid-State Drive`, etc.). |
| [**`app-debug-refined-v4.50.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.50.apk) | **v4.50** | **2026-12-10** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Metro Sellable Item Tier Colored Section Cards**: Styled the 7 Metro Sellable Item sections in `float_tab_metro.xml` with DayNight-balanced opaque rarity backgrounds and `1.5dp` exact-hex borders (`Fabled` `#F59E0B` Gold/Amber, `Mythic` `#DC2626` Red, `Legendary` `#EC4899` Pink/Magenta, `Epic` `#9333EA` Purple, `Rare` `#3B82F6` Blue, `Uncommon` `#449E48` Green, `Common` `#7D8287` Grey), keeping all remaining Metro sections unchanged and preserving zero GPU alpha overdraw & full text/checkbox readability in Dark and Light modes. |
| [**`app-debug-refined-v4.49.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.49.apk) | **v4.49** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Gas Can & Shop Token Fixes + Horse, Dual MP7, JS9, ASM Abakan, Panzerfaust**: Fixed `GasCan_Destructible_Pickup_C` → **`Gas Can`** & `GoldenTokenWrapper_C` → **`Shop Token`** in `ESPView.java` + `UE4.cpp`; added **`Horse`** (`VH_Horse02_C`, Vehicles), **`Dual MP7`** (`BP_Other_MP7_Wrapper_C`, Pistols), **`JS9`** (`BP_MachineGun_JS9_Wrapper_C`, Auto & SMG), **`ASM Abakan`** (`BP_Rifle_AN94_Wrapper_C`, Auto & SMG), and **`Panzerfaust`** (`BP_Other_PanzerFaust_Wrapper_C`, Special Items, with `!contains("Panzer")` guard on `Pan` so it never mislabels as `Pan`); rebuilt daemons (`doomsocks-20261209_231932.zip`, 28/28 REA parity). |
| [**`app-debug-refined-v4.48.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.48.apk) | **v4.48** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Main Version Pill, Short Password Letters & ESP Switch Dividers**: Highlighted app version (`v4.48`) in `MainActivity` inside an Indigo `bg_pill_accent` chip matching `LauncherActivity`; shortened Metro Password Letters checkbox labels to **`Black`**, **`Red`**, **`Yellow`**, **`White`** while preserving full canonical `"Password Letter (...)"` config keys via `android:tag` (`FloatLogo.getCheckboxConfigKey`); added subtle `1dp` `?omegaOutline` horizontal divider lines between every `SwitchCompat` item in `float_tab_esp.xml`. |
| [**`app-debug-refined-v4.47.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.47.apk) | **v4.47** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Plain Float Icon & Vertically Scrollable Tab Rail**: Removed circular `bg_float_bubble` frame around the collapsed floating icon (displaying crisp `45dp × 45dp` icon directly); wrapped the 6-tab left navigation rail in a vertical `ScrollView` so the `Logs` tab is always reachable on smaller/landscape screens. |
| [**`app-debug-refined-v4.46.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.46.apk) | **v4.46** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Small Military Computer & Store Bus**: Added **`Small military computer`** (`BP_StoreHacker_Wrapper_C`) checkbox under `Special Items` in Loot (`float_tab_loot.xml`) and **`Store Bus`** (`VH_StoreBus_C`) checkbox under `Vehicles` (`float_tab_vehicles.xml`); added ESP mappings in `ESPView.java` and explicit `StoreHacker` (`IsItem`) + `StoreBus` (`IsVehicle`) filters in `sock64b-project/src/UE4.cpp` (`doomsocks-20261209_181613.zip`, 28/28 REA parity). |
| [**`app-debug-refined-v4.45.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.45.apk) | **v4.45** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Segmented 32-Bit / 64-Bit Selector**: Redesigned the `32 Bit` / `64 Bit` selector in `MainActivity` (`activity_main.xml` & `MainActivity.java`) as a DayNight segmented pill control (`bg_segment_track.xml` + `bg_segment_item.xml`) with the selected option highlighted in an elevated rounded pill and each radio button + label centered together inside its half. |
| [**`app-debug-refined-v4.44.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.44.apk) | **v4.44** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Loader Edition Icons**: Added crisp 192×192 rounded app icons (`drawable-nodpi/ic_edition_*.png` from `Originals/Editions_Icons/`) on the left side of all 7 edition cards in `loader.xml`, laid out cleanly as **Icon → Name → Installed/Not Installed pill → Package Name → Launch button**. |
| [**`app-debug-refined-v4.43.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.43.apk) | **v4.43** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Single Theme Switcher in Launcher**: Removed duplicate System/Light/Dark `MaterialButtonToggleGroup` from `MainActivity` (`activity_main.xml` & `MainActivity.java`); kept the theme switcher exclusively in `LauncherActivity`. |
| [**`app-debug-refined-v4.42.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.42.apk) | **v4.42** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — RadioButton & CheckBox Checked/Unchecked/Disabled Tints**: Added DayNight `compound_button_tint.xml` selector and applied it to `OmegaFloatCheckBox`, `OmegaFloatRadio`, and `MainActivity` (`bit32`/`bit64`) RadioButtons (plus `state_enabled="false"` support across `switch_thumb_tint.xml` & `switch_track_tint.xml`): Checked = Indigo `@color/accent`, Unchecked = neutral gray (`#94A3B8`), Disabled = dimmed slate gray. |
| [**`app-debug-refined-v4.41.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.41.apk) | **v4.41** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — SwitchCompat ON/OFF State Tinting**: Replaced static `thumbTint`/`trackTint` on `OmegaFloatSwitch` with DayNight `ColorStateList` selectors (`switch_thumb_tint.xml`, `switch_track_tint.xml`): unchecked/OFF switches now render cleanly in neutral gray (`#94A3B8` thumb / `#334155` dark or `#CBD5E1` light track), while checked/ON switches keep the vibrant Indigo accent thumb & Indigo-tinted track. |
| [**`app-debug-refined-v4.40.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.40.apk) | **v4.40** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Smooth Float UI Polish**: Added **`Hz`** unit to Render Frame Rate pill (`20–420 Hz`, default `120 Hz` matching `ESPView.ChangeFps`); renamed Box display mode options to **`Off`**, **`Corner`**, **`Filled`** (with preference migration aliases for `Legacy`/`Precise*`); changed section quick-toggle pills from `All` / `Clear` to **`All` / `None`** across all tabs; renamed Loot sections (`Armor`, `Shotgun and Melee`, `Consumables`, `Attachments and Others`) and reordered top-to-bottom (`Special Items` → `Armor` → `Scopes` → `Consumables` → `Throwables` → `Ammo` → `Auto and SMG` → `Snipers` → `Shotgun and Melee` → `Pistols` → `Attachments and Others`). |
| [**`app-debug-refined-v4.39.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.39.apk) | **v4.39** | **2026-12-09** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Smooth Birthday Floating Menu (`FloatLogo` Pilot)**: Re-implemented modern Birthday Edition floating bubble & 6-tab panel (`ESP`, `Loot`, `Cars`, `Metro`, `UI`, `Logs`) strictly in `omega-refined` for on-device smoothness testing. Eliminated all lag bottlenecks discovered via REA inspection of `Omega_Birthday_Edition.apk`: bounded pixel panel sizing (`260..360dp × 300..440dp`), zero `CardView`/`RelativeLayout`/`TableLayout`/`HorizontalScrollView`, opaque `@color/surface` cards, lazy `ViewStub` inflation for tabs 1–5 (only ~25 views inflated upfront instead of 380+), VSync-coalesced `Choreographer` dragging on bubble + header with `touchSlop` & `LAYER_TYPE_HARDWARE` drag caching, batched category `All`/`Clear` pills, async `Shell.cmd().submit()`, guarded `hideKeyboard()`, and live System/Light/Dark DayNight theme sync via `ThemeManager.createThemedServiceContext()`. |
| [**`app-debug-refined-v4.38.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.38.apk) | **v4.38** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`)**: Added **`Battle Ready Kit`** (`BattleReadyKit_Pickup_C`) checkbox under `WeaponView` → `Health Kits` and **`Inflatable boat`** (`BP_PickUp_RubberBoat_C`) checkbox under `VehicleView`; updated `sock64b`/`sock` (`UE4.cpp` `IsVehicle` + `IsItem`, `doomsocks-20261208_232723.zip`, 28/28 REA parity) and `ESPView.java` (with `PickUp` truck exclusion guard so `BP_PickUp_RubberBoat_C` never mislabels as `Pickup`). |
| [**`app-debug-unified-v3.31.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.31.apk) | **v3.31** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`)**: Added **`Battle Ready Kit`** (`BattleReadyKit_Pickup_C`) under `WeaponView` → `Health Kits` and **`Inflatable boat`** (`BP_PickUp_RubberBoat_C`) under `VehicleView` (`float_logo.xml`, `FloatLogo.java`, `ESPView.java`, `xalldatq-20261208_232717.zip`, 28/28 REA parity). |
| [**`app-debug-v3.15.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.15.apk) | **v3.15** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`)**: Added **`Battle Ready Kit`** (`BattleReadyKit_Pickup_C`) under `WeaponView` → `Health Kits` and **`Inflatable boat`** (`BP_PickUp_RubberBoat_C`) under `VehicleView` (`float_logo.xml`, `FloatLogo.java`, `ESPView.java` with legacy item fallback, `xalldatq-20261208_232703.zip`, 28/28 REA parity). |
| [**`app-debug-refined-v4.37.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.37.apk) | **v4.37** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`)**: Blocked all `"Recycled"` (case-insensitive) ground items & actors in both `sock64b`/`sock` (`UE4.cpp` `UpdateFrame` + `IsItem`/`IsPlayer`/`IsVehicle`/`IsGrenade`, `doomsocks-20261208_173912.zip`, 28/28 REA parity) and `ESPView.java`; renamed Loader editions (`PUBG GLOBAL`, `PUBG FLASH`, `PUBG VIETNAM`, `PUBG KOREA`, `PUBG TAIWAN`, `BGMI INDIA`, `BGMI AIR`) & button `"Run Menu"` → **`"Launch"`**; visually dim inactive `Start`/`Stop` button (`alpha=0.42f` vs `1.0f`) while keeping both clickable. |
| [**`app-debug-unified-v3.30.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.30.apk) | **v3.30** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`)**: Blocked all `"Recycled"` (case-insensitive) ground items & actors in both `sock64b`/`sock` (`xalldatq-20261208_173906.zip`, 28/28 REA parity) and `ESPView.java`; renamed Loader editions (`PUBG GLOBAL`..`BGMI AIR`) & button `"Run Menu"` → **`"Launch"`**; visually dim inactive `Start`/`Stop` button while keeping both clickable. |
| [**`app-debug-v3.14.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.14.apk) | **v3.14** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`)**: Blocked all `"Recycled"` (case-insensitive) ground items & actors in both `sock64b`/`sock` (`xalldatq-20261208_173900.zip`, 28/28 REA parity) and `ESPView.java`; renamed Loader editions (`PUBG GLOBAL`..`BGMI AIR`) & button `"Run Menu"` → **`"Launch"`**; visually dim inactive `Start`/`Stop` button while keeping both clickable. |
| [**`app-debug-refined-v4.36.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.36.apk) | **v4.36** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Modern Birthday Material DayNight Activities Only**: Withdrew `FloatLogo` redesign (restored original zero-lag lightweight `float_logo.xml` + `FloatLogo.java` after on-device overlay lag report); retained modern Material DayNight UI across all 4 in-app Activities (`Launcher`, `Splash`, `Loader` 7-edition `ScrollView` cards + installed pill, `Main` dashboard + `System/Light/Dark` Dark-default Indigo theme). |
| [**`app-debug-unified-v3.29.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.29.apk) | **v3.29** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`) — Modern Birthday Material DayNight Activities Only**: Withdrew `FloatLogo` redesign (restored original zero-lag `float_logo.xml` + `FloatLogo.java`); retained modern Material DayNight UI across all 4 in-app Activities with `System/Light/Dark` (Dark default, Indigo accent). |
| [**`app-debug-v3.13.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.13.apk) | **v3.13** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`) — Modern Birthday Material DayNight Activities Only**: Withdrew `FloatLogo` redesign (restored original zero-lag `float_logo.xml` + `FloatLogo.java` with all 7 tabs); retained modern Material DayNight UI across all 4 in-app Activities with `System/Light/Dark` (Dark default, Indigo accent). |
| [**`app-debug-refined-v4.35.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.35.apk) | **v4.35** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Modern Birthday Material DayNight UI**: Redesigned all in-app Activities (`Launcher`, `Splash`, `Loader` restyled 7-edition `ScrollView` cards + installed pill, `Main` dashboard with `Idle`/`Active` & Root pills) + translucent Android XML `FloatLogo` floating menu (`bg_float_panel`, active tab pill, tinted vector rail, 100% of 380 IDs / Metro / Logs preserved); added **System / Light / Dark** switcher (`ThemeManager`, Dark default) with Indigo accent; zero changes to `libdoom.so`/`sock64b`/`ESPView`. |
| [**`app-debug-unified-v3.28.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.28.apk) | **v3.28** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`) — Modern Birthday Material DayNight UI**: Redesigned all in-app Activities + translucent Android XML `FloatLogo` floating menu (100% of 380 IDs / Metro / Logs preserved, 100% offline); added **System / Light / Dark** switcher (Dark default) with Indigo accent; zero changes to `libomega.so`/`sock64b`/`ESPView`. |
| [**`app-debug-v3.12.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.12.apk) | **v3.12** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`) — Modern Birthday Material DayNight UI**: Redesigned all in-app Activities (preserving Server/Local/LibOmega/Zip/Password controls) + translucent Android XML `FloatLogo` floating menu (100% of 392 IDs / all 7 tabs including Aim/Memory/Metro preserved); added **System / Light / Dark** switcher (Dark default) with Indigo accent; zero changes to `libomega.so`/`sock64b`/`ESPView`. |
| [**`app-debug-refined-v4.34.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.34.apk) | **v4.34** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — 7 Editions (Birthday Expansion)**: Added **`PUBG FLASH`** (`com.tencent.igfit`) & **`BGMI AIR`** (`com.krafton.bgmilite`) across `AndroidManifest`, scrollable `loader.xml`, `LoaderActivity`, `ESPView` FPS bar (`FLASH` / `BGMI AIR`), and dual-arch daemons (`doomsocks-20261208_124702.zip`, 28/28 REA parity on 64-bit & 32-bit); fixed `Process.cpp` `strcmp` prefix collision; aligned 64-bit `WeaponEntity` (`0x13B8`); added `Bike_WithRack`, `wing_Vehicle`, `TSA_` vehicles. |
| [**`app-debug-unified-v3.27.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.27.apk) | **v3.27** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`) — 7 Editions (Birthday Expansion)**: Added **`PUBG FLASH`** (`com.tencent.igfit`) & **`BGMI AIR`** (`com.krafton.bgmilite`) across UI, FPS bar (`FLASH` / `BGMI AIR`), and dual-arch daemons (`xalldatq-20261208_124657.zip`, 28/28 REA parity on 64-bit & 32-bit); fixed `Process.cpp` `strcmp` prefix collision; aligned 64-bit `WeaponEntity` (`0x13B8`); added Birthday vehicle filters. |
| [**`app-debug-v3.11.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.11.apk) | **v3.11** | **2026-12-08** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`) — 7 Editions (Birthday Expansion)**: Added **`PUBG FLASH`** (`com.tencent.igfit`) & **`BGMI AIR`** (`com.krafton.bgmilite`) across UI, FPS bar (`FLASH` / `BGMI AIR`), and dual-arch daemons (`xalldatq-20261208_124635.zip`, 28/28 REA parity on 64-bit & 32-bit); fixed `Process.cpp` `strcmp` prefix collision; aligned 64-bit `WeaponEntity` (`0x13B8`); added Birthday vehicle filters. |
| [**`app-debug-refined-v4.33.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.33.apk) | **v4.33** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`)**: Deduplicated Death Crate toggle — removed `metroDeathCrate` checkbox from `MetroView` (`Special Items`), kept single checkbox in `WeaponView` renamed from `Crate` to **`Death Crate`** (`@string/crate`), preserving **`Death Crate`** ESP display name. |
| [**`app-debug-unified-v3.26.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.26.apk) | **v3.26** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`)**: Deduplicated Death Crate toggle — removed `metroDeathCrate` checkbox from `MetroView`, kept single checkbox in `WeaponView` renamed from `Crate` to **`Death Crate`** (`@string/crate`), preserving **`Death Crate`** ESP display name. |
| [**`app-debug-v3.10.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.10.apk) | **v3.10** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`)**: Deduplicated Death Crate toggle — removed `metroDeathCrate` checkbox from `MetroView`, kept single checkbox in `WeaponView` renamed from `Crate` to **`Death Crate`** (`@string/crate`), preserving **`Death Crate`** ESP display name. |
| [**`app-debug-refined-v4.32.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.32.apk) | **v4.32** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`)**: Mapped `PlayerDeadBox_C` (and `DeadBox` / `PlayerDeadInventoryBox`) consistently to **`Death Crate`** in `ESPView`; enhanced overlay FPS status line to display **`DOOM FPS : XX \| <Edition> \| <32bit/64bit> \| <sock>`** on the same line with identical text style/size and left-edge clipping protection. |
| [**`app-debug-unified-v3.25.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.25.apk) | **v3.25** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`)**: Explicitly mapped `PlayerDeadBox_C` to **`Death Crate`** in `ESPView`; enhanced overlay FPS status line to display **`OMEGA FPS : XX \| <Edition> \| <32bit/64bit> \| <sock>`** on the same line with identical text style/size and left-edge clipping protection. |
| [**`app-debug-v3.9.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.9.apk) | **v3.9** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`)**: Explicitly mapped `PlayerDeadBox_C` to **`Death Crate`** in `ESPView`; enhanced overlay FPS status line to display **`OMEGA FPS : XX \| <Edition> \| <32bit/64bit> \| <sock>`** on the same line with identical text style/size and left-edge clipping protection. |
| [**`app-debug-refined-v4.31.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.31.apk) | **v4.31** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`)**: Removed redundant `"Use sock64b for all editions"` checkbox and related code from `LoaderActivity` & `MainActivity` (all 4 freshly compiled Plan B daemons `sock64b`, `sock64`, `sockb`, `sock` remain active in `doomsocks-20261207_191029.zip`). |
| [**`app-debug-unified-v3.24.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.24.apk) | **v3.24** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`)**: Removed redundant `"Use sock64b for all editions"` checkbox and related code from `LoaderActivity` & `MainActivity` (all 4 freshly compiled Plan B daemons remain active in `xalldatq-20261207_191024.zip`). |
| [**`app-debug-v3.8.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.8.apk) | **v3.8** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`)**: Removed redundant `"Use sock64b for all editions"` checkbox and related code from `LoaderActivity` & `MainActivity` (all 4 freshly compiled Plan B daemons remain active in `xalldatq-20261207_191018.zip`). |
| [**`app-debug-refined-v4.30.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.30.apk) | **v4.30** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Refined Doom Monorepo (`com.marvel.doom`) — Plan B (64-Bit + 32-Bit Full Dual-Arch)**: Compiled all 4 daemons from scratch (`sock64b`, `sock64` ELF64 AArch64 + `sockb`, `sock` ELF32 ARMv7a with forensically extracted v4.7 32-bit offsets, syscalls `376`/`377`, and 32-bit `DecryptActorsArray` `Enc_1`..`Enc_4`, 28/28 REA parity PASS on both) into `doomsocks-20261207_191029.zip`; re-enabled `32 Bit` radio button while preserving `64 Bit` default, Plan A (`PLAN_A_ONLY=1`), and `"Use sock64b for all editions"`. |
| [**`app-debug-unified-v3.23.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.23.apk) | **v3.23** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Unified Omega Monorepo (`com.ghost.omega`) — Plan B (64-Bit + 32-Bit Full Dual-Arch)**: Compiled all 4 daemons from scratch (`sock64b`, `sock64` + `sockb`, `sock`, 28/28 REA parity PASS on both 64-bit & 32-bit) into `xalldatq-20261207_191024.zip`; re-enabled `32 Bit` radio button while keeping `64 Bit` default, Plan A support, and `"Use sock64b for all editions"`. |
| [**`app-debug-v3.7.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.7.apk) | **v3.7** | **2026-12-07** | `arm64-v8a` + 32-bit/64-bit daemons | **Omega Standalone Framework (`com.ghost.omega`) — Plan B (64-Bit + 32-Bit Full Dual-Arch)**: Compiled all 4 daemons from scratch (`sock64b`, `sock64` + `sockb`, `sock`, 28/28 REA parity PASS on both 64-bit & 32-bit) into `xalldatq-20261207_191018.zip`; re-enabled `32 Bit` radio button while keeping `64 Bit` default, Plan A support, and `"Use sock64b for all editions"`. |
| [**`app-debug-refined-v4.29.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.29.apk) | **v4.29** | **2026-12-07** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Added `"Use sock64b for all editions"` checkbox in `LoaderActivity` (persisted via `SharedPreferences`, defaults off); when unchecked uses existing flow (`sock64b` for BGMI, `sock64` for GL/KR/VN/TW), when checked forces `sock64b` for all 5 editions. |
| [**`app-debug-unified-v3.22.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.22.apk) | **v3.22** | **2026-12-07** | `arm64-v8a` (AArch64) | **Unified Omega Monorepo (`com.ghost.omega`)**: Added `"Use sock64b for all editions"` checkbox in `LoaderActivity` (persisted via `SharedPreferences`, defaults off); forces `sock64b` across all editions when checked, preserves current flow when unchecked. |
| [**`app-debug-v3.6.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.6.apk) | **v3.6** | **2026-12-07** | `arm64-v8a` (AArch64) | **Omega Standalone Framework (`com.ghost.omega`)**: Added `"Use sock64b for all editions"` checkbox in `LoaderActivity` (persisted via `SharedPreferences`, defaults off); forces `sock64b` across all editions when checked, preserves current flow when unchecked. |
| [**`app-debug-refined-v4.28.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.28.apk) | **v4.28** | **2026-12-07** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`) — Plan A (64-Bit Only)**: Packaged strictly freshly compiled 64-bit `sock64b` + `sock64` in `doomsocks-20261207_123944.zip` (removed stale v4.6 32-bit `sock`/`sockb`); updated `PayloadManager` to track 64-bit binaries & purge legacy 32-bit files; disabled 32-bit radio button & guarded 64-bit-only launch in `MainActivity`. |
| [**`app-debug-unified-v3.21.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.21.apk) | **v3.21** | **2026-12-07** | `arm64-v8a` (AArch64) | **Unified Omega Monorepo (`com.ghost.omega`) — Plan A (64-Bit Only)**: Fixed `sock64b-project/Makefile` to bundle freshly compiled 64-bit `sock64b` + `sock64` in `xalldatq-20261207_123941.zip` (enabling Global/KR/VN/TW 64-bit support alongside BGMI); disabled 32-bit radio button & guarded 64-bit-only launch in `MainActivity`. |
| [**`app-debug-v3.5.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.5.apk) | **v3.5** | **2026-12-07** | `arm64-v8a` (AArch64) | **Omega Standalone Framework (`com.ghost.omega`) — Plan A (64-Bit Only)**: Fixed `sock64b-project/Makefile` to bundle freshly compiled 64-bit `sock64b` + `sock64` in `xalldatq-20261207_123939.zip`; defaulted `bit64` checked, disabled 32-bit radio button, and guarded 64-bit-only launch in `MainActivity`. |
| [**`app-debug-unified-v3.20.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.20.apk) | **v3.20** | **2026-12-03** | `arm64-v8a` (AArch64) | **Unified Omega Monorepo (`com.ghost.omega`) — Aligned with Refined v4.27**: Full Seal City **`Pawns / Zombies / Bosses`** section (all 12 checkboxes: Silver/Golden Treasure Seal, Mimic Mask, Grinning Clown, Darkwing, Running Back, Leaper, Barrage, Earthshaker, Wasteland Scavenger, Aberrant Vine, Reaper Scorpion) with **bold tier colors**, **red outlined circle weak-point indicators** (<=200m, parent-gated), **300m `PVE MOBS` telemetry line**, **Azure Heart** (`BP_haiyangzhixin_Pickup_C`), and **360° top-center Gold `Golden Seal Notice`** (`xalldatq-20261203_110607.zip`, `libomega-20261203_110611.so`). |
| [**`app-debug-v3.4.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.4.apk) | **v3.4** | **2026-12-03** | `arm64-v8a` (AArch64) | **Omega Standalone Framework (`com.ghost.omega`) — Aligned with Refined v4.27**: Full Seal City **`Pawns / Zombies / Bosses`** section (12 checkboxes, bold tier colors, parent-gated red outlined weak-point circles <=200m), **300m `PVE MOBS` telemetry line**, **Azure Heart**, and **360° top-center Gold `Golden Seal Notice`** (`xalldatq-20261203_110625.zip`, `libomega-20261203_110628.so`). |
| [**`app-debug-refined-v4.27.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.27.apk) | **v4.27** | **2026-12-02** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Added **Azure Heart** (`BP_haiyangzhixin_Pickup_C`) under **Fabled Sellable Item** in Metro tab; added **Golden Seal Notice** toggle (`SettingValue` code `18`) rendering a **360° top-center Gold info notice** (`Notice : Golden Treasure Seal Nearby (Xm)`) whenever a Golden Treasure Seal is within range without overlapping throwable warnings (`doomsocks-20261202_110811.zip`, `libdoom-20261202_110814.so`). |
| [**`app-debug-refined-v4.26.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.26.apk) | **v4.26** | **2026-12-01** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Added **Grinning Clown** (`BP_ClownZombie_C`) checkbox; styled all 12 `Pawns / Zombies / Bosses` labels in **bold** with tier color-coding (Silver/Gold Seals, Yellow Mimic/Clown/Darkwing/Running Back, Red Leaper/Barrage/Earthshaker, Orange Scavenger/Aberrant Vine, Gold Reaper Scorpion); added **red outlined circle weak-point indicators** (<=200m, parent-gated) for Darkwing, Leaper, Barrage, Earthshaker, Wasteland Scavenger, Aberrant Vine, and Reaper Scorpion (`doomsocks-20261201_182725.zip`). |
| [**`app-debug-refined-v4.25.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.25.apk) | **v4.25** | **2026-12-01** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Added new **`Pawns / Zombies / Bosses`** section in Metro tab with checkboxes & name+distance ESP (body actors only, weak points ignored, starvation-protected) for **Silver/Golden Treasure Seal** (relocated), **Mimic Mask**, **Darkwing**, **Leaper**, **Barrage**, **Earthshaker**, **Running Back**, **Wasteland Scavenger**, **Aberrant Vine**, and **Reaper Scorpion** (`doomsocks-20261201_163042.zip`); excluded `weakpoint`/`_wp_` false positives from container detection. |
| [**`app-debug-refined-v4.24.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.24.apk) | **v4.24** | **2026-12-01** | `arm64-v8a` (AArch64) | **Refined Doom Monorepo (`com.marvel.doom`)**: Updated `sock64b` payload (`doomsocks-20261201_115258.zip`) with dedicated **300m PvE Mobs / Bosses & Named Elites discovery logging** (`-> PVE MOBS (300m)` line printing real display names & UE4 class names); separated Yellow Crate (Low, Medium, High) from Supply Crate; moved Silver & Golden Treasure Seals into Treasure Boxes/Crates. |
| [**`app-debug-unified-v3.19.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.19.apk) | **v3.19** | **2026-12-01** | `arm64-v8a` (AArch64) | **Unified Omega Monorepo (`com.ghost.omega`)**: Separated Yellow Crate (Low, Medium, High) from Supply Crate (Low, Medium, High); moved Silver & Golden Treasure Seals into Treasure Boxes/Crates; 100% offline execution. |
| [**`app-debug-v3.3.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.3.apk) | **v3.3** | **2026-12-01** | `arm64-v8a` (AArch64) | **Omega Standalone Framework (`com.ghost.omega`)**: Separated Yellow Crate (Low, Medium, High) from Supply Crate (Low, Medium, High); moved Silver & Golden Treasure Seals into Treasure Boxes/Crates. |
| [**`app-debug-refined-v4.23.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-refined-v4.23.apk) | **v4.23** | 2026-11-30 | `arm64-v8a` (AArch64) | Med Kit (MedicineBox) Low/High keyword discrimination without Level dependencies; complete removal of Lucky Egg code and configs; Blueprint signature discrimination (`BP_Map_Pickup_C`). |
| [**`app-debug-unified-v3.18.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-unified-v3.18.apk) | **v3.18** | 2026-11-30 | `arm64-v8a` (AArch64) | Med Kit Low/High keyword discrimination; complete removal of Lucky Egg; Blueprint signature discrimination; unified internal storage logging. |
| [**`app-debug-v3.2.apk`**](file:///home/icps1101/Desktop/Omega-REA/shared_resources/app-debug-v3.2.apk) | **v3.2** | 2026-11-30 | `arm64-v8a` (AArch64) | Med Kit Low/High discrimination; complete removal of Lucky Egg; Blueprint signature discrimination. |

> [!NOTE]
> **Repository Hygiene & Asset Pruning**: Outdated intermediate test APKs (legacy v1.x–v3.1 and v4.10–v4.22 builds) have been removed from the repository to optimize storage and maintain clean distribution. Testers should evaluate using the active release builds listed above.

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
# Refined Doom Monorepo (v4.24 - Recommended)
adb install -r app-debug-refined-v4.24.apk

# Unified Omega Monorepo (v3.19)
adb install -r app-debug-unified-v3.19.apk

# Standalone Omega Project (v3.3)
adb install -r app-debug-v3.3.apk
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
     - **Treasure Boxes / Crates:** Med Kit (Low/High), Supply Crate (Low/Medium/High), Yellow Crate (Low/Medium/High), Equipment Box (Low/Medium/High), Silver & Golden Treasure Seals, Safe (Decrypt), Desk Drawer, Locker, Storage Cabinet, Dumpster, Sedan Trunk Lid, Luggage Bag, Suitcase, Wall Cabinet, Cardboard Box, Radiator Box, Blue Worker Outfit, Egg Box.
     - **Seal City Map Items:** Blueprint, Solid Gold Egg, Lens, Adrenaline Syringe, Processor (GPU), Detector, Tablet PC, Military Battery/Circuit Board, Top Secret Information.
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
