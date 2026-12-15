# Data / 数据

## Files / 文件

| File | Contents | Status |
|---|---|---|
| `codebook.csv` | Field definitions and coding rules, English and Chinese | Included |
| `sample_answers.csv` | Six coded ChatGPT answers, to show the format and test the scripts | Included |
| `chatgpt_answers.csv` | First-turn ChatGPT answers, pilot (D1) | Planned for v2.1 |
| `doubao_answers.csv` | First-turn Doubao answers, pilot (D1) | Planned for v2.1 |
| `reruns_followups.csv` | Re-runs and follow-up turns (D1) | Planned for v2.1 |
| `memory_experiment.csv` | Experiment C: personas, baselines and memory checks (D5) | Planned for v2.1 |

## What is not published / 不公开的内容

- **D4 (1,080 Doubao answers from a commercial GEO monitoring tool).** These come from client projects. Only the anonymized aggregates in the paper are published.
- **Screenshots.** They can show account names, locations and chat history.
- **Personal details.** City-level locations are generalized to country, and any detail from a tester's real chat history that appears in an AI answer is removed or replaced with a description (e.g. "[earlier chat: home size]").

- **D4（第三方 GEO 监测系统的 1,080 条豆包回答）**来自客户项目，只公开论文中已匿名的汇总结果。
- **截图**可能显示账号、位置和聊天记录，不公开。
- **个人信息：**城市级位置统一改为国家；AI 回答中引用到测试者真实聊天记录的细节，删除或改为描述（如"[历史对话：住房面积]"）。

## Conventions / 约定

- One row per AI answer. Column names follow `codebook.csv`.
- Yes/no fields use `yes`, `no`, `not applicable`.
- `brands_mentioned` is a semicolon-separated list in order of appearance; `none` means no brand.
- The `notes` column in the full files is in Chinese, as written by the coders.
