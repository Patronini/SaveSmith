#!/usr/bin/env python3
"""Regenerate catalog/compatibility.json and COMPATIBILITY.md from upstream snapshots.

Expected layout inside --upstream:
  apollo-patches/PS4/*.savepatch (+ *.keystone)
  ps5-toolkit/README.md
  save-decrypters-README.md
"""
import argparse
import datetime
import json
import re
from pathlib import Path


def parse_section_table(text, heading):
    m = re.search(rf"##\s+{re.escape(heading)}\s*\n(.*?)(?=\n##\s|\Z)", text, flags=re.S)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        rm = re.match(r"\|\s*([^|]+?)\s*\|\s*\[([^\]]+)\]\(\./([^)]+)\)\s*\|", line)
        if rm:
            rows.append({"game": rm.group(1).strip(), "tool": rm.group(2).strip(), "path": rm.group(3).strip()})
    return rows


def main():
    parser = argparse.ArgumentParser(description="Refresh SaveSmith compatibility catalog.")
    parser.add_argument("--upstream", required=True, type=Path, help="Folder holding upstream snapshots")
    parser.add_argument("--repo", default=Path(__file__).resolve().parent.parent, type=Path, help="SaveSmith repo root")
    args = parser.parse_args()

    upstream = args.upstream.resolve()
    repo = args.repo.resolve()
    today = datetime.date.today().isoformat()

    # 1. PS4 .savepatch files (bucanero/apollo-patches)
    ps4_dir = upstream / "apollo-patches" / "PS4"
    ps4_keystones = {p.stem.upper() for p in ps4_dir.glob("*.keystone")}
    ps4_patches = []
    for p in sorted(ps4_dir.glob("*.savepatch")):
        tid = p.stem.upper()
        text = p.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        comments, cheats = [], []
        for line in lines:
            s = line.strip()
            if s.startswith(";") and len(comments) < 6:
                c = s.lstrip(";").strip()
                if c and not re.fullmatch(r"X+|[-=*]+", c) and c.upper() != tid:
                    comments.append(c)
            elif re.fullmatch(r"\[[^\]]+\]", s):
                name = s[1:-1].strip()
                if name and not name.upper().startswith("INFO:"):
                    cheats.append(name)
        title = comments[0] if comments else tid
        title = re.sub(r"^PS4\s+", "", title, flags=re.I).strip()
        title = re.sub(r"\s*[-–]\s*CUSA\d{5}.*$", "", title, flags=re.I).strip()
        if title.lower().startswith(("by ", "source:", "https://", "http://", "note:", "credit")):
            title = tid
        untested = any("untested" in ln.lower() for ln in lines[:20])
        ps4_patches.append({
            "titleId": tid,
            "platform": "PS4",
            "title": title,
            "cheatCount": len(cheats),
            "hasKeystone": tid in ps4_keystones,
            "untested": untested,
            "source": "bucanero/apollo-patches",
            "patchFile": f"PS4/{p.name}",
        })

    # 2. PS4 decrypters & checksum fixers (bucanero/save-decrypters)
    sd_text = (upstream / "save-decrypters-README.md").read_text(encoding="utf-8", errors="replace")
    ps4_decrypters = parse_section_table(sd_text, "PS4 Decrypters")
    checksum_fixers = [
        r for r in parse_section_table(sd_text, "Checksum fixers")
        if "PS4" in r["game"] or "PS3/PS4" in r["game"]
    ]

    # 3. PS5 plugins (JKamsker/PS5SaveGame-Toolkit)
    tk_text = (upstream / "ps5-toolkit" / "README.md").read_text(encoding="utf-8", errors="replace")
    ps5_plugins = []
    m = re.search(r"##\s+Supported games and formats(.*?)(?=\n##\s|\Z)", tk_text, flags=re.S)
    if m:
        for line in m.group(1).splitlines():
            if line.startswith("| [") and "plugins/" in line:
                parts = [c.strip() for c in line.strip("|").split("|")]
                if len(parts) >= 4:
                    nm = re.match(r"\[([^\]]+)\]\(([^)]+)\)\s*[—-]\s*(.*)", parts[0])
                    plugin_id = nm.group(1) if nm else parts[0]
                    game_label = nm.group(3).strip() if nm else parts[0]
                    ps5_plugins.append({
                        "plugin": plugin_id,
                        "platform": "PS5",
                        "title": game_label,
                        "maturity": parts[1],
                        "view": parts[2],
                        "edit": parts[3],
                        "source": "JKamsker/PS5SaveGame-Toolkit",
                    })

    catalog = {
        "schemaVersion": 1,
        "generatedAt": today,
        "summary": {
            "ps4SavePatches": len(ps4_patches),
            "ps4Keystones": len(ps4_keystones),
            "ps4Decrypters": len(ps4_decrypters),
            "ps4ChecksumFixers": len(checksum_fixers),
            "ps5Plugins": len(ps5_plugins),
        },
        "sources": {
            "ps4SavePatches": "https://github.com/bucanero/apollo-patches",
            "saveDecrypters": "https://github.com/bucanero/save-decrypters",
            "ps5Plugins": "https://github.com/JKamsker/PS5SaveGame-Toolkit",
            "transferAndCrypto": "https://github.com/earthonion/GarlicTransfer",
            "garlicSavesApi": "https://garlicsaves.com/api/docs",
        },
        "ps5Plugins": ps5_plugins,
        "ps4Decrypters": ps4_decrypters,
        "ps4ChecksumFixers": checksum_fixers,
        "ps4SavePatches": ps4_patches,
    }
    (repo / "catalog").mkdir(parents=True, exist_ok=True)
    (repo / "catalog" / "compatibility.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    md = [
        "# SaveSmith — Compatibility Catalog",
        "",
        f"> Generated on **{today}** from upstream open-source repositories. All entries target **offline single-player games** only.",
        "",
        "## Summary",
        "",
        "| Category | Count | Upstream Source |",
        "| :--- | :---: | :--- |",
        f"| **PS5 Native Plugins** (decrypted saves) | {len(ps5_plugins)} | [`JKamsker/PS5SaveGame-Toolkit`](https://github.com/JKamsker/PS5SaveGame-Toolkit) |",
        f"| **PS4 Save Patches** (`.savepatch`, Quick Codes) | {len(ps4_patches)} | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |",
        f"| **PS4 Custom Keystones** | {len(ps4_keystones)} | [`bucanero/apollo-patches`](https://github.com/bucanero/apollo-patches) |",
        f"| **PS4 Inner Decrypters / Unpackers** | {len(ps4_decrypters)} | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |",
        f"| **PS4 Checksum Fixers** | {len(checksum_fixers)} | [`bucanero/save-decrypters`](https://github.com/bucanero/save-decrypters) |",
        "",
        "> [!NOTE]",
        "> **Container extraction & decryption** via [`GarlicTransfer`](https://github.com/earthonion/GarlicTransfer) + [GarlicSaves API](https://garlicsaves.com/api/docs) works for **most PS4 (`CUSAxxxxx`) and PS5 (`PPSAxxxxx`) titles** — even those not listed below. The tables below list titles that already have **known patches, decrypters, checksum fixers, or structured editor plugins**.",
        "",
        "## 1. PS5 Native Plugins (Experimental)",
        "",
        "Requires decrypting the PS5 container first via GarlicSaves. Always keep an untouched backup and test on a disposable save slot.",
        "",
        "| Plugin | Game / Format | Maturity | Supported Edits |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for pl in ps5_plugins:
        md.append(f"| `{pl['plugin']}` | {pl['title']} | {pl['maturity']} | {pl['edit']} |")

    md += ["", "## 2. PS4 Inner Decrypters & Checksum Fixers", "", "| Game | Tool | Type |", "| :--- | :--- | :--- |"]
    for d in ps4_decrypters:
        md.append(f"| {d['game']} | [`{d['tool']}`](https://github.com/bucanero/save-decrypters/tree/master/{d['path']}) | Decrypter / Unpacker |")
    for c in checksum_fixers:
        md.append(f"| {c['game']} | [`{c['tool']}`](https://github.com/bucanero/save-decrypters/tree/master/{c['path']}) | Checksum Fixer |")

    md += ["", f"## 3. PS4 `.savepatch` Catalog ({len(ps4_patches)} Title IDs)", "", "| Title ID | Game | Codes | Keystone | Status |", "| :--- | :--- | :---: | :---: | :--- |"]
    for p in ps4_patches:
        ks = "Yes" if p["hasKeystone"] else "—"
        st = "Untested" if p["untested"] else "Listed"
        safe_title = p["title"].replace("|", "/")
        md.append(f"| `{p['titleId']}` | {safe_title} | {p['cheatCount']} | {ks} | {st} |")

    (repo / "COMPATIBILITY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(catalog["summary"], indent=2))


if __name__ == "__main__":
    main()
