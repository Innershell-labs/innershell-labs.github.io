---
title: "Chile / South America Threat Landscape 2025–2026"
description: "A public-source assessment of ransomware and compromised access in Chile and South America, covering regional trends, evidence behind named cases, and defensive priorities."
topic: Threat Intelligence
publication_type: Threat Assessment
permalink: /2026/09/21/Chile-South-America-Threat-Landscape-2025-2026.html
last_modified_at: 2026-12-14
redirect_from:
  - /2026/09/21/Chile-Sudamerica-Threat-Landscape-2025-2026.html
---

Evidence cutoff: 21 September 2026. The 2025 baseline covers the full calendar year; the 2026 assessment uses information available by the cutoff, including first-half statistics. This editorial revision preserves that historical scope.

The most revealing thing about ransomware in Chile is how difficult it can be to establish what actually happened. A criminal group publishes an organization on its leak site, a handful of trackers reproduce the listing, and the company may issue a brief statement that tells us almost nothing about the intrusion. Sometimes journalists subsequently examine the leaked material and establish that the claim was more than an attempt at intimidation. Tanner is a particularly good example of that progression.

Meanwhile, the global ransomware market has been reorganizing. The disappearance of several established operations in 2025 did not remove their affiliates, access inventories or operational knowledge. By the first half of 2026, Qilin and The Gentlemen had become major competitors within an ecosystem that was both concentrated and increasingly crowded. For South America, the consequences extend well beyond the number of companies published on leak sites.

The connecting factor is the market for compromised access. Infostealers, stolen sessions, exposed remote services and access brokers make corporate access available to actors who can monetize it through fraud, espionage or extortion. Ransomware is one possible outcome. In Chile, where production, logistics, financial services and healthcare often depend on a comparatively small number of identity and infrastructure services, the consequences can extend far beyond the originally compromised system.

This assessment examines the regional market, the evidence behind named Chilean cases and the technical conditions that make those incidents consequential. It is a public-source assessment, not a forensic reconstruction of the named organizations or a census of every intrusion in South America.

## 1. What the evidence actually supports

| Intelligence judgment | Confidence | Basis and limitation |
| --- | --- | --- |
| Regional ransomware exposure is substantial and likely to persist into 2027. | High | Elevated observed activity and an adaptable affiliate ecosystem; not a forecast of exact victim counts. [S01–S06] |
| Global activity reconcentrated in early 2026, then became more dispersed in Q2 without a material fall in volume. | High | Comparable quarterly leak-site measurements from Check Point. [S03–S05] |
| Brazil leads the South American countries in the 2025 Recorded Future dataset; Chile&#x27;s 2026 cases show actor and sector diversity. | High for the dataset and observed cases | Public visibility does not establish national incidence rates or a Chilean year-on-year increase in actual breaches. [S01, S16] |
| Identity and remote access deserve sustained defensive priority. | High | Regional credential telemetry and Chilean incident reporting; not proof that every named case used stolen credentials. [S09–S14, S27] |
| Administrative and recovery dependencies can amplify the consequences of a compromise. | High | Documented ransomware capabilities and industrial disruption patterns; organization-specific exposure requires validation. [S07, S08, S24] |
| AI-assisted development can accelerate criminal tooling. | Moderate | Evidence from The Gentlemen; limited basis for predicting broad autonomous operations. [S05, S25] |

### A victim is not a unit of measurement until we define it

A data leak site (DLS) records what a criminal operation wants the public to believe. A tracker observes and preserves some of that material. Neither necessarily establishes whether an intrusion occurred, which systems were affected, or whether the named organization was directly compromised rather than exposed through a provider. In my experience in CTI, dismissing all claims until a company issues a statement is equally unhelpful. Intelligence has to work with incomplete evidence; its value comes from making that uncertainty explicit and updating the assessment when better evidence emerges.

| Status | What it establishes | What it does not establish |
| --- | --- | --- |
| Confirmed | A credible organizational or authority statement, or sufficiently strong independent evidence, establishes an incident. | Actor identity, full impact and technical details unless separately supported. |
| Corroborated | Independent reporting or evidence supports a defined part of a claim, such as exposure of internal documents. | Full compromise, encryption, access vector or every claim made by the actor. |
| Claimed | A listing or assertion attributed to an actor was recorded. | Whether the asserted compromise, data theft or encryption occurred. |
| Reported / attribution pending | A credible report describes activity or an incident; the available record does not resolve every material question. | Definitive attribution or a complete account of events. |
| Disputed / false positive | Evidence challenges identity, novelty or accuracy of the record. | A new confirmed incident unless independently established. |

I use confidence to describe the strength of the evidence for a specific proposition, not as a substitute for these states. A listing can be well documented while the compromise it alleges remains unverified. Two trackers that reproduce the same DLS post are not independent sources for the underlying breach. For historical records, publication date, tracker discovery date and actual attack date must remain separate. The timeline below draws on historical claim observations and contemporaneous reporting, rather than a frozen export of every tracker. Some records could only be checked against retained observations and secondary sources, and their status is limited accordingly.

This also applies to quantitative analysis. DLS records, unique organizations, incidents reported to a CSIRT, endpoint detections, credential records and monetary losses measure different things. A company may be listed twice, a device may generate several detections, and a single intrusion may involve several legal entities. Combining these counts without harmonizing their definitions produces numbers that look authoritative but cannot support the conclusions attached to them.

## 2. The ransomware market: fragmentation without relief

### What changed from 2025 to 2026

RansomHub&#x27;s disappearance in April 2025 and disruption or inactivity involving BianLian, 8Base, Cactus and Hunters International changed the choice of services available to affiliates. Check Point tracked Qilin&#x27;s monthly posting volume rising from roughly 36 in Q1 2025 to around 75 in Q3. At the same time, the number of active leak sites increased to 85. [S02, S03]

