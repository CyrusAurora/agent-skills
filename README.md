# agent-skills

[English](README.en.md)

三个可以直接装进 Claude Code、Codex 等 Agent 的 Skill。

| Skill | 做什么 | 什么时候用 |
|---|---|---|
| [any2html](skills/any2html) | 把文件、笔记、代码、数据或上一条 AI 回答做成好读、可交互的单文件 HTML | 长回答读不下去、要对比几个方案、要一份能点开细节的报告，或者要一个调参数、排顺序后能导出结果的小工具 |
| [ticket-analysis-reporting](skills/ticket-analysis-reporting) | 分析任意工单系统导出的 CSV/XLSX，核查主要问题、可能原因和改进办法，生成 HTML 报告 | 做月度或季度工单复盘、想降低工单量、要给管理层汇报、要整理知识库问答 |
| [ai-native-reinvention](skills/ai-native-reinvention) | 判断新产品值得做什么，设计和开发单个功能，或重做已有流程 | 从想法出发、改进体验、重构旧系统、接手或评审项目 |

## 安装

**npx skills**（[skills CLI](https://github.com/vercel-labs/skills)，需要 Node.js 22.20 及以上）。不加 `-a`、`-y` 时，它会问你装哪些 Skill、装给哪些 Agent；在 Cursor 等 Agent 里运行时会跳过提问直接安装。默认只装进当前项目，加 `-g` 才对所有项目生效：

```bash
npx skills add CyrusAurora/agent-skills -g                                # 所有项目
npx skills add CyrusAurora/agent-skills --skill any2html -a claude-code   # 只装一个，只在当前项目
npx skills add CyrusAurora/agent-skills -g -a codex cursor opencode -y    # 不提问
```

安装时会显示 Gen、Socket、Snyk 三家的安全评估。Snyk 给 any2html 和 ai-native-reinvention 标的 Med Risk（W011）是指它们会读你交给它的文件、网页、工单文本，这些内容里可能藏着针对 Agent 的指令。Skill 自带的脚本只用 Python 标准库，不联网。项目级安装会在项目根目录生成 `skills-lock.json`，记录来源和 commit，`npx skills update` 靠它更新；想让团队装到同样的版本就把它提交进仓库。

**Claude Code 插件市场：** 下面是 Claude Code 会话里输入的斜杠命令，也可以在终端用 `claude plugin marketplace add …`、`claude plugin install …`。

```text
/plugin marketplace add CyrusAurora/agent-skills
/plugin install any2html@cyrusaurora-skills
/plugin install ticket-analysis-reporting@cyrusaurora-skills
/plugin install ai-native-reinvention@cyrusaurora-skills
```

**手动复制：** 把 `skills/` 下需要的目录复制到 `~/.claude/skills/`（Claude Code）或 `~/.agents/skills/`（Codex、Cursor、OpenCode）。只对一个项目生效，就放到项目根目录的 `.claude/skills/` 或 `.agents/skills/`。

```bash
git clone https://github.com/CyrusAurora/agent-skills
mkdir -p ~/.claude/skills && cp -r agent-skills/skills/any2html ~/.claude/skills/     # 所有项目
mkdir -p .agents/skills && cp -r agent-skills/skills/any2html .agents/skills/         # 只在当前项目
```

### 确认装好了

- `npx skills list`（全局安装加 `-g`）列出已装的 Skill。Cursor、Codex、OpenCode 共用 `.agents/skills`，列表里的 Agent 名不一定都显示出来。
- Claude Code：开新会话后输入 `/`，能看到 `/any2html` 等；插件方式安装的在 `/plugin` 里也能看到。
- OpenCode：`opencode debug skill`。

装好后开一个新会话，Agent 启动时才会加载 Skill。直接描述任务就会触发，也可以点名，比如“用 any2html 把上面的方案做成网页”。

### 先试一下

Skill 要在一个已登录、能调用模型的 Agent 里才会工作。手上没有付费账号时，可以用 OpenCode 自带的免费模型试（`opencode models opencode` 里名字以 `-free` 结尾的那些，不用注册）：

```bash
npm i -g opencode-ai
npx skills add CyrusAurora/agent-skills -a opencode -y
cp -r .agents/skills/ticket-analysis-reporting/samples/helpdesk-export.csv .
opencode run --auto -m opencode/deepseek-v4.1-flash-free \
  "用 ticket-analysis-reporting 分析 helpdesk-export.csv，生成 ticket-report.html"
```

工单报告要 Agent 一步步跑脚本、写页面，免费模型上大约 5 分钟。非交互运行时要允许 Agent 写文件，否则会一直停在等待授权：OpenCode 用 `--auto`，Claude Code 用 `claude -p --permission-mode acceptEdits`，Codex 用 `codex exec --approve-for-me`。只想看分析结果、不想用模型，可以直接运行下面 ticket-analysis-reporting 一节的脚本。

## any2html

说“把上一个回答做成 HTML”或输入 `/any2html`，它会先判断你拿到这页要做什么（读懂、比较、决定、调整还是导出），按需参考 31 种页面场景：方案对比、实施计划、PR 讲解、流程图、演示稿、事故复盘、可拖拽的看板、Prompt 调试器等。输出是一个不依赖网络的 HTML 文件，自带校验脚本。

## ticket-analysis-reporting

把 Jira Service Management、Zendesk、Freshdesk、ServiceNow 或自建系统导出的表格交给它：

1. 对照数据检查表头和字段含义。只有歧义会改变结论时才追问。
2. 计算工单量和趋势、Pareto、解决时长和 SLA、积压、重复求助、重开率、CSAT、渠道分布。
3. 没有可用分类时，从工单文本归纳分类。
4. 区分现象与可能的原因，推荐最值得先做的改进和验证办法。
5. 找出适合做知识库或自助服务的问题，起草问答。
6. 共享报告默认只放汇总、统计口径和必要依据。获准后可做能查看对应工单的明细版。

脚本只用 Python 标准库，数据在本地处理。`samples/` 里有两份虚构的示例数据，可以先拿来试：

```bash
cd skills/ticket-analysis-reporting
python3 scripts/discover_schema.py samples/helpdesk-export.csv
python3 scripts/analyze_tickets.py samples/helpdesk-export.csv --sla-target high=8 --sla-target normal=48
```

## ai-native-reinvention

可以问“每周都要重复解释筛选条件，值得做一款新产品吗？”也可以请它“解决重复报名，只改提交这一步，做完验证。”

它会比较现有办法，判断模型或现有产品继续进步后还有什么值得做。开发时沿着用户第一次使用、下次返回和出错恢复的路径验证。旧系统重构、线下业务改造、跨 Agent 接手与方案评审仍可单独使用。

## 运行要求

- Python 3.10 及以上，用于各 Skill 的脚本，不需要额外安装依赖。
- Node.js 22.20 及以上，只有用 `npx skills` 安装时需要。
- 报告和页面在浏览器里打开即可。

## 参与

欢迎提 issue 和 PR，见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题见 [SECURITY.md](SECURITY.md)。

## 许可证

[MIT](LICENSE)。any2html 引用的 html-effectiveness 示例 Prompt 遵循 Apache License 2.0，见 [NOTICE](NOTICE)。
