#!/usr/bin/env python3
"""清理 gh-pages 上过期的 APK，只保留最近 N 个版本。

为什么要做：站点总量 39.7MB，其中 30MB 是 12 个 APK（每个 2.5MB）。新闻正文
30 天才 1.09MB，所以空间真正吃紧的是安装包，而且二进制文件没法靠 git 压缩。
Pages 的发布上限约 1GB，按每版 2.5MB 算，几百版就会顶到天花板。

用法（在 Actions 里跑，需要 GITHUB_TOKEN 有 contents:write）：
    python scripts/prune_apks.py            # 保留最近 3 个
    python scripts/prune_apks.py --keep 5
    python scripts/prune_apks.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.request

BRANCH = "gh-pages"
DIR = "app"
KEEP_DEFAULT = 3
VER = re.compile(r"kikinews-(\d+)\.(\d+)\.(\d+)\.apk$", re.I)


def api(path: str, method: str = "GET", body: dict | None = None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    repo = os.environ.get("GITHUB_REPOSITORY", "dearwood777/KIKINEWS")
    url = f"https://api.github.com/repos/{repo}/{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    })
    if data:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode() or "{}")


def version_key(name: str):
    m = VER.search(name)
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep", type=int, default=KEEP_DEFAULT)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    files = api(f"contents/{DIR}?ref={BRANCH}")
    apks = [f for f in files if f["name"].lower().endswith(".apk")]
    apks.sort(key=lambda f: version_key(f["name"]), reverse=True)
    keep = apks[: args.keep]
    drop = apks[args.keep:]

    print(f"[info] 共 {len(apks)} 个 APK，保留 {len(keep)} 个，待删 {len(drop)} 个")
    for f in keep:
        print(f"  keep  {f['name']}  {round(f['size'] / 1024)}KB")
    for f in drop:
        print(f"  del   {f['name']}  {round(f['size'] / 1024)}KB")
        if args.dry_run:
            continue
        try:
            api(f"contents/{DIR}/{f['name']}", "DELETE", {
                "message": f"chore: 清理旧版 APK {f['name']}（保留最近 {args.keep} 个）",
                "sha": f["sha"],
                "branch": BRANCH,
            })
        except Exception as exc:  # noqa: BLE001
            print(f"  [warn] 删除失败 {f['name']}: {type(exc).__name__}: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())