<figure class="post-image post-image-wide">
  <img
    src="{{ '/assets/img/posts/chile-south-america-threat-landscape-2025-2026/dragonforce-ransomhub-message.webp' | relative_url }}"
    alt="Screenshot of a DragonForce message mentioning RansomHub and its affiliates."
    width="936" height="450"
    loading="lazy"
  >
  <figcaption>Forum message in which DragonForce claimed that RansomHub was moving to its infrastructure. Source: <a href="https://thehackernews.com/2025/04/ransomhub-went-dark-april-1-affiliates.html">thehackernews.com</a></figcaption>
</figure>

The commercial structure matters more than the identity of any single brand. An affiliate can retain access, contacts and technical knowledge after its previous RaaS provider disappears. Disrupting the provider removes infrastructure and imposes costs, but does not necessarily remove the individuals or the access market that supported the intrusion. That is why brand takedowns and defensive exposure reduction should be evaluated separately.

In Q1 2026, Check Point observed 2,122 new listings; Q2 recorded 2,139. Yet the top ten groups&#x27; share fell from 71% to 57.6%, while the number of active groups rose from 71 to 93. Qilin led Q2 with 279 listings and The Gentlemen followed with 269. The latter led in June. [S04, S05] The interesting result is not simply which group won the ranking: essentially stable observed volume coexisted with a substantial expansion of the long tail.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/chile-south-america-threat-landscape-2025-2026/ransomware-group-concentration.png' | relative_url }}" alt="Two charts show groups rising from 85 to 93 across the selected quarters, and the top ten share rising to 71 percent in Q1 then falling to 57.6 percent in Q2." width="1845" height="610" loading="lazy">
  <figcaption>Figure 1. Active ransomware groups and the ten leading groups’ share of postings. Selected quarters from Check Point Research [S03–S05]; Q3 2025 share rounded.</figcaption>
</figure>

The full-year 2025 and partial-year 2026 figures in this article are not a direct annual comparison. ESET&#x27;s H1 2026 reporting, drawing on ransomware.live, recorded approximately 4,699 records, an increase of 16.5% over the corresponding half of 2025. That same-period comparison provides a useful additional signal, but the total cannot be added to Check Point&#x27;s data. Differences in collection and classification are part of the result, not noise to be removed. [S06]

### The actors worth tracking

| Operation | Why it matters | Intelligence requirement |
| --- | --- | --- |
| Qilin | Established RaaS provider with diverse affiliates and Windows, Linux and ESXi capabilities. | Distinguish Water Galura / GOLD FEATHER, the malware family, affiliates and campaign clusters. |
| The Gentlemen | Rapid increase in observed activity and an internal leak revealing affiliate structure and development practices. | Track the changing affiliate ecosystem, access sources and evidence of distinct campaigns. |
| Akira | Persistent industrial exposure and pressure on enterprise IT and recovery dependencies. | Track identity, remote access and recovery-control exposure; avoid assuming every incident is identical. |
| LockBit 5.0, DragonForce | Continuing competition among infrastructure providers following disruption of established brands. | Monitor rebranding and shared infrastructure; do not treat every new brand as a new intrusion operator. |

