# Notice & Upstream Credits

SaveSmith is free, open-source software licensed under the **GNU General Public License v3.0** (`LICENSE`). It is an independent multi-game project and is **not affiliated with, endorsed by, or sponsored by Sony Interactive Entertainment, PlayStation, Rockstar Games, or any game publisher**.

SaveSmith builds upon the open-source research and engineering of the PlayStation preservation and modding community:

| Project | Author | License | Role / Reference in SaveSmith |
| :--- | :--- | :--- | :--- |
| **[GarlicTransfer](https://github.com/earthonion/GarlicTransfer)** | earthonion | GPL-3.0 | PS5/PS4 Data Transfer protocol (`PPSA`/`CUSA`), `.bin` companion detection, and GarlicSaves client conventions. |
| **[GarlicSaves](https://garlicsaves.com)** | GarlicSaves team | Web service | Official remote API (`device/code`, `decrypt`, `encrypt`, `resign`, `createsave`, `ppr_derive`) enabling retail non-jailbroken workflows. |
| **[apollo-patches](https://github.com/bucanero/apollo-patches)** | Damian Parrino (bucanero) | GPL-3.0 | Open database of PS4 `.savepatch` files and custom keystones indexed in `catalog/compatibility.json`. |
| **[apollo-lib](https://github.com/bucanero/apollo-lib)** & **[apollo-patcher](https://github.com/bucanero/apollo-patcher)** | Damian Parrino (bucanero) | GPL-3.0 | `.savepatch` / Quick Code patching engine (native C and WebAssembly build). |
| **[save-decrypters](https://github.com/bucanero/save-decrypters)** | Damian Parrino (bucanero) | GPL-3.0 | Per-game inner decrypters and checksum fixers for PS4/PS3/PSP/PS Vita saves. |
| **[PS5SaveGame-Toolkit](https://github.com/JKamsker/PS5SaveGame-Toolkit)** | JKamsker | GPL-3.0 | Modular plugin architecture and 17 experimental native PS5 decrypted save plugins. |
| **[Save Garage](https://github.com/NotHGM/save-garage)** | NotHGM | GPL-3.0 + Section 7 | Architectural reference for network/firewall diagnostics, IPv6 compatibility notes, and safe backup/transfer UX. SaveSmith uses its own name, logo, and codebase, and is **not** an official Save Garage release. |

> Based on open-source research including Save Garage by NotHGM (https://github.com/NotHGM/save-garage), GarlicTransfer by earthonion, Apollo Save Tool by bucanero, and PS5SaveGame-Toolkit by JKamsker.

## Trademark & Scope Notice

- **SaveSmith** does **not** use the names, logos, or branding of *Save Wizard*, *Save Garage*, *GarlicTransfer*, or *PlayStation*.
- SaveSmith is strictly intended for **offline, single-player game saves owned by the user**. It does not target online multiplayer games, trophies, or competitive leaderboards.
- The visual assets in `assets/` are original artwork created specifically for SaveSmith.
