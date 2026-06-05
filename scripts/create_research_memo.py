#!/usr/bin/env python3
"""Generate a blank value-investing company research memo.

This script creates a Markdown skeleton only. It does not fetch market data,
perform valuation, or provide investment advice.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import re


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "company"


def build_memo(company: str, ticker: str | None, exchange: str | None, currency: str | None) -> str:
    today = date.today().isoformat()
    ticker_text = ticker or "待补充"
    exchange_text = exchange or "待补充"
    currency_text = currency or "待补充"
    return f"""# {company} 价值投资研究备忘录

> 研究对象：{company}（{ticker_text}，{exchange_text}）  
> 报告日期：{today}  
> 数据截至：待补充  
> 货币单位：{currency_text}  
> 说明：本备忘录模板仅用于研究，不构成个性化投资建议。

## 1. 结论摘要

一句话结论：待补充。

| 项目 | 结论 |
|---|---|
| 公司质量 | 待补充 |
| 财务质量 | 待补充 |
| 护城河 | 待补充 |
| 管理层与资本配置 | 待补充 |
| 估值吸引力 | 待补充 |
| 研究结论 | 值得深挖 / 观察 / 进入买入研究区 / 估值过高 / 暂时放弃 / 资料不足 |

## 2. 公司画像

| 项目 | 内容 |
|---|---|
| 主营业务 | 待补充 |
| 主要客户 | 待补充 |
| 收入模式 | 待补充 |
| 主要地区 | 待补充 |
| 市值 | 待补充 |
| 企业价值 | 待补充 |
| 净现金 / 净债务 | 待补充 |

## 3. 投资论点与反论点

支持点：

1. 待补充。
2. 待补充。
3. 待补充。

反对点：

1. 待补充。
2. 待补充。
3. 待补充。

## 4. 商业模式

```text
收入驱动 = 价格 × 数量/客户数 × 频率/留存 × 产品组合
自由现金流 = 经营利润 - 现金税 - 维护性资本开支 - 营运资本增量
```

待补充。

## 5. 行业与竞争格局

待补充。

## 6. 财务质量

| 年份 | 收入 | 毛利率 | 营业利润率 | 净利润 | 经营现金流 | 资本开支 | 自由现金流 | ROIC/ROE | 净债务 | 稀释股数 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FY-5 |  |  |  |  |  |  |  |  |  |  |
| FY-4 |  |  |  |  |  |  |  |  |  |  |
| FY-3 |  |  |  |  |  |  |  |  |  |  |
| FY-2 |  |  |  |  |  |  |  |  |  |  |
| FY-1 |  |  |  |  |  |  |  |  |  |  |
| FY |  |  |  |  |  |  |  |  |  |  |

## 7. 护城河

| 护城河类型 | 支持证据 | 反证 | 持续性 | 强度 |
|---|---|---|---|---|
| 无形资产 |  |  |  |  |
| 转换成本 |  |  |  |  |
| 网络效应 |  |  |  |  |
| 成本优势 |  |  |  |  |
| 有效规模 |  |  |  |  |

## 8. 管理层、治理与资本配置

待补充。

## 9. 估值与安全边际

| 项目 | 熊市情景 | 基准情景 | 牛市情景 |
|---|---:|---:|---:|
| 收入 CAGR |  |  |  |
| 终局营业利润率 |  |  |  |
| FCF margin |  |  |  |
| 折现率 |  |  |  |
| 终值增长率 / 退出倍数 |  |  |  |
| 每股价值区间 |  |  |  |

## 10. 风险、反证与跟踪清单

待补充。

## 11. 资料来源

| 来源 | 日期 | 用途 |
|---|---|---|
| 待补充 | 待补充 | 待补充 |
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a blank value-investing research memo in Markdown.")
    parser.add_argument("company", help="Company name")
    parser.add_argument("--ticker", default=None, help="Ticker symbol")
    parser.add_argument("--exchange", default=None, help="Exchange")
    parser.add_argument("--currency", default=None, help="Reporting currency")
    parser.add_argument("--output", default=None, help="Output Markdown path")
    args = parser.parse_args()

    output = Path(args.output) if args.output else Path(f"{slugify(args.company)}-value-investing-research-memo.md")
    output.write_text(build_memo(args.company, args.ticker, args.exchange, args.currency), encoding="utf-8")
    print(str(output))


if __name__ == "__main__":
    main()
