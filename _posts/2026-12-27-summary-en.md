---
layout: default
title: "Horizon Summary: 2026-12-27 (EN)"
date: 2026-12-27
lang: en
---

> From 57 items, 16 important content pieces were selected

---

**Technology News**
1. [Nvidia AI Chips Now Consume 6–9% of Global EUV Capacity](#item-tech-news-1) ⭐️ 8.0/10
2. [Asahi Linux Progress Linux 7.4](#item-tech-news-2) ⭐️ 8.0/10
3. [SHA‑512 Collision Attacks Reduce Cost to 2^53.58 for 38 Rounds](#item-tech-news-3) ⭐️ 8.0/10
4. [Google Adds Guardrails to Gemini to Protect Cryptography](#item-tech-news-4) ⭐️ 8.0/10
5. [韩国“全民 AI”上线 12 天频出常识错误，三大企业追加训练整改](#item-tech-news-5) ⭐️ 8.0/10
6. [JSON Huang: an algorithm for parsing JSON on GPUs](#item-tech-news-6) ⭐️ 7.0/10
7. [Asia-Pacific ends 2026 on high cyber alert](#item-tech-news-7) ⭐️ 7.0/10
8. [Anthropic 为 Claude 推出可添加到主屏的自定义小组件](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenAI 称其 AI 已证明 BSD 猜想更强形式](#item-tech-news-9) ⭐️ 6.0/10

**World News**
1. [Funeral held for Hezbollah commander killed in Israeli strike](#item-world-news-1) ⭐️ 8.0/10
2. [Nigeria&\#x27;s Tinubu Campaign Amid Economic Hardship](#item-world-news-2) ⭐️ 8.0/10
3. [Burnham vows to speed up efforts to hand frozen Russian assets to Kyiv](#item-world-news-3) ⭐️ 8.0/10
4. [Israel escalates military action in Lebanon with airstrikes aimed at Hezbollah](#item-world-news-4) ⭐️ 8.0/10
5. [Powerful storm poised to hit US east coast amid busy holiday travel season](#item-world-news-5) ⭐️ 7.0/10
6. [Serbia&\#x27;s student-led movement declares victory in presidential election](#item-world-news-6) ⭐️ 6.0/10
7. [Record Himalayan snow and rain raises threat of avalanches and landslides](#item-world-news-7) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Nvidia AI Chips Now Consume 6–9% of Global EUV Capacity](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 8.0/10

Nvidia’s AI chip production now accounts for roughly 6–9 % of worldwide EUV lithography capacity, up from about 1 % in 2023. The share is measured against the total EUV output of ASML, the sole commercial EUV supplier, and reflects the company’s ramp‑up of 3‑nm and 2‑nm nodes. The increase signals a tightening of the EUV supply chain and a growing reliance on a single lithography vendor.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「EUV Lithography Context」** EUV lithography is the high‑resolution process that enables sub‑10‑nm nodes used in modern AI accelerators, and the global EUV capacity is limited and largely controlled by a handful of fabs. Because of this scarcity, a single customer’s share of EUV capacity can have a significant impact on the supply of advanced chips.

**「Impact」** The higher EUV share may constrain Nvidia’s ability to scale new AI processors, potentially raising costs and delaying product launches, and could expose the broader AI ecosystem to supply disruptions if the Dutch supplier faces outages or geopolitical pressure.

**「Community Discussion」** Commenters highlighted that the concentration of EUV capacity in a single Dutch company creates a single point of failure, suggesting that geopolitical actions against that supplier could slow AI development.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51073598">Nvidia &#x27;s AI chips use 6 – 9 % of world EUV capacity , up... | Hacker News</a></li>

</ul>
</details>

**Tags**: `#hardware`, `#AI chips`, `#EUV lithography`, `#supply chain`

---

<a id="item-tech-news-2"></a>
### [Asahi Linux Progress Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

A detailed progress report on Asahi Linux 7.4, highlighting substantial hardware support advances for Apple Silicon.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**Tags**: `#Asahi Linux`, `#Apple Silicon`, `#Linux`, `#Open Source`, `#Hardware Support`

---

<a id="item-tech-news-3"></a>
### [SHA‑512 Collision Attacks Reduce Cost to 2^53.58 for 38 Rounds](https://eprint.iacr.org/2026/3595) ⭐️ 8.0/10

Researchers have published a collision attack on a weakened 38‑round version of SHA‑512 that cuts the cost of finding a collision from 2^99 to 2^53.58, roughly 1,479 V100‑GPU hours. The attack does not break the full 80‑round SHA‑512, but it halves the effective rounds and demonstrates a significant advance in SHA‑2 cryptanalysis.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background on SHA-512 and prior hash attacks」** SHA‑512 is an 80‑round hash function in the SHA‑2 family, designed to be resistant to collision attacks. Earlier work by Wang, Yu, and others broke MD5 and SHA‑1 in 2005, showing that even widely used hash functions can be compromised. These successes set the stage for ongoing research into weaker versions of SHA‑2, such as the 38‑round attacks reported here.

**「Impact」** The reduced cost narrows the security margin of SHA‑512, meaning that security assessments and future cryptographic designs may need to account for a lower effective strength when considering potential collision attacks.

**「Community Discussion」** Commentators noted the progress but emphasized that 38‑round SHA‑512 is a heavily weakened variant; the attack is far from breaking the full algorithm. Some highlighted the rapid improvement pace, attributing it to AI‑driven research, while others cautioned against overreacting to a theoretical attack that remains impractical for the complete hash.

<details><summary>References</summary>
<ul>
<li><a href="http://merlot.usc.edu/csac-f06/papers/Wang05a.pdf">md5-Euro-Final - University of Southern California</a></li>
<li><a href="https://www.researchgate.net/publication/225230142_How_to_Break_MD5_and_Other_Hash_Functions">(PDF) How to Break MD5 and Other Hash Functions - ResearchGate</a></li>
<li><a href="https://www.sciencedirect.com/science/article/pii/S1742287605000058">MD5 collisions and the impact on computer forensics ...</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#hash-functions`, `#security`, `#cryptanalysis`, `#SHA-512`

---

<a id="item-tech-news-4"></a>
### [Google Adds Guardrails to Gemini to Protect Cryptography](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) ⭐️ 8.0/10

Google announced that it will add guardrails to its Gemini AI models so they cannot be used to break widely used cryptographic schemes. The change follows a NSA statement and a joint industry statement urging a shift to post‑quantum cryptography. The guardrails are a technical safeguard that restricts Gemini’s ability to generate code or queries that could compromise standard encryption algorithms.

rss · TechCrunch · Dec 27, 19:32

**「Context of the Joint Post‑Quantum Cryptography Statement」** Earlier in December 2026, Google and seven other AI and tech firms issued a joint statement urging rapid adoption of post‑quantum cryptography in response to NSA guidance, highlighting the need to protect encryption against emerging quantum threats.

**「Impact」** The safeguard means developers and security researchers can rely on Gemini not to produce exploits against common cryptographic primitives, reducing the risk of accidental or malicious cryptographic attacks.

<details><summary>References</summary>
<ul>
<li><a href="https://outspokendigest.com/article/ai-and-tech-giants-joint-statement-post-quantum-cryptography-nsa-guidance-december-2026">Anthropic, OpenAI, Google Joint Statement on Encryption</a></li>
<li><a href="https://witscode.com/blogs/post-quantum-cryptography-joint-statement">Post - Quantum Cryptography Joint Statement : What It Means</a></li>
<li><a href="https://hackernoon.com/anthropic-apple-google-microsoft-openai-and-others-issue-joint-post-quantum-cryptography-warning">hackernoon.com/anthropic-apple- google -microsoft-openai-and-others...</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#AI security`, `#Google`, `#Gemini`, `#policy`

---

<a id="item-tech-news-5"></a>
### [韩国“全民 AI”上线 12 天频出常识错误，三大企业追加训练整改](https://www.yna.co.kr/view/AKR20261227046500017?section=search) ⭐️ 8.0/10

South Korea’s nationwide AI service has shown frequent factual errors, leading major companies to add targeted training data to improve accuracy.

telegram · zaihuapd · Dec 27, 12:55

**Tags**: `#AI`, `#Large Language Models`, `#AI Safety`, `#Training Data`, `#Korean Tech`

---

<a id="item-tech-news-6"></a>
### [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

A technical deep‑dive into a GPU‑accelerated JSON parser that may outperform simdjson, offering significant performance insights for data‑centric software engineering.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**Tags**: `#GPU`, `#JSON parsing`, `#performance`, `#high‑performance computing`, `#data processing`

---

<a id="item-tech-news-7"></a>
### [Asia-Pacific ends 2026 on high cyber alert](https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/) ⭐️ 7.0/10

AI‑driven cyberattacks hit over 50 Chinese payment firms, marking a notable rise in financial system threats and exposing ERP security risks.

rss · TechCrunch · Dec 27, 17:00

**Tags**: `#cybersecurity`, `#AI`, `#financial systems`, `#ERP`, `#Asia-Pacific`

---

<a id="item-tech-news-8"></a>
### [Anthropic 为 Claude 推出可添加到主屏的自定义小组件](https://www.wired.com/story/its-official-im-a-widget-guy-now-anthropic-claude/) ⭐️ 6.0/10

Anthropic introduces paid‑only custom widgets for Claude, allowing mobile users to add AI‑generated widgets to their home screens, but the feature is still in testing and offers limited technical depth.

telegram · zaihuapd · Dec 27, 11:42

**Tags**: `#AI`, `#Claude`, `#Widgets`, `#Mobile`, `#Anthropic`

---

<a id="item-tech-news-9"></a>
### [OpenAI 称其 AI 已证明 BSD 猜想更强形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 6.0/10

Unverified claim that OpenAI’s AI solved a stronger form of the BSD conjecture, a Millennium Prize problem.

telegram · zaihuapd · Dec 27, 13:53

**Tags**: `#AI`, `#Mathematics`, `#OpenAI`, `#Millennium Prize`, `#BSD Conjecture`

---

## World News

<a id="item-world-news-1"></a>
### [Funeral held for Hezbollah commander killed in Israeli strike](https://www.bbc.co.uk/news/articles/cw5yy4l24873o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

A senior Hezbollah commander was killed in an Israeli strike, prompting a funeral in Beirut that drew large crowds.

rss · BBC World · Dec 27, 17:51

**Tags**: `#Hezbollah`, `#Israel`, `#Lebanon`, `#military`, `#conflict`

---

<a id="item-world-news-2"></a>
### [Nigeria&\#x27;s Tinubu Campaign Amid Economic Hardship](https://www.theguardian.com/world/2026/dec/26/nigera-election-economic-hardship-bola-tinubu) ⭐️ 8.0/10

President Bola Tinubu is campaigning for re‑election in Nigeria as voters face a cost‑of‑living crisis, deteriorating security and frequent power cuts. On 22 December, a police officer named Sunday at the Rivers‑Bayelsa border flagged down a private car to get a free ride to a market so he could charge duty torches, citing unpaid salary and rising fuel prices.

rss · The Guardian World · Dec 27, 11:27

**「Background: Tinubu’s first term and economic context」** Bola Tinubu assumed the presidency in 2023 after winning that year’s election.  His first term has been marked by rising inflation, frequent power outages and security concerns, all of which have become central issues in the forthcoming 2027 election.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/ck5ynyw527wdo">Bola Tinubu: Can Nigeria&#x27;s president regain voters&#x27; trust ...</a></li>
<li><a href="https://www.bbc.co.uk/news/articles/ck5ynyw527wdo">Bola Tinubu: Can Nigeria&#x27;s president regain voters&#x27; trust ...</a></li>

</ul>
</details>

**Tags**: `#Nigeria`, `#Election`, `#Bola Tinubu`, `#Economic Hardship`, `#Politics`

---

<a id="item-world-news-3"></a>
### [Burnham vows to speed up efforts to hand frozen Russian assets to Kyiv](https://www.theguardian.com/world/2026/dec/27/andy-burnham-raise-efforts-to-hand-frozen-russian-assets-to-kyiv) ⭐️ 8.0/10

UK politician Andy Burnham pledges to speed up the release of £223 bn in frozen Russian assets to Ukraine amid renewed Russian attacks after a ceasefire.

rss · The Guardian World · Dec 27, 12:44

**Tags**: `#Ukraine war`, `#frozen Russian assets`, `#UK politics`, `#international finance`, `#ceasefire`

---

<a id="item-world-news-4"></a>
### [Israel escalates military action in Lebanon with airstrikes aimed at Hezbollah](https://www.theguardian.com/world/2026/dec/27/israel-escalates-military-action-in-lebanon-with-airstrikes-aimed-at-hezbollah) ⭐️ 8.0/10

Israel has launched airstrikes in Lebanon’s Bekaa region targeting Hezbollah positions, escalating tensions between the two parties.

rss · The Guardian World · Dec 27, 18:18

**Tags**: `#Israel`, `#Lebanon`, `#Hezbollah`, `#military escalation`, `#airstrikes`

---

<a id="item-world-news-5"></a>
### [Powerful storm poised to hit US east coast amid busy holiday travel season](https://www.theguardian.com/us-news/2026/dec/27/noreaster-storm-busy-holiday-travel-season) ⭐️ 7.0/10

A powerful nor&\#x27;easter is projected to strike 14 US east coast states with heavy rain and strong winds during the holiday travel season.

rss · The Guardian World · Dec 27, 20:55

**Tags**: `#weather`, `#nor&\#x27;easter`, `#US east coast`, `#holiday travel`, `#storm`

---

<a id="item-world-news-6"></a>
### [Serbia&\#x27;s student-led movement declares victory in presidential election](https://www.bbc.co.uk/news/articles/cw2447qzr0vro?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

Serbia’s student-led movement claims victory in the presidential election, with preliminary results showing their candidate winning over 80% of the vote.

rss · BBC World · Dec 27, 21:08

**Tags**: `#Serbia`, `#presidential election`, `#student movement`, `#politics`

---

<a id="item-world-news-7"></a>
### [Record Himalayan snow and rain raises threat of avalanches and landslides](https://www.bbc.co.uk/news/articles/cq788x74yjz2o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

Record snowfall and rain in the western Himalayas triggered avalanches and landslides, killing at least 12 people and disrupting travel.

rss · BBC World · Dec 27, 18:18

**Tags**: `#Himalayas`, `#Avalanches`, `#India`, `#Natural disaster`, `#Weather`

---