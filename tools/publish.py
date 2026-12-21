"""Builds zips/<id>.zip and index.json from themes/<id>/.

Run from anywhere:  python tools/publish.py
Then commit and push. Talk Enjoy reads index.json when the user opens
Settings > Sounds > Sound theme, and downloads a theme when it is chosen.

A theme folder holds:
  theme.txt   name on the first line (required), description after it
  about.json  {"license": "...", "authors": [...], "source": "..."} (not in the ZIP)
  sounds      named after the event, e.g. focus.ogg, key_1.ogg

The ZIPs are built the same way each time (sorted, fixed dates), so a theme
whose files did not change keeps its sha256 and its version. A changed theme
gets version + 1, which the app offers as an update.
"""

import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "themes"
ZIPS = ROOT / "zips"
INDEX = ROOT / "index.json"
RAW = "https://raw.githubusercontent.com/TalkEnjoy/Talk-Enjoy-Sound-Themes/main/zips/"
AUDIO = {".ogg", ".wav", ".mp3", ".m4a", ".aac", ".flac", ".opus"}
ID_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789-")
MAX_FILE = 2 * 1024 * 1024
MAX_THEME = 30 * 1024 * 1024
DATE = (1980, 1, 1, 0, 0, 0)


def fail(message):
    sys.exit("publish: " + message)


def build_zip(folder, target):
    files = ["theme.txt"] + sorted(
        p.name for p in folder.iterdir() if p.is_file() and p.suffix.lower() in AUDIO
    )
    if len(files) == 1:
        fail(f"{folder.name}: no sounds")
    total = 0
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for name in files:
            data = (folder / name).read_bytes()
            if len(data) > MAX_FILE:
                fail(f"{folder.name}/{name}: over 2 MB")
            total += len(data)
            info = zipfile.ZipInfo(name, DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    if total > MAX_THEME:
        fail(f"{folder.name}: over 30 MB")


def main():
    old = {}
    if INDEX.exists():
        old = {t["id"]: t for t in json.loads(INDEX.read_text("utf-8"))["themes"]}
    ZIPS.mkdir(exist_ok=True)
    themes = []
    for folder in sorted(p for p in THEMES.iterdir() if p.is_dir()):
        tid = folder.name
        if not set(tid) <= ID_CHARS or tid in ("default",) or tid.startswith("user-"):
            fail(f"{tid}: ids are lower-case letters, digits and '-', not 'default' or 'user-...'")
        info = (folder / "theme.txt").read_text("utf-8-sig").strip().splitlines()
        if not info or not info[0].strip():
            fail(f"{tid}: theme.txt has no name")
        about_file = folder / "about.json"
        about = json.loads(about_file.read_text("utf-8")) if about_file.exists() else {}
        if not about.get("license"):
            fail(f"{tid}: about.json must give the license")
        target = ZIPS / f"{tid}.zip"
        build_zip(folder, target)
        data = target.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        prev = old.get(tid)
        version = 1 if prev is None else prev["version"] + (prev["sha256"] != sha)
        themes.append({
            "id": tid,
            "name": info[0].strip(),
            "description": "\n".join(info[1:]).strip(),
            "license": about["license"],
            "authors": about.get("authors", []),
            "source": about.get("source", ""),
            "version": version,
            "size": len(data),
            "sha256": sha,
            "url": RAW + target.name,
        })
        print(f"{tid}: version {version}, {len(data) // 1024} KB")
    for stale in ZIPS.glob("*.zip"):
        if stale.stem not in {t["id"] for t in themes}:
            stale.unlink()
            print(f"{stale.name}: removed")
    INDEX.write_text(json.dumps({"format": 1, "themes": themes}, indent=2, ensure_ascii=False) + "\n", "utf-8", newline="\n")


if __name__ == "__main__":
    main()
