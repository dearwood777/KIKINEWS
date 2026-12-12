---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

> From 54 items, 16 important content pieces were selected

---

**Technology News**
1. [MediaTek Wi‑Fi Driver Vulnerability Enables Auth Bypass and Key Recovery](#item-tech-news-1) ⭐️ 8.0/10
2. [Can Rivian’s adventurous spirit survive the robotaxi era?](#item-tech-news-2) ⭐️ 8.0/10
3. [The abc conjecture \[pdf\]](#item-tech-news-3) ⭐️ 7.0/10
4. [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers](#item-tech-news-4) ⭐️ 7.0/10
5. [Japanese CA SECOM Trust Systems Issues 1.01M Certificates with Predictable Serial Numbers](#item-tech-news-5) ⭐️ 7.0/10
6. [Google may have paused its work with data labeling startup Mercor](#item-tech-news-6) ⭐️ 6.0/10
7. [OpenAI reportedly sees major revenue slowdown](#item-tech-news-7) ⭐️ 6.0/10

**World News**
1. [Trump raises voice at Zelenskyy and urges trip to Moscow in tense phone call, FT reports](#item-world-news-1) ⭐️ 8.0/10
2. [UK Treasury seeks Trump backing for debt relief deal](#item-world-news-2) ⭐️ 8.0/10
3. [Serbian Explosives Plant Explosion Kills 11, Injures 1,700+](#item-world-news-3) ⭐️ 8.0/10
4. [Puigdemont Returns to Spain, Calls for Catalan Independence](#item-world-news-4) ⭐️ 7.0/10
5. [UK Atomic Energy Authority Suspends Operations After Cyber Breach](#item-world-news-5) ⭐️ 7.0/10
6. [£90bn of water firms’ debts could be reclassified as UK government’s](#item-world-news-6) ⭐️ 7.0/10
7. [Details emerge of deadly Milwaukee mosque shooting – and heroic response of security guards](#item-world-news-7) ⭐️ 7.0/10
8. [Ryanair and Jet2 hit by data breach on 575,000 passengers](#item-world-news-8) ⭐️ 6.0/10
9. [Belgian prime minister resigns after failure to agree cost-cutting budget](#item-world-news-9) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [MediaTek Wi‑Fi Driver Vulnerability Enables Auth Bypass and Key Recovery](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

MediaTek’s mt\_wifi driver contains a critical flaw that lets attackers bypass WPA2/WPA3 authentication, recover SAE keys, and trigger a pre‑authentication denial‑of‑service. The vulnerability is present in firmware shipped to many consumer and prosumer routers, including GL.iNet GL‑MT6000, and has no patch yet. Affected devices must receive firmware updates to mitigate the risk.

hackernews · throwaway887228 · Dec 12, 17:42 · [Discussion](https://news.ycombinator.com/item?id=50867581)

**「Background」** MediaTek’s mt\_wifi driver implements WPA2/WPA3 authentication, SAE, and WPS entirely in the kernel, unlike the mt76 driver that relies on hostapd. Prior to this disclosure, the driver was considered secure, but the new findings show that its use of a 32‑bit linear‑feedback shift register for SAE values and lack of hostapd separation allows attackers to bypass authentication, recover session keys, and trigger pre‑authentication denial‑of‑service.

**「Impact」** Users of routers/APs running the vulnerable MediaTek firmware must apply vendor‑supplied patches immediately; otherwise, attackers can connect without credentials or disrupt network availability.

**「Community Discussion」** Commenters noted that the flaw is similar to past WPS bypasses that worked even when WPS was disabled, and that MediaTek’s SOCs are ubiquitous across consumer and prosumer hardware, raising concerns about widespread exposure.

<details><summary>References</summary>
<ul>
<li>oss-security - MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more</li>
<li>oss-sec: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more</li>
<li>MediaTek Router Flaws Break WPA3 in 10 Seconds — Chip Dispatch</li>

</ul>
</details>

**Tags**: `#security`, `#networking`, `#firmware`, `#Wi‑Fi`

---

<a id="item-tech-news-2"></a>
### [Can Rivian’s adventurous spirit survive the robotaxi era?](https://techcrunch.com/2026/12/12/can-rivians-adventurous-spirit-survive-the-robotaxi-era/) ⭐️ 8.0/10

Rivian’s new D2 robotaxi launch positions the company in the emerging autonomous ride‑hailing market, highlighting strategic and technological implications.

rss · TechCrunch · Dec 12, 18:06

**Tags**: `#autonomous vehicles`, `#robotaxi`, `#Rivian`, `#Uber`, `#AI transportation`

---

<a id="item-tech-news-3"></a>
### [The abc conjecture \[pdf\]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 7.0/10

A possibly AI‑assisted formal proof of the abc conjecture generates significant interest, though its verification remains uncertain.

hackernews · asdfologist · Dec 12, 18:11 · [Discussion](https://news.ycombinator.com/item?id=50867875)

**Tags**: `#math`, `#ai`, `#formal verification`, `#lean`, `#number theory`

---

<a id="item-tech-news-4"></a>
### [Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers](https://techcrunch.com/2026/12/12/ex-openai-and-anthropic-safety-insiders-turn-to-lawmakers-to-rein-in-former-employers/) ⭐️ 7.0/10

Former AI safety insiders from OpenAI and Anthropic are lobbying lawmakers to impose stricter safety regulations on their former employers.

rss · TechCrunch · Dec 12, 18:00

**Tags**: `#AI safety`, `#policy`, `#regulation`, `#industry`

---

<a id="item-tech-news-5"></a>
### [Japanese CA SECOM Trust Systems Issues 1.01M Certificates with Predictable Serial Numbers](https://bugzilla.mozilla.org/show_bug.cgi?id=2096366) ⭐️ 7.0/10

Japanese CA SECOM Trust Systems issued 1.01 million certificates with serial numbers generated from the start‑time seed, making them predictable. Mozilla reported the flaw on 30 Oct 2026; SECOM replaced the generator on 5 Nov 2026, but 143,179 certificates remained valid as of 30 Nov 2026.

telegram · zaihuapd · Dec 12, 13:39

**「Background」** A certificate authority \(CA\) issues digital certificates that bind a public key to an identity, and each certificate contains a serial number that must be unique and unpredictable. SECOM Trust Systems is a Japanese CA that provides such certificates.

**「Impact」** Affected certificates must be revoked or replaced; systems relying on those certs should audit for the 143,179 remaining serials to mitigate potential impersonation attacks.

<details><summary>References</summary>
<ul>
<li><a href="https://www.arteria-net.com/en/business/casestudy/case030/">Secom Trust Systems Co., Ltd.｜ARTERIA Networks Corporation</a></li>

</ul>
</details>

**Tags**: `#security`, `#certificates`, `#CA`, `#Mozilla`, `#bug`

---

<a id="item-tech-news-6"></a>
### [Google may have paused its work with data labeling startup Mercor](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/) ⭐️ 6.0/10

Google has reportedly suspended its collaboration with data‑labeling startup Mercor, a move that may signal industry shifts but is not a technical innovation.

rss · TechCrunch · Dec 12, 20:50

**Tags**: `#AI`, `#Data Labeling`, `#Google`, `#Industry News`

---

<a id="item-tech-news-7"></a>
### [OpenAI reportedly sees major revenue slowdown](https://techcrunch.com/2026/12/12/openai-reportedly-sees-major-revenue-slowdown/) ⭐️ 6.0/10

OpenAI’s revenue slowdown signals a notable business shift for a leading AI firm, important for industry stakeholders but not a technical innovation.

rss · TechCrunch · Dec 12, 17:27

**Tags**: `#OpenAI`, `#Revenue`, `#AI industry`, `#Business`

---

## World News

<a id="item-world-news-1"></a>
### [Trump raises voice at Zelenskyy and urges trip to Moscow in tense phone call, FT reports](https://www.theguardian.com/us-news/2026/dec/12/trump-zelenskyy-phone-call-ukraine-russia) ⭐️ 8.0/10

Trump’s tense phone call with President Zelenskyy, urging a visit to Moscow, marks a notable diplomatic development amid the Russia‑Ukraine conflict.

rss · The Guardian World · Dec 12, 20:15

**Tags**: `#US politics`, `#Ukraine`, `#Russia`, `#diplomacy`, `#Trump`

---

<a id="item-world-news-2"></a>
### [UK Treasury seeks Trump backing for debt relief deal](https://www.theguardian.com/world/2026/dec/12/uk-seeks-trump-backing-for-major-debt-deal-for-poorer-countries) ⭐️ 8.0/10

UK Treasury officials travelled to Washington DC this week to persuade Donald Trump&\#x27;s administration to support a major debt relief deal for poorer countries. The deal, being developed by former prime minister Gordon Brown in his role as special envoy to Andy Burnham, is part of the UK&\#x27;s preparations for its upcoming G20 presidency.

rss · The Guardian World · Dec 12, 17:00

**「UK G20 Debt‑Relief Push」** The UK is preparing for its 2027 G20 presidency, during which it aims to push for debt relief for poorer nations. Former PM Gordon Brown serves as a special envoy on global finance, working with the Treasury to shape proposals.

<details><summary>References</summary>
<ul>
<li><a href="https://debtjustice.org.uk/wp-content/uploads/2026/09/UK-G20-Presidency-briefing_09.26.pdf">The 2027 UK G20 Presidency: A Historic Opportunity for Action ...</a></li>
<li><a href="https://focus2030.org/en/g20-2027-the-u-k-presidency-and-the-urgent-challenges-of-debt-and-development-financing/">UK G20 Presidency 2027: Priorities and What to Watch</a></li>

</ul>
</details>

**Tags**: `#International Finance`, `#Debt Relief`, `#UK`, `#Trump`, `#G20`

---

<a id="item-world-news-3"></a>
### [Serbian Explosives Plant Explosion Kills 11, Injures 1,700+](https://news.google.com/rss/articles/CBMinAFBVV95cUxQZ3lDZ3EybG4zT2g0NEFVWmlqdkQ0YjVfY0swOGxyQ3Y5ZTVaZndwbXdHQy1aQ1VURlNZOFVPdnVJblJsQTBpczlIY2dPVGpwUktwc05UcFB1NXJLRkItWnozbVNpc2FudGRWaUZKYWlza2I4X0ptdV9EZHZfUEswbVpxa2Zkblg1RWUtYWlTTktYdnlRWGotd2VzZks?oc=5) ⭐️ 8.0/10

A massive blast at an explosives factory near Belgrade on 12 December 2026 killed 11 people and injured more than 1,700, according to local officials. The incident occurred at a plant in the town of Baric, southwest of the capital.

google\_news · Reuters · Dec 12, 18:08

**「Prva Iskra explosives factory background」** The Prva Iskra explosives factory in Baric, a town southwest of Belgrade, is a defense industry facility that has produced munitions for the Serbian armed forces for decades.

**「Impact」** Thousands of residents in Baric have been urged to evacuate their homes amid fears of further explosions.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/liveblog/2026/12/12/serbia-live-explosion-at-serbia-defence-facility-injures-700">Serbia live: Blasts tear through explosives factory... | Al Jazeera</a></li>
<li><a href="https://www.nytimes.com/live/2026/12/12/world/serbia-factory-explosion">At Least 11 Dead in Blasts at Serbian Explosives Plant : Live Updates</a></li>
<li><a href="https://www.theguardian.com/world/live/2026/dec/12/serbia-explosvies-factory-blast-belgrade-baric-explosion-latest-news-updates">Hundreds injured as huge blast at Serbian explosives ... | The Guardian</a></li>

</ul>
</details>

**Tags**: `#Serbia`, `#industrial accident`, `#explosives plant`, `#casualties`, `#disaster`

---

<a id="item-world-news-4"></a>
### [Puigdemont Returns to Spain, Calls for Catalan Independence](https://www.bbc.co.uk/news/articles/cjr4g9q5k1eko?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

Carles Puigdemont, the former president of Catalonia, returned to Spain after nine years in self‑imposed exile, arriving in Barcelona on a chartered plane from Brussels with dozens of supporters. Hours later he addressed the Catalan parliament and urged the region to pursue independence. The return was made possible by a Supreme Court ruling in October that he could come back without fear of arrest.

rss · BBC World · Dec 12, 13:56

**「Catalan independence context」** The Catalan independence movement, rooted in Catalan nationalism, has long sought a separate republic following the 2017 referendum and failed push. Carles Puigdemont, who led the movement, was later tried in Spain; in October 2026 the Supreme Court ruled he could return without arrest.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Catalan_independence_movement">Catalan independence movement - Wikipedia</a></li>
<li><a href="https://www.dw.com/en/catalan-separatist-puigdemont-lands-in-spain-as-power-shifts-in-madrid/a-80207334">Catalan separatist Puigdemont lands in a changing Spain</a></li>

</ul>
</details>

**Tags**: `#Catalonia`, `#Spain`, `#independence`, `#Puigdemont`, `#politics`

---

<a id="item-world-news-5"></a>
### [UK Atomic Energy Authority Suspends Operations After Cyber Breach](https://www.theguardian.com/technology/2026/dec/12/uk-nuclear-research-agency-cybersecurity-breach) ⭐️ 7.0/10

The UK Atomic Energy Authority confirmed a cybersecurity breach on Friday, 12 December 2026, and suspended several operations, including closing some Microsoft services, after discovering the intrusion earlier that week. The agency has not yet identified the cause or the perpetrator.

rss · The Guardian World · Dec 12, 16:29

**「UK Atomic Energy Authority background」** The UK Atomic Energy Authority \(UKAEA\) is a UK government research organisation that leads the development of fusion energy and oversees nuclear research programmes, including the JET tokamak and the STEP prototype. It was established in 1954 and has evolved from running Britain’s nuclear programme to focusing on fusion.

**「Impact」** The suspension of operations may delay ongoing nuclear research projects and affect the agency’s ability to deliver services to the UK government.

<details><summary>References</summary>
<ul>
<li>United Kingdom Atomic Energy Authority - Wikipedia</li>
<li>UK Atomic Energy Authority (UKAEA): from fission to fusion</li>

</ul>
</details>

**Tags**: `#cybersecurity`, `#nuclear`, `#UK`, `#government`, `#national security`

---

<a id="item-world-news-6"></a>
### [£90bn of water firms’ debts could be reclassified as UK government’s](https://www.theguardian.com/business/2026/dec/12/90bn-of-water-firms-debts-could-be-reclassified-as-uk-governments) ⭐️ 7.0/10

UK statistics agency may reclassify £90 bn of water firms’ debts as public debt, potentially easing the path to nationalisation.

rss · The Guardian World · Dec 12, 13:30

**Tags**: `#UK`, `#Water sector`, `#Public debt`, `#Policy change`, `#Nationalisation`

---

<a id="item-world-news-7"></a>
### [Details emerge of deadly Milwaukee mosque shooting – and heroic response of security guards](https://www.theguardian.com/us-news/2026/dec/12/milwaukee-dawa-mosque-shooting) ⭐️ 7.0/10

A 19‑year‑old gunman attacked a Milwaukee mosque, killing one person and wounding another before being stopped by security guards.

rss · The Guardian World · Dec 12, 15:26

**Tags**: `#terrorism`, `#religious violence`, `#US`, `#milwaukee`, `#shooting`

---

<a id="item-world-news-8"></a>
### [Ryanair and Jet2 hit by data breach on 575,000 passengers](https://www.bbc.co.uk/news/articles/cwgkl47djn35o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 6.0/10

A data breach at third‑party payment service Apexx compromised personal data of 575,000 passengers from Ryanair and Jet2.

rss · BBC World · Dec 12, 11:14

**Tags**: `#data breach`, `#airlines`, `#cybersecurity`, `#passengers`, `#payment service`

---

<a id="item-world-news-9"></a>
### [Belgian prime minister resigns after failure to agree cost-cutting budget](https://www.theguardian.com/world/2026/dec/12/belgium-government-resigns-failure-agree-cost-cutting-budget) ⭐️ 6.0/10

Belgium’s prime minister Bart De Wever resigned after his coalition failed to agree on a cost‑cutting budget, highlighting political instability in the country.

rss · The Guardian World · Dec 12, 18:38

**Tags**: `#Belgium`, `#politics`, `#government`, `#budget`, `#coalition`

---