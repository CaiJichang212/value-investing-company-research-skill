# value-investing-company-research Agent Skill

这是一个用于“价值投资公司研究”的 Agent Skill。它把《价值投资研究公司教程》转化为可复用的工作流，帮助 Agent 在研究公司时稳定执行：资料收集、商业模式分析、行业竞争、财务质量、盈利质量、护城河、管理层、资本配置、估值、安全边际、风险反证和后续跟踪。

## 技能定位

- 技能名称：`value-investing-company-research`
- 主要语言：中文
- 适用任务：公司研究、投资备忘录、60 分钟初筛、深度研究报告、估值备忘录、季度跟踪、同业比较、护城河分析、价值陷阱排查。
- 不适用任务：短线交易信号、技术分析、保证收益预测、个性化证券买卖建议、税务或法律意见。

## 版本与兼容性

- 当前版本：`0.2.0`
- 主要语言：`zh-CN`
- 兼容平台：OpenAI Agent Skills、Codex Skills
- 更新日期：2026-06-05
- 维护范围：公司研究、股票基本面、价值投资框架、估值备忘录、季度跟踪和研究质量控制。

## 目录结构

```text
value-investing-company-research-skill/
  SKILL.md
  README.md
  agents/
    openai.yaml
  references/
    value_investing_company_research_tutorial.md
    research_process_reference.md
    research_workflow.md
    checklists.md
    valuation_framework.md
    output_standards.md
  assets/
    full_research_report_template.md
    company_research_report_template.md
    quick_screen_template.md
    quarterly_tracking_template.md
    checklists.md
    valuation_assumptions_template.csv
    valuation_scenarios_template.csv
    thesis_tracking_template.csv
  scripts/
    create_research_memo.py
```

## 主要文件说明

- `SKILL.md`：技能入口，包含触发条件、边界、工作流、输出格式和质量检查清单。
- `references/value_investing_company_research_tutorial.md`：完整教程原文。
- `references/research_workflow.md`：更细的研究步骤。
- `references/checklists.md`：快速放弃信号、商业模式、行业、财务、会计、护城河、管理层、估值和反证清单。
- `references/valuation_framework.md`：DCF、Owner Earnings、EPV、相对估值、三情景和安全边际方法。
- `references/examples.md`：初筛、完整报告摘要、季度跟踪、边界拒绝和外部资料注入防护示例。
- `assets/full_research_report_template.md`：完整报告模板。
- `assets/company_research_report_template.md`：标准报告模板。
- `assets/quick_screen_template.md`：60 分钟初筛模板。
- `assets/quarterly_tracking_template.md`：季度跟踪模板。
- `assets/valuation_assumptions_template.csv`：估值假设表。
- `assets/valuation_scenarios_template.csv`：三情景估值表。
- `assets/thesis_tracking_template.csv`：研究结论跟踪表。
- `scripts/create_research_memo.py`：生成空白 Markdown 研究备忘录；不联网、不抓取数据、不做投资判断。

## 按场景加载资源

| 场景 | 优先读取 | 交付物 |
|---|---|---|
| 60 分钟初筛 | `references/research_process_reference.md`、`references/checklists.md` | `assets/quick_screen_template.md` |
| 完整公司研究报告 | `references/research_workflow.md`、`references/output_standards.md` | `assets/full_research_report_template.md` 或 `assets/company_research_report_template.md` |
| 估值备忘录 | `references/valuation_framework.md` | `assets/valuation_assumptions_template.csv`、`assets/valuation_scenarios_template.csv` |
| 季度跟踪 | `references/research_process_reference.md`、`references/checklists.md` | `assets/quarterly_tracking_template.md`、`assets/thesis_tracking_template.csv` |
| 输出示例或边界示范 | `references/examples.md`、`references/output_standards.md` | 按用户请求生成结构化 Markdown |

## 安装方式

在支持 Agent Skills 的环境中，上传 `value-investing-company-research-skill.zip`。ZIP 内部已经包含单一顶层目录。

也可以把解压后的 `value-investing-company-research-skill/` 文件夹放到本地 Agent Skills 目录中使用。

## 调用示例

```text
用 value-investing-company-research 技能分析 Apple，输出价值投资研究报告。
```

```text
请用价值投资框架快速筛选腾讯控股，判断是否值得深挖。
```

```text
帮我比较 Costco 和 Walmart 的护城河、资本配置和估值吸引力。
```

```text
根据最新财报，更新我对台积电的季度跟踪清单。
```

## 可选脚本用法

```bash
python scripts/create_research_memo.py "Apple Inc." --ticker AAPL --exchange NASDAQ --currency USD
```

生成结果是一个空白 Markdown 研究备忘录模板。该脚本不会提供任何投资判断。

## 重要边界

该技能只用于教育和研究，不构成针对任何个人的证券买卖建议。对真实公司进行研究时，应使用最新公开资料并标明来源、日期、币种、单位和会计口径。
