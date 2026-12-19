# Roadmap

SaveSmith is built incrementally so every layer is tested offline before touching real console saves.

## Phase 0 — Foundation & Branding (Current)
- [x] Project name (`SaveSmith`), original logo & README banner
- [x] GPL-3.0 licensing, attribution (`NOTICE.md`), and contribution guidelines
- [x] Initial machine-readable compatibility catalog (`catalog/compatibility.json`) and `COMPATIBILITY.md`
  - 17 PS5 plugins (`PS5SaveGame-Toolkit`)
  - 267 PS4 `.savepatch` files & 117 keystones (`apollo-patches`)
  - 41 PS4 decrypters & 25 PS4 checksum fixers (`save-decrypters`)
- [x] Architecture & GarlicSaves API specification (`ARCHITECTURE.md`)

## Phase 1 — Core Engine & Offline Tests
- [ ] Set up desktop app shell (Electron or Python + WebView2) and CI test pipeline
- [ ] Implement **GarlicSaves API client** (`device/code` auth, rate-limiter for 2 concurrent / 5 per min, chunked uploads, local mocks)
- [ ] Implement **Backup Vault** (immutable original snapshots, SHA-256 verification, `param.sfo` & 96-byte `keystone` guards)
- [ ] Implement **PS4 USB importer/exporter** with `.bin` (`pfsSKKey`) validation

## Phase 2 — Universal Patcher ("Quick Codes")
- [ ] Bundle/integrate `apollo-lib` (WebAssembly) or `apollo-patcher` CLI
- [ ] Searchable browser backed by `catalog/compatibility.json` (filter by game name, `CUSA`/`PPSA` Title ID, region, platform)
- [ ] Preview & apply `.savepatch` codes locally with automatic diff summary and rollback
- [ ] Wire up priority `save-decrypters` & checksum fixers (starting with *Shadow of War*, *RDR2*, *Uncharted*)

## Phase 3 — Retail PS5 Data Transfer
- [ ] Integrate `GarlicTransfer` (`v0.4.30+`) Data Transfer protocol with fixed `savedata/` + `savedata_prospero/` metadata updates
- [ ] Add network/firewall/IPv6 diagnostic wizard (Windows Defender Firewall, PS5 Pro/Slim IPv6 fallback, `DT_ORACLE_WAIT=120`)
- [ ] Document firmware compatibility matrix (including known `14.40.00.05` `0x92 Echo` / `NW-102232-0` issue)

## Phase 4 — Workbench & PS5 Plugin Bridge
- [ ] Built-in **Hex Editor & Dual-Save Diff** (compare before/after saves to locate currency/XP/stats offsets)
- [ ] One-click export/re-import bridge for external PC save editors and `PS5SaveGame-Toolkit` plugins (e.g., *God of War Ragnarök*)
- [ ] Community format templates for games without existing patches (e.g., *Prototype 1 & 2* PS4 research)

## Phase 5 — Packaged Desktop Releases (v1.0)
- [ ] Signed Windows installer (`.exe`), plus macOS and Linux builds
- [ ] Built-in catalog updater (pulls latest `apollo-patches` / `compatibility.json`)
- [ ] Auto-update check & user-friendly error reporting (zero telemetry)
