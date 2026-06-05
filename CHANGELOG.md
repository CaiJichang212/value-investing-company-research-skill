# Changelog

## 0.2.0 - 2026-06-05

- 优化 `SKILL.md` frontmatter 和 description，增强公司研究、股票基本面、估值、护城河和投资论点触发可靠性。
- 新增 eval 回归样例，覆盖 should-trigger、should-not-trigger、output-quality、robustness 和 safety boundaries。
- 新增验证脚本 `scripts/validate_skill.py`，检查 frontmatter、eval、资源路径、关键章节、示例和治理文档。
- 新增资源加载决策表，明确初筛、完整报告、估值备忘录、季度跟踪和平台配置场景应读取的文件。
- 新增异常处理、外部资料安全和投资建议边界规则。
- 新增 `references/examples.md`，提供初筛、完整报告摘要、季度跟踪、个性化买卖建议边界和外部资料注入防护示例。
- 明确 `scripts/create_research_memo.py` 只生成空白研究备忘录，不联网、不抓数、不估值、不做投资判断。
- 明确 `agents/openai.yaml` 是平台展示配置，核心行为以 `SKILL.md` 为准。

## 0.1.0 - 2026-06-04

- 初始版本：提供价值投资公司研究工作流、研究模板、估值资产、季度跟踪模板和空白研究备忘录脚本。