Qilin deserves a standing intelligence requirement in Chile. The broader assessment is complemented by my separate article, [Qilin Ransomware in 2026: Tradecraft, RaaS Evolution, and Risk for Chile](https://innershell-labs.github.io/2026/08/27/Qilin_Ransomware-in-2026-Tradecraft-RaaS-Evolution-and-Risk-for-Chile.html), which examines its technical behavior and the limits of attribution in detail. Here, the more relevant question is what Qilin&#x27;s recurring activity tells us about the accessibility of regional enterprises and the criminal market behind them.

Check Point&#x27;s examination of The Gentlemen&#x27;s internal material provides an unusually direct view of the role of AI. Its reporting describes roughly nine core operators and the use of coding assistants to develop a management panel in about three days. [S05, S25] I consider that a more useful signal than a headline about AI-powered ransomware. It shows that existing actors can shorten development cycles. It does not demonstrate that their intrusions were autonomous, or that AI explains their growing victim count. The relationship between tooling productivity and intrusion success still needs evidence.

## 3. South America: a regional comparison with honest denominators

Recorded Future recorded 452 public ransomware records in Latin America and the Caribbean (LAC) during 2025, out of 7,346 globally. Brazil led the regional country counts with 128, followed by Mexico (78), Argentina (63), Colombia (51) and Peru (27). Mexico is a useful LAC comparator, but is not part of South America. Chile was not in that dataset&#x27;s top five. [S01]

<figure class="post-image">
  <img src="{{ '/assets/img/posts/chile-south-america-threat-landscape-2025-2026/recorded-future-2025-lac-counts.png' | relative_url }}" alt="Bar chart: Brazil 128, Mexico 78, Argentina 63, Colombia 51, Peru 27." width="1813" height="583" loading="lazy">
  <figcaption>Figure 2. Five LAC countries with the highest observed counts in Recorded Future’s 2025 dataset [S01]. Mexico is a comparator, not part of South America.</figcaption>
</figure>

Manufacturing (49), healthcare (36), government (28), IT (21) and education (20) were prominent sectors in the same LAC dataset. Qilin led its actor count with 54 records, followed by LockBit, SafePay, The Gentlemen and Kazu. These are observed counts, not estimates of risk per company. A comparison between countries would need denominators such as the population of organizations, internet exposure, sensor coverage and reporting practices. There is no sufficiently consistent denominator here.

### Brazil: a market for more than ransomware

Brazil&#x27;s scale is visible in both 2025 listings and H1 2026 reporting, but focusing exclusively on ransomware would obscure an important part of its threat economy. Payment fraud, banking malware and identity compromise coexist with corporate extortion. On 1 September 2026, Google Threat Intelligence Group described BREEZE COMET (formerly UNC5669), a financially motivated actor targeting Brazilian payment systems and banking software. [S18] Manipulating a transaction is a different monetization objective from encrypting a server; the common defensive concern is access to trusted workflows and privileged systems.

Brazil&#x27;s CTIR.Gov also published 2026 recommendations concerning ClickFix, phishing, vulnerabilities and compromised identities. [S19, S20] Those alerts are useful precisely because they concern mechanisms that can enable several different criminal objectives. They should not be counted as evidence of a single ransomware campaign.

### Argentina and Colombia: different forms of public exposure

Argentina ranked second among South American countries in the 2025 Recorded Future dataset. ESET&#x27;s first-half reporting also placed Argentina and Colombia among the region&#x27;s more visible markets. Qilin&#x27;s July 2026 claim against the Argentine Army (Ejército Argentino) is a significant intelligence lead, not a confirmed forensic account. [S06, S31] Its strategic importance is a reason to investigate the claim, not a reason to lower the standard of evidence.

Colombia offers a contrasting example. On 3 August 2026, its Ministry of Justice and Law publicly confirmed ransomware affecting part of its technology infrastructure and service availability. COLCERT secured evidence for forensic work; the Ministry introduced alternative channels for serving citizens and published a recovery plan. [S21, S22, S30] Here, impact is supported by the affected institution&#x27;s own reporting. The appropriate measure of recovery is the restoration of public services, not merely the restoration of individual servers. The Ministry&#x27;s statement does not, by itself, resolve the identity of the intruder.

### Peru, Ecuador, Bolivia, Paraguay and Uruguay

Peru&#x27;s 27 records in the 2025 dataset demonstrate persistent public activity. Ecuador also appears in regional financial-sector cases, while reporting granularity varies considerably across Bolivia, Paraguay and Uruguay. [S01] I would not turn those differences into a national risk ranking. An incident involving a major utility, telecommunications operator, financial institution or health service may affect a smaller market disproportionately even if its public listing count is low. For organizations operating across the region, the relevant comparison is shared exposure and operational dependence, not simply the country with the largest bar on a chart.

## 4. Chile: more visible activity, not necessarily a higher incidence rate

Chile&#x27;s 2026 public record is materially richer than the impression left by its position in the 2025 regional ranking. Several different criminal operations appear in local claim records, and there are examples of incident confirmation and independent examination of leaked information. At the same time, the national reporting environment is changing.

ANCI&#x27;s first annual review recorded 3,258 institutions registered on its incident-reporting portal and more than 400 reports during 2025. The first OIV designation stage identified 915 Operators of Vital Importance; the July 2026 stage completed the process with a total reported as 1,154. [S11, S12] Under Law 21.663, stronger reporting and coordination requirements are changing what becomes visible to authorities. They do not mean every report is available to the public.

At a 2026 AmCham seminar, figures attributed to ANCI identified 161 significant-impact cases among 410 reports received in 2025, with more than 60% of those serious cases originating in stolen passwords or exposed vulnerabilities. The account also attributed three of five costly government incidents to Qilin; recovery for the five was reported at approximately CLP 850 million. [S27] I would use that as an aggregate government-risk signal, not as five individually verified public case histories or as a Qilin-only cost estimate.

What has changed in Chile may be a combination of actual activity, reporting maturity, tracker coverage and greater attention from researchers and journalists. We cannot isolate their contributions with these sources. There is a real analytical cost to equating a larger visible dataset with a measured increase in actual victimization: it can penalize the organizations and institutions that improve disclosure while understating risk in those that remain silent.

### Named organizations: selected chronology

This is a selected chronology of named claims and publicly reported incidents. Dates refer to the period of public reporting or claim observation unless explicitly stated otherwise; they are not asserted intrusion dates. Grouped rows do not imply one campaign or one affiliate. The named claims are retained even where detailed forensic confirmation was unavailable. [S16, S28, S32–S34]

| Period | Organization(s) | Public record / assessment |
| --- | --- | --- |
| Jan. 2025 | Garces Fruit (Garcés Fruit); CMSG | Claims attributed to Akira and RansomHub respectively in historical records. |
| Early–mid 2025 | Emin; Megacentro; Emotrans; University of Chile (Universidad de Chile); Petroquim | Historical claims across several actors, including Akira, RansomHub, Hunters, NightSpire and Lynx. No common campaign inferred. |
| Aug.–Dec. 2025 | OfficePro; Nubox / SumaSaaS; Liceo Francés; Pangea; Clínica Dávila | Claim records involving Qilin, AlphaLocker, The Gentlemen, Devman and others. Dávila acknowledged an incident; actor attribution and later publication require separate assessment. [S41–S43] |
| 28–29 Jan. 2026 | Unidentified strategic OIV/PSE institution | National CSIRT alert: reported significant incident with early Qilin attribution; institution not publicly identified in the alert. [S14] |
| Jan.–Feb. 2026 | Valbifrut; Ducasse Comercial; Conectados Chile; Graneles de Chile | Qilin claims; the records do not establish a common affiliate or initial vector. |
| Jan.–Feb. 2026 | INDH; Pucobre; ISESA | Claim records involving The Gentlemen, INC Ransom and LockBit respectively. Incident scope and attribution not established here. |
| Mar.–Apr. 2026 | NOI Hotels; Corporación Colina; Frutícola Olmué | Claim records involving Qilin and The Gentlemen. No general assumption of direct compromise or encryption. |
| Apr.–May 2026 | SAAM Towage | Qilin listing; subsequent press reporting on leaked documents. See case analysis below. [S29, S35] |
| Jun. 2026 | Clínica Maitenes | Organization-confirmed incident affecting backup infrastructure; separate Qilin claim dated 2 June. [S15] |
| Jul.–Aug. 2026 | Las Cenizas; CONTAC; ESPAC; Layher; Incolur | Claims attributed to The Gentlemen in the original observations. |
| Aug. 2026 | AGUNSA; Difor | Qilin claim records; technical vector and impact remain unverified here. |
| 30 Aug. 2026 | Hospital Clínico Universidad de Chile | DireWolf claim, independently reported as an unverified listing. [S28] |
| 2–4 Sep. 2026 | Tanner | Qilin publication reported on 2 September; tracker discovery on 4 September. Leak independently corroborated by press on 17 September. [S17] |
| Early Sep. 2026 | S&amp;A Chile | The Gentlemen claim, relevant to technology-provider exposure. |

The SOCRadar snapshot preserved in the original article also lists FORUS S.A. (LockBit), Futuro Forestal (Qilin), Verbux (The Gentlemen) and Red Clínica (DireWolf, possibly corresponding to the Hospital Clínico Universidad de Chile record; entity matching remains necessary). These names are retained here as claims visible in that snapshot, not additional confirmed incidents. Its relative dates do not establish precise discovery dates, and similarly named records must be resolved before counting them separately. [S33]

This inventory is useful for recognizing geographic and sector diversity. It is not sufficient to calculate a victim total or determine whether the actor targeted Chile deliberately. A recurring actor name establishes a regional intelligence requirement; it does not establish a single regional campaign.

### Tanner: when a claim becomes corroborated evidence

Tanner deserves more attention than a row in the timeline. The first available signal was a listing attributed to Qilin. The tracker capture in the original article records discovery on 4 September 2026, while Interferencia reports that material was published on 2 September. Those dates are compatible because publication and discovery are different events. Neither identifies the date of initial access.

On 17 September, Interferencia published a report based on internal Tanner material it had examined. It describes collections-related files, property and legal records, and documentation involving financing transactions and business relationships. The report includes checks against public records. [S17] Its significance for CTI is the move from an assertion to evidence external to the actor&#x27;s claim. This is why I classify the exposure of internal information as corroborated, rather than leaving the case in the same category as an unexamined listing. The reporting also mentions companies such as Factop and CorpGroup in connection with the documents; that does not establish a separate breach at either company.

<figure class="post-image">
  <img src="{{ '/assets/img/posts/chile-south-america-threat-landscape-2025-2026/tanner-evidence-timeline.png' | relative_url }}" alt="Timeline: publication reported September 2, tracker discovery September 4, independent reporting September 17, assessment cutoff September 21." width="1944" height="530" loading="lazy">
  <figcaption>Figure 3. Tanner evidence timeline, September 2026. The press report and tracker discovery establish different events; neither establishes the date of initial intrusion [S17, S32].</figcaption>
</figure>

The case does not establish how access was obtained, which systems were compromised, the exact data scope, whether production was encrypted or what recovery required. The fact that Qilin also appears in a Chilean alert about a firewall does not establish that Tanner was compromised through that firewall or the same affiliate. Nor does the infostealer enrichment visible on a tracker establish that a stolen credential caused this particular incident.

The business implications are still serious. Internal financial and legal records can expose relationships and transaction context to secondary abuse. The harm of that exposure is not measured by the number of encrypted endpoints. A financial institution can suffer a significant confidentiality incident without the public ever seeing an encryption event.

I find the usual public response to cases like this unsatisfactory. A brief statement that systems are operating normally, where one exists, answers only part of the question. It says little about what information has left the organization, what downstream parties may be affected or what controls failed. There are legitimate reasons to withhold sensitive forensic details during an investigation. Those reasons do not preclude a useful, appropriately scoped explanation once the organization can provide one. We should expect better than a choice between silence and publishing the contents of stolen files.

### Four cases that separate impact, attribution and visibility

**The unnamed OIV/PSE institution.** In late January 2026, ANCI publicly attributed an ongoing incident to Qilin and identified entry through a WatchGuard firewall. The contemporaneous reproduction of National CSIRT alert AIC26-00002 describes brute-force access and inadequate authentication controls. [S14, S36] I could not independently retrieve the full original alert; the public ANCI message and contemporaneous reproduction support the limited account used here. I will not identify an institution that the public alert did not name. The useful lesson is about remote access and identity: changing appliance brands alone would not eliminate exposure created by insufficient authentication, unmanaged access paths and weak separation from critical systems.

**Clínica Maitenes.** Its 13 June communication confirms a cybersecurity incident affecting a backup system, activation of containment and notification to ANCI; the clinic stated that care continued. [S15] Qilin&#x27;s earlier listing and the confirmed incident are two pieces of evidence with different provenance. The clinic&#x27;s communication does not publicly establish Qilin as the actor. This is an example of why incident confirmation, attribution and clinical impact need separate fields.

**Clínica Dávila.** A December 2025 incident was acknowledged by the clinic in a statement reported by Emol, and SERNAC requested information about the alleged exposure of sensitive patient data, with Devman named in preliminary reporting. In March 2026, Interferencia reported that LockBit had published material reportedly obtained in the earlier incident. [S41–S43] This is precisely the type of record that can inflate a national count if actor labels and dates are treated as new intrusions. The December incident and later publication are separate events; the second publication does not demonstrate a second compromise. Clinical continuity and the confidentiality of patient information also require independent assessment.

**SAAM Towage.** Qilin&#x27;s April listing was followed by Interferencia&#x27;s 22 May report describing published private business documents, including contractual, compensation and operational information. [S29, S35] The dated archive entry was verified, although the full article could not be recovered. I therefore treat the leak as press-reported corroboration, with less direct source access than the Tanner case. The access path, encryption and scope of the intrusion remain unknown. Contracts and operational procedures can expose commercial dependencies even without a publicly established outage.

## 5. The access economy connects threats that are usually reported separately

Microsoft&#x27;s Digital Defense Report 2025 recorded 5,606 Chilean devices affected by Lumma Stealer between March and May 2025. The corresponding regional device counts included 21,137 in Brazil, 10,486 in Argentina, 8,303 in Colombia and 6,618 in Peru. [S09] Those are observations of a specific malware family, not a count of corporate breaches or a probability that a stolen credential will become ransomware access.

CrowdStrike&#x27;s 2025 regional assessment identified 107 access brokers advertising access to 428 LATAM entities in 2024, and more than one billion credential records recovered from leak and stealer-log sources associated with the region. [S10] The figures refer to different collection methods and periods; the credential records should not be interpreted as one billion distinct people. The economic significance is that the actor ultimately monetizing an intrusion may not be the actor who first obtained access.

ANCI supplied a local example in May 2026. It reported unauthorized access involving valid credentials likely associated with earlier leaks or infostealers, while noting that its investigation had not found evidence of direct attacks on technological infrastructure in the cases it discussed. [S13] That is a more specific explanation than a generic warning about phishing. It should drive investigation of credential provenance, active sessions and identity controls; it should not be generalized to every Chilean breach.

### Telecom cases illustrate why attribution boundaries matter

Telefónica&#x27;s January 2025 ticketing-system incident was discussed by Hudson Rock, which reported an infostealer connection partly on the basis of actor accounts and related credential exposure. [S37] That is a useful access-economy example, but it does not establish that the specific compromised credentials were independently verified by the vendor or that the incident was Chilean ransomware.

<figure class="post-image post-image-wide">
  <img
    src="{{ '/assets/img/posts/chile-south-america-threat-landscape-2025-2026/telefonica-forum-claim.png' | relative_url }}"
    alt="Forum screenshot claiming a Telefonica data leak."
    width="1536" height="728"
    loading="lazy"
  >
  <figcaption>Forum post claiming a data leak involving Telefónica. Source: <a href="https://www.infostealers.com/article/telefonica-breach-infostealer-malware-opens-door-for-social-engineering-tactics/">infostealers.com</a></figcaption>
</figure>

A different public report, published by 24 Horas on 9 August 2026, describes a Chilean investigation following a U.S. intelligence warning involving Entel, Movistar, Telmex and Brotec Construcción Limitada, with alleged espionage activity. [S38] It should be treated as an investigation and distinct threat context, not evidence that those companies were victims of infostealer-driven ransomware. The two reports are not proof of a shared campaign. Combining them because both concern telecommunications would erase the differences in objective, provenance and geography that matter to intelligence analysis.

### Malware, fraud and espionage

The regional malware landscape includes infostealers such as Lumma, loaders, remote-access trojans and banking malware. Grandoreiro, Mispadu, Astaroth, Coyote, Casbaneiro, BBTok, SORVEPOTEL and the mobile-oriented Crocodilus are useful examples from the 2025 regional reporting. [S01] Their relevance depends on the environment: credentials and session compromise can create enterprise exposure, while banking trojans may pursue direct financial fraud. A malware detection is not proof that either outcome has occurred.

Kaspersky reported over 1.1 million blocked ransomware attempts across LAC between August 2024 and June 2025, with approximately 43,000 detections in Chile. [S26] That is a telemetry measure, not a contradictory victim ranking. Countries with different endpoint-sensor populations and incident-disclosure practices can appear differently in detection and leak-site datasets.

Espionage also belongs in a regional threat landscape. Recorded Future discusses FamousSparrow / TAG-141 activity involving Mexico, Argentina and Chile and Storm-2603 activity across sectors in LAC and Asia-Pacific. [S01] CrowdStrike&#x27;s regional work also identifies China-nexus espionage as a relevant concern. [S10] The shared use of valid accounts, remote services and administrative tooling can create overlapping defensive requirements, while motivation and attribution remain distinct. A SOC should not wait to determine whether an intrusion is criminal or state-linked before investigating a credible compromise. A CTI team should not merge the two simply because their observed techniques overlap.

## 6. From access to consequence: technical intelligence that changes decisions

I would use the regional evidence to define a small set of intelligence requirements rather than produce a universal ransomware sequence. The following table is a defensive interpretation of recurring behaviors described in the cited reporting; it is not an assertion that every actor used each technique or that every named Chilean organization experienced it. ATT&amp;CK identifiers are included where they add a stable behavioral reference, not as an attribution score. [S08, S23–S25, S39]

| Intelligence requirement | Behavioral reference | Evidence to seek in the defended environment |
| --- | --- | --- |
| Is an exposed or compromised identity being used outside its expected context? | Valid Accounts (T1078); External Remote Services (T1133) | Identity and remote-access audit records, device context, approved access scope and account lifecycle evidence. |
| Is administrative authority being exercised beyond its intended boundary? | Remote Services (T1021); Group Policy Modification (T1484.001) | Independently collected directory and management audit events; authorized change records and effective administrative reach. |
| Is defensive visibility being impaired? | Disable or Modify Tools (T1685) | Endpoint health, independent network and identity records, service integrity and authorized maintenance context. |
| Is recovery capability exposed to the same compromised trust plane? | Inhibit System Recovery (T1490) | Backup and hypervisor audit trails, administrative separation and verified restore results. |
| Is confidentiality or availability being lost? | Data Encrypted for Impact (T1486); exfiltration behavior | Data-access and egress records, business-service availability, forensic evidence and impact assessment. |

The most important distinction is between a technique&#x27;s detection value and its attribution value. Valid accounts and legitimate remote administration are common across many actors. A match can justify investigating an event without materially identifying the actor. More specific malware or infrastructure evidence may improve attribution, but it must be evaluated in context and against plausible reuse. The same behavior appearing in two vendor reports may originate from one incident, just as two trackers may derive from one DLS entry.

### Identity and administrative dependencies

An identity incident becomes considerably more consequential when access to one administrative plane creates effective authority over another. In enterprises where directory services, endpoint administration, cloud services, backup management and virtualization share trust relationships, a logical separation in an architecture diagram may not correspond to independent security boundaries. GPO and SYSVOL are particularly relevant to the integrity of domain-managed systems, while vendor accounts and RMM platforms can extend authority beyond one organization.

The defensive question is whether those administrative dependencies are actually constrained. An inventory of privileged accounts is insufficient without an understanding of their effective reach. A provider with access to several tenants or organizations is an exposure concentration even if each customer&#x27;s perimeter is separately managed. None of the provider claims in the Chilean chronology establishes downstream compromise; that would need additional evidence.

### Visibility and recovery as independent capabilities

ESET&#x27;s H1 2026 report describes more than 100 EDR-killing tools observed in real incidents; Talos documented Qilin-related impairment of endpoint security, and ESET separately analyzed a framework associated with The Gentlemen. [S23, S39, S40] This does not mean all variants work against all products. It establishes that the adversary may actively target the sensor on which detection depends.

For a SOC, a missing heartbeat is neither proof of compromise nor evidence that the host is clean. It is a change in the ability to observe the environment. Its significance depends on the affected population, authorized maintenance and evidence from independent sources. Security teams need a defined response to lost visibility rather than simply treating every absence as an IT ticket or marking it as a healthy zero-alert period.

Recovery raises a similar question. Qilin and Akira reporting documents threats to recovery infrastructure and virtualized environments. [S08, S24] Backups provide limited assurance if restoration depends on the same administrative trust that has been compromised. The key security property is the ability to restore required business services from trustworthy data and infrastructure within the required time, including identity and management dependencies. My earlier article, [A Security Control Is Not Real Until It Can Be Operated](https://innershell-labs.github.io/2026/07/22/A_Security_Control_Is_Not_Real_Until_It_Can_Be_Operated.html), develops a general model for assessing that kind of operational guarantee. Here, its relevance is the concentration of consequences in regional businesses.

## 7. What the regional exposure means for different sectors

Manufacturing deserves particular attention. Dragos counted 1,020 global industrial ransomware records in Q1 2026 and 1,140 in Q2, of which 747 in the latter quarter concerned manufacturing. [S07, S08] This is a worldwide industrial dataset, not a South American incidence rate. Its significance is the observed pressure on industrial continuity and the importance of enterprise IT, ERP and virtualization dependencies.

An attacker does not need to compromise a PLC to stop a plant. A Chilean salmon producer, mining company or food processor may depend on digital planning, quality, traceability and dispatch workflows. If those services are unavailable, production may become unsafe, inefficient or commercially impossible even though the control system remains intact. That dependency is why a Red Team or risk assessment should distinguish direct OT compromise from operational disruption through IT. The distinction affects both remediation and recovery priorities.

| Sector | Material consequence and local evidence | What decision-makers should establish |
| --- | --- | --- |
| Manufacturing, mining, energy, food and agriculture | Production and traceability disruption; claims involving Garces Fruit, Valbifrut, Pucobre and Las Cenizas illustrate visible exposure, not an established sector-wide attack rate. | Which business services and administrative dependencies are required to sustain safe operation. |
| Finance | Fraud, confidentiality loss and service disruption; Tanner illustrates the value of internal financial/legal information. | Which sensitive data and payment workflows are protected, and what evidence supports incident scope and downstream exposure assessment. |
| Government and essential services | Public-service disruption; the Chilean OIV/PSE alert and Colombia&#x27;s Ministry of Justice illustrate different degrees of public disclosure. | Continuity of citizen-facing services, incident escalation, evidence preservation and regulatory reporting readiness. |
| Healthcare | Care availability and privacy; distinguish Clínica Maitenes&#x27; confirmed incident from the Hospital Clínico Universidad de Chile claim. | Whether clinical operations can continue safely and recover if shared digital dependencies fail. |
| Transportation and logistics | Operational dependence and commercially sensitive information; SAAM Towage and AGUNSA illustrate different evidence states. | Recovery of dispatch, logistics and supplier coordination, and assessment of exposed operational information. |
| Technology, MSPs and education | Concentrated customer access and heterogeneous identity populations; S&amp;A Chile, CONTAC, Nubox / SumaSaaS and the university listings illustrate the intelligence requirement. | Effective separation of customer environments, privileged access ownership and cross-organization incident communication. |

There is no evidence in this assessment to rank these sectors by a precise probability of attack. Prioritization should combine observed adversarial relevance, validated exposure and business consequence. The Chilean regulatory environment adds a practical requirement: organizations subject to Law 21.663 should verify their applicable incident-reporting duties and rehearse escalation, classification and communication with their responsible teams. Regulatory reporting is not a substitute for incident containment, but a response process that cannot recognize or escalate significant events in time is not operationally credible.

## 8. Outlook: what I would monitor next

From the September 2026 cutoff, my assessment for the next six to twelve months is that the access economy will remain a more durable risk factor than the leadership position of any particular ransomware brand. I would keep four hypotheses under review, with explicit conditions that would make me change my mind.

| Judgment | Confidence | What would change the assessment |
| --- | --- | --- |
| Affiliate movement will continue to sustain activity even when major providers are disrupted. | High | Persistent decline in comparable same-period listings together with evidence of reduced access supply and affiliate activity, not merely fewer active brands. |
| Identity and remote access will remain important regional exposure classes. | High | Sustained improvement in validated identity/edge coverage and incident evidence showing a meaningful shift in initial-access patterns. |
| Defense impairment, exfiltration and recovery disruption will remain material risks. | High | Evidence of sustained change in observed intrusion behavior, together with validated improvements in sensor independence and recovery resilience. |
| AI will accelerate parts of criminal work rather than independently explain regional intrusion growth. | Moderate | Credible incident evidence establishing more autonomous execution or a measurable change in capabilities and outcomes attributable to AI. |

### Intelligence gaps that matter

Chile lacks a public, consistently classified historical dataset covering named claims, incident confirmations, corroborated exposure and disputed records. It also lacks comparable denominators for identity exposure, unsupported appliances, vendor access and recovery-plane dependencies. For Tanner, SAAM Towage, AGUNSA, Difor and many other listings, initial access remains publicly unresolved. We cannot reliably assign most of those cases to a specific affiliate. Those are distinct gaps and should lead to distinct collection requirements.

A useful public incident disclosure would describe the affected service classes, confirmed impact, broad initial-access category if established, time of discovery, containment and recovery status, with appropriate redactions. When technical detail cannot safely be released, explaining that limitation is more useful than speculation. This need not mean publishing victim data, exploit details or sensitive infrastructure information. In my view, the Chilean industry loses too much defensive learning when public discussions end at a leak-site screenshot or a vague company statement.

Chile does not need to wait for every DLS claim to be confirmed before investing in prevention. It also does not need to inflate every listing into a proven intrusion to justify that investment. The evidence already supports examining how identities, privileged administration, data access and recovery are interconnected. What remains uncertain should drive investigation and collection, not be concealed behind a confident national ranking.

I would judge the value of this landscape by whether it changes an organization&#x27;s intelligence requirements, its assessment of material dependencies or the evidence it demands before relying on a control. Knowing which criminal brands are active is useful. Understanding how much of their potential impact is enabled by the organization&#x27;s own architecture is what makes that intelligence worth acting on.

## Sources and references

References identify public material available by 21 September 2026 and historical claim observations. Some tracker pages are dynamic; present-day totals are not treated as historical measurements. No stolen documents were collected or reproduced for this revision. Primary-source verification was selective, and specific limits are stated in the relevant case analysis.

**[S01]** [Recorded Future / Insikt Group — Latin America and the Caribbean Cybercrime Landscape (2025 data, 2026 publication)](https://www.recordedfuture.com/research/latin-america-and-the-caribbean-cybercrime-landscape)

**[S02]** [Check Point Research — The State of Ransomware Q2 2025](https://research.checkpoint.com/2025/the-state-of-ransomware-q2-2025/)

**[S03]** [Check Point Research — The State of Ransomware Q3 2025](https://research.checkpoint.com/2025/the-state-of-ransomware-q3-2025/)

**[S04]** [Check Point Research — The State of Ransomware Q1 2026](https://research.checkpoint.com/2026/the-state-of-ransomware-q1-2026/)

**[S05]** [Check Point Research — The State of Ransomware Q2 2026 (13 August)](https://research.checkpoint.com/2026/the-state-of-ransomware-q2-2026/)

**[S06]** [ESET / WeLiveSecurity — Ransomware en el primer semestre de 2026](https://www.welivesecurity.com/es/ransomware/primer-semestre-2026-ataques-sectores-mas-afectados/)

**[S07]** [Dragos — Industrial Ransomware Analysis Q1 2026](https://www.dragos.com/dragos-industrial-ransomware-analysis-q1-2026)

**[S08]** [Dragos — Industrial Ransomware Analysis Q2 2026](https://www.dragos.com/blog/dragos-industrial-ransomware-analysis-q2-2026)

**[S09]** [Microsoft — Digital Defense Report 2025, Lumma Stealer country-level device observations](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/security/Microsoft-Digital-Defense-Report-2025.pdf)

**[S10]** [CrowdStrike — 2025 Latin America Threat Landscape Report: A Deep Dive into an Evolving Region](https://www.crowdstrike.com/en-us/blog/2025-latam-threat-landscape-report-deep-dive/)

**[S11]** [ANCI — Primer balance anual (2 January 2026)](https://anci.gob.cl/noticias/anci-primer-balance/)

**[S12]** [ANCI — Finalización del primer proceso de calificación de OIV (24 July 2026)](https://anci.gob.cl/noticias/anci-finaliza-el-primer-proceso-de-calificacion-de-operadores-de-importancia-vital/)

**[S13]** [ANCI — Actualización: filtraciones por robo de credenciales (8 May 2026)](https://anci.gob.cl/noticias/actualizacion-anci-filtraciones-por-robo-de-credenciales/)

**[S14]** [NIVEL4 Labs — Reproduction of National CSIRT alert AIC26-00002 (29 January 2026)](https://blog.nivel4.com/anci/csirt-nacional-alerta-sobre-incidente-de-efecto-significativo-en-entidad-estrategica-e-identifica-a-ransomware-qilin-como-autor)

**[S15]** [Clínica Maitenes — Comunicados: cybersecurity incident (13 June 2026)](https://clinicamaitenes.cl/comunicados/)

**[S16]** [Ransomwatch — Chile historical claim records (dynamic tracker; original report observations)](https://ransomwatch.mousqueton.io/map/CL)

**[S17]** [Interferencia — Hackeo a Tanner expone gestiones vinculadas a Antonio Jalaff, Factop, Francisco Frei y CorpGroup (17 September 2026)](https://interferencia.cl/articulos/hackeo-tanner-expone-gestiones-vinculadas-antonio-jalaff-factop-francisco-frei-y-corpgroup)

**[S18]** [Google Threat Intelligence Group / Mandiant — Financially Motivated Threat Actor BREEZE COMET Targets Brazil (1 September 2026)](https://cloud.google.com/blog/topics/threat-intelligence/financially-motivated-threat-actor-breeze-comet-targets-brazil)

**[S19]** [CTIR.Gov Brazil — Recommendation 03/2026](https://www.gov.br/gsi/pt-br/assuntos/ctir/recomendacoes/2026/recomendacao-03-2026)

**[S20]** [CTIR.Gov Brazil — Recommendation 04/2026](https://www.gov.br/gsi/pt-br/assuntos/ctir/recomendacoes/2026/recomendacao-04-2026)

**[S21]** [Colombian Ministry of Justice and Law — Actualización sobre el ataque cibernético (3 August 2026)](https://www.minjusticia.gov.co/Sala-de-prensa/Paginas/Actualizacion-sobre-el-ataque-cibernetico.aspx)

**[S22]** [COLCERT — Intelligence bulletins and reports 2026](https://colcert.gov.co/800/w3-propertyvalue-412601.html)

**[S23]** [ESET — Threat Report H1 2026](https://www.welivesecurity.com/es/informes/eset-threat-report-informe-de-amenazas-primer-semestre-2026/)

**[S24]** [MITRE ATT&amp;CK — Qilin, S1242](https://attack.mitre.org/software/S1242/)

**[S25]** [Check Point Research — Threat Intelligence Report, 18 May 2026](https://research.checkpoint.com/2026/18th-may-threat-intelligence-report/)

**[S26]** [Kaspersky — Ransomware attacks exceed 1.1 million attempts in Latin America (2025)](https://latam.kaspersky.com/about/press-releases/ataques-de-ransomware-superan-11-millones-de-intentos-en-america-latina)

**[S27]** [AmCham Chile — Seminar with ANCI on the Cybersecurity Framework Law (2026)](https://amchamchile.cl/noticia/seminario-de-amcham-chile-reune-a-la-anci-y-a-la-industria-en-plena-implementacion-de-la-ley-marco-de-ciberseguridad/)

**[S28]** [GalaxyWarden — Hospital Clínico Universidad de Chile listed by DireWolf (30 August 2026; unverified claim)](https://www.galaxywarden.com/blog/breach/hospital-clnico-universidad-de-chile-direwolf-2026-08)

**[S29]** [Interferencia — Contratos confidenciales: grupo hacker filtra miles de documentos de SAAM Towage (22 May 2026; dated archive entry, not full article)](https://interferencia.cl/secciones/empresas?_url=%2Fsecciones%2Fempresas&page=1)

**[S30]** [Colombian Ministry of Justice and Law — Technology recovery plan after cyber incident (August 2026)](https://www.minjusticia.gov.co/Sala-de-prensa/Paginas/MinJusticia-activa-plan-de-recuperacion-tecnologica-luego-de-vulneracion-cibernetica-garantizando-servicios-esenciales.aspx)

**[S31]** [DeXpose — Qilin claim against Ejército Argentino (24 July 2026)](https://www.dexpose.io/qilin-ransomware-group-targets-ejercito-argentino/)

**[S32]** [Ransomware.live — Chile historical listings and Tanner record (dynamic tracker; original September 2026 observations)](https://www.ransomware.live/country/CHL)

**[S33]** [SOCRadar — Chile claim listings (September snapshot retained in original article)](https://socradar.io/free-tools/ransomware-intelligence/countries/chile)

**[S34]** [Security Advisor — Chile bajo presión RaaS: actores, TTPs e inflexión regulatoria (2026)](https://sadvisor.com/chile-bajo-presion-raas-actores-ttps-e-inflexion-regulatoria/)

**[S35]** [DeXpose — SAAM Towage listing (April 2026; claim reporting)](https://www.dexpose.io/qilin-ransomware-strikes-saam-towage-in-chile/)

**[S36]** [ANCI — Public message about the Qilin incident (historical screenshot retained in the original article)](https://x.com/ANCIChile/status/2016609735160496194)

**[S37]** [Hudson Rock / InfoStealers — Telefónica breach and reported infostealer connection (11 January 2025)](https://www.infostealers.com/article/telefonica-breach-infostealer-malware-opens-door-for-social-engineering-tactics/)

**[S38]** [24 Horas — Investigation concerning Entel, Movistar and Telmex (9 August 2026)](https://www.24horas.cl/actualidad/nacional/pdi-investiga-posible-espionaje-a-entel-movistar-telmex-hackeo)

**[S39]** [Cisco Talos — Qilin EDR killer analysis](https://blog.talosintelligence.com/qilin-edr-killer/)

**[S40]** [ESET — GentleKiller: analysis of The Gentlemen EDR-killer framework (June 2026)](https://www.welivesecurity.com/es/investigaciones/gentlekiller-analisis-del-framework-edr-killer-de-gentlemen/)

**[S41]** [Emol — Clínica Dávila acknowledges cybersecurity incident and forensic analysis (19 December 2025)](https://www.emol.com/noticias/Nacional/2025/12/19/1186381/hackean-sitio-web-clinica-davila.html)

**[S42]** [SERNAC — Information request concerning Clínica Dávila (24 December 2025)](https://www.sernac.cl/portal/604/w3-article-87923.html)

**[S43]** [Interferencia — Hackers publican información de pacientes de Clínica Dávila robada en diciembre por otro grupo (18 March 2026; dated archive entry)](https://interferencia.cl/secciones/empresas?_url=%2Fsecciones%2Fempresas&page=1)
