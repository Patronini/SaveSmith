<p align="center">
  <img src="assets/savesmith-banner.png" alt="SaveSmith — Open-Source PS4 & PS5 Save Workbench" width="100%">
</p>

<p align="center">
  <strong>A free, open-source desktop save manager, patcher, and workbench for offline PS4 &amp; PS5 single-player games — no jailbreak required.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-D7B16C?labelColor=171715"></a>
  <a href="COMPATIBILITY.md"><img alt="PS4 Save Patches" src="https://img.shields.io/badge/PS4%20patches-267-D7B16C?labelColor=171715"></a>
  <a href="COMPATIBILITY.md"><img alt="PS5 Plugins" src="https://img.shields.io/badge/PS5%20plugins-17%20experimental-D7B16C?labelColor=171715"></a>
  <a href="ROADMAP.md"><img alt="Status: Phase 0 Foundation" src="https://img.shields.io/badge/status-Phase%200%20Foundation-8C7449?labelColor=171715"></a>
</p>

---

> [!IMPORTANT]
> **Early Project Status:** SaveSmith is currently in **Phase 0 (Foundation & Specification)**. The branding, architecture, licensing, and full compatibility catalog are in place; downloadable desktop builds are not released yet. Follow the progress in [ROADMAP.md](ROADMAP.md).

## Why SaveSmith?

Managing and customizing **offline, single-player** PlayStation saves shouldn't require locked-down paid software or a jailbroken console.

SaveSmith brings together the best **open-source, GPL-3.0** building blocks into one unified desktop application:

- **No Jailbreak Required:** Works with **retail PS5** consoles using Sony's Data Transfer protocol (for PS5 & PS4 saves) and native **USB import/export** (for PS4 saves on PS5).
- **Powered by Your Own GarlicSaves Account:** Uses the official [GarlicSaves API](https://garlicsaves.com/api/docs) (OAuth Device Authorization) to decrypt, re-encrypt, and resign console save containers. No shared keys are ever embedded.
- **Free "Quick Codes" Patcher (100% Local):** Built around the open [`apollo-patches`](https://github.com/bucanero/apollo-patches) catalog (267 PS4 `.savepatch` files) and [`apollo-lib`](https://github.com/bucanero/apollo-lib) engine, plus [`save-decrypters`](https://github.com/bucanero/save-decrypters) for inner-game decryption and checksum fixing.
- **PS5 Plugin & Workbench Support:** Bridges to [`PS5SaveGame-Toolkit`](https://github.com/JKamsker/PS5SaveGame-Toolkit) (17 experimental PS5 plugins) and includes a planned **Hex Editor + Dual-Save Diff** workbench for titles without dedicated editors yet.
- **Safety First:** Immutable automatic backups, SHA-256 verification, `param.sfo` / 96-byte `keystone` / `.bin` companion checks, and explicit confirmation before writing back to any console.

## Current Compatibility Snapshot

See the complete, searchable list in **[COMPATIBILITY.md](COMPATIBILITY.md)** (and machine-readable data in [`catalog/compatibility.json`](catalog/compatibility.json)).

| Category | Count | Source |
| :--- | :---: | :--- |
| PS5 Native Plugins *(experimental)* | **17** | [`JKamsker/PS5SaveGame-Toolkit`](https://github.com/JKamsker/PS5SaveGame-Toolkit) |
| PS4 `.savepatch` Files *(Quick Codes)* | **267** | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |
| PS4 Custom Keystones | **117** | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |
| PS4 Inner Decrypters / Unpackers | **41** | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |
| PS4 Checksum Fixers | **25** | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |

### Example Highlights
- **Middle-earth: Shadow of War (PS4):** `CUSA04402.savepatch` + `mearth-checksum-fixer`
- **Red Dead Redemption 2 (PS4):** `CUSA03041.savepatch`, `CUSA08519.savepatch` + `rdr2-decrypter`
- **Uncharted Series (PS4):** `CUSA00341.savepatch` (UC4), `CUSA02320.savepatch` (Drake's Fortune) + `naughtydog-decrypter`
- **God of War Ragnarök (PS4 on PS5):** `CUSA34384.savepatch` *(PS5 native plugin also exists in `PS5SaveGame-Toolkit`, experimental — integrity unknown)*
- **God of War (2018) (PS4):** `CUSA07408.savepatch`, `CUSA07410.savepatch` *(untested — backup required)*

> [!WARNING]
> **Honest Limitations:**
> - **Offline single-player only.** SaveSmith is not intended for multiplayer games, competitive rankings, or trophy unlocking.
> - **Not every game has ready-made cheats or resolved checksums.** Container decryption works broadly via GarlicSaves, but internal formats and checksums vary per game and firmware.
> - **Firmware changes:** Retail PS5 Data Transfer behavior can change across Sony system updates (for example, the known `14.40.00.05` `0x92 Echo` / `NW-102232-0` send-back issue documented by the community).
> - **Always keep untouched backups** before modifying or re-uploading any save.

## Documentation

- [ARCHITECTURE.md](ARCHITECTURE.md) — System layers, GarlicSaves API limits, safety pipeline, and planned layout
- [COMPATIBILITY.md](COMPATIBILITY.md) — Full list of compatible PS4 & PS5 titles, decrypters, and checksum fixers
- [ROADMAP.md](ROADMAP.md) — Phased plan from foundation to packaged desktop releases
- [CONTRIBUTING.md](CONTRIBUTING.md) — Scope rules, catalog refresh guide, and testing reports
- [NOTICE.md](NOTICE.md) — Full upstream attributions and trademark notice

## License

SaveSmith is licensed under the **[GNU General Public License v3.0](LICENSE)**. See [NOTICE.md](NOTICE.md) for upstream credits.

*SaveSmith is an independent community project and is not affiliated with, endorsed by, or sponsored by Sony Interactive Entertainment, PlayStation, Save Wizard, Save Garage, or any game publisher.*
