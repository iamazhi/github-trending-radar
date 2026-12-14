# 2026 年所有 GitHub 最火项目，我都分类整理好了

![2026 年 GitHub 开源项目分类整理](./images/2026/00-cover.jpg)

> 一共 295 个项目，挣钱的、省钱的、好玩的、学习的、免费软件、自媒体、多agent、安全的。应有尽有。
>
> 数据快照：2026 年 12 月 · 按 star 倒序 · 每个项目一句中文说明

**自带 skill：`github-radar`** —— 说一句话（比如「我 token 老不够用」），它就从这 295 个项目里挑出最合适的几个，告诉你下一步做什么，需要的话直接 clone 到本地。装法见下方「这份清单可以直接当 skill 用」。

## 2026 年最火的 10 个项目

> 2026 年新建、按 star 排。想看全库历史总榜的话，前三是 build-your-own-x（56.9 万）、awesome（55.2 万）、public-apis（50.5 万）。

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [morluto/rea](https://github.com/morluto/rea) | 49.8 万 | 用智能体逆向分析任何东西，从应用行为一直到原生二进制文件 |
| 02 | [mattpocock/skills](https://github.com/mattpocock/skills) | 34.6 万 | 给真正的工程师的技能。直接来自我的 .agents 目录 |
| 03 | [affaan-m/ECC](https://github.com/affaan-m/ECC) | 32.2 万 | 智能体框架性能优化系统。为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全以及研究优先的开发方式 |
| 04 | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 29.4 万 | DeepSeek Harness：一切都是插件 |
| 05 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 24.1 万 | 一个用于改善 Claude Code 行为的 CLAUDE.md 文件，源自 Andrej Karpathy 对 LLM 编程陷阱的观察 |
| 06 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 21.1 万 | 让你的 AI 智能体像屋里最懒的资深开发者那样思考。最好的代码是你从未写过的代码 |
| 07 | [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 19.5 万 | 一个由 agent 管理的博物馆展品，使用 Rust 与 Gajae-Code / LazyCodex 构建 |
| 08 | [stablyai/orca](https://github.com/stablyai/orca) | 17.8 万 | Orca 让你用自己的订阅（例如 Claude Code、Grok、Agy、Codex）运行一群 bot。支持桌面端、移动端和远程运行时 |
| 09 | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 16.0 万 | 将任何代码库及其文档、SQL schema、配置和 PDF 转换为可查询的知识图谱。适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify skill：本地确定性 AST 解析，每条边都有解释，无需向量存储 |
| 10 | [garrytan/gstack](https://github.com/garrytan/gstack) | 14.4 万 | 交付可信任的 agent 编写代码：审查、QA、破坏性命令防护，以及自带证据的 PR，适用于 Claude Code 和其他编程 agent |

---

## 为什么这么分

上个月我把这一年存下来的项目重新过了一遍，295 个。

起因很简单：我找不到东西了。收藏夹里躺着四百多个链接，真要用的那天，搜也搜不出来。因为我当初是按「这是什么」存的——AI 工具一栏、开发工具一栏、学习资料一栏。存的时候觉得挺清楚，用的时候全废。

我真正想问的是另一句话：**我现在卡住了，谁能帮我**。

不是「有哪些 AI 工具」。

所以换了个存法：295 个归成 13 句，每一句都是我自己会在心里默念的那种话。下面是这 13 句，和它们各自收着的项目——**一个不漏，都有名字，你可以直接搜**。

## 这份清单可以直接当 skill 用

如果你不想一个一个翻，仓库里带了个 skill：**github-radar**。

装好之后，你在 Claude Code、Codex 或 DSH 里说「我 token 老不够用」「我的 AI 老是忘事」「帮我找个替代 Photoshop 的」，它会自己搜出最合适的几个，告诉你先做什么，需要的话直接 clone 下来。

装法：

```bash
git clone https://github.com/iamazhi/github-trending-radar.git
cp -r github-trending-radar/skills/github-radar ~/.dsh/skills/   # Claude Code 用 ~/.claude/skills/，Cursor 放到 .cursor/skills/
```

它查的就是上面这份 295 项的清单，按 13 句话分好，每个方向有三个「先装这个」的推荐。命令就三条：

```bash
python3 scripts/radar.py find "我的 AI 总是忘事"
python3 scripts/radar.py show rtk-ai/rtk
python3 scripts/radar.py clone rtk-ai/rtk --to ./repos
```

返回的也是三样：项目是什么、为什么适合你、下一步做什么。详情见 [`skills/README.md`](./skills/README.md)。

## 目录

| # | 这一句 | 项目数 |
| ---: | --- | ---: |
| 01 | 如果你想要少花点钱，用上一样的 AI | 12 |
| 02 | 如果你想要让模型跑在自己的电脑上 | 16 |
| 03 | 如果你想要让 AI 记住你的项目和资料 | 20 |
| 04 | 如果你想要让 AI 写的东西能直接交出去 | 39 |
| 05 | 如果你想要让一群 AI 同时替你干活 | 36 |
| 06 | 如果你想要让 AI 替你操作软件和网页 | 19 |
| 07 | 如果你想要一次做出一整批内容 | 26 |
| 08 | 如果你想要让 AI 顶上你不懂的那一行 | 17 |
| 09 | 如果你想要多一点收入 | 11 |
| 10 | 如果你想要换掉那个每月扣钱的软件 | 34 |
| 11 | 如果你想要自己造一个东西 | 15 |
| 12 | 如果你想要从零学明白一件事 | 27 |
| 13 | 如果你想要折腾点好玩的 | 23 |

---

## 01 · 如果你想要少花点钱，用上一样的 AI

![省钱](./images/2026/01-save-money.jpg)

*把额度、token、单价三件事分开治*

月初那几天最难受。订阅的额度跑完了，重置还没到，手上活又没干完，你开始翻免费额度、找便宜的镜像站、研究怎么让模型少说两句废话。

这个毛病我治了大半年。试下来省钱分三层：**把话说短**（`rtk` 把命令输出重编码，官方说省 60%–90% token）、**把输出压掉**（`headroom` 在进上下文之前压任意数据，JSON 省 60%–95%）、**把额度拼起来**（`OmniRoute` 一个地址接 375 家服务商，会自动换人，某家限流下一家顶上）。

**完整清单（12 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 12.6 万 | 能用少量 token 解决的事，何必用大量 token。面向编程 agent 的 Skill + 本地代理：更简短的答案、更小的工具输出，且所有原文均可恢复 |
| 02 | [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | 9.4 万 | 编码不停歇。免费 MIT AI 网关：一个端点，375 家提供商（150+ 免费），1,400+ 模型 Kimi、Claude、GPT、Gemini、GLM、DeepSeek、MiniMax。支持 Claude Code、Codex、Cursor、OpenCode、Cline 和 Copilot。配额感知的自动回退，RTK+Caveman 压缩节省 15-95% token，MCP/A2A，桌面端/PWA。由 900+ 贡献者构建 |
| 03 | [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | 9.0 万 | 在常见开发命令上减少 60-90% LLM token 消耗的 CLI 代理。单个 Rust 二进制文件，零依赖 |
| 04 | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | 8.2 万 | 在工具输出、日志、文件和 RAG 分块到达 LLM 之前进行压缩。编码智能体减少 20% token，JSON 减少 60-95% token，答案不变。提供库、代理和 MCP server |
| 05 | [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code) | 7.9 万 | 在终端、应用、IDE 或手机上免费使用 Claude Code、Codex、Antigravity、VSCode、Pi 和 OpenCode（另有 6 个 harness），享 13 亿+ 免费 token；现在还可通过浏览器原生会话在浏览器中使用，支持多 harness + 多模型，类似 OpenClaw（支持语音，且符合 ToS） |
| 06 | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | 6.5 万 | 每月 101 亿 tokens。87 个免费 LLM 提供商。1,313 个免费模型端点。全部统一在一个 /v1 端点之后，并支持任意自定义的 OpenAI 兼容端点。智能路由、自动故障转移、密钥加密。仅供个人实验使用 |
| 07 | [yetone/magpie](https://github.com/yetone/magpie) | 4.8 万 | 汇集你付费的所有套餐 |
| 08 | [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) | 4.3 万 | 最快、最省钱、最高效的开源 agent harness。在一台 10 美元的 VPS 上运行 500 多个 agent |
| 09 | [mksglu/context-mode](https://github.com/mksglu/context-mode) | 3.9 万 | 把工具输出挡在上下文外，存本地按需查 |
| 10 | [decolua/9router](https://github.com/decolua/9router) | 3.3 万 | 无限免费 AI 编程。通过 40+ 提供商将 Claude Code、Codex、Cursor、Cline、Copilot、Antigravity 连接到免费的 Claude/GPT/Gemini。自动回退，RTK 节省 40% token，永不触及限制 |
| 11 | [miuuyy/codex-chatgpt-web](https://github.com/miuuyy/codex-chatgpt-web) | 1.6 万 | 将 ChatGPT Web（含 Pro）作为 Codex 中的原生模型使用 |
| 12 | [weave-os/router](https://github.com/weave-os/router) | 6384 | 50 毫秒内把请求路由到对的模型 |

> 省钱最容易变成用时间换钱。先装压缩，再上路由，最后才谈换模型。

---

## 02 · 如果你想要让模型跑在自己的电脑上

![本地算力](./images/2026/02-local.jpg)

*显存调度、量化、显卡解锁*

上面那条路的尽头是别人的服务器，这条反过来。

我一开始的想法很土：本地跑不要钱。后来发现不是，电费、显卡、折腾的时间算下来不一定便宜。真正让我留下来的是另一点——数据不出门，也不用等重置。

必装的就三个：`llama.cpp` 是所有本地工具的上游，也是量化格式的事实标准；`omlx` 解决 Mac 上「模型加载完内存就被钉死、第二个请求只能排队」，做的是真并发；`gpu-unlock` 不跑模型，它把 NVIDIA 消费卡被砍掉的那一半张量吞吐要回来，官方说最高两倍。

**完整清单（16 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 13.8 万 | 本地跑大模型的底层引擎，很多工具的上游 |
| 02 | [karpathy/autoresearch](https://github.com/karpathy/autoresearch) | 10.2 万 | 让 AI agent 在单 GPU 上自动运行 nanochat 训练研究 |
| 03 | [unslothai/unsloth](https://github.com/unslothai/unsloth) | 8.4 万 | 本地跑模型和微调的界面，支持 GGUF、MLX |
| 04 | [Niko1221/Strata](https://github.com/Niko1221/Strata) | 6.2 万 | 在任意消费级硬件上运行 Qwen3.8-Flash-Next：Windows / Linux 一键安装。Strata 推理引擎，在 localhost 提供 OpenAI/Anthropic API，可选图像输入 |
| 05 | [JustVugg/colibri](https://github.com/JustVugg/colibri) | 5.6 万 | 面向前沿 MoE 模型的分层推理引擎：热专家放在 GPU（CUDA、Vulkan），温专家放在内存，冷专家从 NVMe 流式读取。用 C 编写，运行在你已有的硬件上 |
| 06 | [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) | 4.0 万 | 一条命令告诉你哪些模型能在你机器上跑 |
| 07 | [NandhaKishorM/laya](https://github.com/NandhaKishorM/laya) | 3.6 万 | 非自回归 System 1 决策引擎。单次前向传播即可对任意文本做出类型化的选择、打分和是/否决策，支持 100+ 种语言，并配有按请求选择正确检查点的路由器 |
| 08 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | 2.8 万 | DeepInfer：面向 DeepSeek 模型的高性能、大规模推理框架 |
| 09 | [jundot/omlx](https://github.com/jundot/omlx) | 2.6 万 | Apple Silicon 推理服务，支持并发和 SSD 缓存 |
| 10 | [antirez/ds4](https://github.com/antirez/ds4) | 2.5 万 | 面向 Metal、CUDA 和 ROCm 的 DeepSeek 4 Flash 与 PRO 本地推理引擎 |
| 11 | [Zagitta/gpu-unlock](https://github.com/Zagitta/gpu-unlock) | 2.4 万 | 你的 GeForce 以半速运行 AI。这个项目为 20/30/40 系列显卡解决此问题。FP16 / BF16 / TF32 张量吞吐最高提升 2 倍 |
| 12 | [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | 1.9 万 | 把模型摊到 GPU、内存、SSD 三级 |
| 13 | [FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) | 1.8 万 | FreeToken 将数据中心级模型服务带到你的桌面。在本地快速高效地运行超大模型 |
| 14 | [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 1.4 万 | OpenVINO™ 是一个用于优化和部署 AI 推理的开源工具包 |
| 15 | [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored) | 8475 | 桌面端本地 AI 一体机 |
| 16 | [jesdga95/basalt](https://github.com/jesdga95/basalt) | 6737 | 针对 NVIDIA Blackwell 优化的本地引擎 |

> 本地推理已经不是「能不能跑」，而是「三级存储怎么用」。买卡之前先跑 llmfit。

---

## 03 · 如果你想要让 AI 记住你的项目和资料

![记忆](./images/2026/03-memory.jpg)

*记会话、建图谱、把资料变成它能吃的样子*

你花二十分钟跟它讲架构：这个服务干什么的、那张表为什么不能动、上次为什么把 Redis 换了。它听懂了，改得也对。第二天开新会话，它又是个新人。

你甚至开始怀疑它是不是故意的。

三种治法。**记会话**用 `claude-mem`，把它自己干过什么压成摘要注入下一次；**懂结构**用 `graphify`，把代码库、文档、SQL、PDF 变成能查的图谱，一次查询顶它读五个文件；**吃资料**用 `book-to-skill`，一本书按章拆成技能，问第 7 章只加载第 7 章，比整本 dump 少用 24–51 倍 token。

**完整清单（20 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 22.0 万 | 让你的智能体更聪明的知识基础设施。通过一个 API 搜索、抓取并访问 550+ 数据提供商 |
| 02 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 20.1 万 | 用于将文件和办公文档转换为 Markdown 的 Python 工具 |
| 03 | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 16.0 万 | 将任何代码库及其文档、SQL schema、配置和 PDF 转换为可查询的知识图谱。适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify skill：本地确定性 AST 解析，每条边都有解释，无需向量存储 |
| 04 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 12.3 万 | 为每个 agent 提供跨会话的持久上下文 |
| 05 | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 9.6 万 | 能教人的图胜过好看的图。把任何代码变成可探索、可搜索、可提问的交互式知识图谱。支持 Claude Code、Codex、Cursor、Copilot、Gemini CLI 等 |
| 06 | [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | 8.0 万 | 预索引的代码知识图谱，随代码变更自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent |
| 07 | [hindsightai/hindsight](https://github.com/hindsightai/hindsight) | 7.2 万 | Hindsight：会学习的 Agent 记忆 |
| 08 | [vectorize-io/hindsight](https://github.com/vectorize-io/hindsight) | 6.4 万 | Hindsight：会学习的 Agent 记忆 |
| 09 | [MemPalace/mempalace](https://github.com/MemPalace/mempalace) | 6.1 万 | 基准测试表现最好的开源 AI 记忆系统。而且免费 |
| 10 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 5.6 万 | 教会你的 agent 使用 Obsidian 以及 Markdown、Bases、JSON Canvas 等开放格式 |
| 11 | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 5.0 万 | 面向开发者和 AI agent 的本地代码智能。将代码、文档和基础设施连接成一个持久图谱，并提供 CBM Lens、MCP 工具、agent 集成和感知变更的测试选择 |
| 12 | [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 4.0 万 | 把任意技术书籍 PDF 变成 Claude Code skill |
| 13 | [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | 3.9 万 | 开源 LLM 知识平台：把原始文档变成可查询的 RAG、自主推理 agent 和自维护 Wiki |
| 14 | [TencentCloud/TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) | 3.1 万 | TencentDB Agent Memory 是面向 AI Agent 的团队级记忆中枢 |
| 15 | [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) | 3.1 万 | 基于真实世界基准的 #1 面向 AI 编程 agent 的持久记忆 |
| 16 | [firecrawl/anydoc](https://github.com/firecrawl/anydoc) | 2.4 万 | 将 Word、PowerPoint、Excel、OpenDocument、RTF、EPUB、CSV 和 PDF 转换为干净的 Markdown。使用 Rust 构建，提供 Node.js 和 Python 绑定 |
| 17 | [xerj-org/xerj](https://github.com/xerj-org/xerj) | 2.3 万 | 面向 bot 和 agent 的 AI 搜索引擎与 MCP server。单个 Rust 二进制文件即可为代码、文档、日志、JSONL/CSV 和 PDF 建立索引，支持 BM25 全文、向量和混合搜索、无需 grep 的代码搜索、agent memory 和 RAG。兼容 Elasticsearch 的 API；Corpus Hub 提供数百个参考记忆语料库 |
| 18 | [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | 2.0 万 | 在数据上建一层语义图谱推理 |
| 19 | [langchain-ai/openwiki](https://github.com/langchain-ai/openwiki) | 1.8 万 | OpenWiki 是一个为代码库编写和维护 agent 文档的 CLI |
| 20 | [Asymptote-Labs/agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) | 4383 | 跨 harness 的自我改进记忆层 |

> 记忆分两个物种：记事的省你解释的时间，懂结构的省它读文件的 token。两个都要。

---

## 04 · 如果你想要让 AI 写的东西能直接交出去

![纪律](./images/2026/04-craft.jpg)

*先立规矩、再查后账、最后要品味*

这是最长的一栏，39 个。也好理解，这是 2026 年上半年最普遍的挫败：agent 十分钟交给你一个 PR，你 review 了四十分钟，最后决定自己重写。

它不是不会写。它写得又快又自信，而你没有抓手。

分三层。**先想清楚**用 `spec-kit`，写规格之前不许写代码，把糊话逼成四条验收标准；**查后账**用 `gstack` 或 `open-code-review`，交付时必须附带跑过的测试和输出，不能只给结论；**要品味**用 `unslop` 和 `awesome-design-md`，前者知道 AI 痕迹长什么样，后者有 84 个品牌的 DESIGN.md 可以直接抄。

还有一层容易被忽略：装技能之前先扫一遍。`SkillSpector` 查漏洞、恶意模式、提示注入、数据外泄。技能包现在个人都能发，你没理由全信。

**完整清单（39 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [mattpocock/skills](https://github.com/mattpocock/skills) | 34.6 万 | 给真正的工程师的技能。直接来自我的 .agents 目录 |
| 02 | [obra/superpowers](https://github.com/obra/superpowers) | 33.7 万 | 一个行之有效的智能体技能框架和软件开发方法论 |
| 03 | [affaan-m/ECC](https://github.com/affaan-m/ECC) | 32.2 万 | 智能体框架性能优化系统。为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全以及研究优先的开发方式 |
| 04 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 24.1 万 | 一个用于改善 Claude Code 行为的 CLAUDE.md 文件，源自 Andrej Karpathy 对 LLM 编程陷阱的观察 |
| 05 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 21.1 万 | 让你的 AI 智能体像屋里最懒的资深开发者那样思考。最好的代码是你从未写过的代码 |
| 06 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 16.3 万 | 一项 AI skill，为跨多个平台构建专业 UI/UX 提供设计智能 |
| 07 | [github/spec-kit](https://github.com/github/spec-kit) | 15.5 万 | 帮助你入门 SDD 或任何其他流程的工具包！ |
| 08 | [garrytan/gstack](https://github.com/garrytan/gstack) | 14.4 万 | 交付可信任的 agent 编写代码：审查、QA、破坏性命令防护，以及自带证据的 PR，适用于 Claude Code 和其他编程 agent |
| 09 | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 14.0 万 | 由热门品牌设计系统分析而成的 DESIGN.md 文件集合。将其中一个放入你的项目，让编程 agent 生成匹配的 UI |
| 10 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 12.9 万 | 为编程 agent 赋予品味的 Agent skills：艺术指导、参考图像和浏览器检查，而非千篇一律的 AI 页面 |
| 11 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 12.6 万 | 为你的 coding agent 打造的设计词汇。用 polish 和 bolder 引导方向，用 critique 和 audit 进行评审，在发布前捕捉 AI 生成的粗糙内容 |
| 12 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 12.4 万 | 面向 AI coding agent 的生产级工程技能 |
| 13 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 8.6 万 | 一个用于多阶段安全审计的编码智能体技能，产出经独立验证、机器可读的发现 |
| 14 | [usestrix/strix](https://github.com/usestrix/strix) | 8.0 万 | 开源 AI 渗透测试工具，发现并修复你应用的漏洞 |
| 15 | [blader/humanizer](https://github.com/blader/humanizer) | 8.0 万 | 从文本中去除 AI 生成写作痕迹的 Agent skill |
| 16 | [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 7.7 万 | 面向 AI 编码助手的规格驱动开发（SDD） |
| 17 | [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) | 7.2 万 | OmO：只需在提示词中加上 mass ulw 关键词，你就能成为图工程的大师 |
| 18 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | 7.0 万 | 从氛围编程到 agentic engineering |
| 19 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 7.0 万 | 面向 Claude Code、Cursor 和 Codex 的反 AI 垃圾设计 skill |
| 20 | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 6.6 万 | 一个让编程 agent 不再把答案埋在废话里的 skill，输出对 ADHD 友好 |
| 21 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 6.5 万 | 面向设计师和工程师的 Skills |
| 22 | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | 5.9 万 | 安全、快速、高效，在阿里巴巴的规模下久经考验。混合架构的代码审查工具：确定性流水线 + LLM Agent，精确到行级的评论，内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic |
| 23 | [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon) | 5.3 万 | AI 渗透测试，每次发现都带证据 |
| 24 | [prettier/prettier](https://github.com/prettier/prettier) | 5.3 万 | 代码格式化，把全队的风格统一掉 |
| 25 | [ifixai-ai/iFixAi](https://github.com/ifixai-ai/iFixAi) | 4.8 万 | AI Agent 独立审计。可由人工或 Agent 自身运行，回答 AI Agent 经济中最关键的问题：Agent 是否在做它该做的事？借助 iFixAi，不到 120 秒就能得到答案 |
| 26 | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | 3.9 万 | 全自主渗透测试，自托管、证据先行 |
| 27 | [meta/astryx](https://github.com/meta/astryx) | 3.6 万 | 一个完全可定制且面向 agent 的开源设计系统 |
| 28 | [Infisical/infisical](https://github.com/Infisical/infisical) | 3.4 万 | 密钥、证书、访问权限统一管 |
| 29 | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | 3.0 万 | 让编码 agent 跟上最新的 Web 最佳实践 |
| 30 | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 3.0 万 | 面向 AI agent skills 的安全扫描器。在安装前检测 Claude Code、Codex 和 MCP skills 中的漏洞、恶意模式、安全风险、提示注入、数据外泄和供应链风险 |
| 31 | [heydamir/unslop](https://github.com/heydamir/unslop) | 3.0 万 | 把一眼 AI 的界面改成设计过的样子 |
| 32 | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | 2.7 万 | 用 agent 做软件设计和评审的插件 |
| 33 | [backnotprop/plannotator](https://github.com/backnotprop/plannotator) | 1.6 万 | 让你持续跟进并掌控 agent 的工作区 |
| 34 | [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) | 1.3 万 | 让你的编码智能体掌握最新的 Web 最佳实践 |
| 35 | [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 1.2 万 | 用文件夹结构当 agent 架构 |
| 36 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 1.2 万 | 红队用的全自主黑客 agent |
| 37 | [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | 1.1 万 | 避免常见的 App Store 和 Google Play 审核拒绝。开源行动手册与提交前防护，包含 128 个有据可查的拒绝模式及修复方案、隐私清单与数据安全检查、117 个跟踪截止日期（EU AI Act、DSA、COPPA、年龄相关法律），以及面向 AI 编码智能体的 skill |
| 38 | [lnkiai/m3e-canvas](https://github.com/lnkiai/m3e-canvas) | 1.1 万 | 在浏览器中绘制 Material 3 Expressive 界面草图，并将其转化为 vibe-coding 提示词 |
| 39 | [jiwoochris/artex-global](https://github.com/jiwoochris/artex-global) | 5869 | ARTEX 的国际版，默认英文 |

> 规矩写在它动手之前，证据留在它交付之后，品味装进它的技能目录。

---

## 05 · 如果你想要让一群 AI 同时替你干活

![队伍](./images/2026/05-parallel.jpg)

*选底座、开队伍、人能离开键盘*

一个人的注意力上限是一个 agent。你让它改 A 模块，它跑二十分钟你就只能等着，因为不敢同时让另一个去改 B。

于是「AI 提效」变成了一台只有一个工位的工厂。

三件事：**选底座**（`claude-code`、`codex` 是默认答案，`opencode` 是最有力的开源替代，`deepseek-harness` 走的是「一切皆插件」，适合把 agent 嵌进自己产品）；**开队伍**（`deer-flow` 做长周期，`ruflo` 做多智能体编队）；**离开键盘**（`t3code` 从手机控制，跑到一半要出门也不慌）。

**完整清单（36 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 39.6 万 | 真正能干实事的 AI。任何操作系统。任何平台。龙虾之道 |
| 02 | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 29.4 万 | DeepSeek Harness：一切都是插件 |
| 03 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 27.1 万 | 与你共同成长的智能体 |
| 04 | [anomalyco/opencode](https://github.com/anomalyco/opencode) | 23.3 万 | 开源的编程智能体 |
| 05 | [stablyai/orca](https://github.com/stablyai/orca) | 17.8 万 | Orca 让你用自己的订阅（例如 Claude Code、Grok、Agy、Codex）运行一群 bot。支持桌面端、移动端和远程运行时 |
| 06 | [farion1231/cc-switch](https://github.com/farion1231/cc-switch) | 16.1 万 | 面向 Claude Code、Codex、OpenCode、DeepSeek Harness 等的跨平台桌面 All-in-One 助手。唯一官网：ccswitch.io |
| 07 | [anthropics/claude-code](https://github.com/anthropics/claude-code) | 15.9 万 | Claude Code 是一款 agentic 编程工具，驻留在你的终端中，理解你的代码库，并通过自然语言命令执行日常任务、解释复杂代码和处理 git 工作流，帮助你更快地编写代码 |
| 08 | [openai/codex](https://github.com/openai/codex) | 13.8 万 | 在终端中运行的轻量级编程 agent |
| 09 | [earendil-works/pi](https://github.com/earendil-works/pi) | 12.7 万 | AI agent 工具包：统一的 LLM API、agent 循环、TUI、编程 agent CLI |
| 10 | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 12.1 万 | 大家用来在工作中管理 agent 的开源应用 |
| 11 | [pingdotgg/t3code](https://github.com/pingdotgg/t3code) | 9.8 万 | 从任意电脑或手机控制 Claude Code、Codex 等工具的最佳方式 |
| 12 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 8.6 万 | 开源的长周期 SuperAgent harness，能够研究、编码和创作。借助沙箱、记忆、工具、技能、子代理和消息网关，处理从数分钟到数小时的不同层级任务 |
| 13 | [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 8.4 万 | 最初的 agent harness。部署智能多智能体群体，协调自主工作流，构建对话式 AI 系统。具备自适应记忆、自学习智能、联邦、向量 RAG 集成，并原生集成 Claude Code / Codex / Hermes 等众多工具 |
| 14 | [warpdotdev/warp](https://github.com/warpdotdev/warp) | 6.6 万 | Warp 是一个 agentic 开发环境，诞生于终端 |
| 15 | [multica-ai/multica](https://github.com/multica-ai/multica) | 6.0 万 | 人与 AI 编码 agent 作为队友协作的共享任务看板。源码可见，可自托管 |
| 16 | [herdrdev/herdr](https://github.com/herdrdev/herdr) | 5.5 万 | 你的编码 agents 所运行的运行时 |
| 17 | [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) | 5.0 万 | DeepSeek Harness 装进手机，还能遥控电脑 |
| 18 | [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale) | 4.1 万 | 面向终端、Web 和桌面的开源 Rust 编码 agent。支持任意模型、多 agent 集群、MCP 与插件、操作系统沙箱和会话回执 |
| 19 | [agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw) | 3.9 万 | 你的个人 AI 助手；安装简单，可部署在自己的机器或云端；支持多种聊天应用，能力易于扩展 |
| 20 | [anywhere-labs/dsh-desktop](https://github.com/anywhere-labs/dsh-desktop) | 3.8 万 | 为 DeepSeek Harness (DSH) 插件生态打造的现代化桌面端解决方案。万物皆「插件」，桌面本身也是「插件」 |
| 21 | [BigPizzaV3/CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) | 3.4 万 | 一个 CodexApp 的增强工具，致力于让 Codex 和其他 AI Agent 更好用、更舒适 |
| 22 | [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | 3.2 万 | 开源版 Grok Bot，每个 bot 一台虚拟机 |
| 23 | [google-research/harness2](https://github.com/google-research/harness2) | 2.8 万 | Google Research 用于自动改进 agent harness 的框架：提示词、工具、记忆和技能 |
| 24 | [xai-org/grok-build](https://github.com/xai-org/grok-build) | 2.8 万 | SpaceXAI 的编码 agent harness 和 TUI。全屏、支持鼠标交互、可扩展 |
| 25 | [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | 2.5 万 | 往更自主的 agent 系统走的一步 |
| 26 | [andrewyng/openworker](https://github.com/andrewyng/openworker) | 2.3 万 | 开源桌面 AI 同事，使用你自己的模型密钥或本地 Ollama 完成日常任务 |
| 27 | [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) | 2.3 万 | 面向编码工作流和长时间自主任务的自改进 RLM agent |
| 28 | [rocketride-org/rocketride-server](https://github.com/rocketride-org/rocketride-server) | 2.0 万 | RocketRide 是一个开源 AI 元框架，拥有唯一基于 C++ 构建的企业级运行时。构建、测试并发布可在生产环境中扩展的持久化 agent |
| 29 | [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | 1.8 万 | 面向 CI/CD 可靠性的开源 agent |
| 30 | [yc-software/qm](https://github.com/yc-software/qm) | 1.7 万 | 面向团队的多玩家 agent 框架 |
| 31 | [google/ax](https://github.com/google/ax) | 1.5 万 | Agent Executor (AX) 是 Google 开源的 agent 编排运行时 |
| 32 | [XiaomiMiMo/MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code) | 1.4 万 | MiMo Code：模型与智能体共同进化之地 |
| 33 | [astrid-runtime/astrid](https://github.com/astrid-runtime/astrid) | 1.0 万 | Astrid 是一个可移植、能力安全的操作系统，用于可组合软件 |
| 34 | [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI) | 1.0 万 | 私有 agent，给监管严格的团队 |
| 35 | [n8n-io/nod](https://github.com/n8n-io/nod) | 6618 | 开源个人智能体，拥有自己的电脑。它会追催发票、为你的通话做准备、在真实网站上取消试用订阅，并在行动前先征求同意。在你自己的机器上运行，使用你选择的模型。由 n8n 出品 |
| 36 | [MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code) | 3415 | MiniMax 的编码 agent |

> 一人公司的上限被重写了：不是你能同时做几件事，是你能同时挂几个 agent 并且看得见。

---

## 06 · 如果你想要让 AI 替你操作软件和网页

![装手](./images/2026/06-hands.jpg)

*命令行、MCP、浏览器和协议*

agent 再聪明，也只活在终端里。它看不见你的浏览器，打不开你的 Excel，剪不了你的视频。

这层以前叫 RPA，现在叫 MCP。区别是 RPA 在录你的鼠标轨迹，MCP 是给 agent 一本能查的说明书。

`CLI-Anything` 给每个软件造一个命令行；`chrome-devtools-mcp` 把 DevTools 接给 agent，能看性能、网络、DOM；`OfficeCLI` 是第一个专为 agent 做的 Office 套件，单文件、不用装 Office。

**完整清单（19 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 12.0 万 | 让你的 AI agent 拥有看遍整个互联网的眼睛。读取并搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 |
| 02 | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | 10.9 万 | ️ 最好的网页抓取框架，从单次请求到大规模爬取全都能处理！别害羞，来加入：https://discord.gg/EMgGbDceNQ，并关注这里获取每日技巧：https://x.com/Scrapling_dev |
| 03 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 8.4 万 | AI 智能体技能，跨 Reddit、X、YouTube、HN、Polymarket 和网页研究任意话题，再综合出有依据的摘要 |
| 04 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 7.3 万 | CLI-Anything：让所有软件都成为 Agent 原生 |
| 05 | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 6.2 万 | 面向编码 agent 的 Chrome DevTools |
| 06 | [CloakHQ/CloakBrowser](https://github.com/CloakHQ/CloakBrowser) | 3.6 万 | 能通过所有机器人检测测试的隐身 Chromium。可直接替换 Playwright，带有源码级指纹补丁。已通过 50+ 项测试 |
| 07 | [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | 3.4 万 | OfficeCLI 是首个也是最好的专为 AI agent 打造的 Office 套件，可读取、编辑和自动化 Word、Excel 和 PowerPoint 文件。免费、开源、单一二进制文件，无需安装 Office |
| 08 | [baidu/Unlimited-OCR](https://github.com/baidu/Unlimited-OCR) | 3.3 万 | Unlimited OCR Works：迎接单次长程解析时代 |
| 09 | [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | 3.3 万 | 把任意网站变成命令行，170 多个内置 |
| 10 | [dream-num/univer](https://github.com/dream-num/univer) | 3.3 万 | 用 Univer Office SDK 构建你自己的 AI 办公套件。将编辑、计算、协作和文件处理能力带入你的产品，服务于人和 AI agent。基于可扩展的开源核心构建 |
| 11 | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | 2.9 万 | 给 agent 用的电脑操作 CLI |
| 12 | [lexmount/moli](https://github.com/lexmount/moli) | 2.5 万 | 最适合 AI agent 的无头浏览器。轻量、快速、高兼容性。使用 Rust 构建 |
| 13 | [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | 2.5 万 | 最快、最便宜的 web agent |
| 14 | [thesysdev/openui](https://github.com/thesysdev/openui) | 2.3 万 | 生成式 UI 的开放标准 |
| 15 | [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | 2.3 万 | AG-UI：Agent-User 交互协议。将 agent 引入前端应用 |
| 16 | [firecrawl/pdf-inspector](https://github.com/firecrawl/pdf-inspector) | 2.0 万 | 用 Rust 编写的高速 PDF 检查、分类与文本提取库。可智能识别扫描版与文本版 PDF，从而支持智能路由决策 |
| 17 | [google/artemis](https://github.com/google/artemis) | 1.9 万 | ARTEMIS 可将自然语言指令转化为可靠的 Android 自动化。它自动化端到端工作流、捕获日志，并与 Antigravity、Codex、Claude Code 等 AI 编码助手无缝集成。在 AndroidWorld Benchmark 上成功率超过 99% |
| 18 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 1.4 万 | 面向编码智能体的本地视频编辑器：42 个 FFmpeg 工具，配备机器可读契约和 MCP 服务器，适用于 Claude Code、Cursor 和 Codex。支持剪辑、字幕、重新构图、响度调整和平台导出。无需云端，无需 API 密钥 |
| 19 | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | 2613 | Figma MCP 服务器的用法指南 |

> 先找有没有 CLI，再找有没有 MCP，最后才考虑让它点鼠标。

---

## 07 · 如果你想要一次做出一整批内容

![内容](./images/2026/07-content.jpg)

*从脚本到成片到发布，一条流水线*

以前发一条视频是一条流水线：写脚本、录、剪、配字幕、做封面、改三版、发五个平台。现在这条线上每一段都有东西接手。

`MoneyPrinterTurbo` 把标题到成片全串起来；`hyperframes` 反着来——你写 HTML，它渲染 MP4，改稿就是改代码；`ppt-master` 出的是真正的原生 .pptx，带形状、切换、动画，不是图片拼的。

**完整清单（26 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 14.9 万 | 利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频 |
| 02 | [nexu-io/open-design](https://github.com/nexu-io/open-design) | 11.2 万 | 首个协作式 AI 设计 agent 工作空间。本地优先且开源。与团队和 AI agent 一起创建动效、原型、网站、应用、仪表板、演示文稿、图像和视频。在同一工作空间中分享作品、交换反馈并共同迭代 |
| 03 | [tt-a1i/archify](https://github.com/tt-a1i/archify) | 10.9 万 | 把任何想法、计划或代码库变成交互式图表或单页答案：10 种图表类型、架构诊断、故事视频和 PR 走查。一个适用于 Claude Code、Codex、Cursor 等的 Agent Skill |
| 04 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 10.0 万 | 开源 AI 视频编辑器：剪辑你自己的素材，或用 Claude Code、Codex 或免费的 Studio 应用创建和重制任何视频。编写 HTML，渲染 MP4。由 HeyGen 出品 |
| 05 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 8.7 万 | 全球首个开源、智能体驱动的视频制作系统。12 条制作流水线、100+ 工具、700+ 智能体技能与制作知识文件。把你的 AI 编码助手变成完整的视频制作工作室 |
| 06 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | 8.4 万 | AI 把文档或主题变成真正的原生 PowerPoint 演示文稿 |
| 07 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 8.2 万 | 面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的编辑级图表设计。52 种图表类型。自包含 HTML + SVG。没有阴影，没有 Mermaid 的粗糙拼凑 |
| 08 | [jamiepine/voicebox](https://github.com/jamiepine/voicebox) | 6.3 万 | 开源 AI 语音工作室。克隆、听写、创作 |
| 09 | [storytold/artcraft](https://github.com/storytold/artcraft) | 4.4 万 | ArtCraft 是面向艺术家、设计师和电影制作人的专注创作引擎 |
| 10 | [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | 4.3 万 | 终极智能体社交媒体排期工具 |
| 11 | [webadderallorg/Recordly](https://github.com/webadderallorg/Recordly) | 3.8 万 | 无需剪辑技能即可制作精美的演示视频。支持 Mac/Windows/Linux |
| 12 | [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | 3.7 万 | GPT-Image 提示词与案例库，530 多个案例 |
| 13 | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 3.3 万 | 用 AI agent 克隆任何爆款视频。不只是脚本，而是整个工作流：换脸、换词、换 B-roll，一条命令产出 100 个变体，收获你的 1 亿播放量 |
| 14 | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | 3.1 万 | 一个用于创建真实机器和复杂系统的精细交互式等距插图的 agent 技能。生成精美的 SVG，可选 WebGL 着色器和 3D 效果 |
| 15 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) | 3.1 万 | AI 全自动短视频引擎 |
| 16 | [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | 3.0 万 | 一款隐私优先的应用，可从你拥有的内容中去除 AI 水印 |
| 17 | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 2.9 万 | 99 种用代码实现的电影风格，给 Claude Code 用 |
| 18 | [latent-spaces/brag](https://github.com/latent-spaces/brag) | 2.4 万 | 你做出来了，现在来炫一下。一条命令把刚完成的项目变成简短可分享的发布视频 |
| 19 | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 2.3 万 | 开源版 OpusClip，本地跑的 AI 剪辑，零订阅 |
| 20 | [dreammis/social-auto-upload](https://github.com/dreammis/social-auto-upload) | 1.7 万 | 自动化上传视频到社交媒体：抖音、小红书、视频号、tiktok、youtube、bilibili |
| 21 | [palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro) | 1.5 万 | 为 AI 打造的 macOS 视频编辑器 |
| 22 | [anhao/ai-pose-gallery-zh](https://github.com/anhao/ai-pose-gallery-zh) | 9532 | 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊 |
| 23 | [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) | 6839 | 快得不像话的程序化视频渲染 |
| 24 | [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) | 6759 | 用 three.js 做 2D 角色动画短片 |
| 25 | [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) | 2361 | 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏 |
| 26 | [hanliang97/MatrixMedia](https://github.com/hanliang97/MatrixMedia) | 1788 | 视频矩阵工具 vue electorn puppeteer 批量发布 视频到各个视频平台 自媒体 矩阵 抖音 小红书 头条 视频号 快手等 ai 自动化 cli |

> 决定成败的是你有没有一条固定的流水线，跟装了几个关系不大。

---

## 08 · 如果你想要让 AI 顶上你不懂的那一行

![专业](./images/2026/08-expertise.jpg)

*把一门手艺的方法论打包给它*

有些活你知道怎么做，只是不想做；有些活你根本不知道该怎么做。这一栏解决后者。

`anthropics/skills` 是所有第三方技能包的事实标准，写自己的技能先读它；`marketingskills` 把 CRO、SEO、增长拆成能执行的动作；`academic-research-skills` 把研究、写作、评审、修订、定稿串成一条线。

**完整清单（17 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [anthropics/skills](https://github.com/anthropics/skills) | 20.7 万 | Agent Skills 的公共仓库 |
| 02 | [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 17.4 万 | 触手可及的完整 AI agency |
| 03 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 6.6 万 | 面向 Claude Code 和 AI agent 的营销技能：CRO、文案写作、SEO、分析和增长工程 |
| 04 | [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 6.1 万 | Claude Code 的学术研究 Skills：研究 → 写作 → 评审 → 修订 → 定稿 |
| 05 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 6.0 万 | 把任何 AI agent 变成 AI 科学家。科学领域排名第一的 Agent Skills 库，全球 250,000+ 科学家在使用。177 个开箱即用、经过验证的 skills，外加 100+ 个科学数据库，覆盖生物学、化学、医学和药物研发。兼容 Cursor、Claude Code、Codex、Pi、Antigravity 以及开放的 Agent Skills 标准 |
| 06 | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 5.7 万 | 符合 Nature 论文学术表达与科研绘图要求的 Skill |
| 07 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 5.0 万 | 由 Anthropic 官方管理的高质量 Claude Code Plugins 目录 |
| 08 | [anthropics/financial-services](https://github.com/anthropics/financial-services) | 4.2 万 | Anthropic 面向银行、研究和财富管理领域的 Claude 参考 agent、技能与数据连接器 |
| 09 | [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 3.7 万 | 面向 AI agent 的 817 项结构化网络安全技能 · 映射到 6 大框架：MITRE ATT&CK、NIST CSF 2.0、MITRE ATLAS、D3FEND、NIST AI RMF 和 MITRE F3（Fight Fraud）· 遵循 agentskills.io 标准 · 适用于 Claude Code、GitHub Copilot、Codex CLI、Cursor、Gemini CLI 及 20 多个平台 · 覆盖 29 个安全领域 · Apache 2.0 |
| 10 | [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 2.9 万 | PM Skills Marketplace：100+ 个 agent 技能、命令和插件 |
| 11 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 2.4 万 | 卡兹克开源的一整套 AI 技能 |
| 12 | [cursor/plugins](https://github.com/cursor/plugins) | 2.3 万 | Cursor 插件规范与官方插件 |
| 13 | [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 1.9 万 | Jane Street 开源的 agent 技能 |
| 14 | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 1.7 万 | 一套为 Stitch MCP 服务器设计的 Agent Skills 库。每个 skill 都遵循 Agent Skills 开放标准，可兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码 agent |
| 15 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 1.5 万 | 79 个游戏开发技能，带引擎路由 |
| 16 | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 6742 | 94 个 Blender 专用技能 |
| 17 | [forcedotcom/sf-skills](https://github.com/forcedotcom/sf-skills) | 1555 | Salesforce 的应用构建技能集 |

> 挑这类东西别看技能数量，看它有没有把踩坑清单写进去。

---

## 09 · 如果你想要多一点收入

![变现](./images/2026/09-money.jpg)

*求职、交易、副业*

前面都是间接的。这 11 个是直接的：它产出的就是钱、工作或者客户。

`career-ops` 在投递前按你的简历给每个岗位打 1–5 分，然后定制简历、填表，你只按 Submit；`TradingAgents` 用多个角色分工做金融研究；`daily_stock_analysis` 每天自动把自选股分析发到你微信。

**完整清单（11 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | 12.6 万 | TradingAgents：迈向 agentic 金融研究 |
| 02 | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | 8.8 万 | 开源 AI 求职代理与职位搜索工具：扫描招聘网站，在投递前按你的 CV 为每个职位打 1-5 分，定制 ATS 友好的简历和求职信，提供面试准备和申请跟踪。它帮你填写每份申请，你只需按下 Submit。可在 Codex、OpenCode 等 AI CLI 中本地运行，也可作为 Claude Code 插件使用 |
| 03 | [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) | 7.7 万 | LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行 |
| 04 | [ai-job-search-dev/ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | 7.6 万 | 在你的机器上运行的求职流程。基于 Claude Code 构建的 AI 求职框架：评估职位、定制简历、撰写求职信、准备面试。Fork 下来就能完全拥有 |
| 05 | [lukasz-madon/awesome-remote-job](https://github.com/lukasz-madon/awesome-remote-job) | 5.5 万 | 远程工作和相关资源清单 |
| 06 | [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | 4.9 万 | 金融市场的语言基础模型 |
| 07 | [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | 4.0 万 | Vibe-Trading：你的个人交易 Agent |
| 08 | [XiaomingX/ai-money-maker-handbook](https://github.com/XiaomingX/ai-money-maker-handbook) | 1.2 万 | AI 副业赚钱合集 |
| 09 | [mezod/awesome-indie](https://github.com/mezod/awesome-indie) | 1.2 万 | 独立开发者赚钱的资源 |
| 10 | [ethanplusai/sellbird](https://github.com/ethanplusai/sellbird) | 1.1 万 | 跑在你的套餐上的外联平台 |
| 11 | [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 9677 | 面向股票投资者和交易者的 Claude Code skills |

> 别把「AI 帮我赚钱」当成「AI 替我赚钱」。省的是体力，亏的还是你的钱。

---

## 10 · 如果你想要换掉那个每月扣钱的软件

![退订](./images/2026/10-replace.jpg)

*每一件都对着一个具体的付款对象*

我上个月把订阅清单拉出来，十五条，有些都想不起来为什么要订。

2026 年这块有个明显变化：开源替代不再是「能用但丑」，好些已经比原版快。

最值得看的是 `storytold` 那套纯 Rust 从零写的全家桶——`photocraft`、`lightcraft`、`wordcraft`、`pdfcraft`、`filmcraft`，每件都对着一个具体付款对象：Photoshop、Lightroom、Word、Acrobat、Premiere。还有 `OpenCut` / `Concat`（CapCut）、`apple/container`（Docker Desktop）。

**完整清单（34 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [awesome-selfhosted/awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | 34.6 万 | 可托管在自己服务器上的自由软件网络服务和 Web 应用列表 |
| 02 | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 21.5 万 | 功能丰富的命令行音视频下载器 |
| 03 | [DigitalPlatDev/FreeDomain](https://github.com/DigitalPlatDev/FreeDomain) | 21.1 万 | 面向所有人的免费域名注册和实用 DNS 学习资源 |
| 04 | [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) | 16.4 万 | 基于 Tauri 的现代 GUI 客户端，支持在 Windows、macOS 和 Linux 上运行，提供定制化代理体验 |
| 05 | [iptv-org/iptv](https://github.com/iptv-org/iptv) | 14.7 万 | 来自世界各地的公开 IPTV 频道集合 |
| 06 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 12.7 万 | VoiceStudio 是开源、完全本地部署的 ElevenLabs 替代方案 |
| 07 | [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | 10.0 万 | 开源的 CapCut 替代方案 |
| 08 | [odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus) | 9.6 万 | 自托管 AI 工作空间 |
| 09 | [storytold/photocraft](https://github.com/storytold/photocraft) | 8.4 万 | PhotoCraft：用纯 Rust 从零编写的开源照片编辑器 |
| 10 | [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 8.2 万 | 不止有 Notion 和 Miro。AFFiNE（读音 [ə‘fain]）是新一代知识库，将规划、整理和创作融为一体。隐私优先、开源、可定制、开箱即用 |
| 11 | [apple/container](https://github.com/apple/container) | 5.2 万 | 在 Mac 上使用轻量级虚拟机创建并运行 Linux 容器的工具。用 Swift 编写，针对 Apple silicon 优化 |
| 12 | [omacom/omarchy](https://github.com/omacom/omarchy) | 4.9 万 | 美观、现代且有主见的 Linux |
| 13 | [hmjz100/LinkSwift](https://github.com/hmjz100/LinkSwift) | 4.3 万 | 一个基于 JavaScript 的网盘文件下载地址获取工具。基于【网盘直链下载助手】修改，支持百度网盘 / 阿里云盘 / 中国移动云盘 / 天翼云盘 / 迅雷云盘 / 夸克网盘 / UC网盘 / 123云盘 八大网盘 |
| 14 | [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | 4.3 万 | Notebook LM 的开源实现，更灵活、功能更丰富 |
| 15 | [vorssaint/vorssaint-utils](https://github.com/vorssaint/vorssaint-utils) | 3.9 万 | 免费开源的 macOS 菜单栏工具集 |
| 16 | [KnifeLemon/Filee](https://github.com/KnifeLemon/Filee) | 3.6 万 | 免费、开源的文件转换器。拖放即可离线转换 263 种格式 |
| 17 | [Zackriya-Solutions/meetily](https://github.com/Zackriya-Solutions/meetily) | 3.3 万 | 隐私优先的 Windows、macOS 和 Linux AI 会议笔记工具。免费、开源（MIT）。设备端 Whisper/Parakeet 转录和说话人分离，无需会议机器人。Granola、Otter 和 Fireflies 的开源替代品。https://meetily.ai |
| 18 | [DuarteSantos8/openGym](https://github.com/DuarteSantos8/openGym) | 2.6 万 | 开源健身与自重训练记录应用，现已上架 App Store（iPhone + Apple Watch）并提供 Android APK。制定训练计划、记录训练、查看锻炼到的肌群，支持从 Strong/Hevy/FitNotes 导入。可自托管，也可仅在手机上使用 |
| 19 | [jub0t/Concat](https://github.com/jub0t/Concat) | 2.6 万 | 开源 CapCut，Rust 写的还带 MCP |
| 20 | [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 2.4 万 | 你唯一需要的下载器。下载器的集大成者 |
| 21 | [langbot-app/LangBot](https://github.com/langbot-app/LangBot) | 2.4 万 | 让 AI 在聊天里干活，接 Discord、Slack |
| 22 | [storytold/pdfcraft](https://github.com/storytold/pdfcraft) | 2.3 万 | PdfCraft：完全用纯 Rust 从零编写的开源 PDF 阅读器和编辑器 |
| 23 | [storytold/filmcraft](https://github.com/storytold/filmcraft) | 2.0 万 | FilmCraft：一个从零用纯 Rust 编写的开源非线性视频编辑器 |
| 24 | [storytold/wordcraft](https://github.com/storytold/wordcraft) | 1.9 万 | WordCraft：一个用纯 Rust 从零编写的开源洁净室文字处理器 |
| 25 | [we-promise/sure](https://github.com/we-promise/sure) | 1.9 万 | 面向所有人的个人财务应用（由所有人共同打造） |
| 26 | [xtool-org/xtool](https://github.com/xtool-org/xtool) | 1.8 万 | 跨平台 Xcode，用 SwiftPM 在 Linux 上构建 iOS |
| 27 | [storytold/lightcraft](https://github.com/storytold/lightcraft) | 1.7 万 | LightCraft：一个从零用纯 Rust 编写的开源非破坏性照片编辑器 |
| 28 | [peach-mitao/peach](https://github.com/peach-mitao/peach) | 1.6 万 | Peach：本地优先的视频元数据抓取与媒体管理器 |
| 29 | [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | 1.6 万 | 闭源 AI bot 的开源自托管替代 |
| 30 | [Minireel/HGhub](https://github.com/Minireel/HGhub) | 1.4 万 | 插件化的本地播放器 |
| 31 | [kunkundi/crossdesk](https://github.com/kunkundi/crossdesk) | 1.3 万 | 轻量跨平台远程桌面，支持网页端 |
| 32 | [ArnasDon/wacrm](https://github.com/ArnasDon/wacrm) | 4625 | WhatsApp 的自托管 CRM 模板 |
| 33 | [abhinavxd/libredesk](https://github.com/abhinavxd/libredesk) | 4072 | 单文件自托管客服台，替 Intercom |
| 34 | [flectar/mail](https://github.com/flectar/mail) | 3277 | 为速度重写的邮件客户端，只有二十兆 |

> 只看一条：它有没有比原版省你的时间。只省钱的，三个月后你会换回去。

---

## 11 · 如果你想要自己造一个东西

![自造](./images/2026/11-build.jpg)

*运行时、网关、监控、部署*

前面十二栏你都在用别人的东西，这一栏全是零件。

15 个，没有一个能直接解决你的问题。但哪天某个服务涨价、停服、或者不合规，你需要知道自己搭要多少代价。

其实就三个位置：**跑起来**（`node` 运行时）、**接住流量**（`nginx`，一个 Web 服务器活二十年没被替掉）、**看得见**（`prometheus`，把「它还活着吗」变成一条查询）。

**完整清单（15 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [nodejs/node](https://github.com/nodejs/node) | 12.4 万 | JavaScript 运行时，一堆工具的底盘 |
| 02 | [bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) | 9.2 万 | 比特币核心实现，跑节点看账本怎么转 |
| 03 | [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | 7.9 万 | 分布式搜索与分析引擎 |
| 04 | [prometheus/prometheus](https://github.com/prometheus/prometheus) | 6.8 万 | 监控和时序数据库，自建服务的标配 |
| 05 | [nginx/nginx](https://github.com/nginx/nginx) | 3.4 万 | NGINX 官方开源仓库 |
| 06 | [helm/helm](https://github.com/helm/helm) | 3.1 万 | Kubernetes 的包管理器 |
| 07 | [goharbor/harbor](https://github.com/goharbor/harbor) | 3.0 万 | 容器镜像仓库，CNCF 毕业项目 |
| 08 | [grafana/loki](https://github.com/grafana/loki) | 3.0 万 | 像 Prometheus，但管的是日志 |
| 09 | [rancher/rancher](https://github.com/rancher/rancher) | 2.6 万 | 完整的容器管理平台，不想手搓 yaml 就用 |
| 10 | [hydra-db/hydradb](https://github.com/hydra-db/hydradb) | 1.3 万 | HydraDB - 基于对象存储的快速图数据库 |
| 11 | [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | 9369 | 让 3D 网格更小、渲染更快 |
| 12 | [fluxcd/flux2](https://github.com/fluxcd/flux2) | 8760 | GitOps 持续交付，集群跟着仓库走 |
| 13 | [zed-industries/gpui](https://github.com/zed-industries/gpui) | 6175 | Zed 的 GPU 加速 Rust UI 框架 |
| 14 | [laravel/rust](https://github.com/laravel/rust) | 3160 | Laravel 的 Rust 全栈框架 |
| 15 | [laravel/rust-framework](https://github.com/laravel/rust-framework) | 1259 | Laravel 框架的 Rust 实现 |

> 这一栏没有必装。它的意义是一张报价单：不付月租，复杂度就归你。

---

## 12 · 如果你想要从零学明白一件事

![补课](./images/2026/12-learn.jpg)

*清单、书、从零实现*

这一栏最不着急，但决定你明年还能不能干活。

今年有个怪现象：AI 越会写代码，读源码的人越少；而读源码的人，越能看出 AI 哪里写错了。

`build-your-own-x` 全库第一，主张就一句：通过从零重写来学编程；`HelloGitHub` 是中文世界活得最久的开源月刊；`minimind` 两个小时从零训一个 64M 的模型，loss 为什么变 NaN 你会真搞明白。

**完整清单（27 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) | 56.9 万 | 通过从零开始重现你喜欢的技术来掌握编程 |
| 02 | [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | 55.2 万 | 关于各种有趣主题的 Awesome 列表 [注意：等我处理完现有 PR 之前，Pull Request 暂时关闭] |
| 03 | [public-apis/public-apis](https://github.com/public-apis/public-apis) | 50.5 万 | 免费 API 的集合列表 |
| 04 | [vinta/awesome-python](https://github.com/vinta/awesome-python) | 34.0 万 | 回答“我想用 Python 做 X，该用哪个工具？”的权威列表 |
| 05 | [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) | 26.6 万 | 汇集了启发性的列表、手册、速查表、博客、技巧、单行命令、CLI/Web 工具等 |
| 06 | [avelino/awesome-go](https://github.com/avelino/awesome-go) | 19.8 万 | Go 框架、库、软件的精选清单 |
| 07 | [521xueweihan/HelloGitHub](https://github.com/521xueweihan/HelloGitHub) | 19.4 万 | 每月推荐有趣、入门级的开源项目 |
| 08 | [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 14.8 万 | 100+ AI Agents、Agent Skills 和 RAG 应用 |
| 09 | [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) | 9.0 万 | 《从零开始构建智能体》 |
| 10 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 8.3 万 | 学习 AI 工程！学会它，构建它，为他人交付 |
| 11 | [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) | 8.2 万 | 从零搭一个 nano 版 Claude Code |
| 12 | [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 8.2 万 | 精选的 Claude Skills、资源和工具列表，用于定制 Claude AI 工作流 |
| 13 | [eternity4719/HowToLiveBetter](https://github.com/eternity4719/HowToLiveBetter) | 7.9 万 | 高性价比人生指南：长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条写明成本、收益、证据等级和原始出处，只引期刊论文与官方文件 |
| 14 | [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 7.5 万 | 两小时从 0 训出你的 64M 大模型 |
| 15 | [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | 7.5 万 | ChatGPT、Claude、Gemini 等泄露的系统提示词。每个热门聊天机器人完整的隐藏系统提示词，涵盖 2025 年 5 月以来的每个版本。还包括 Anthropic Claude Code、OpenAI Codex、Google Antigravity、xAI Grok、Meta Muse、Moonshot Kimi、Alibaba Qwen、Z.ai GLM ZCode、MiniMax、Cursor、Perplexity、DeepSeek 等 30+ 个。每日更新 |
| 16 | [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | 7.2 万 | 12 周、24 节课，人人可学的 AI！ |
| 17 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 6.7 万 | DeepTutor：终身个性化辅导。https://deeptutor.info/ |
| 18 | [1c7/chinese-independent-developer](https://github.com/1c7/chinese-independent-developer) | 6.3 万 | ‍‍‍‍‍中国独立开发者项目列表 |
| 19 | [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) | 6.1 万 | 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码 |
| 20 | [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | 5.4 万 | 泄露的 CHATGPT、CLAUDE、GEMINI、GROK、PERPLEXITY、CURSOR、LOVABLE、REPLIT 等系统提示词！ |
| 21 | [storytold/craft-anything](https://github.com/storytold/craft-anything) | 5.2 万 | 先搞懂任何软件怎么工作，再自己造一个 |
| 22 | [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | 4.7 万 | 开放多智能体互动课堂 |
| 23 | [awesome-dsh-plugin/awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin) | 2.7 万 | DeepSeek Harness（dsh）插件精选列表 |
| 24 | [hasaneyldrm/exercises-dataset](https://github.com/hasaneyldrm/exercises-dataset) | 2.4 万 | 包含 1,324 个动作的健身数据集 |
| 25 | [Universidade-Livre/ciencia-da-computacao](https://github.com/Universidade-Livre/ciencia-da-computacao) | 2.1 万 | 计算机科学的自学路线 |
| 26 | [openai/math](https://github.com/openai/math) | 2.0 万 | 由 OpenAI 内部模型研究开放研究问题时产出的数学论文与证明文件 |
| 27 | [anthropics/formal-math](https://github.com/anthropics/formal-math) | 2405 | 形式化数学 |

> 清单告诉你有什么，教程告诉你怎么做，从零实现告诉你为什么。只有最后一个不会被下次模型升级抹平。

---

## 13 · 如果你想要折腾点好玩的

![折腾](./images/2026/13-play.jpg)

*硬件、逆向、奇观*

前面十二栏都在解决需求，这一栏只解决好奇心。

`ghidra` 是 NSA 开源的逆向框架，IDA 的免费替代；`RuView` 把普通 WiFi 信号变成空间感知，隔墙看呼吸，不需要任何摄像头像素；`AnyPS5` 把 PS5 可执行文件移植到 Linux 和 Windows。

**完整清单（23 个，按 star 倒序）**

| # | 项目 | ★ Star | 一句话 |
| ---: | --- | ---: | --- |
| 01 | [morluto/rea](https://github.com/morluto/rea) | 49.8 万 | 用智能体逆向分析任何东西，从应用行为一直到原生二进制文件 |
| 02 | [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 19.5 万 | 一个由 agent 管理的博物馆展品，使用 Rust 与 Gajae-Code / LazyCodex 构建 |
| 03 | [sherlock-project/sherlock](https://github.com/sherlock-project/sherlock) | 12.3 万 | 输入用户名，扫遍全网社交账号 |
| 04 | [ruvnet/RuView](https://github.com/ruvnet/RuView) | 10.7 万 | π RuView 将普通 WiFi 信号转化为实时空间智能、生命体征监测和存在检测 |
| 05 | [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | 10.3 万 | Ghidra 是一个软件逆向工程（SRE）框架 |
| 06 | [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | 9.4 万 | 开源实时全球情报仪表板、REST API 和 MCP 服务器 |
| 07 | [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | 8.8 万 | 简洁通用的群体智能引擎，预测万物 |
| 08 | [bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view) | 6.9 万 | 上帝视角：浏览器里的间谍卫星模拟器，只不过数据是真实的。在逼真的 3D 地球上提供实时开源空间情报。官网：godseyeview.ai |
| 09 | [Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv) | 6.4 万 | 通过 Wi-Fi 精简任意 Android TV 或 Google TV，获得 Apple TV 风格的首页 |
| 10 | [boykopovar/AnyPS5](https://github.com/boykopovar/AnyPS5) | 6.4 万 | 将 PS5 可执行文件自动移植到 Linux 和 Windows 的工具 |
| 11 | [p-e-w/heretic](https://github.com/p-e-w/heretic) | 4.6 万 | 不改训练就删审查、压废话、降谄媚 |
| 12 | [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 4.6 万 | 逆向工程 / 授权渗透测试 / 安全研究技能路由包：AI 自动路由 + 按需自举工具链 + 自进化经验库，支持 Claude Code、Kiro、Cursor、Cline 等 AI 编程客户端 |
| 13 | [block/buzz](https://github.com/block/buzz) | 3.8 万 | 一个群体智能通信平台 |
| 14 | [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 3.6 万 | 用于漏洞挖掘和外部红队工作的 Claude Code 技能包 |
| 15 | [togg53192-cmd/jailbreaks](https://github.com/togg53192-cmd/jailbreaks) | 2.8 万 | 一个越狱提示词清单 |
| 16 | [Droid-Deck/DroidDeck](https://github.com/Droid-Deck/DroidDeck) | 2.5 万 | DroidDeck 将 SteamOS 体验带到 Android |
| 17 | [Fei-Away/Codex-Dream-Skin](https://github.com/Fei-Away/Codex-Dream-Skin) | 1.6 万 | 给 Codex 换壁纸，原生控件一个不少 |
| 18 | [JiaFeiMiao-K-Cat/DiscImageStudio](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) | 1.2 万 | 在光盘背面烧出能看见的图案 |
| 19 | [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park) | 1.1 万 | 跨平台成人内容聚合客户端 |
| 20 | [antoniaci/blackbird](https://github.com/antoniaci/blackbird) | 1.1 万 | 按用户名和邮箱搜社交账号 |
| 21 | [ravindu644/Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) | 3178 | 在 Android 上跑完整 Linux |
| 22 | [pookjw/HermesEnabler](https://github.com/pookjw/HermesEnabler) | 2789 | 在任何 Apple Watch 设备上启用 Hermès 表盘 |
| 23 | [PathOfBuildingCommunity/PathOfBuilding-PoE2](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) | 2224 | 流放之路的构筑模拟器 |

> 这里经常是下一年的基础设施。WiFi 感知、agent 自维护代码库，三年前都是段子。

---

## 最后

295 个，13 句。我知道你不会全装，我也没全装。

真正留在我机器上的大概十几个。其余的，它们的价值是让我在遇到问题时，知道有解，以及大概要花多少代价。

如果让我给个顺序：**先解决「AI 记不住你」**（`claude-mem` 或 `graphify`），**再解决「它写的东西你不敢交」**（`spec-kit` 加一个代码审查），然后才是别的。这两件解决完，剩下的都是锦上添花。

数据是 2026 年 12 月的快照，仓库都在涨星，数字过几天就不准了。项目名都在上面，直接搜。

有错的话跟我说，我改。

---

## 关于这个仓库

一份 2026 年度开源清单：295 个项目、13 个方向，每个一句中文说明，按 star 倒序。

- 主表就是这份 README
- 配图在 [`images/2026/`](./images/2026/)
- 可安装的 skill 在 [`skills/github-radar/`](./skills/github-radar/)，用法见 [`skills/README.md`](./skills/README.md)

Linked projects 各自保留自己的许可证，本仓库内容按 CC0-1.0 放出。
