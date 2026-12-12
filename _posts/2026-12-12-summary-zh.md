---
layout: default
title: "Horizon Summary: 2026-12-12 (ZH)"
date: 2026-12-12
lang: zh
---

> 从 54 条内容中筛选出 16 条重要资讯。

---

**科技新闻**
1. [联发科 AP 驱动漏洞：WPA2/WPA3 认证绕过与 SAE 密钥恢复](#item-tech-news-1) ⭐️ 8.0/10
2. [Can Rivian’s adventurous spirit survive the robotaxi era?](#item-tech-news-2) ⭐️ 8.0/10
3. [The abc conjecture \[pdf\]](#item-tech-news-3) ⭐️ 7.0/10
4. [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers](#item-tech-news-4) ⭐️ 7.0/10
5. [日本 CA 证书颁发机构签发缺陷证书，101 万张证书受影响](#item-tech-news-5) ⭐️ 7.0/10
6. [Google may have paused its work with data labeling startup Mercor](#item-tech-news-6) ⭐️ 6.0/10
7. [OpenAI reportedly sees major revenue slowdown](#item-tech-news-7) ⭐️ 6.0/10

**国际要闻**
1. [Trump raises voice at Zelenskyy and urges trip to Moscow in tense phone call, FT reports](#item-world-news-1) ⭐️ 8.0/10
2. [英国寻求特朗普支持贫困国家债务减免](#item-world-news-2) ⭐️ 8.0/10
3. [塞尔维亚爆炸厂爆炸致 11 人死亡，1700 多人受伤](#item-world-news-3) ⭐️ 8.0/10
4. [普伊格蒙特归国后再次呼吁加泰罗尼亚独立](#item-world-news-4) ⭐️ 7.0/10
5. [英国核能机构因网络安全漏洞暂停运营](#item-world-news-5) ⭐️ 7.0/10
6. [£90bn of water firms’ debts could be reclassified as UK government’s](#item-world-news-6) ⭐️ 7.0/10
7. [Details emerge of deadly Milwaukee mosque shooting – and heroic response of security guards](#item-world-news-7) ⭐️ 7.0/10
8. [Ryanair and Jet2 hit by data breach on 575,000 passengers](#item-world-news-8) ⭐️ 6.0/10
9. [Belgian prime minister resigns after failure to agree cost-cutting budget](#item-world-news-9) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [联发科 AP 驱动漏洞：WPA2/WPA3 认证绕过与 SAE 密钥恢复](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

联发科 mt\_wifi 驱动存在严重漏洞，攻击者可绕过 WPA2/WPA3 认证、恢复 SAE 会话密钥，并在预认证阶段触发路由器重启导致 DoS。该缺陷已在多款路由器和 AP 上验证，影响范围广泛。

hackernews · throwaway887228 · 12月12日 17:42 · [社区讨论](https://news.ycombinator.com/item?id=50867581)

**「背景」** 联发科的 mt\_wifi 驱动在内核层实现 WPA2/WPA3 认证、4‑way 握手、SAE 与 WPS，而非依赖 hostapd。该驱动在 GL.iNet GL‑MT6000 等设备上被发现存在可绕过认证、恢复 WPA3 会话密钥以及在预认证阶段触发 DoS 的漏洞。

**「影响」** 受影响设备必须尽快发布固件补丁以阻止认证绕过和密钥泄露，未更新的设备面临被攻击者接入网络或导致服务中断的风险。

**「社区讨论」** 评论指出 WPS 相关漏洞仍可在禁用状态下利用，且联发科芯片广泛用于消费级和专业级路由器，强调需要及时更新固件以修复此安全缺陷。

<details><summary>参考链接</summary>
<ul>
<li>oss-security - MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more</li>
<li>oss-sec: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more</li>
<li>MediaTek Router Flaws Break WPA3 in 10 Seconds — Chip Dispatch</li>

</ul>
</details>

**标签**: `#security`, `#networking`, `#firmware`, `#Wi‑Fi`

---

<a id="item-tech-news-2"></a>
### [Can Rivian’s adventurous spirit survive the robotaxi era?](https://techcrunch.com/2026/12/12/can-rivians-adventurous-spirit-survive-the-robotaxi-era/) ⭐️ 8.0/10

Rivian 推出新款 D2 robotaxi，使其跻身新兴的自动驾驶网约车市场，凸显出战略和技术层面的深远影响。

rss · TechCrunch · 12月12日 18:06

**标签**: `#autonomous vehicles`, `#robotaxi`, `#Rivian`, `#Uber`, `#AI transportation`

---

<a id="item-tech-news-3"></a>
### [The abc conjecture \[pdf\]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 7.0/10

一份可能由 AI 辅助完成的 abc conjecture 形式化证明引发了极大关注，不过其验证结果仍存在不确定性。

hackernews · asdfologist · 12月12日 18:11 · [社区讨论](https://news.ycombinator.com/item?id=50867875)

**标签**: `#math`, `#ai`, `#formal verification`, `#lean`, `#number theory`

---

<a id="item-tech-news-4"></a>
### [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers](https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/) ⭐️ 7.0/10

来自 OpenAI 和 Anthropic 的前 AI 安全内部人士正在游说立法者，呼吁对其前雇主实施更严格的安全监管。

rss · TechCrunch · 12月12日 18:00

**标签**: `#AI safety`, `#policy`, `#regulation`, `#industry`

---

<a id="item-tech-news-5"></a>
### [日本 CA 证书颁发机构签发缺陷证书，101 万张证书受影响](https://bugzilla.mozilla.org/show_bug.cgi?id=2096366) ⭐️ 7.0/10

日本 CA SECOM Trust Systems 在 2026 年 10 月 30 日的 Bugzilla 报告中，发现其证书签发环境使用启动时间作为随机数生成器种子，导致证书序列号不够随机，约 101 万张证书受影响。SECOM 于 11 月 5 日更换生成器并移除时间依赖种子，之后签发的证书不再受影响。截至 11 月 30 日，仍有 143,179 张受影响证书有效。Mozilla 已通报此问题并跟踪修复。

telegram · zaihuapd · 12月12日 13:39

**「背景」** CA（证书颁发机构）负责为网站和服务颁发数字证书，验证其身份并建立安全连接。日本的 SECOM Trust Systems 是一家主要的 CA，向全球客户发行证书，并被多种平台（如浏览器和操作系统）信任。

**「影响」** 受影响的证书仍在有效期内，可能导致客户端无法验证服务器身份或被攻击者利用伪造证书。受影响的系统需要更新受影响证书或等待 CA 重新签发。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.arteria-net.com/en/business/casestudy/case030/">Secom Trust Systems Co., Ltd.｜ARTERIA Networks Corporation</a></li>

</ul>
</details>

**标签**: `#security`, `#certificates`, `#CA`, `#Mozilla`, `#bug`

---

<a id="item-tech-news-6"></a>
### [Google may have paused its work with data labeling startup Mercor](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/) ⭐️ 6.0/10

据报道 Google 已暂停与数据标注初创公司 Mercor 的合作，此举可能预示着行业变化，但并不属于技术创新。

rss · TechCrunch · 12月12日 20:50

**标签**: `#AI`, `#Data Labeling`, `#Google`, `#Industry News`

---

<a id="item-tech-news-7"></a>
### [OpenAI reportedly sees major revenue slowdown](https://techcrunch.com/2026/12/12/openai-reportedly-sees-major-revenue-slowdown/) ⭐️ 6.0/10

OpenAI 的营收放缓标志着这家领先 AI 企业的显著业务转变，这对行业利益相关者十分重要，但并不属于技术创新。

rss · TechCrunch · 12月12日 17:27

**标签**: `#OpenAI`, `#Revenue`, `#AI industry`, `#Business`

---

## 国际要闻

<a id="item-world-news-1"></a>
### [Trump raises voice at Zelenskyy and urges trip to Moscow in tense phone call, FT reports](https://www.theguardian.com/us-news/2026/dec/12/trump-zelenskyy-phone-call-ukraine-russia) ⭐️ 8.0/10

Trump 与 Zelenskyy 总统进行了紧张的通话并敦促其前往 Moscow，这标志着 Russia 与 Ukraine 冲突中一次值得注意的外交进展。

rss · The Guardian World · 12月12日 20:15

**标签**: `#US politics`, `#Ukraine`, `#Russia`, `#diplomacy`, `#Trump`

---

<a id="item-world-news-2"></a>
### [英国寻求特朗普支持贫困国家债务减免](https://www.theguardian.com/world/2026/dec/12/uk-seeks-trump-backing-for-major-debt-deal-for-poorer-countries) ⭐️ 8.0/10

英国财政部官员本周访问华盛顿，试图说服特朗普政府支持一项针对贫困国家的大规模债务减免计划。该计划由前首相戈登·布朗在其担任安迪·伯恩汉姆全球金融特别大使期间制定。此举是英国为即将担任的 G20 主席国做准备的外交努力。

rss · The Guardian World · 12月12日 17:00

**「英国 G20 主席计划与债务减免」** 英国正准备在 2027 年担任 G20 主席，计划推动贫困国家债务减免。前首相戈登·布朗担任全球金融特别特使，正在制定相关方案。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/world/2026/dec/12/uk-seeks-trump-backing-for-major-debt-deal-for-poorer-countries">UK seeks Trump backing for major debt deal for poorer countries</a></li>
<li><a href="https://debtjustice.org.uk/wp-content/uploads/2026/09/UK-G20-Presidency-briefing_09.26.pdf">The 2027 UK G20 Presidency: A Historic Opportunity for Action ...</a></li>
<li><a href="https://focus2030.org/en/g20-2027-the-u-k-presidency-and-the-urgent-challenges-of-debt-and-development-financing/">UK G20 Presidency 2027: Priorities and What to Watch</a></li>

</ul>
</details>

**标签**: `#International Finance`, `#Debt Relief`, `#UK`, `#Trump`, `#G20`

---

<a id="item-world-news-3"></a>
### [塞尔维亚爆炸厂爆炸致 11 人死亡，1700 多人受伤](https://news.google.com/rss/articles/CBMinAFBVV95cUxQZ3lDZ3EybG4zT2g0NEFVWmlqdkQ0YjVfY0swOGxyQ3Y5ZTVaZndwbXdHQy1aQ1VURlNZOFVPdnVJblJsQTBpczlIY2dPVGpwUktwc05UcFB1NXJLRkItWnozbVNpc2FudGRWaUZKYWlza2I4X0ptdV9EZHZfUEswbVpxa2Zkblg1RWUtYWlTTktYdnlRWGotd2VzZks?oc=5) ⭐️ 8.0/10

2026 年 12 月 12 日，塞尔维亚贝尔格莱德附近的爆炸物工厂发生大规模爆炸，造成 11 人死亡，超过 1700 人受伤。当地官员确认事故并呼吁巴里奇镇居民疏散以防止进一步爆炸。

google\_news · Reuters · 12月12日 18:08

**「工厂背景」** 巴里奇的 Prva Iskra 爆炸物工厂是塞尔维亚防务工业的重要设施，已有数十年历史，过去曾出现安全隐患。

**「后续影响」** 因爆炸风险，巴里奇镇数千名居民被迫撤离家园，地区安全局已加强监测并准备应急救援。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/12/serbia-live-explosion-at-serbia-defence-facility-injures-700">Serbia live: Blasts tear through explosives factory... | Al Jazeera</a></li>

</ul>
</details>

**标签**: `#Serbia`, `#industrial accident`, `#explosives plant`, `#casualties`, `#disaster`

---

<a id="item-world-news-4"></a>
### [普伊格蒙特归国后再次呼吁加泰罗尼亚独立](https://www.bbc.co.uk/news/articles/cjr4g9q5k1eko?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

前加泰罗尼亚主席卡尔斯·普伊格蒙特于 2026 年 12 月 12 日从布鲁塞尔自愿流亡九年后返回西班牙，并在巴塞罗那的加泰罗尼亚议会发表演讲，公开呼吁该地区独立。根据西班牙最高法院在 10 月的裁决，他可以无须担心被捕而归国。演讲中，他强调“国家需要保障未来”，并表示已有实现独立的方案。

rss · BBC World · 12月12日 13:56

**「背景」** 卡塔尔独立运动起源于加泰罗尼亚民族主义，旨在脱离西班牙；2017 年，普伊格德蒙特领导的独立运动被镇压；2026 年 10 月，西班牙最高法院裁定他可无拘束返回。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Catalan_independence_movement">Catalan independence movement - Wikipedia</a></li>
<li><a href="https://www.dw.com/en/catalan-separatist-puigdemont-lands-in-spain-as-power-shifts-in-madrid/a-80207334">Catalan separatist Puigdemont lands in a changing Spain</a></li>

</ul>
</details>

**标签**: `#Catalonia`, `#Spain`, `#independence`, `#Puigdemont`, `#politics`

---

<a id="item-world-news-5"></a>
### [英国核能机构因网络安全漏洞暂停运营](https://www.theguardian.com/technology/2026/dec/12/uk-nuclear-research-agency-cybersecurity-breach) ⭐️ 7.0/10

英国原子能局（UK Atomic Energy Authority）在本周确认遭遇网络安全漏洞，已暂停一系列运营并关闭部分 Microsoft 服务。该机构已在网站上发布公告，但尚未透露攻击原因或可能的攻击者。

rss · The Guardian World · 12月12日 16:29

**「英国原子能局背景」** 英国原子能局（UKAEA）是英国政府研究机构，成立于 1954 年，负责核能与聚变能源研发，现主导 Culham 的聚变实验。

**「直接影响」** 由于暂停运营，英国核能研究机构的部分项目和日常工作被迫中断，导致相关科研和维护活动受到延误。

<details><summary>参考链接</summary>
<ul>
<li>United Kingdom Atomic Energy Authority - Wikipedia</li>
<li>UK Atomic Energy Authority (UKAEA): from fission to fusion</li>

</ul>
</details>

**标签**: `#cybersecurity`, `#nuclear`, `#UK`, `#government`, `#national security`

---

<a id="item-world-news-6"></a>
### [£90bn of water firms’ debts could be reclassified as UK government’s](https://www.theguardian.com/business/2026/dec/12/90bn-of-water-firms-debts-could-be-reclassified-as-uk-governments) ⭐️ 7.0/10

英国统计机构可能会将水务公司900亿英镑的债务重新归类为公共债务，这可能会为国有化铺平道路。

rss · The Guardian World · 12月12日 13:30

**标签**: `#UK`, `#Water sector`, `#Public debt`, `#Policy change`, `#Nationalisation`

---

<a id="item-world-news-7"></a>
### [Details emerge of deadly Milwaukee mosque shooting – and heroic response of security guards](https://www.theguardian.com/us-news/2026/dec/12/milwaukee-dawa-mosque-shooting) ⭐️ 7.0/10

一名19岁的持枪袭击者在Milwaukee的一座清真寺开枪，造成一人死亡、一人受伤，随后被安保人员制止。

rss · The Guardian World · 12月12日 15:26

**标签**: `#terrorism`, `#religious violence`, `#US`, `#milwaukee`, `#shooting`

---

<a id="item-world-news-8"></a>
### [Ryanair and Jet2 hit by data breach on 575,000 passengers](https://www.bbc.co.uk/news/articles/cwgkl47djn35o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

第三方支付服务商Apexx发生数据泄露，导致来自Ryanair和Jet2的57.5万名乘客的个人数据遭到泄露。

rss · BBC World · 12月12日 11:14

**标签**: `#data breach`, `#airlines`, `#cybersecurity`, `#passengers`, `#payment service`

---

<a id="item-world-news-9"></a>
### [Belgian prime minister resigns after failure to agree cost-cutting budget](https://www.theguardian.com/world/2026/dec/12/belgium-government-resigns-failure-agree-cost-cutting-budget) ⭐️ 6.0/10

在执政联盟未能就削减开支的预算达成一致后，比利时首相Bart De Wever宣布辞职，凸显了该国政局的不稳定。

rss · The Guardian World · 12月12日 18:38

**标签**: `#Belgium`, `#politics`, `#government`, `#budget`, `#coalition`

---