# Code / 代码

Python 3.9 or later.

```bash
pip install -r code/requirements.txt
```

| Script | What it does | Paper section |
|---|---|---|
| `metrics.py` | Per-platform clarifying-question, recommend-before-ask, ad and product-card rates; brand mention and first-pick rates | Results on clarification and monetization; brand visibility |
| `brand_gap.py` | AI–market brand gap: top-N coverage and Spearman rank correlation between market ranking and AI ranking | Brand rankings vs. market data |
| `memory_resolve.py` | Design sketch: ask the user when memories conflict instead of using an old detail | Memory experiment (discussion) |

Examples:

```bash
python code/metrics.py data/sample_answers.csv
python code/metrics.py data/sample_answers.csv --brand "La Roche-Posay"
python code/brand_gap.py        # (1.0, 0.8) on the illustrative input
python code/memory_resolve.py   # ('ask', [...])
```

`brand_gap.py` uses illustrative brand names; replace them with your own market and AI rankings.
`brand_gap.py` 中的品牌是示意数据，请替换为你自己的市场排名和 AI 排名。
