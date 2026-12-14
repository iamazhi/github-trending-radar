---
name: github-radar
description: >-
  按用户此刻的处境，从 295 个 2026 年 GitHub 开源项目里找到最合适的几个，并告诉用户下一步该做什么；
  需要时直接把项目 clone 到本地。适用于「有没有能……的开源项目」「推荐个工具」「XX 的平替」
  「我想学……」「我的 AI 老是……」「帮我找项目 / 帮我克隆某个仓库」这类请求。
  数据是 2026-12 的清单快照，按 13 个「如果你想要……」分类，295 项全量收录。
---

# github-radar

一个可以**按处境找开源项目**的 skill。数据在 `data/repos.json`：295 个仓库、13 个方向、每个一句中文说明，按 star 倒序。

## 什么时候用

用户说这些的时候，直接用它，不要让用户自己去翻清单：

- 「有没有能……的开源项目」「推荐几个工具」「XX 的开源替代 / 平替」
- 「我想省钱 / 省 token」「我想让 AI 记住我的项目」「我想管很多 agent」「我想做视频」
- 「2026 年有什么好项目」「帮我找项目」「帮我 clone 某个仓库」

## 怎么用（三步，别超过）

1. **先听处境，再定方向。** 用户说「我的 Claude 老是忘事」，方向是 `memory`；说「token 太贵」是 `save-money`。拿不准就 `radar.py buckets` 看 13 句话，挑最贴近的一句。
2. **搜出来，按他的问题解释。** `radar.py find` 拿走候选，但不要原样贴表格——每次只讲 2–3 个，说清楚**它是什么、为什么适合他、下一步做什么**。
3. **该 clone 就 clone。** 用户说「帮我装」「给我下载」，直接 `radar.py clone`，然后读克隆下来的 README，给出真实的安装步骤。

## 命令

> 下面命令在 skill 目录下执行（把 `<skill>` 换成你安装它的实际路径）。

```bash
# 看 13 个方向
python3 scripts/radar.py buckets

# 按处境 / 关键词搜（支持自然语言）
python3 scripts/radar.py find "我的 AI 总是忘事"
python3 scripts/radar.py find "省钱" --limit 5
python3 scripts/radar.py find "token" --bucket craft --min-stars 10000

# 看单个项目
python3 scripts/radar.py show rtk-ai/rtk

# clone 到本地（默认 ./repos）
python3 scripts/radar.py clone rtk-ai/rtk --to ./repos
python3 scripts/radar.py clone --bucket memory --top 3 --to ./repos
python3 scripts/radar.py clone "token" --query --top 3 --dry-run

# 需要结构化数据时
python3 scripts/radar.py find "省钱" --json
```

> 脚本用标准库，Python 3.8+ 即可，不需要装依赖。

## 回答的格式

固定三段，别写成产品说明书：

```
**rtk-ai/rtk** ★ 9.0 万 · Rust
在常见开发命令上减少 60–90% 的 token 消耗，单文件零依赖。
适合你：你每天让 agent 跑 git/npm 命令，输出占了上下文。
下一步：python3 radar.py clone rtk-ai/rtk --to ./repos，然后看它的 README。
```

- 先说**是什么**（一句话，用 `desc`，不要夸）
- 再说**为什么适合他**（对着他的处境说，不是对着项目说）
- 最后**给一个动作**（clone / 打开链接 / 看一眼它解决什么）
- 有坑就直说（比如「只支持 macOS」「需要 React 19」「Beta 阶段」——以 README 为准）

## 硬规则

- **不编造** star、链接、功能。一切以 `data/repos.json` 和 clone 下来后的 README 为准。
- **不替用户装莫名其妙的脚本**。clone 之后先读 README，只给明确的前置条件和启动命令；遇到 `curl | sh`、需要 sudo 的，先停下来问。
- **一次最多 clone 10 个**（脚本本身也挡着），默认 3 个。
- 数据是 2026-12 快照。用户问「现在还是这个星数吗」，要说清楚这是快照，去 GitHub 看最新。
- 用户的问题不在 13 类里时，老实说「这个清单里没有收录」；不要硬凑。
- 只在用户明确要「装 / 下载 / 跑起来」时才 clone；只是问「有什么」就给建议，不要擅自动磁盘。

## 举例

**用户**：我的 Claude Code 每次都忘事，昨天说的话今天又不知道了。

**做法**：`find "AI 忘事"` → 命中 `memory` 方向 → 讲三个：`claude-mem`（记会话）、`graphify`（建图谱）、`book-to-skill`（吃资料），各一句为什么，最后问他「要我把哪个 clone 下来」。

**用户**：帮我找一个能替代 Photoshop 的。

**做法**：`find "替代 photoshop"` → 命中 `replace` 方向 → 讲 `photocraft` / `lightcraft`，说明是 Rust 重写、非破坏性编辑，再给 clone 命令。

**用户**：我 token 老不够用。

**做法**：`find "token 不够"` → `save-money` → 先 `rtk`（压缩命令输出）、再 `headroom`（压缩任意输入）、再 `OmniRoute`（拼免费额度），并给一个顺序建议。
