# People Ask AI: Intent Commerce and How Conversational AI Turns Questions into Purchases

**从人找货、货找人到人找 AI：意图电商的理论框架与跨平台初步证据**

Working paper v2 · December 2026 · Not peer reviewed. Comments welcome.
工作论文 V2 · 2026 年 12 月 · 未经同行评审，欢迎指正。

Jack Li (李佐生), HollyGlobe AI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25234099.svg)](https://doi.org/10.5281/zenodo.25234099)

> **Search → Scroll → Ask.** People find products. Products find people. People ask AI.
> **人找货 → 货找人 → 人找 AI。**

[English](#english) · [中文](#中文)

---

## English

### Read the paper

| Version | File | Also on |
|---|---|---|

| English | [paper/Intent_Commerce_Working_Paper_v2_EN.pdf](paper/Intent_Commerce_Working_Paper_v2_EN.pdf) | SSRN: *https://papers.ssrn.com/abstract=7828782* |

| Chinese | [paper/Intent_Commerce_Working_Paper_v2_ZH.pdf](paper/Intent_Commerce_Working_Paper_v2_ZH.pdf) | Chinese preprint: *link to be added* |

The English version is the version of record. The Chinese version is a parallel edition written for Chinese readers, not a line-by-line translation.

### Abstract

Shoppers increasingly start with a question to an AI assistant rather than a search box or a social feed. Building on the Chinese industry's distinction between shelf-based e-commerce ("people find products") and interest-based e-commerce ("products find people"), this paper proposes *intent commerce* as a third mode, summed up as "people ask AI": shoppers rely on an AI assistant to research, compare and shortlist what to buy, and the AI clarifies what they want through conversation, then recommends products and connects the purchase. Feeds guess; AI asks.

We report five exploratory data sets from ChatGPT, Gemini, DeepSeek, Qwen and Doubao across Europe, the US and China, including a memory experiment with two fictional shopper personas. Five patterns emerge:

1. Both ChatGPT and Doubao ask clarifying questions in over 90% of shopping answers, and clarification can change the recommended brand or even the category.
2. Monetization follows ownership of supply: Doubao embeds unlabeled cards from its sister marketplace in 79% of first answers; ChatGPT shows labeled ads outside the answer in 87%.
3. The brands AI ranks first reflect the evidence a platform relies on. Rankings match market share where expert ratings and sales agree (robot vacuums) and diverge where mass-market brands lead (US sunscreen and cat food).
4. Within ByteDance's ecosystem, Doubao's answer text reflects web content while its embedded Douyin product cards track Douyin sales. Even "the market" is plural: cat food has a different best seller on Douyin, JD.com and Tmall.
5. Today's AI memory makes recommendations more personal, but it does not yet amount to understanding the shopper.

All data are small-sample pilots; findings are directional.

### What's in this repository

```
paper/   the working paper (PDF, English and Chinese)
data/    codebook and coded answer records (see data/README.md)
code/    scripts for the metrics used in the paper (see code/README.md)
```

### Reproduce the metrics

```bash
pip install -r code/requirements.txt
python code/metrics.py data/sample_answers.csv --brand "La Roche-Posay"
python code/brand_gap.py
```

### How to cite

Use the **"Cite this repository"** button on the right side of this page, or:

> Li, J. (2026). *People Ask AI: Intent Commerce and How Conversational AI Turns Questions into Purchases* (Working Paper v2). HollyGlobe AI.

### Disclosures

- **Interests.** The author's company provides GEO (generative engine optimization) and AI advertising services. One data set comes from the company's own monitoring tool; client brands are anonymized and no client data are published here.
- **AI assistance.** AI tools were used for coding answers from screenshots, drafting, translation and editing. The author designed the study, ran the tests, checked the coding and is responsible for all content.
- **Testing.** Ads were recorded but never clicked. Screenshots are not published because they may show account details.

### License

Paper and data: [CC BY 4.0](LICENSE). Code: [MIT](LICENSE-CODE).

### Contact

Jack Li · jack@hollyglobe.com · [www.hollyglobe.com](https://www.hollyglobe.com)
Corrections and replications are welcome: open an issue on this repository.

---

## 中文

### 阅读论文

| 版本 | 文件 | 其他平台 |
|---|---|---|

| 英文 | [paper/Intent_Commerce_Working_Paper_v2_EN.pdf](paper/Intent_Commerce_Working_Paper_v2_EN.pdf) | SSRN：*https://papers.ssrn.com/abstract=7828782* |

| 中文 | [paper/Intent_Commerce_Working_Paper_v2_ZH.pdf](paper/Intent_Commerce_Working_Paper_v2_ZH.pdf) | 中文预印本：*待补链接* |

以英文版为准。中文版是面向中文读者单独写作的平行版本，不是逐句翻译。

### 摘要

生成式 AI 正在改变消费者获取商品信息、做出购买决策的方式。本文提出"意图电商"（Intent Commerce）的理论框架：在货架电商的"人找货"、兴趣电商的"货找人"之后，AI 通过对话理解并澄清用户的消费意图，再推荐商品、连接交易，形成第三种连接方式，本文概括为"人找 AI"：消费者越来越依靠 AI 获取购物信息和推荐，由 AI 替他们完成筛选。货找人靠猜，人找 AI 靠问。

本文用五组探索性数据做初步检验，覆盖 ChatGPT、Gemini、DeepSeek、千问和豆包，以及一项用两个虚构人设做的记忆实验。初步结果有五点：

1. 两类平台面对购物提问都会主动追问，追问率都在九成以上，澄清会改变推荐的品牌甚至品类。
2. 变现位置取决于平台是否拥有供给：豆包把抖音商城商品卡嵌进回答（首轮 79%），ChatGPT 把带标注的广告放在回答之外（87%）。
3. AI 的品牌排序取决于平台采信的证据源：专家评价与销量一致的品类（扫地机器人）高度吻合，大众品牌主导的品类（美国防晒霜、猫粮）明显偏离。
4. 在字节跳动体系内，豆包的文字推荐反映网上内容，嵌入的抖音商品卡更接近抖音成交；猫粮在抖音、京东、天猫的"销量第一"各不相同。
5. 当下 AI 应用的记忆让推荐更个性化，但还不等于懂人。

所有数据都来自小样本预测试，结论只具有方向性。

### 仓库内容

- `paper/`：论文 PDF（英文、中文）
- `data/`：编码规则与编码记录（见 data/README.md）
- `code/`：论文指标的计算脚本（见 code/README.md）

### 引用

点本页右侧的 **"Cite this repository"**，或按以下格式引用：

> 李佐生（2026）。《从人找货、货找人到人找 AI：意图电商的理论框架与跨平台初步证据》（工作论文 V2）。荷里购科技（HollyGlobe AI）。

### 声明

- **利益相关：**作者所在公司提供 GEO 和 AI 广告服务。其中一组数据来自公司自有监测系统，客户品牌已匿名，本仓库不公开任何客户数据。
- **AI 辅助：**根据截图编码回答、写作、翻译和编辑使用了 AI 工具。研究设计和测试执行由作者完成，编码结果经作者核对，作者对全部内容负责。
- **测试规范：**测试中只记录广告，从不点击。截图可能包含账号信息，因此不公开。

### 许可

论文与数据：[CC BY 4.0](LICENSE)；代码：[MIT](LICENSE-CODE)。

### 联系

李佐生 · jack@hollyglobe.com · [www.hollyglobe.com](https://www.hollyglobe.com)
欢迎纠错和复现：请在本仓库提交 Issue。
