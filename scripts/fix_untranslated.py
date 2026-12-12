#!/usr/bin/env python3
"""补译：把中文摘要里仍然是英文的条目，打包成少量请求一次性翻成中文。

为什么要这一步
--------------
Horizon 的 enrichment（写中文正文 + 「背景」「影响」）是逐条发请求的，碰上 Groq
免费层的 429 限流就会中途失败；失败条目会退回英文原摘要，页面于是出现
“双语 9/16”这种半翻状态（2026-12-10 那期日志为 Enriched 8/16）。

这一步在 Horizon 跑完、建页之前执行：只做“把英文摘要译成中文”这一件事，
把所有待译条目合并成一两个请求，token 消耗比逐条充实低一个数量级，
Gemini 免费额度（20 次/天）完全够用，Groq 作为兜底。

用法
----
    python scripts/fix_untranslated.py                # 自动找最新一期
    python scripts/fix_untranslated.py --date 2026-12-12
    python scripts/fix_untranslated.py --dry-run      # 只统计不翻译

原则：失败绝不阻断发布。任何异常都只打印警告并退出 0。
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request

POSTS = os.path.join("docs", "_posts")
CJK = re.compile(r"[\u4e00-\u9fff]")
GEMINI_MODEL = os.environ.get("TRANSLATE_GEMINI_MODEL", "gemini-3.8-flash")
GROQ_MODEL = os.environ.get("TRANSLATE_GROQ_MODEL", "openai/gpt-oss-20b")
BATCH = 6

SYSTEM = (
    "你是资深科技新闻译者。把给定的英文摘要译成简体中文，要求：\n"
    "1. 完整传达原意，不增不减，不要添加评论；\n"
    "2. 公司名、产品名、人名、协议名等专有名词保留英文原文；\n"
    "3. 输出一到三句连贯的中文，不要分点，不要加引号或前缀；\n"
    "4. 只输出 JSON，格式为 {\"rows\":[{\"i\":0,\"zh\":\"译文\"}]}，i 对应输入序号。"
)


def newest_post(day: str | None) -> str | None:
    if day:
        path = os.path.join(POSTS, f"{day}-summary-zh.md")
        return path if os.path.exists(path) else None
    files = sorted(glob.glob(os.path.join(POSTS, "*-summary-zh.md")))
    return files[-1] if files else None


def parse_items(text: str):
    """按 <a id="item-..."> 切块，返回 [(起, 止, 摘要段起, 摘要段止, 标题, 摘要)]。"""
    starts = [m.start() for m in re.finditer(r'^<a id="item-', text, re.M)]
    items = []
    for idx, s in enumerate(starts):
        e = starts[idx + 1] if idx + 1 < len(starts) else len(text)
        block = text[s:e]
        lines = block.split("\n")
        head_i = next((k for k, ln in enumerate(lines) if ln.startswith("### ")), None)
        if head_i is None:
            continue
        title = lines[head_i][4:].strip()
        para_i = next((k for k in range(head_i + 1, len(lines)) if lines[k].strip()), None)
        if para_i is None:
            continue
        # 摘要段可能跨多行（软换行），直到空行为止
        para_j = para_i
        while para_j + 1 < len(lines) and lines[para_j + 1].strip():
            para_j += 1
        summary = " ".join(ln.strip() for ln in lines[para_i:para_j + 1])
        if len(summary) < 20:          # 太短的多半是残留标点，跳过
            continue
        if CJK.search(summary):        # 已经是中文
            continue
        off = s
        items.append({
            "start": off, "end": e,
            "p_start": off + sum(len(ln) + 1 for ln in lines[:para_i]),
            "p_end": off + sum(len(ln) + 1 for ln in lines[:para_j + 1]) - 1,
            "title": title, "summary": summary,
        })
    return items


def _post_json(url: str, body: dict, headers: dict, timeout: int = 90) -> dict:
    data = json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def translate_gemini(rows: list[dict]) -> dict[int, str]:
    key = os.environ.get("GOOGLE_API_KEY", "").strip()
    if not key:
        raise RuntimeError("GOOGLE_API_KEY 未设置")
    payload = {
        "system_instruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": json.dumps(rows, ensure_ascii=False)}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"},
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    obj = _post_json(url, payload, {"X-goog-api-key": key})
    text = obj["candidates"][0]["content"]["parts"][0]["text"]
    return _parse_rows(text)


def translate_groq(rows: list[dict]) -> dict[int, str]:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key:
        raise RuntimeError("GROQ_API_KEY 未设置")
    payload = {
        "model": GROQ_MODEL,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": json.dumps(rows, ensure_ascii=False)},
        ],
    }
    obj = _post_json("https://api.groq.com/openai/v1/chat/completions", payload,
                     {"Authorization": f"Bearer {key}"})
    return _parse_rows(obj["choices"][0]["message"]["content"])


def _parse_rows(text: str) -> dict[int, str]:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-z]*\n?|\n?```$", "", text)
    obj = json.loads(text)
    out = {}
    for row in obj.get("rows", []):
        zh = (row.get("zh") or "").strip()
        if zh and CJK.search(zh):
            out[int(row["i"])] = zh
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="YYYY-MM-DD")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    path = newest_post(args.date)
    if not path:
        print("[skip] 找不到中文摘要文件")
        return 0
    text = open(path, encoding="utf-8").read()
    todo = parse_items(text)
    total = len(re.findall(r'^<a id="item-', text, re.M))
    print(f"[info] {os.path.basename(path)}：共 {total} 条，待译 {len(todo)} 条")
    if not todo or args.dry_run:
        return 0

    translated: dict[int, str] = {}
    for base in range(0, len(todo), BATCH):
        chunk = todo[base:base + BATCH]
        rows = [{"i": k, "title": it["title"], "text": it["summary"]} for k, it in enumerate(chunk)]
        for fn, name in ((translate_gemini, "gemini"), (translate_groq, "groq")):
            try:
                got = fn(rows)
                translated.update({base + k: v for k, v in got.items()})
                print(f"[ok] {name} 译出 {len(got)}/{len(chunk)} 条")
                break
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] {name} 失败：{type(exc).__name__}: {exc}")
        else:
            print("[warn] 本批全部失败，保留英文原文")

    if not translated:
        print("[warn] 一条都没译成，页面保持原样")
        return 0

    # 从后往前替换，避免偏移错位
    out = text
    for k in sorted(translated, reverse=True):
        it = todo[k]
        out = out[:it["p_start"]] + translated[k] + out[it["p_end"]:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"[done] 补译 {len(translated)} 条，写入 {os.path.basename(path)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] 补译步骤异常，跳过：{type(exc).__name__}: {exc}")
        sys.exit(0)