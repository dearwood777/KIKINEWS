---
layout: default
title: "Horizon Summary: 2026-12-27 (ZH)"
date: 2026-12-27
lang: zh
---

> 从 57 条内容中筛选出 16 条重要资讯。

---

**科技新闻**
1. [Nvidia AI 芯片占 EUV 容量 6–9%](#item-tech-news-1) ⭐️ 8.0/10
2. [Asahi Linux Progress Linux 7.4](#item-tech-news-2) ⭐️ 8.0/10
3. [SHA‑512 38 轮碰撞攻击成本大幅降低](#item-tech-news-3) ⭐️ 8.0/10
4. [Google 加强 Gemini 以防止破解加密](#item-tech-news-4) ⭐️ 8.0/10
5. [韩国“全民 AI”上线 12 天频出常识错误，三大企业追加训练整改](#item-tech-news-5) ⭐️ 8.0/10
6. [JSON Huang: an algorithm for parsing JSON on GPUs](#item-tech-news-6) ⭐️ 7.0/10
7. [Asia-Pacific ends 2026 on high cyber alert](#item-tech-news-7) ⭐️ 7.0/10
8. [Anthropic 为 Claude 推出可添加到主屏的自定义小组件](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenAI 称其 AI 已证明 BSD 猜想更强形式](#item-tech-news-9) ⭐️ 6.0/10

**国际要闻**
1. [Funeral held for Hezbollah commander killed in Israeli strike](#item-world-news-1) ⭐️ 8.0/10
2. [尼日利亚总统竞选中经济困境加剧](#item-world-news-2) ⭐️ 8.0/10
3. [Burnham vows to speed up efforts to hand frozen Russian assets to Kyiv](#item-world-news-3) ⭐️ 8.0/10
4. [Israel escalates military action in Lebanon with airstrikes aimed at Hezbollah](#item-world-news-4) ⭐️ 8.0/10
5. [Powerful storm poised to hit US east coast amid busy holiday travel season](#item-world-news-5) ⭐️ 7.0/10
6. [Serbia&\#x27;s student-led movement declares victory in presidential election](#item-world-news-6) ⭐️ 6.0/10
7. [Record Himalayan snow and rain raises threat of avalanches and landslides](#item-world-news-7) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Nvidia AI 芯片占 EUV 容量 6–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 8.0/10

Nvidia 的 AI 芯片生产现在占全球 EUV 光刻容量的 6–9%，较 2023 年的 1% 大幅提升，显示出对有限 EUV 资源的日益依赖。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** EUV 光刻是制造最小晶体管节点的关键工艺，广泛用于 AI 加速器的生产。Nvidia 的 Blackwell GPU 依赖 EUV，且公司已预订并使用了全球有限 EUV 产能的相当比例。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51073598">Nvidia &#x27;s AI chips use 6 – 9 % of world EUV capacity , up... | Hacker News</a></li>
<li><a href="https://www.linkedin.com/posts/bytestrike_bytestrike-activity-7426556148910133248-jJbp">Nvidia , TSMC, and AI Infrastructure: $600B CapEx Risk... | LinkedIn</a></li>

</ul>
</details>

**标签**: `#hardware`, `#AI chips`, `#EUV lithography`, `#supply chain`

---

<a id="item-tech-news-2"></a>
### [Asahi Linux Progress Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

A detailed progress report on Asahi Linux 7.4, highlighting substantial hardware support advances for Apple Silicon.

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**标签**: `#Asahi Linux`, `#Apple Silicon`, `#Linux`, `#Open Source`, `#Hardware Support`

---

<a id="item-tech-news-3"></a>
### [SHA‑512 38 轮碰撞攻击成本大幅降低](https://eprint.iacr.org/2026/3595) ⭐️ 8.0/10

研究人员公布了针对 SHA‑512 的 38 轮碰撞攻击，攻击成本从 2^99 降至 2^53.58（约 1,479 V100‑小时），相当于将有效轮数从 80 轮降至 38 轮。该攻击仅适用于弱化版本，尚未突破完整的 80 轮 SHA‑512。研究还指出相同方法可用于 SHA‑256 的 38‑39 轮，进一步削弱其安全边际。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「先前的哈希函数攻击研究」** SHA‑512 属于 SHA‑2 系列，采用 80 轮迭代；早期对 MD5 与 SHA‑1 的攻击（如 2005 年 Wang、Yu 等人成功构造 MD5 碰撞）已证明在 10 年内可破坏旧算法，提示对新算法的持续关注。

**「影响」** 安全评估人员需重新评估使用 SHA‑512 的系统安全边际，可能需要迁移至完整轮数或更强的哈希方案。

**「社区讨论」** 评论者指出，尽管进展显著，但 AI 的加速并未导致完整算法被破解，且 38 轮攻击仍远离实际可行性。

<details><summary>参考链接</summary>
<ul>
<li><a href="http://merlot.usc.edu/csac-f06/papers/Wang05a.pdf">md5-Euro-Final - University of Southern California</a></li>
<li><a href="https://www.researchgate.net/publication/225230142_How_to_Break_MD5_and_Other_Hash_Functions">(PDF) How to Break MD5 and Other Hash Functions - ResearchGate</a></li>
<li><a href="https://www.sciencedirect.com/science/article/pii/S1742287605000058">MD5 collisions and the impact on computer forensics ...</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#hash-functions`, `#security`, `#cryptanalysis`, `#SHA-512`

---

<a id="item-tech-news-4"></a>
### [Google 加强 Gemini 以防止破解加密](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) ⭐️ 8.0/10

Google 宣布在 Gemini AI 模型中加入安全防护，阻止其生成可用于破解广泛使用的加密方案的内容。此举是对 NSA 等机构警告的回应，也是行业联合声明推动后量子密码学的延伸。该功能已在最新 Gemini 版本中启用，适用于所有使用该模型的开发者。

rss · TechCrunch · 12月27日 19:32

**「背景」** 在 2026 年 12 月，Google 与其他科技巨头发布联合声明，呼吁加速向后量子密码学过渡，以应对潜在的加密威胁。该声明为 Google 近期宣布在 Gemini AI 上加入防护措施以防止破坏常用密码方案提供了背景。

**「影响」** 开发者在使用 Gemini 进行加密相关任务时，可放心模型不会提供破坏加密的指令或代码，从而降低安全风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://outspokendigest.com/article/ai-and-tech-giants-joint-statement-post-quantum-cryptography-nsa-guidance-december-2026">Anthropic, OpenAI, Google Joint Statement on Encryption</a></li>
<li><a href="https://witscode.com/blogs/post-quantum-cryptography-joint-statement">Post - Quantum Cryptography Joint Statement : What It Means</a></li>
<li><a href="https://hackernoon.com/anthropic-apple-google-microsoft-openai-and-others-issue-joint-post-quantum-cryptography-warning">hackernoon.com/anthropic-apple- google -microsoft-openai-and-others...</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#AI security`, `#Google`, `#Gemini`, `#policy`

---

<a id="item-tech-news-5"></a>
### [韩国“全民 AI”上线 12 天频出常识错误，三大企业追加训练整改](https://www.yna.co.kr/view/AKR20261227046500017?section=search) ⭐️ 8.0/10

South Korea’s nationwide AI service has shown frequent factual errors, leading major companies to add targeted training data to improve accuracy.

telegram · zaihuapd · 12月27日 12:55

**标签**: `#AI`, `#Large Language Models`, `#AI Safety`, `#Training Data`, `#Korean Tech`

---

<a id="item-tech-news-6"></a>
### [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

A technical deep‑dive into a GPU‑accelerated JSON parser that may outperform simdjson, offering significant performance insights for data‑centric software engineering.

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**标签**: `#GPU`, `#JSON parsing`, `#performance`, `#high‑performance computing`, `#data processing`

---

<a id="item-tech-news-7"></a>
### [Asia-Pacific ends 2026 on high cyber alert](https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/) ⭐️ 7.0/10

AI‑driven cyberattacks hit over 50 Chinese payment firms, marking a notable rise in financial system threats and exposing ERP security risks.

rss · TechCrunch · 12月27日 17:00

**标签**: `#cybersecurity`, `#AI`, `#financial systems`, `#ERP`, `#Asia-Pacific`

---

<a id="item-tech-news-8"></a>
### [Anthropic 为 Claude 推出可添加到主屏的自定义小组件](https://www.wired.com/story/its-official-im-a-widget-guy-now-anthropic-claude/) ⭐️ 6.0/10

Anthropic introduces paid‑only custom widgets for Claude, allowing mobile users to add AI‑generated widgets to their home screens, but the feature is still in testing and offers limited technical depth.

telegram · zaihuapd · 12月27日 11:42

**标签**: `#AI`, `#Claude`, `#Widgets`, `#Mobile`, `#Anthropic`

---

<a id="item-tech-news-9"></a>
### [OpenAI 称其 AI 已证明 BSD 猜想更强形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 6.0/10

Unverified claim that OpenAI’s AI solved a stronger form of the BSD conjecture, a Millennium Prize problem.

telegram · zaihuapd · 12月27日 13:53

**标签**: `#AI`, `#Mathematics`, `#OpenAI`, `#Millennium Prize`, `#BSD Conjecture`

---

## 国际要闻

<a id="item-world-news-1"></a>
### [Funeral held for Hezbollah commander killed in Israeli strike](https://www.bbc.co.uk/news/articles/cw5yy4l24873o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

A senior Hezbollah commander was killed in an Israeli strike, prompting a funeral in Beirut that drew large crowds.

rss · BBC World · 12月27日 17:51

**标签**: `#Hezbollah`, `#Israel`, `#Lebanon`, `#military`, `#conflict`

---

<a id="item-world-news-2"></a>
### [尼日利亚总统竞选中经济困境加剧](https://www.theguardian.com/world/2026/dec/26/nigera-election-economic-hardship-bola-tinubu) ⭐️ 8.0/10

在 2026 年 12 月 22 日，尼日利亚河流州与贝伊尔萨州边境附近的警官 Sgt Sunday 在私人汽车前停下，要求免费搭乘前往市场，以便给工作用的充电手电筒充电。Sgt Sunday 表示，因燃油价格上涨和工资未发，他正为家庭生计发愁。与此同时，尼日利亚总统博拉·蒂努比正积极竞选连任，媒体报道显示，经济困境、治安恶化和电力中断已成为选民普遍不满的主要原因。

rss · The Guardian World · 12月27日 11:27

**「尼日利亚总统选举前的经济背景」** 自 2023 年上任以来，博拉·蒂努比执政期间，尼日利亚面临严重的生活成本危机，导致公众对政府的信任度下降。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/ck5ynyw527wdo">Bola Tinubu: Can Nigeria&#x27;s president regain voters&#x27; trust ...</a></li>

</ul>
</details>

**标签**: `#Nigeria`, `#Election`, `#Bola Tinubu`, `#Economic Hardship`, `#Politics`

---

<a id="item-world-news-3"></a>
### [Burnham vows to speed up efforts to hand frozen Russian assets to Kyiv](https://www.theguardian.com/world/2026/dec/27/andy-burnham-raise-efforts-to-hand-frozen-russian-assets-to-kyiv) ⭐️ 8.0/10

UK politician Andy Burnham pledges to speed up the release of £223 bn in frozen Russian assets to Ukraine amid renewed Russian attacks after a ceasefire.

rss · The Guardian World · 12月27日 12:44

**标签**: `#Ukraine war`, `#frozen Russian assets`, `#UK politics`, `#international finance`, `#ceasefire`

---

<a id="item-world-news-4"></a>
### [Israel escalates military action in Lebanon with airstrikes aimed at Hezbollah](https://www.theguardian.com/world/2026/dec/27/israel-escalates-military-action-in-lebanon-with-airstrikes-aimed-at-hezbollah) ⭐️ 8.0/10

Israel has launched airstrikes in Lebanon’s Bekaa region targeting Hezbollah positions, escalating tensions between the two parties.

rss · The Guardian World · 12月27日 18:18

**标签**: `#Israel`, `#Lebanon`, `#Hezbollah`, `#military escalation`, `#airstrikes`

---

<a id="item-world-news-5"></a>
### [Powerful storm poised to hit US east coast amid busy holiday travel season](https://www.theguardian.com/us-news/2026/dec/27/noreaster-storm-busy-holiday-travel-season) ⭐️ 7.0/10

A powerful nor&\#x27;easter is projected to strike 14 US east coast states with heavy rain and strong winds during the holiday travel season.

rss · The Guardian World · 12月27日 20:55

**标签**: `#weather`, `#nor&\#x27;easter`, `#US east coast`, `#holiday travel`, `#storm`

---

<a id="item-world-news-6"></a>
### [Serbia&\#x27;s student-led movement declares victory in presidential election](https://www.bbc.co.uk/news/articles/cw2447qzr0vro?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

Serbia’s student-led movement claims victory in the presidential election, with preliminary results showing their candidate winning over 80% of the vote.

rss · BBC World · 12月27日 21:08

**标签**: `#Serbia`, `#presidential election`, `#student movement`, `#politics`

---

<a id="item-world-news-7"></a>
### [Record Himalayan snow and rain raises threat of avalanches and landslides](https://www.bbc.co.uk/news/articles/cq788x74yjz2o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

Record snowfall and rain in the western Himalayas triggered avalanches and landslides, killing at least 12 people and disrupting travel.

rss · BBC World · 12月27日 18:18

**标签**: `#Himalayas`, `#Avalanches`, `#India`, `#Natural disaster`, `#Weather`

---