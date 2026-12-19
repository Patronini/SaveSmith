# Contributing

Contributions to SaveSmith are welcome — especially compatibility reports, safe offline patches, documentation, and bug fixes.

## Scope Rules
1. **Offline single-player games only.** Do not submit patches, cheats, or tools targeting online multiplayer, competitive leaderboards, or trophy unlocking.
2. **Never commit personal data.** Do not commit real save files, `account_id`s, `worker_key`s, `installation_id`s, or console identifiers.
3. **No jailbreak requirement.** Core workflows must remain usable on retail PS5 consoles via GarlicSaves or PS4 USB export.
4. **License.** All contributions are licensed under **GNU GPL v3.0** (`LICENSE`).

## Refreshing the Compatibility Catalog

```bash
# Requires shallow clones of apollo-patches, PS5SaveGame-Toolkit, and save-decrypters README
py tools/refresh_catalog.py --upstream path/to/upstream
```

## Reporting Firmware or Game Compatibility
When opening an issue for a game or PS5 firmware version, please include:
- Platform (`PS4 on PS5` or `PS5 Native`) and Title ID (`CUSAxxxxx` or `PPSAxxxxx`)
- PS5 system software version (e.g., `14.23`, `14.40`)
- Transfer method (`USB` or `Data Transfer`)
- Whether the backup/decrypt/edit/encrypt/upload step succeeded or where it stopped
- **Never** attach your GarlicSaves `worker_key` or unredacted personal identifiers
