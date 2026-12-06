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
HEADER = """# TVBox 合集 — 最新版

一个 Release 里有六个壳：⬜ 白盒子、⬛ 黑盒子、黑盒子手机版、🟦 彩盒子（OK 影视）、白盒子手机版、kertou 手机版。
只更新了哪个壳，就只换那个壳的包和说明，其他壳不动，不重编。都是空壳，自己填点播源、直播源就能用。

| 壳 | 源码 | 手机版 / 电视版 | 最低安卓 |
| --- | --- | --- | --- |
| ⬜ 白盒子 | q215613905/TVBoxOS | 不分手机/电视版，只有一个电视界面 | Android 4.4+ |
| ⬛ 黑盒子 | takagen99/Box | 不分手机/电视版，只有一个电视界面 | Android 5.0+ |
| 黑盒子手机版 | djbadboy-56959566-qq-com/Box-Mobile | 只有竖屏手机版（黑盒子竖屏移植） | Android 5.0+ |
| 🟦 彩盒子（OK 影视） | okcaptain/TV（release 分支，OK 哥在老 FongMi 基础上接着做，2.5.8） | 分 mobile 手机版 / leanback 电视版，还分 java/python、x86/arm64/armeabi | Android 5.0+ |
| 白盒子手机版 | liukiss/TVBoxOS-MultiwarehouseToMobile | 只有竖屏手机版 | Android 5.0+ |
| kertou 手机版 | kertou/TVBox-mobile | 只有竖屏手机版，只 64 位 | Android 7.0+ |

白盒子、黑盒子、黑盒子手机版、彩盒子、kertou 手机版包名各不相同，可以同时安装；白盒子手机版与白盒子 TV 版包名相同，不能同时装；彩盒子的 mobile 和 leanback 包名相同，也不能同时装，装一个会覆盖另一个。

### 哪个机型装哪个

电视/盒子：Android 4.4 老设备只能白盒子；Android 5~6 按 32/64 位选白盒子 java32/java64、黑盒子 armeabi/arm64-generic-java 或彩盒子 leanback-java-armeabi_v7a/arm64_v8a；Android 7+ 新电视首选彩盒子 leanback-java-arm64_v8a；海信电视用黑盒子 hisense 版。手机/平板：Android 7+ 64 位首选彩盒子 mobile-java-arm64_v8a，备选黑盒子手机版 arm64-generic-java、kertou 手机版、白盒子手机版 java64；Android 5~6 用白盒子手机版 java32/java64、黑盒子手机版或彩盒子 mobile-java-armeabi_v7a/arm64_v8a；Android 4.4 只能白盒子 TV 版通用包。java 版跑 jar 爬虫，默认装 java；只有源明确要 `.py` 时才换同架构的 python 版。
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
    status, rel = gh_api(args.repo, f"releases/tags/{args.tag}")
    created = False
    if status == 404:
        run(["gh", "release", "create", args.tag, "--title", "最新合集",
             "--notes-file", args.body_out, "--repo", args.repo])
        created = True
    for info in updated.values():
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
