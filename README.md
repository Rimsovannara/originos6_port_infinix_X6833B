# Official vivo OriginOS 6 Port — Infinix Note 30 (`X6833B`)

[![Download Latest Release](https://img.shields.io/github/v/release/Rimsovannara/originos6_port_infinix_X6833B?label=Download%20OriginOS%206&style=for-the-badge&color=415FFF)](https://github.com/Rimsovannara/originos6_port_infinix_X6833B/releases/latest)
[![Build Status](https://img.shields.io/github/actions/workflow/status/Rimsovannara/originos6_port_infinix_X6833B/Build%20OriginOS6%20Port.yml?style=for-the-badge&label=CI%20Build)](https://github.com/Rimsovannara/originos6_port_infinix_X6833B/actions)

100% clean **Official vivo OriginOS 6 (Android 16)** port from **vivo X200 Pro (`PD2408` / MediaTek)** for **Infinix Note 30 (`X6833B` / `MT6789`)**, resolved live directly from official vivo OTA servers (`sysupgrade.vivo.com.cn`) with zero third-party repacks.

---

## ROM Details

| Item | Value |
| :--- | :--- |
| **Target** | Infinix Note 30 (`X6833B`, `MT6789`) |
| **Donor** | Official vivo X200 Pro (`PD2408`, `16.1.19.14.W10.V000L1`) |
| **Android** | Android 16 (OriginOS 6) |
| **Base Vendor** | Stock XOS 14 (`VNDK 31`, Linux `5.10.209`) |
| **Partitions** | `system` (+ `vgc`/`oem`), `product`, `system_ext` |
| **GApps** | Google Mobile Services framework supported |
| **Status** | Experimental / Build-verified (`TRUE_RC=0` ARMv8.2-A, `FULL_SECILC_RC=0`); live boot currently blocked by vivo's proprietary `vfcheck` (`vfcheck will reboot survival`) embedded in vivo's `/system/bin/init` on non-vivo hardware |

---

## Quick Flash Guide

1. Download the latest ZIP from [**Releases**](https://github.com/Rimsovannara/originos6_port_infinix_X6833B/releases/latest).
2. Boot **OrangeFox / PBRP / SHRP / TWRP**.
3. Flash the ZIP (updates `system`, `product`, `system_ext` on the active slot only — stock `vendor` and `boot` are untouched).
4. First install: **Wipe → Format Data → `yes`**.
5. Tap **Reboot → System**.

---

<details>
<summary><b>Technical Adaptations for X6833B (MT6789 / Linux 5.10)</b></summary>

- **Official vivo OTA Fetch:** Queries `sysupgrade.vivo.com.cn` live for the full signed OriginOS 6 OTA (`sysuptxdl.vivo.com.cn`) and extracts `system`, `product`, `system_ext`, and `vgc` via `payload-dumper-go`.
- **Native `/vgc` Root Integration:** Merges vivo's `vgc`/`oem`/`custom` logical partitions directly into `system.img` root.
- **Linux `5.10.209` Compatibility:** Patches `libutils.so` (`epoll_pwait2` → `epoll_pwait`), patches `libsurfaceflinger.so` (HWC 2.3), injects official `com.android.vndk.v31.apex`, and applies SELinux `31.0.cil` + `genfscon` + context reconciliation.
- **X6833B Hardware Tuning:** Signed `X6833BFrameworkResOverlay.apk` (12-bit IPS LCD backlight curve, AOD off), `460 DPI`, true 120 Hz pacing, Mali-G57 Skia Vulkan HWUI, and NXP HIDL 1.2 NFC fix.

</details>

---

*Ported and maintained for `X6833B` by **RimSovannra**.*
