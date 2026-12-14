# Skills

这个仓库里可以装的 skill。

## github-radar

按你此刻的处境，从 295 个开源项目里找到最合适的几个，告诉你下一步做什么，需要的话直接 clone 到本地。

### 安装

把 `skills/github-radar` 复制到你用的 agent 的 skills 目录：

```bash
git clone https://github.com/iamazhi/github-trending-radar.git
cp -r github-trending-radar/skills/github-radar ~/.dsh/skills/        # DeepSeek Harness
# 或者
cp -r github-trending-radar/skills/github-radar ~/.claude/skills/     # Claude Code
# Cursor：放到项目里的 .cursor/skills/
```

### 用法

装好后直接用自然语言问它：

- 「我 token 老不够用，有什么开源项目能省」
- 「我的 AI 老是忘事」
- 「帮我找个替代 Photoshop 的」
- 「帮我 clone rtk-ai/rtk 到 ./repos」

也可以直接跑脚本：

```bash
cd skills/github-radar
python3 scripts/radar.py buckets
python3 scripts/radar.py find "省钱" --limit 5
python3 scripts/radar.py show rtk-ai/rtk
python3 scripts/radar.py clone rtk-ai/rtk --to ./repos
```

数据在 `skills/github-radar/data/repos.json`：295 个仓库、13 个方向、每个一句中文说明，按 star 倒序，快照 2026-12。
