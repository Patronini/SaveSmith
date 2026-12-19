# SaveSmith — Compatibility Catalog

> Generated on **2026-12-19** from upstream open-source repositories. All entries target **offline single-player games** only.

## Summary

| Category | Count | Upstream Source |
| :--- | :---: | :--- |
| **PS5 Native Plugins** (decrypted saves) | 17 | [`JKamsker/PS5SaveGame-Toolkit`](https://github.com/JKamsker/PS5SaveGame-Toolkit) |
| **PS4 Save Patches** (`.savepatch`, Quick Codes) | 267 | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |
| **PS4 Custom Keystones** | 117 | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |
| **PS4 Inner Decrypters / Unpackers** | 41 | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |
| **PS4 Checksum Fixers** | 25 | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |

> [!NOTE]
> **Container extraction & decryption** via [`GarlicTransfer`](https://github.com/earthonion/GarlicTransfer) + [GarlicSaves API](https://garlicsaves.com/api/docs) works for **most PS4 (`CUSAxxxxx`) and PS5 (`PPSAxxxxx`) titles** — even those not listed below. The tables below list titles that already have **known patches, decrypters, checksum fixers, or structured editor plugins**.

## 1. PS5 Native Plugins (Experimental)

Requires decrypting the PS5 container first via GarlicSaves. Always keep an untouched backup and test on a disposable save slot.

| Plugin | Game / Format | Maturity | Supported Edits |
| :--- | :--- | :--- | :--- |
| `AstroPlayroom` | ASTRO's PLAYROOM | Experimental | Existing coins/play count and supported booleans; reviewed collectible/world and gatcha-budget presets |
| `AtomicHeart` | Atomic Heart | Experimental | Existing Amounts, constrained same-category asset replacements and reviewed Amount batches |
| `BaldursGate3` | Baldur's Gate 3 | Experimental | Supported v18/LSF primitives and summary tokens; bounded NewAge quantities, HP/ability-cache candidates, two-key container reorder and imported-quantity restore. Source rows are not authoritative party identities |
| `Cyberpunk2077` | Cyberpunk 2077 | Experimental | Money, attributes/point balances, supported stacks, raw Level/Cred/XP/thresholds and existing facts; reviewed stack targets/refills |
| `EldenRing` | Elden Ring | Experimental | Held runes, mirrored names/history, two allowlisted positive stack types and reviewed rune/refill actions |
| `FinalFantasy16` | FF XVI retail/demo | Experimental | Supported existing IDs/stacks, gear, raw ranks/flags, player/party context and time; reviewed main-stack targets |
| `FinalFantasy7` | FF VII Remake/INTERmission, Rebirth retail/demo | Experimental | Gil, mapped counts, HP/MP/XP/level, ordinary materia AP/stars, qualified Rebirth owned-weapon references and individual progress bits; restock/star presets |
| `Gearbox` | Borderlands 3 / Tiny Tina's Wonderlands | Experimental | Progression, currencies/keys/ammo, supported serial parts/levels/marks, SDUs/difficulty, import/duplicate/remove; F7 bank/lost-loot and existing account fields. BL4 is research-only and excluded |
| `GenericJson` | JSON; Cyberpunk settings, It Takes Two profile, Ridge Racer 2 wrapper | Experimental | Generic scalar/structural JSON; reviewed existing settings, value/index pairs, present minigame/chapter/checkpoint values and wrapper resets |
| `GodOfWarRagnarok` | God of War Ragnarök | Experimental | Existing decoded wallet counters, play time and reviewed restore-to-imported counters; preferences remain read-only |
| `Insomniac` | Ratchet & Clank: Rift Apart | Experimental | CareerBolts/SpentBolts, seven existing gold-bolt options, 61 scalar boolean preferences and reviewed calculated bolt target |
| `Pragmata` | Pragmata | Experimental | Existing IDs/quantities, header/clocks and supported primitives in five family tabs; reviewed quantities. RSA trailer remains unverified |
| `SuckerPunch` | Ghost of Tsushima / Ghost of Yōtei | Experimental | Tsushima existing resources/ammo, supported v48/v49 timer and reviewed quantities; Yōtei 14 eligible existing quantity types and reviewed targets, with unknown checksum tail coverage |
| `TalesOfArise` | Tales of Arise EU base game | Experimental | Gald, existing active-character level/HP/SP, recognized consumable quantities and reviewed quantity batches |
| `UnrealGvas` | GVAS; Hogwarts Legacy, Jedi: Fallen Order, Sackboy | Experimental | Supported existing GVAS scalars, including warned Jedi/Sackboy fields; bounded Hogwarts nonidentity integer/real/text cells in unwrapped, fully decoded image pairs. Known checksum fields and Jedi actor-stream lengths stay read-only |
| `Witcher3` | The Witcher 3 Complete Edition | Experimental | Level/XP/free points/Crowns, quantities/durability, existing non-core ranks/Gwent copies; reviewed repair and food/water refill |
| `XorJson` | obfuscated JSON / Minecraft Dungeons II offline schema | Experimental | Scalar/structural JSON, reviewed existing-value batches and F7 character/global group edits; unsupported character versions/online modes stay read-only |

## 2. PS4 Inner Decrypters & Checksum Fixers

| Game | Tool | Type |
| :--- | :--- | :--- |
| Borderlands 3 (PS4) | [`ps4-borderlands3-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ps4-borderlands3-decrypter) | Decrypter / Unpacker |
| Call of Duty: Black Ops (PS4) | [`cod-blackops-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/cod-blackops-decrypter) | Decrypter / Unpacker |
| Call of Duty: Black Ops 2 (PS4) | [`cod-blackops-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/cod-blackops-decrypter) | Decrypter / Unpacker |
| Crisis Core: Final Fantasy VII (PS4) | [`ff7cc-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ff7cc-decrypter) | Decrypter / Unpacker |
| Dark Souls Remastered (PS4) | [`darksouls-remaster-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/darksouls-remaster-decrypter) | Decrypter / Unpacker |
| Dead Island 2 (PS4) | [`di2-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/di2-unpacker) | Decrypter / Unpacker |
| Dead or Alive 5 (PS4) | [`doa5-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/doa5-decrypter) | Decrypter / Unpacker |
| Dead or Alive 6 (PS4) | [`doa6-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/doa6-decrypter) | Decrypter / Unpacker |
| Demon Gaze EXTRA (PS4) | [`demongaze-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/demongaze-decrypter) | Decrypter / Unpacker |
| Diablo III (PS4) | [`diablo3-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/diablo3-decrypter) | Decrypter / Unpacker |
| Dragon Ball Z Xenoverse 2 (PS4) | [`dbz-xenoverse2-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/dbz-xenoverse2-decrypter) | Decrypter / Unpacker |
| Dying Light 2 (PS4) | [`dl2-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/dl2-unpacker) | Decrypter / Unpacker |
| Final Fantasy Pixel Remaster (PS4) | [`ff-pixel-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ff-pixel-decrypter) | Decrypter / Unpacker |
| Goat Simulator 3 (PS4) | [`gs3-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/gs3-decrypter) | Decrypter / Unpacker |
| Grand Theft Auto 5 (PS4) | [`gta5-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/gta5-decrypter) | Decrypter / Unpacker |
| L.A. Noire (PS4) | [`la-noire-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/la-noire-decrypter) | Decrypter / Unpacker |
| Like a Dragon: Ishin! (PS4) | [`rgg-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/rgg-decrypter) | Decrypter / Unpacker |
| MC4 Cheat Decrypter (PS4) | [`mc4-cheat-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/mc4-cheat-decrypter) | Decrypter / Unpacker |
| Metal Gear Solid V: The Phantom Pain (PS4) | [`mgs5-tpp-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/mgs5-tpp-decrypter) | Decrypter / Unpacker |
| Metal Gear Solid V: Ground Zeroes (PS4) | [`mgs5-tpp-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/mgs5-tpp-decrypter) | Decrypter / Unpacker |
| Monster Hunter World (PS4) | [`monsterhunter-world-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/monsterhunter-world-decrypter) | Decrypter / Unpacker |
| Nioh 2 (PS4) | [`nioh2-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/nioh2-decrypter) | Decrypter / Unpacker |
| No Man's Sky (PS4) | [`ps4-nms-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/ps4-nms-unpacker) | Decrypter / Unpacker |
| ShnExt Cheat Decrypter (PS4) | [`shnext-cheat-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/shnext-cheat-decrypter) | Decrypter / Unpacker |
| Tales of Berseria Remastered (PS4) | [`berseria-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/berseria-decrypter) | Decrypter / Unpacker |
| The Last of Us Remastered (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| The Last of Us Part II (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| The Legend of Heroes: Trails of Cold Steel IV (PS4) | [`trails-cs-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/trails-cs-unpacker) | Decrypter / Unpacker |
| Tomb Raider VI: Angel of Darkness Remaster (PS4) | [`tr6r-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/tr6r-unpacker) | Decrypter / Unpacker |
| Uncharted 2 Remastered (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| Uncharted 3 Remastered (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| Uncharted 4: A Thief's End (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| Uncharted: The Lost Legacy (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| Uncharted: The Nathan Drake Collection (PS4) | [`naughtydog-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/naughtydog-decrypter) | Decrypter / Unpacker |
| Red Dead Redemption 2 (PS4) | [`rdr2-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/rdr2-decrypter) | Decrypter / Unpacker |
| Resident Evil Revelations 2 (PS4) | [`re-revelations2-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/re-revelations2-decrypter) | Decrypter / Unpacker |
| Resident Evil 2 Remake (PS4) | [`ps4-re4r-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ps4-re4r-decrypter) | Decrypter / Unpacker |
| Resident Evil 4 Remake (PS4) | [`ps4-re4r-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ps4-re4r-decrypter) | Decrypter / Unpacker |
| Shantae: Risky's Revenge: Director's Cut (PS4) | [`shantae-pirates-curse-unpacker`](https://github.com/bucanero/save-decrypters/tree/master/shantae-pirates-curse-unpacker) | Decrypter / Unpacker |
| Shin Megami Tensei V (PS4) | [`smt5-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/smt5-decrypter) | Decrypter / Unpacker |
| Terraria (PS4) | [`ps4-terraria-decrypter`](https://github.com/bucanero/save-decrypters/tree/master/ps4-terraria-decrypter) | Decrypter / Unpacker |
| Alien: Isolation (PS3/PS4) | [`alien-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/alien-checksum-fixer) | Checksum Fixer |
| Dead Rising (PS4) | [`deadrising-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/deadrising-checksum-fixer) | Checksum Fixer |
| Death Stranding (PS4) | [`dstranding-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/dstranding-checksum-fixer) | Checksum Fixer |
| Digimon World Next Order (PS4) | [`ps4-digimon-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/ps4-digimon-checksum-fixer) | Checksum Fixer |
| Far Cry 5 (PS4) | [`far-cry-5-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/far-cry-5-checksum-fixer) | Checksum Fixer |
| Kingdom Hearts III (PS4) | [`kh3-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/kh3-checksum-fixer) | Checksum Fixer |
| LUNAR Remastered Collection (PS4) | [`lunar-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/lunar-checksum-fixer) | Checksum Fixer |
| Mafia III (PS4) | [`mafia3-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/mafia3-checksum-fixer) | Checksum Fixer |
| Middle-Earth: Shadow of Mordor (PS4) | [`mearth-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/mearth-checksum-fixer) | Checksum Fixer |
| Middle-Earth: Shadow of War (PS4) | [`mearth-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/mearth-checksum-fixer) | Checksum Fixer |
| Monster Hunter Rise (PS4) | [`re7-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re7-checksum-fixer) | Checksum Fixer |
| Resident Evil 3 Remake (PS4) | [`re7-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re7-checksum-fixer) | Checksum Fixer |
| Resident Evil 5 (PS4) | [`re5-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re5-checksum-fixer) | Checksum Fixer |
| Resident Evil 6 (PS4) | [`re6-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re6-checksum-fixer) | Checksum Fixer |
| Resident Evil 7: Biohazard (PS4) | [`re7-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re7-checksum-fixer) | Checksum Fixer |
| Resident Evil Resistance (PS4) | [`re7-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re7-checksum-fixer) | Checksum Fixer |
| Resident Evil Village (PS4) | [`re7-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/re7-checksum-fixer) | Checksum Fixer |
| Strider (PS4) | [`strider-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/strider-checksum-fixer) | Checksum Fixer |
| Sword Art Online: Fatal Bullet (PS4) | [`sao-fb-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/sao-fb-checksum-fixer) | Checksum Fixer |
| Tales of Symphonia Remastered (PS4) | [`tosr-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/tosr-checksum-fixer) | Checksum Fixer |
| The Legend of Heroes: Beyond the Horizon (PS4) | [`trails-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/trails-checksum-fixer) | Checksum Fixer |
| The Legend of Heroes: Trails from Zero (PS4) | [`trails-zero-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/trails-zero-checksum-fixer) | Checksum Fixer |
| The Legend of Heroes: Trails through Daybreak (PS4) | [`trails-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/trails-checksum-fixer) | Checksum Fixer |
| The Legend of Heroes: Trails through Daybreak II (PS4) | [`trails-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/trails-checksum-fixer) | Checksum Fixer |
| The Legend of Heroes: Trails to Azure (PS4) | [`trails-zero-checksum-fixer`](https://github.com/bucanero/save-decrypters/tree/master/trails-zero-checksum-fixer) | Checksum Fixer |

## 3. PS4 `.savepatch` Catalog (267 Title IDs)

| Title ID | Game | Codes | Keystone | Status |
| :--- | :--- | :---: | :---: | :--- |
| `CUSA00004` | Infamous Second Son | 3 | Yes | Untested |
| `CUSA00006` | Knack | 16 | — | Untested |
| `CUSA00009` | Assassin's Creed IV - Black Flag | 1 | — | Untested |
| `CUSA00010` | Assassins Creed Black Flag | 1 | — | Listed |
| `CUSA00053` | Middle-earth: Shadow of Mordor | 1 | — | Listed |
| `CUSA00057` | Strider | 1 | — | Listed |
| `CUSA00087` | Strider | 1 | — | Listed |
| `CUSA00107` | Tomb Raider: Definitive Edition | 14 | Yes | Untested |
| `CUSA00109` | Tomb Raider: Definitive Edition | 14 | Yes | Untested |
| `CUSA00202` | Knack | 9 | — | Untested |
| `CUSA00203` | The Evil Within | 21 | Yes | Listed |
| `CUSA00206` | Assassins Creed Black Flag | 1 | — | Listed |
| `CUSA00207` | Bloodborne | 45 | Yes | Untested |
| `CUSA00211` | Metal Gear Solid 5: Ground Zeroes | 3 | — | Listed |
| `CUSA00218` | Metal Gear Solid 5: Ground Zeroes | 3 | — | Listed |
| `CUSA00223` | Infamous Second Son | 3 | — | Untested |
| `CUSA00242` | Diablo III | 2 | — | Listed |
| `CUSA00341` | Uncharted 4: A Thief's End | 4 | Yes | Listed |
| `CUSA00362` | Alien: Isolation | 1 | — | Listed |
| `CUSA00363` | Alien: Isolation | 1 | — | Listed |
| `CUSA00375` | The Evil Within | 16 | — | Untested |
| `CUSA00411` | Grand Theft Auto V | 6 | Yes | Listed |
| `CUSA00419` | Grand Theft Auto V | 6 | Yes | Listed |
| `CUSA00462` | Far Cry 4 | 9 | — | Untested |
| `CUSA00552` | The Last of Us: Remastered | 13 | Yes | Untested |
| `CUSA00556` | The Last of Us: Remastered | 13 | Yes | Untested |
| `CUSA00705` | Natural Doctrine | 2 | — | Untested |
| `CUSA00836` | Fat Princess | 1 | — | Untested |
| `CUSA00900` | BloodBorne | 84 | Yes | Untested |
| `CUSA00919` | Samurai Warriors 4 | 10 | — | Untested |
| `CUSA00924` | Resident Evil Revelations 2 | 32 | — | Listed |
| `CUSA01067` | RESIDENT EVIL HD REMASTER | 18 | — | Untested |
| `CUSA01140` | Metal Gear Solid 5: The Phantom Pain | 18 | Yes | Listed |
| `CUSA01141` | Resident Evil Revelations 2 | 67 | — | Listed |
| `CUSA01154` | Metal Gear Solid 5: The Phantom Pain | 18 | — | Listed |
| `CUSA01244` | Final Fantasy X HD Remaster | 88 | — | Untested |
| `CUSA01401` | Borderlands 2 | 4 | — | Untested |
| `CUSA01587` | Shantae: Risky's Revenge | 1 | — | Listed |
| `CUSA01609` | Shantae and the Pirate's Curse | 3 | — | Listed |
| `CUSA01615` | Final Fantasy XV | 9 | Yes | Untested |
| `CUSA01633` | Final Fantasy XV | 11 | — | Untested |
| `CUSA01778` | Dead or Alive 5 Last Round | 2 | — | Listed |
| `CUSA02320` | Uncharted: Drake's Fortune Remastered | 4 | Yes | Listed |
| `CUSA02337` | Resident Evil 0 | 17 | — | Untested |
| `CUSA02353` | Salt and Sanctuary | 3 | — | Untested |
| `CUSA02376` | Assassin's Creed® Syndicate | 1 | — | Listed |
| `CUSA02377` | Assassin's Creed® Syndicate | 1 | — | Listed |
| `CUSA02378` | Assassin's Creed® Syndicate | 1 | — | Listed |
| `CUSA02384` | Assassin's Creed® Syndicate | 1 | — | Listed |
| `CUSA02389` | Assassin's Creed® Syndicate | 1 | Yes | Listed |
| `CUSA02664` | Disgaea 5 | 62 | — | Untested |
| `CUSA02769` | Dragon Quest Heroes | 3 | — | Untested |
| `CUSA02811` | Shantae: Risky's Revenge | 1 | — | Listed |
| `CUSA02819` | Tom Clancy’s Ghost Recon Wildlands | 6 | — | Untested |
| `CUSA02823` | Sword Art Online: Lost Song | 3 | — | Untested |
| `CUSA02826` | Uncharted: The Nathan Drake Collection | 4 | — | Listed |
| `CUSA02855` | Samurai Warriors 4-II | 1 | — | Listed |
| `CUSA02860` | Samurai Warriors 4-II | 1 | — | Listed |
| `CUSA02902` | Tom Clancy’s Ghost Recon Wildlands | 6 | — | Untested |
| `CUSA02961` | Fallout 4 | 31 | — | Untested |
| `CUSA02962` | Fallout 4 | 31 | — | Untested |
| `CUSA03041` | Red dead redemption 2 | 20 | — | Untested |
| `CUSA03199` | Shantae and the Pirate's Curse | 3 | — | Listed |
| `CUSA03219` | Star Ocean 5: Integrity And Faithlessness | 47 | — | Untested |
| `CUSA03281` | Uncharted 2: Among Thieves Remastered | 4 | — | Listed |
| `CUSA03282` | Uncharted 3: Drake's Deception Remastered | 4 | — | Listed |
| `CUSA03448` | Fallout 4 | 31 | — | Untested |
| `CUSA03450` | Fallout 4 | 31 | — | Untested |
| `CUSA03604` | Dishonored 2 | 3 | — | Listed |
| `CUSA03613` | Fallout 4 | 31 | — | Untested |
| `CUSA03617` | Mafia III | 12 | — | Listed |
| `CUSA03652` | Mafia III | 12 | — | Listed |
| `CUSA03842` | Resident Evil 7: Biohazard | 10 | Yes | Listed |
| `CUSA03856` | Resident Evil 6 | 1 | Yes | Listed |
| `CUSA03931` | Tales of Berseria | 97 | — | Untested |
| `CUSA03962` | Resident Evil 7: Biohazard | 10 | Yes | Listed |
| `CUSA03979` | BioShock: The Collection | 2 | — | Untested |
| `CUSA03986` | Bioshock Infinite | 1 | — | Untested |
| `CUSA04402` | Middle-earth: Shadow of War | 1 | — | Listed |
| `CUSA04437` | Resident Evil 5 | 3 | Yes | Untested |
| `CUSA04480` | NieR: Automata | 7 | Yes | Untested |
| `CUSA04513` | Dead Rising | 2 | — | Untested |
| `CUSA04630` | Grand Kingdom Limited Edition | 3 | — | Untested |
| `CUSA04646` | Grand Kingdom | 7 | — | Untested |
| `CUSA04671` | Dead Rising | 2 | — | Untested |
| `CUSA04704` | Resident Evil 4 | 16 | — | Untested |
| `CUSA04825` | Dead Rising | 2 | — | Untested |
| `CUSA04893` | Assassins Creed II | 14 | Yes | Untested |
| `CUSA05070` | Yakuza 0 | 23 | — | Untested |
| `CUSA05088` | Dragon Ball Z Xenoverse 2 | 4 | — | Listed |
| `CUSA05105` | Tales of Berseria Remastered | 25 | — | Listed |
| `CUSA05258` | Tales of Berseria Remastered | 25 | — | Listed |
| `CUSA05333` | Skyrim The Elder Scrolls V | 6 | Yes | Untested |
| `CUSA05392` | Digimon World: Next Order | 1 | — | Listed |
| `CUSA05486` | Skyrim The Elder Scrolls V | 6 | — | Untested |
| `CUSA05625` | Assassin's Creed Origins | 1 | — | Untested |
| `CUSA05787` | Kingdom Hearts 0.2: Birth By Sleep - A Fragmentary Passage | 180 | — | Untested |
| `CUSA05877` | Persona 5 | 62 | — | Listed |
| `CUSA05904` | Far Cry 5 | 1 | — | Listed |
| `CUSA06166` | Evil Within 2 | 1 | — | Untested |
| `CUSA06638` | Persona 5 | 62 | — | Listed |
| `CUSA06740` | Dragon Quest Heroes 2 | 5 | — | Untested |
| `CUSA06997` | Yakuza Kiwami | 14 | — | Untested |
| `CUSA07123` | Nioh | 78 | Yes | Listed |
| `CUSA07211` | Final Fantasy 7 Remake | 16 | — | Untested |
| `CUSA07408` | God of War | 8 | — | Untested |
| `CUSA07410` | God of War | 8 | Yes | Untested |
| `CUSA07581` | Atelier Firis | 2 | — | Untested |
| `CUSA07615` | Yakuza Kiwami | 14 | — | Untested |
| `CUSA07691` | .hack//G.U. Last Recode | 16 | — | Untested |
| `CUSA07713` | Monster Hunter World | 2 | — | Listed |
| `CUSA07820` | The Last of Us Part II | 13 | — | Listed |
| `CUSA07823` | Borderlands 3 | 4 | — | Listed |
| `CUSA07875` | Uncharted: The Lost Legacy | 4 | Yes | Listed |
| `CUSA07931` | Samurai Warriors: Spirit of Sanada | 1 | — | Listed |
| `CUSA08161` | Devil May Cry 5 | 3 | — | Untested |
| `CUSA08216` | Devil May Cry 5 | 3 | — | Untested |
| `CUSA08495` | Dark Souls Remastered | 3 | — | Listed |
| `CUSA08519` | Red Dead Redemption 2 | 20 | — | Listed |
| `CUSA08570` | Ys VIII: Lacrimosa of DANA | 1 | — | Listed |
| `CUSA08644` | Persona 5 Royal (JP) | 1 | — | Listed |
| `CUSA08798` | Darksiders III | 1 | — | Untested |
| `CUSA08880` | Darksiders III | 1 | — | Untested |
| `CUSA08956` | Attack On Titan 2 | 7 | — | Untested |
| `CUSA08966` | Days Gone | 79 | — | Untested |
| `CUSA09084` | L.A. Noire | 2 | — | Listed |
| `CUSA09152` | Sword Art Online Fatal Bullet | 1 | — | Listed |
| `CUSA09171` | Resident evil 2 remake | 2 | — | Untested |
| `CUSA09193` | Resident Evil 2 Remake | 10 | — | Listed |
| `CUSA09276` | Demon Gaze 2 | 1 | — | Untested |
| `CUSA09303` | Assassin's Creed® Odyssey | 7 | — | Listed |
| `CUSA09311` | Assassin's Creed® Odyssey | 7 | — | Listed |
| `CUSA09344` | Assassin's Creed® Odyssey | 7 | — | Listed |
| `CUSA09402` | Hidden Dragon: Legend | 2 | — | Untested |
| `CUSA09407` | Devil May Cry HD Collection | 11 | — | Untested |
| `CUSA09485` | Star Ocean: The Last Hope 4K & Full HD Remaster | 2 | — | Listed |
| `CUSA09562` | Hidden Dragon: Legend | 2 | — | Untested |
| `CUSA09824` | CODE VEIN | 8 | — | Untested |
| `CUSA09848` | Biomutant | 12 | — | Listed |
| `CUSA09923` | Digimon Story: Cyber Sleuth | 4 | Yes | Untested |
| `CUSA10036` | Monkey King: Hero is Back | 2 | — | Untested |
| `CUSA10041` | Biomutant | 12 | — | Listed |
| `CUSA10136` | Labyrinth of Refrain: Coven of Dusk | 2 | — | Untested |
| `CUSA10155` | The Witch and the Hundred Knight 2 | 21 | — | Untested |
| `CUSA10156` | The Lost Child | 1 | — | Untested |
| `CUSA10159` | Labyrinth of Refrain | 2 | — | Untested |
| `CUSA10421` | Dynasty Warriors 9 | 14 | — | Untested |
| `CUSA10507` | Remnant: From the Ashes | 2 | — | Untested |
| `CUSA10872` | Shadow of Tomb Raider | 10 | — | Untested |
| `CUSA11260` | Death Stranding | 30 | — | Listed |
| `CUSA11456` | Ghost of Tsushima | 207 | — | Untested |
| `CUSA11625` | Jump Force | 2 | — | Listed |
| `CUSA12025` | Kingdom Hearts III | 9 | — | Listed |
| `CUSA12031` | Kingdom Hearts III | 13 | — | Listed |
| `CUSA12041` | Assassin's Creed® Odyssey | 7 | — | Listed |
| `CUSA12042` | Assassin's Creed® Odyssey | 7 | — | Listed |
| `CUSA12047` | Sekiro: Shadows Die Twice | 25 | — | Untested |
| `CUSA12153` | Dead or Alive 6 | 5 | — | Listed |
| `CUSA12287` | Tales of Vesperia Definitive Edition | 15 | — | Untested |
| `CUSA12398` | The Forest | 2 | — | Listed |
| `CUSA12555` | Dying Light 2 | 9 | — | Untested |
| `CUSA12564` | The Surge 2 | 4 | — | Untested |
| `CUSA12605` | Death Stranding | 30 | — | Untested |
| `CUSA13275` | Doom Eternal | 11 | — | Untested |
| `CUSA13326` | God eater 3 | 11 | — | Untested |
| `CUSA13330` | They Are Billions | 6 | — | Listed |
| `CUSA13367` | Asterix & Obelix XXL 2 | 3 | — | Listed |
| `CUSA13463` | They Are Billions | 6 | — | Listed |
| `CUSA13470` | Asterix & Obelix XXL 2 | 3 | — | Listed |
| `CUSA13801` | Sekiro: Shadows Die Twice | 23 | — | Untested |
| `CUSA13826` | Resonance of Fate 4K/HD remastered | 1 | — | Untested |
| `CUSA13830` | Remnant: From the Ashes | 2 | — | Untested |
| `CUSA13909` | Sekiro: Shadows Die Twice | 25 | — | Untested |
| `CUSA14026` | Marvel’s Avengers | 22 | — | Untested |
| `CUSA14168` | Resident Evil 3 Remake | 1 | — | Listed |
| `CUSA14169` | Resident Evil Resistance | 1 | — | Listed |
| `CUSA14390` | Tom Clancy's Ghost Recon | 14 | — | Untested |
| `CUSA14409` | Castle Crashers Remastered | 3 | — | Listed |
| `CUSA14503` | Dragon Star Varnir | 28 | — | Listed |
| `CUSA14637` | Ultra Age | 6 | — | Untested |
| `CUSA14655` | Dragonball Z Kakarot | 36 | — | Untested |
| `CUSA14835` | Dragonball Z Kakarot | 36 | — | Untested |
| `CUSA15101` | Castlevania Anniversary Collection | 2 | — | Untested |
| `CUSA15175` | Crystar | 73 | — | Listed |
| `CUSA15257` | Crystar | 87 | — | Listed |
| `CUSA15414` | Doom Eternal | 1 | — | Untested |
| `CUSA15526` | Nioh 2 | 13 | — | Untested |
| `CUSA15532` | Nioh 2 | 13 | — | Untested |
| `CUSA15609` | Ninja Gaiden Master Collection | 8 | — | Untested |
| `CUSA15696` | Ys IX: Monstrum Nox | 3 | — | Untested |
| `CUSA15724` | Dragon Star Varnir | 28 | — | Listed |
| `CUSA16120` | Langrisser I & II | 2 | — | Untested |
| `CUSA16194` | Dirt 5 | 1 | — | Untested |
| `CUSA16195` | Dirt 5 | 1 | — | Untested |
| `CUSA16298` | Monkey King: Hero is Back | 2 | — | Untested |
| `CUSA16311` | Monkey King: Hero is Back | 2 | — | Untested |
| `CUSA16563` | Dusk diver | 1 | — | Untested |
| `CUSA16978` | trials of mana | 58 | — | Untested |
| `CUSA17416` | Persona 5 Royal | 34 | — | Listed |
| `CUSA17419` | Persona 5 Royal | 34 | — | Listed |
| `CUSA17637` | Dead or school | 3 | — | Untested |
| `CUSA17962` | The Last of Us: Part II | 13 | — | Listed |
| `CUSA18008` | Resident Evil Village | 11 | — | Untested |
| `CUSA18522` | Assassin's Creed® Valhalla | 5 | — | Listed |
| `CUSA18524` | Assassin's Creed® Valhalla | 5 | — | Listed |
| `CUSA18534` | Assassin's Creed® Valhalla | 5 | — | Listed |
| `CUSA18535` | Assassin's Creed® Valhalla | 5 | — | Listed |
| `CUSA18536` | Assassin's Creed® Valhalla | 5 | — | Listed |
| `CUSA18723` | Elden Ring | 1 | — | Untested |
| `CUSA19493` | Disciples liberation | 22 | — | Listed |
| `CUSA19521` | Disciples liberation | 22 | — | Listed |
| `CUSA19602` | Remnant: From the Ashes | 2 | — | Untested |
| `CUSA20034` | The Legend of Heroes: Trails of Cold Steel IV | 3 | — | Listed |
| `CUSA20414` | Ys IX: Monstrum Nox | 3 | — | Untested |
| `CUSA24705` | Horizon Forbidden West | 2 | — | Untested |
| `CUSA25090` | Bleach Rebirth of Souls | 19 | — | Listed |
| `CUSA25234` | Dungeons & Dragons: Dark Alliance | 14 | — | Untested |
| `CUSA26097` | King's Bounty II | 2 | — | Untested |
| `CUSA26734` | Biomutant | 12 | — | Listed |
| `CUSA27387` | Hades | 5 | — | Untested |
| `CUSA27746` | Demon Gaze EXTRA | 2 | — | Listed |
| `CUSA27774` | The Legend of Heroes: Trails through Daybreak (Kuro no Kiseki) | 1 | — | Listed |
| `CUSA28133` | ELEX 2 | 22 | — | Listed |
| `CUSA28134` | ELEX 2 | 22 | — | Listed |
| `CUSA28183` | lost judgement | 2 | — | Listed |
| `CUSA28447` | Atelier Sophie 2: The Alchemist of the Mysterious Dream | 1 | — | Untested |
| `CUSA28770` | JoJo's Bizarre Adventure: All-Star Battle | 5 | — | Listed |
| `CUSA28934` | The Legend of Heroes: Trails from Zero | 1 | — | Listed |
| `CUSA29189` | The Legend of Heroes: Trails to Azure | 1 | — | Listed |
| `CUSA29214` | Tales of Symphonia Remastered | 1 | — | Listed |
| `CUSA29331` | The Ascent | 1 | — | Untested |
| `CUSA29578` | stranger of paradise | 7 | — | Listed |
| `CUSA29579` | stranger of paradise | 7 | — | Listed |
| `CUSA29833` | Dandy Ace | 2 | — | Untested |
| `CUSA30202` | Sifu | 2 | — | Untested |
| `CUSA31348` | Crisis Core: Final Fantasy VII: Reunion | 31 | — | Listed |
| `CUSA31390` | The DioField Chronicle | 10 | — | Listed |
| `CUSA31396` | The DioField Chronicle | 10 | — | Listed |
| `CUSA31854` | STAR OCEAN THE DIVINE FORCE | 56 | — | Listed |
| `CUSA31855` | STAR OCEAN THE DIVINE FORCE | 56 | — | Listed |
| `CUSA32171` | Like a Dragon: Ishin! | 10 | — | Listed |
| `CUSA32283` | Dusk Diver 2 | 5 | — | Listed |
| `CUSA32315` | Dusk Diver 2 | 5 | — | Listed |
| `CUSA33212` | VALKYRIE ELYSIUM | 12 | — | Listed |
| `CUSA33214` | VALKYRIE ELYSIUM | 12 | — | Listed |
| `CUSA33388` | Resident Evil 4 REMAKE | 3 | — | Listed |
| `CUSA33817` | Final Fantasy Pixel Remaster | 4 | — | Listed |
| `CUSA34119` | Monster Hunter Rise | 1 | — | Listed |
| `CUSA34384` | God Of War Ragnarök | 14 | — | Listed |
| `CUSA34394` | God Of War Ragnarök | 14 | — | Listed |
| `CUSA34766` | Granblue Fantasy: Relink | 23 | — | Listed |
| `CUSA35791` | Unicorn Overlord | 3 | — | Listed |
| `CUSA36581` | Prince of Persia The Lost Crown | 8 | — | Listed |
| `CUSA36847` | Lies of P | 8 | — | Listed |
| `CUSA36848` | Lies of P | 8 | — | Listed |
| `CUSA40359` | Ys X: Nordics | 1 | — | Listed |
| `CUSA42502` | Shin Megami Tensei V: Vengeance | 17 | — | Listed |
| `CUSA42697` | Shin Megami Tensei V: Vengeance | 17 | — | Listed |
| `CUSA42698` | Shin Megami Tensei V: Vengeance | 17 | — | Listed |
| `CUSA46680` | Goat Simulator 3 | 2 | — | Listed |
| `CUSA47038` | Metaphor: ReFantazio | 103 | — | Listed |
| `CUSA47529` | Ys X: Nordics | 1 | — | Listed |
| `CUSA47530` | Ys X: Nordics | 1 | — | Listed |
| `CUSA48262` | Lunar Remastered | 25 | — | Listed |
| `CUSA49814` | The Legend of Heroes: Trails through Daybreak II | 1 | — | Listed |
| `CUSA49939` | Like a Dragon: Pirate Yakuza in Hawaii | 9 | — | Listed |
| `CUSA51534` | The Legend of Heroes: Trails beyond the Horizon | 1 | — | Listed |
