# Architecture

SaveSmith separates **transport**, **console cryptography**, **inner-game formats**, and **editing UI** into four independent layers so no single game or console limitation blocks the rest of the app.

```mermaid
flowchart TB
    subgraph UI["Layer 4 — Desktop App / Local Web UI"]
        LIB["Save Library & Automatic Backups"]
        PATCH["Quick Codes UI (.savepatch)"]
        HEX["Hex Editor & Save Diff Workbench"]
        PLUG["External Editors / PS5 Toolkit Bridge"]
    end

    subgraph INNER["Layer 3 — Inner Game Formats (100% Local)"]
        APOLLO["apollo-lib WASM / CLI (.savepatch engine)"]
        DEC["save-decrypters (41 PS4 decrypters + 25 checksum fixers)"]
        PS5T["PS5SaveGame-Toolkit plugins (17 experimental)"]
    end

    subgraph CRYPTO["Layer 2 — Console Container Crypto"]
        GS["GarlicSaves Official API (OAuth Device Flow)"]
        CHK["Integrity Guard (param.sfo, keystone, PFS blocks, SHA-256)"]
    end

    subgraph TRANS["Layer 1 — Console I/O (No Jailbreak)"]
        DT["PS5/PS4 Data Transfer (UDP 1006, TCP 1004/1005)"]
        USB["PS4 USB Import/Export (SAVEDATA/CUSAxxxxx)"]
    end

    UI --> INNER
    INNER --> CRYPTO
    CRYPTO --> TRANS
```

## Key Design Decisions

### 1. Zero Jailbreak Requirement (Retail PS5 Only)
- Retail PS5 consoles do not expose root cryptographic keys (SAMU) to a PC.
- Instead of bundling or requiring a jailbroken console, SaveSmith authenticates each user's **own** GarlicSaves account via the official **OAuth Device Authorization flow** (`POST /api/v1/device/code` → `POST /api/v1/device/token`).
- Credentials (`worker_key`, `installation_id`) are stored locally only and never embedded or shared.

### 2. Dual Transport for PS4 and PS5
- **PS5 (`PPSAxxxxx`):** Sony Data Transfer protocol over the home LAN (following `earthonion/GarlicTransfer` v0.4.30), plus IPv6 link-local/global and Windows Firewall diagnostics.
- **PS4 on PS5 (`CUSAxxxxx`):**
  - Native **USB drive import/export** (`PS4/SAVEDATA/<account>/<CUSAxxxxx>/`) — fastest and safest.
  - Optional Data Transfer (`savedata/CUSAxxxxx`), noting that `dt_metadata.py`'s `users_savedata_tbl` update query must match both `savedata_prospero/` and `savedata/`.

### 3. GarlicSaves API Guardrails
Official personal-use fair-use limits from `https://garlicsaves.com/api/docs`:
- Max **3 trusted installations** per account.
- Max **2 active save jobs** simultaneously.
- Max **5 jobs per minute** (including `ppr_derive`).
- Max **20 device-code requests** per IP per hour.
- Chunked uploads via `/api/upload/init` (up to **50 MiB** per chunk).

SaveSmith will enforce a local token-bucket queue, exponential backoff on `429 Retry-After`, and job caching to avoid wasting user quota.

### 4. Safety-First Backup & Verification Pipeline
Before **any** upload or export back to a console:
1. Snapshot the original encrypted container + SHA-256 hash into an immutable backup folder.
2. Verify `sce_sys/param.sfo` and the 96-byte `keystone` are preserved intact.
3. Verify PS4 `.bin` sealed-key companions (`pfsSKKey`) match 1-to-1 with their save image.
4. For PS5 PFS images, verify image size stays aligned to 64 KiB blocks and matches declared `SAVEDATA_BLOCKS`.
5. Require explicit user confirmation showing what changed before writing back.

### 5. Offline-First Inner Patching
- All `.savepatch` execution (from `bucanero/apollo-patches`) and per-game checksum fixing (`bucanero/save-decrypters`) run **locally** on the user's computer (via WebAssembly or native CLI), never exposing decrypted files to third parties unnecessarily.
- Games without a `.savepatch` or plugin fall back cleanly to:
  1. Export/re-import decrypted files for external PC editors, and
  2. Built-in **Hex Editor + Dual-Save Diff** workbench to discover offsets safely.

## Planned Repository Layout

```text
SaveSmith/
├── assets/                 # Original SaveSmith logo & README banner
├── catalog/
│   └── compatibility.json  # Machine-readable catalog of supported titles
├── docs/                   # Future user guides, firmware notes & API specs
├── src/                    # (Phase 1+) Core engine & desktop UI
│   ├── transport/          # PS5 Data Transfer & PS4 USB importer
│   ├── crypto/             # GarlicSaves API client & queue manager
│   ├── patcher/            # .savepatch WASM/CLI runner & checksum fixers
│   ├── workbench/          # Hex viewer & dual-save diff tool
│   └── ui/                 # Desktop shell & frontend
├── tests/                  # Offline unit & fixture tests
├── tools/                  # Catalog generator & maintenance scripts
├── ARCHITECTURE.md
├── COMPATIBILITY.md
├── CONTRIBUTING.md
├── LICENSE                 # GNU GPL v3.0
├── NOTICE.md
├── README.md
└── ROADMAP.md
```
