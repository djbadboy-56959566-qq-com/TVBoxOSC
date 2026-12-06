#!/usr/bin/env python3
"""Merge per-shell release notes into one evergreen `latest` release.

One Release (tag `latest`) holds all six shells: white / black / box-mobile / OK / white-mobile / kertou.
Only a shell whose upstream moved is rebuilt; this script only replaces
that shell's section (between <!-- BEGIN <key> --> markers) and only
re-uploads that shell's APKs (--clobber). Other shells' sections and
assets are left untouched, and no other shell is recompiled.

Usage (in the publish job):
  python3 .github/scripts/merge_release_body.py \
      --artifacts artifacts --repo owner/repo --body-out combined.md
  # --dry-run: only write combined.md and update README.md, no gh calls.

Artifacts layout: artifacts/<user>-<repo>/*-Release.log + *.apk
Release.log first line is "## <shell> — <tag>", and it contains a
"Commit: <40-hex>" line used to update README.md.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ORDER = ["white", "black", "box-mobile", "ok", "white-mobile", "kertou"]
USER_TO_KEY = {
    "q215613905": "white",
    "takagen99": "black",
    "djbadboy-56959566-qq-com": "box-mobile",
    "okcaptain": "ok",
    "liukiss": "white-mobile",
    "kertou": "kertou",
}
HEADER = """# TVBox 合集

6 个壳，都是空壳，自己填点播源、直播源。

**电视 / 盒子装哪个：**
- 新电视 Android 7+：okcaptain-tv-pad-java-64
- Android 5~6：takagen99-tv-pad-java-64/32，或 q215613905-tv-pad-java-64/32
- Android 4.4 老设备：q215613905-tv-pad-java-32-64（通用包）
- 海信电视：takagen99-tv-pad-java-64-hisense

**手机 / 平板装哪个：**
- 新手机 Android 7+：okcaptain-Mobile-java-64，或 takagen99-Mobile-java-64
- Android 5~6：q215613905-Mobile-java-64/32，或 takagen99-Mobile-java-64/32
- Android 4.4：只能 q215613905-tv-pad-java-32-64（电视界面）

java 默认；源要 .py 才换 python。白/黑/黑手机/彩/kertou 可同时装；白手机版与白 TV 版、彩盒子 mobile 与 leanback 各只能装一个。Source code 那两个不用下。
"""


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def gh_api(repo, path):
    """GET via gh; return (status, parsed json or None)."""
    try:
        r = run(["gh", "api", f"repos/{repo}/{path}"])
        return 200, json.loads(r.stdout or "{}")
    except subprocess.CalledProcessError as e:
        if "404" in (e.stderr or ""):
            return 404, None
        raise


def extract_sections(body):
    sections = {}
    for key in ORDER:
        m = re.search(
            rf"<!-- BEGIN {key} -->\n(.*?)\n<!-- END {key} -->",
            body or "", re.S)
        if m:
            sections[key] = m.group(1).strip()
    return sections


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--artifacts", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--body-out", required=True)
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--tag", default="latest")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    artifacts = Path(args.artifacts)
    updated = {}  # key -> {"log": Path, "commit": str, "apks": [Path]}
    for log in sorted(artifacts.rglob("*-Release.log")):
        user = log.name.rsplit("-Release.log", 1)[0]
        key = USER_TO_KEY.get(user)
        if not key:
            continue
        text = log.read_text(encoding="utf-8")
        m = re.search(r"Commit：\s*([0-9a-f]{40})", text)
        commit = m.group(1) if m else ""
        apks = sorted(log.parent.glob("*.apk"))
        updated[key] = {"log": log, "text": text.strip(),
                        "commit": commit, "apks": apks}
    if not updated:
        print("no shell updated in this run, nothing to publish")
        Path(args.body_out).write_text("", encoding="utf-8")
        return 0

    # Current combined body.
    if args.dry_run:
        cur = Path("current_body.md")
        body = cur.read_text(encoding="utf-8") if cur.exists() else ""
    else:
        status, rel = gh_api(args.repo, f"releases/tags/{args.tag}")
        body = rel.get("body", "") if status == 200 and rel else ""
    sections = extract_sections(body)
    for key, info in updated.items():
        sections[key] = info["text"]

    parts = [HEADER.rstrip()]
    for key in ORDER:
        if key in sections:
            parts.append(f"<!-- BEGIN {key} -->\n{sections[key]}\n<!-- END {key} -->")
    combined = "\n\n".join(parts) + "\n"
    Path(args.body_out).write_text(combined, encoding="utf-8")

    # README: update the Updated: hash for each updated shell.
    readme = Path(args.readme)
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        for key, info in updated.items():
            if not info["commit"]:
                continue
            user = next(u for u, k in USER_TO_KEY.items() if k == key)
            # README line: - [user/Repo](...) (Updated: <sha>)
            text, n = re.subn(
                rf"({re.escape(user)}/[^\s\)]+.*?Updated: )[0-9a-f]{{40}}",
                rf"\g<1>{info['commit']}", text, count=1)
            print(f"README {user}: updated={n}")
        readme.write_text(text, encoding="utf-8")

    if args.dry_run:
        print(f"dry-run: combined body -> {args.body_out}")
        return 0

    # Upload only the updated shells' APKs, replacing same-name assets.
    # Order follows ORDER (white -> black -> box-mobile -> ok ->
    # white-mobile -> kertou) so the download list reads top to bottom
    # in the same order as the intro guide.
    status, rel = gh_api(args.repo, f"releases/tags/{args.tag}")
    created = False
    if status == 404:
        run(["gh", "release", "create", args.tag, "--title", "最新合集",
             "--notes-file", args.body_out, "--repo", args.repo])
        created = True
    for key in ORDER:
        info = updated.get(key)
        if not info:
            continue
        for apk in info["apks"]:
            run(["gh", "release", "upload", args.tag, str(apk),
                 "--clobber", "--repo", args.repo])
            print(f"uploaded {apk.name}")
    if not created:
        run(["gh", "release", "edit", args.tag, "--notes-file",
             args.body_out, "--repo", args.repo])
    print(f"published to tag {args.tag}: {', '.join(sorted(updated))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
