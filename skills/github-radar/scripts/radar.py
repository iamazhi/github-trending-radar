#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""github-radar — 按「你现在想解决什么」找开源项目，并能直接 clone。

用法：
  python3 radar.py buckets
  python3 radar.py find "我的 AI 老是忘事"            # 自然语言也能搜
  python3 radar.py find "省钱" --limit 5 --json
  python3 radar.py show rtk-ai/rtk
  python3 radar.py clone rtk-ai/rtk --to ./repos
  python3 radar.py clone --bucket memory --top 3 --to ./repos --dry-run
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "repos.json"


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def norm(s):
    return (s or "").lower()


def cjk_bigrams(s):
    s = re.sub(r"[^\u4e00-\u9fff]", "", s or "")
    return {s[i:i + 2] for i in range(len(s) - 1)} if len(s) > 1 else set()


STOP = {"ai", "a", "an", "the", "to", "of", "for", "and", "or", "is", "it",
        "帮我", "有没有", "推荐", "推荐个", "想", "想要", "一下", "可以", "一个", "这个", "那个",
        "能", "怎么", "什么", "我", "你", "我的", "你的", "的", "是", "有", "和", "吗", "吧", "了",
        "总是", "老是", "一个", "东西", "项目", "工具"}


def clean_query(q, buckets):
    """去掉意图词和口头词，剩下的才是真正要找的东西。"""
    q = norm(q)
    for b in buckets:
        for kw in b.get("intent") or []:
            if kw:
                q = q.replace(kw.lower(), " ")
    return q


def text_score(q, repo):
    """纯文本匹配分（名称 / 说明 / 标签 / CJK 双字）。"""
    q = norm(q).strip()
    if not q:
        return 0.0
    name = norm(repo["name"])
    desc = norm(repo["desc"])
    tags = " ".join(repo.get("tags") or []).lower()
    qwords = [w for w in re.split(r"[\s,，。；;、]+", q) if w]
    s = 0.0
    if len(q) >= 2 and q not in STOP and q in name:
        s += 30
    if len(q) >= 2 and q not in STOP and q in desc:
        s += 16
    for w in qwords:
        if len(w) < 2 or w in STOP:
            continue
        w2 = w[:5] if len(w) >= 5 else w
        if w in name or (len(w) >= 5 and w2 in name):
            s += 14
        if w in desc or (len(w) >= 5 and w2 in desc):
            s += 8
        if w in tags:
            s += 5
    bg = cjk_bigrams(q)
    if bg:
        s += 3 * sum(1 for g in bg if g in desc)
    return s


def intent_buckets(q, buckets):
    """用户的话命中了哪些方向。"""
    q = norm(q)
    hit = set()
    for b in buckets:
        for kw in b.get("intent") or []:
            if kw and kw.lower() in q:
                hit.add(b["slug"])
                break
    return hit


def rank(data, q):
    """命中方向就优先在该方向里按热度排；否则退回文本搜索。"""
    buckets = data["buckets"]
    repos = data["repos"]
    hit = intent_buckets(q, buckets)
    qt = clean_query(q, buckets)
    if hit:
        pool = [r for r in repos if r["bucket"] in hit]
        scored = [(text_score(qt, r), r) for r in pool]
    else:
        scored = [(text_score(qt, r), r) for r in repos]
        scored = [(s, r) for s, r in scored if s > 0]
    if hit:
        picks = {}
        for b in buckets:
            if b["slug"] in hit:
                for i, n in enumerate(b.get("picks") or []):
                    picks.setdefault(n, i)
        hits = [x for x in scored if x[0] > 0]
        if hits:
            hits.sort(key=lambda x: (-x[0], -(x[1]["stars"] or 0)))
            scored = hits
        else:
            scored.sort(key=lambda x: (picks.get(x[1]["name"], 99), -(x[1]["stars"] or 0)))
    else:
        scored.sort(key=lambda x: (-x[0], -(x[1]["stars"] or 0)))
    return [r for _, r in scored], hit


def cmd_buckets(data, args):
    buckets = data["buckets"]
    if args.json:
        print(json.dumps(buckets, ensure_ascii=False, indent=1))
        return
    print(f"{data['meta']['count']} 个项目，{len(buckets)} 个方向（快照 {data['meta']['snapshot']}）\n")
    for i, b in enumerate(buckets, 1):
        print(f"{i:02d} {b['label']:<6} {b['question']}  · {b['count']} 个")
        print(f"   {b['summary']}")


def pick(data, args):
    repos = data["repos"]
    if getattr(args, "bucket", None):
        repos = [r for r in repos if r["bucket"] == args.bucket]
    if getattr(args, "min_stars", None):
        repos = [r for r in repos if r["stars"] >= args.min_stars]
    if getattr(args, "lang", None):
        repos = [r for r in repos if (r["lang"] or "").lower() == args.lang.lower()]
    q = getattr(args, "query", None)
    if q:
        ranked, _ = rank(data, q)
        keep = {id(r) for r in repos}
        repos = [r for r in ranked if id(r) in keep] or ranked
    else:
        if getattr(args, "bucket", None):
            b = next((x for x in data["buckets"] if x["slug"] == args.bucket), None)
            picks = {n: i for i, n in enumerate((b or {}).get("picks") or [])}
            repos.sort(key=lambda r: (picks.get(r["name"], 99), -(r["stars"] or 0)))
        else:
            repos.sort(key=lambda r: -(r["stars"] or 0))
    return repos


def cmd_find(data, args):
    repos = pick(data, args)
    if args.json:
        print(json.dumps(repos[:args.limit], ensure_ascii=False, indent=1))
        return
    if not repos:
        print("没找到。试试换个说法，或者 `radar.py buckets` 看 13 个方向。")
        sys.exit(1)
    bmap = {b["slug"]: b for b in data["buckets"]}
    for i, r in enumerate(repos[:args.limit], 1):
        b = bmap.get(r["bucket"], {})
        print(f"{i:02d} {r['name']}  ★ {r['stars']:,}  {r['lang'] or '-'}  · {b.get('label', r['bucket'])}")
        print(f"   {r['desc'][:160]}")
        print(f"   https://github.com/{r['name']}   创建 {r['created']}")
        print()
    print(f"共 {len(repos)} 个命中，显示前 {min(args.limit, len(repos))} 个。")


def cmd_show(data, args):
    r = next((x for x in data["repos"] if x["name"].lower() == args.name.lower()), None)
    if not r:
        print(f"目录里没有 {args.name}。用 `radar.py find \"关键词\"` 先搜一下。")
        sys.exit(1)
    b = next((x for x in data["buckets"] if x["slug"] == r["bucket"]), {})
    print(f"{r['name']}")
    print(f"  ★ {r['stars']:,}  ·  {r['lang'] or '未标注'}  ·  创建 {r['created']}")
    print(f"  分类：{b.get('question', r['bucket'])}")
    print(f"  一句话：{r['desc']}")
    if r.get("tags"):
        print(f"  标签：{', '.join(r['tags'])}")
    if r.get("themes"):
        print(f"  原主题：{' / '.join(r['themes'])}")
    print(f"  仓库：https://github.com/{r['name']}")
    print()
    print("下一步：")
    print(f"  1) clone 下来看它自己的 README：python3 radar.py clone {r['name']} --to ./repos")
    print("  2) 看完 README 再决定装不装；不要跳过它写的依赖和前置条件。")


def do_clone(repo, to_dir, dry=False):
    name = repo["name"].split("/")[-1]
    target = Path(to_dir).expanduser().resolve() / name
    url = f"https://github.com/{repo['name']}.git"
    cmd = ["git", "clone", "--depth", "1", url, str(target)]
    if dry:
        print(" ".join(cmd))
        return True
    if target.exists():
        print(f"已存在，跳过：{target}")
        return True
    target.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"clone 失败：{repo['name']}\n{p.stderr.strip()[:300]}")
        return False
    print(f"已 clone：{target}")
    print(f"下一步：读 {target / 'README.md'}，按它的安装方式来做。")
    return True


def cmd_clone(data, args):
    targets = []
    if args.name:
        for n in args.name:
            r = next((x for x in data["repos"] if x["name"].lower() == n.lower()), None)
            if not r:
                print(f"不在目录里，跳过：{n}")
            else:
                targets.append(r)
    elif args.query:
        targets = pick(data, argparse.Namespace(query=args.query, bucket=args.bucket,
                                                min_stars=args.min_stars, lang=None))[:args.top]
    elif args.bucket:
        targets = pick(data, argparse.Namespace(query=None, bucket=args.bucket,
                                                min_stars=args.min_stars, lang=None))[:args.top]
    if not targets:
        print("没有可 clone 的目标。给出仓库名，或用 --query/--bucket + --top。")
        sys.exit(1)
    # 上限保护，避免一次拖太多
    if len(targets) > 10:
        print(f"一次最多 clone 10 个，已截断（你要的是 {len(targets)} 个）。")
        targets = targets[:10]
    ok = 0
    for r in targets:
        if do_clone(r, args.to, args.dry_run):
            ok += 1
    print(f"\n完成 {ok}/{len(targets)}。目录：{Path(args.to).expanduser().resolve()}")


def main():
    ap = argparse.ArgumentParser(description="github-radar — 按处境找开源项目")
    sub = ap.add_subparsers(dest="cmd")

    p = sub.add_parser("buckets", help="列出 13 个方向")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("find", help="搜索项目（支持自然语言）")
    p.add_argument("query", nargs="?", default=None)
    p.add_argument("--bucket", help="限定方向 slug")
    p.add_argument("--min-stars", type=int, default=0)
    p.add_argument("--lang")
    p.add_argument("--limit", type=int, default=8)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("show", help="看单个项目详情")
    p.add_argument("name")

    p = sub.add_parser("clone", help="把项目 clone 到本地")
    p.add_argument("name", nargs="*")
    p.add_argument("--query")
    p.add_argument("--bucket")
    p.add_argument("--min-stars", type=int, default=0)
    p.add_argument("--top", type=int, default=3)
    p.add_argument("--to", default="./repos")
    p.add_argument("--dry-run", action="store_true")

    args = ap.parse_args()
    if not args.cmd:
        ap.print_help()
        return
    data = load()
    {"buckets": cmd_buckets, "find": cmd_find, "show": cmd_show, "clone": cmd_clone}[args.cmd](data, args)


if __name__ == "__main__":
    main()
