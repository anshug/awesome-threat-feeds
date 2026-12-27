![Awesome Threat Feeds: what each feed provides, how to get it and whether you can use it at work. By Anshu Gupta, with the Tejas, G-CISO and Fixin Security logos.](assets/banner.jpg)

# Awesome Threat Feeds

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/anshug/awesome-threat-feeds)](https://github.com/anshug/awesome-threat-feeds/stargazers)

**85 threat feeds, detection rules, advisories and lookup tools, with what each one provides, how to get it and whether you can use it at work.**

**[Web page](https://anshug.github.io/awesome-threat-feeds/)** | [Where to start](#where-to-start) | [Starter stacks](#starter-stacks) | [Feeds](#feeds) | [Tips](#tips) | [FAQ](#faq) | [Suggest a feed](#suggest-or-correct-a-feed)

If the list helps you, please star the repo. It helps other defenders find it.

Curated by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Also on [anshugupta.com](https://www.anshugupta.com/resources/threat-feeds), [Fixin Security](https://www.fixinsecurity.com/threat-feeds.html) and [Tejas Cyber Network](https://www.tejascybernetwork.com/resource/threat-feeds).

Checked 27 December 2026. Terms are summarized from each provider's own pages. They change, so read them before you rely on a feed.

## Where to Start

- **Patch first:** CISA KEV and your vendors' advisories. Then use EPSS, weighed against your exposure and business impact. A CVE missing from KEV can still be exploited.
- **Block:** Spamhaus DROP. It is free for business and rarely blocks good traffic. Run it in alert mode first and keep a way to roll back.
- **Detect:** ET Open for network traffic and Sigma for logs.
- **Check your own network:** Shadowserver's free daily reports.
- **Share and enrich:** The MISP default feeds, once you have checked each feed's terms, with MISP Warninglists to catch false positives. OTX is free only for non-commercial use.

## Starter Stacks

Each stack builds on the one before. ET Open includes Spamhaus DROP rules, so if you also block with DROP, turn one of them off.

**Lean Team, No Budget.** Patch, block and see your own exposure with sources that are free for business.

- [CISA Known Exploited Vulnerabilities (KEV)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [CISA Cybersecurity Advisories](https://www.cisa.gov/news-events/cybersecurity-advisories)
- [Spamhaus DROP](https://www.spamhaus.org/blocklists/do-not-route-or-peer/)
- [Shadowserver Reports](https://www.shadowserver.org/what-we-do/network-reporting/get-reports/)
- [Sigma Rules](https://github.com/SigmaHQ/sigma)

**Growing SOC: Add These.** Better patch ranking, network detection, DNS and supply chain coverage.

- [Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
- [Emerging Threats (ET) Open](https://community.emergingthreats.net/)
- [Infoblox Threat Intelligence](https://github.com/infobloxopen/threat-intelligence)
- [OpenSSF Malicious Packages](https://github.com/ossf/malicious-packages)
- [MISP Warninglists](https://github.com/MISP/misp-warninglists)

**Regulated or Enterprise: Add These.** Sector sharing, automation and analyst support. Expect membership, conditions or a budget.

- [Member ISACs](https://www.nationalisacs.org/members)
- [CISA Automated Indicator Sharing (AIS)](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/automated-indicator-sharing-ais)
- [CISA CSAF Advisories](https://github.com/cisagov/CSAF)
- [YARA Forge](https://yarahq.github.io/)
- [Commercial Threat Intelligence](#commercial-threat-intelligence)

## Feeds

"Block" marks a feed to consider for blocking after you test it. Under Business use, "Yes" means the license or terms allow it, sometimes with attribution. "Check terms" means I have not confirmed it, so read the terms or ask the provider.

Download the list as [CSV](feeds.csv) or [JSON](data.json), or filter it on the [web page](https://anshug.github.io/awesome-threat-feeds/#list).

### Malware and Command and Control

Malware URLs, files, certificates and command and control (C2) servers.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**URLhaus (abuse.ch)**](https://urlhaus.abuse.ch/) | Web addresses that distribute malware.<br>**Data:** URLs | Block, detect | Free Auth-Key. CSV, JSON, MISP, RPZ, Snort and Suricata. Refreshed every 5 minutes. | With conditions | Free for not-for-profit use. Business use may need a paid plan, sold through Spamhaus. [Source](https://abuse.ch/terms-of-use/) |
| [**ThreatFox (abuse.ch)**](https://threatfox.abuse.ch/) | IP addresses, domains, URLs and hashes tied to malware. Indicators expire after 6 months.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | Free Auth-Key. JSON, CSV, MISP, RPZ and Suricata. | With conditions | Free for not-for-profit use. Business use may need a paid plan, sold through Spamhaus. [Source](https://abuse.ch/terms-of-use/) |
| [**MalwareBazaar (abuse.ch)**](https://bazaar.abuse.ch/) | Malware samples and file hashes shared by the community.<br>**Data:** Malware samples, File hashes | Detect, investigate | Free Auth-Key. CSV, text, MISP and API. Recent additions refresh every 5 minutes. | With conditions | Free for not-for-profit use. Business use may need a paid plan, sold through Spamhaus. [Source](https://abuse.ch/terms-of-use/) |
| [**SSL Blacklist (abuse.ch)**](https://sslbl.abuse.ch/) | Certificate and JA3 fingerprints linked to malware. JA3 is less reliable now that browsers randomize TLS handshakes, and these entries are not tested against normal traffic. The botnet IP list was retired in January 2025.<br>**Data:** Certificates, JA3 | Detect | CSV and Suricata. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**Feodo Tracker (abuse.ch)**](https://feodotracker.abuse.ch/) (empty) | Botnet C2 servers for Emotet, QakBot and related malware. The service runs, but the list is empty after law enforcement takedowns.<br>**Data:** IPs | Monitor | Text, JSON and Suricata. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**C2IntelFeeds**](https://github.com/drb-ra/C2IntelFeeds) | C2 IP addresses and domains found by internet scanning. The verified lists remove known benign systems. The unverified lists may contain false positives.<br>**Data:** IPs, Domains | Detect, block | GitHub. Text, CSV and JSON, with 7, 30 and 90-day windows. | No | Free, non-commercial only (CC BY-NC-SA 4.0). |
| [**MalShare**](https://malshare.com/) | Public repository of malware samples.<br>**Data:** Malware samples, File hashes | Investigate | Free API key. Hash lists cover the past 24 hours. | Check terms | Free. Read the terms of service first. [Source](https://malshare.com/doc.php) |
| [**ESET Malware IOCs**](https://github.com/eset/malware-ioc) | Indicators from ESET's published malware research.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | GitHub. | Yes | Free (BSD 2-Clause). |
| [**Unit 42 Timely Threat Intel**](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel) | Indicators behind Palo Alto Networks Unit 42's social media posts on active threats.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | GitHub. Text files. | Yes | Free (GPL-3.0), provided as is. |
| [**OpenSSF Malicious Packages**](https://github.com/ossf/malicious-packages) | Reports of malicious open source packages, such as typosquats and hijacked releases.<br>**Data:** Packages | Detect, block | GitHub. OSV format JSON. Also in OSV.dev, so remove duplicates. | Yes | Free (Apache 2.0). |
| [**Volexity Threat Intel**](https://github.com/volexity/threat-intel) | Indicators and rules behind Volexity's published research, sorted by year and post.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | GitHub. CSV, YARA, Snort and Suricata. | Yes | Free (BSD 2-Clause). |

### IP Blocklists and Reputation

Addresses seen attacking, scanning, spamming or under criminal control.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Spamhaus DROP**](https://www.spamhaus.org/blocklists/do-not-route-or-peer/) | Networks controlled by spam and cybercrime operations, with very few false positives.<br>**Data:** IP ranges, ASNs | Block | No sign-up. JSON for IPv4, IPv6 and ASNs. Changes daily. | Yes | Free for any size or type of business. Credit Spamhaus if you put it in a product. |
| [**Spamhaus DNS Blocklists**](https://www.spamhaus.org/blocklists/) | IP and domain reputation for filtering email. The PBL part lists addresses that should not send mail directly, not malicious ones.<br>**Data:** IPs, Domains | Block, enrich | DNS queries through your own resolver. | Paid plan | Free for low-volume, non-commercial use. Paid for other use. [Source](https://www.spamhaus.org/blocklists/dnsbl-fair-use-policy/) |
| [**DShield (SANS Internet Storm Center)**](https://isc.sans.edu/) | The top 20 attacking /24 networks over the last three days, plus scan data.<br>**Data:** IP ranges | Block, investigate | No sign-up. Text list and API in XML or JSON. | No | Free, no resale. Block list is non-commercial (CC BY-NC-SA). |
| [**CINS Army List**](https://cinsscore.com/) | Up to 15,000 IP addresses with poor reputation, from Sentinel sensors.<br>**Data:** IPs | Block | No sign-up. Text. | Yes | Free. The provider lets you use it "in any way you see fit", with no formal license. |
| [**blocklist.de**](https://www.blocklist.de/en/export.html) | IP addresses that attacked servers in the last 48 hours, grouped by service.<br>**Data:** IPs | Block | No sign-up. Text, DNS and API. Refreshed every 30 minutes. | Check terms | Free. |
| [**Binary Defense Banlist**](https://www.binarydefense.com/banlist.txt) | IP addresses from the Artillery threat feed.<br>**Data:** IPs | Block | No sign-up. Text. | With conditions | Free, but not for resale or paid services. |
| [**FireHOL IP Lists**](https://iplists.firehol.org/) | Combines and compares public IP lists. Level 1 includes DShield, Spamhaus DROP and Feodo Tracker. It also includes private address ranges, so apply it only to internet-facing traffic.<br>**Data:** IPs | Block | No sign-up. Text, on its website and GitHub. | With conditions | Free. Each source list keeps its own terms. |
| [**IPsum**](https://github.com/stamparm/ipsum) | Merges 30+ public blocklists and shows how many list each IP address. Its sources overlap with DShield, CINS Army, blocklist.de and Binary Defense.<br>**Data:** IPs | Block, enrich | GitHub. Text. Updated daily. | With conditions | Free. The Unlicense covers the project, but the 30+ source lists keep their own terms. [Source](https://github.com/stamparm/maltrail/tree/master/feeds) |
| [**CrowdSec Blocklists**](https://www.crowdsec.net/blocklists) | IP addresses attacking CrowdSec users.<br>**Data:** IPs | Block | Free account. Connects to major firewalls. | With conditions | Top Attackers list is free. Others are paid. |
| [**AbuseIPDB**](https://www.abuseipdb.com/) | Community reports of abusive IP addresses.<br>**Data:** IPs | Enrich, block | Free API key. 1,000 checks a day and a blocklist of up to 10,000 IPs. | Paid plan | Free plans are barred from commercial use. Paid for business. [Source](https://www.abuseipdb.com/legal) |
| [**GreyNoise**](https://www.greynoise.io/) | Shows which IP addresses scan the whole internet, to help cut alert noise. Many scanners are harmless.<br>**Data:** IPs | Enrich | Free account, up to 50 searches a week. | With conditions | Free and paid. Use is limited to your own internal or non-commercial purposes. [Source](https://www.greynoise.io/terms) |
| [**Project Honey Pot**](https://www.projecthoneypot.org/list_of_ips.php) | IP addresses that harvest emails, send spam or attack websites.<br>**Data:** IPs | Enrich, block | Website. Full lists need a free login. | Check terms | Free. |
| [**Dataplane.org**](https://dataplane.org/) | Scanning and login attempts seen by 300+ sensors on six continents.<br>**Data:** IPs | Detect, enrich | No sign-up. Text, one file per signal. Most refresh hourly. | Check terms | Free, from a nonprofit. No license stated. [Source](https://dataplane.org/signals.html) |
| [**Team Cymru Bogons**](https://www.team-cymru.com/bogon-networks) | Reserved and unallocated address space that should not appear on the internet.<br>**Data:** IP ranges | Block | BGP, HTTP, DNS and other formats. | Check terms | Free. |
| [**Tor Exit List**](https://check.torproject.org/torbulkexitlist) | Exit addresses of the Tor network. Using Tor is not malicious in itself.<br>**Data:** IPs | Enrich, investigate | No sign-up. Text. | Check terms | Free. |

### Phishing and Malicious Domains

Phishing pages, unsafe URLs and domains to block.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**OpenPhish**](https://openphish.com/phishing_feeds.html) | Live phishing URLs.<br>**Data:** URLs | Detect | Community feed is a text file, updated every 12 hours. | Paid plan | Community feed is for personal use, not security operations. Paid for business. |
| [**PhishTank**](https://phishtank.org/) | Community-verified phishing URLs, run by Cisco Talos.<br>**Data:** URLs | Block, investigate | Free key for automated downloads. CSV, XML and other formats, updated hourly. | Check terms | Free download. The site links to Cisco's license agreement and states no separate data license. [Source](https://phishtank.org/developer_info.php) |
| [**PhishStats**](https://phishstats.info/) | Phishing URLs with scores, IP addresses and countries.<br>**Data:** URLs, IPs | Detect, investigate | Free account and API, 150 requests a day. | Check terms | Free and paid. |
| [**Phishing.Database**](https://github.com/Phishing-Database/Phishing.Database) | Phishing domains and links, tested to see which are still active.<br>**Data:** Domains, URLs | Block | Text files, linked from GitHub. Downloads are rate limited. | Yes | Free (MIT). |
| [**CERT Polska Warning List**](https://cert.pl/en/warning-list/) | Phishing domains aimed at people in Poland.<br>**Data:** Domains | Block | No sign-up. Updated around the clock. | Check terms | Free. |
| [**HaGeZi Threat Intelligence Feeds**](https://github.com/hagezi/dns-blocklists) | Malware, phishing, scam and C2 domains for DNS filtering.<br>**Data:** Domains | Block | GitHub. Several DNS and RPZ formats, in three sizes. | With conditions | Free (GPL-3.0). The maintainer asks organizations to check the terms of the upstream sources too. [Source](https://github.com/hagezi/dns-blocklists/blob/main/sources.md) |
| [**Infoblox Threat Intelligence**](https://github.com/infobloxopen/threat-intelligence) | Domains and other indicators from Infoblox research into DNS threat actors.<br>**Data:** Domains, IPs | Detect, block | GitHub. CSV and MISP JSON. | Yes | Free with attribution (CC BY 4.0). |
| [**Google Safe Browsing**](https://developers.google.com/safe-browsing) | Google's lists of phishing and malware sites.<br>**Data:** URLs | Block, enrich | API key. | No | Free, non-commercial only. |
| [**Google Web Risk**](https://cloud.google.com/web-risk) | The commercial version of Safe Browsing, for checking URLs.<br>**Data:** URLs | Block, enrich | Google Cloud API. | With conditions | Paid Google Cloud service, with 100,000 free lookups a month. Needs a billing account. |

### Vulnerabilities and Exploitation

What to patch first.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**CISA Known Exploited Vulnerabilities (KEV)**](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Vulnerabilities confirmed as exploited in the wild. Due dates bind US federal civilian agencies only, under directive BOD 26-04 since June 2026.<br>**Data:** CVEs | Prioritize | No sign-up. CSV and JSON. | Yes | Free for any use (CC0). [Source](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) |
| [**Exploit Prediction Scoring System (EPSS)**](https://www.first.org/epss/) | Daily estimate from FIRST of how likely each CVE is to be exploited in the next 30 days. It does not measure severity or your own risk.<br>**Data:** CVEs | Prioritize | No sign-up. Daily CSV and API. | Yes | Free. FIRST asks for credit in publications and products. [Source](https://www.first.org/epss/faq) |
| [**VulnCheck KEV**](https://www.vulncheck.com/kev) | A broader list of exploited vulnerabilities, with evidence. Free accounts also get an NVD-compatible API and a list of C2 servers.<br>**Data:** CVEs | Prioritize | Free community account. | Yes | Free, including in commercial products, with prominent credit to VulnCheck. Other products are paid. [Source](https://docs.vulncheck.com/community/vulncheck-kev/attribution) |
| [**National Vulnerability Database (NVD)**](https://nvd.nist.gov/vuln/data-feeds) | CVE details, severity scores and affected products, from NIST. Since April 2026 it enriches priority CVEs first, so others may lack NVD data.<br>**Data:** CVEs | Enrich | API and JSON 2.0 files. | Yes | Free, public domain. Apps that use it are asked to say that NVD does not endorse them. [Source](https://nvd.nist.gov/general/FAQ-Sections/General-FAQs) |
| [**CISA Vulnrichment**](https://github.com/cisagov/vulnrichment) | Adds exploitation status, automation and impact ratings (SSVC) to new CVEs, plus some severity scores and weakness types. Helps where NVD data is missing.<br>**Data:** CVEs | Prioritize, enrich | GitHub. JSON in CVE record format. Also included in the CVE List. | Yes | Free for any use (CC0). |
| [**CVE List**](https://github.com/CVEProject/cvelistV5) | The official CVE records, written by the organizations that assign them.<br>**Data:** CVEs | Enrich | GitHub. JSON, updated through the day. | Yes | Free, including commercial use and redistribution. Keep the CVE copyright notice and license. [Source](https://www.cve.org/Legal/TermsOfUse) |
| [**European Vulnerability Database (EUVD)**](https://euvd.enisa.europa.eu/) | ENISA's vulnerability database, including exploited and critical lists.<br>**Data:** CVEs | Prioritize, enrich | No sign-up. API. | Check terms | Free. |
| [**OSV.dev**](https://osv.dev/) | Vulnerabilities in open source packages.<br>**Data:** Packages, CVEs | Enrich | No sign-up. API and scanner. | With conditions | Free. Each source database keeps its own license. |
| [**GitHub Advisory Database**](https://github.com/github/advisory-database) | Security advisories for open source packages.<br>**Data:** Packages, CVEs | Enrich | GitHub. OSV format JSON. | Yes | Free (CC BY 4.0). |
| [**Exploit Database**](https://www.exploit-db.com/) | Public exploit code matched to CVEs. A published exploit raises urgency, but it does not prove attacks are happening.<br>**Data:** CVEs, Exploits | Prioritize, investigate | Website and GitLab. Do not run exploits outside a test lab. | Yes | Free (GPL-2.0 or later). [Source](https://gitlab.com/exploit-database/exploitdb) |

### Government and Vendor Advisories

Official alerts and fixes. Follow the vendors whose products you run.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**CISA Cybersecurity Advisories**](https://www.cisa.gov/news-events/cybersecurity-advisories) | Alerts and joint advisories on active threats, plus industrial control system and medical device advisories. Some include indicators.<br>**Data:** Reports, CVEs | Detect, prioritize | No sign-up. Website, email and RSS. | Yes | Free. US government work, so no US copyright. Material from partners may differ. |
| [**CISA CSAF Advisories**](https://github.com/cisagov/CSAF) | CISA's IT and industrial system advisories in machine-readable form, plus some republished from vendors.<br>**Data:** CVEs | Prioritize | GitHub. CSAF 2.0 JSON. | With conditions | Free. CISA's own advisories are US government work. Republished vendor files keep the vendor's terms. |
| [**UK NCSC Reports and Advisories**](https://www.ncsc.gov.uk/information/rss-feeds) | Threat reports, alerts and guidance from the UK's National Cyber Security Centre.<br>**Data:** Reports | Investigate, prioritize | No sign-up. RSS. | Yes | Free with attribution (Open Government Licence v3.0). Third-party images and logos are excluded. [Source](https://www.ncsc.gov.uk/section/about-this-website/terms-and-conditions) |
| [**Microsoft Security Update Guide**](https://msrc.microsoft.com/update-guide) | Microsoft's own record of its vulnerabilities, affected versions and fixes.<br>**Data:** CVEs | Prioritize | No API key. CVRF API, CSAF files and RSS. | Check terms | Free. |
| [**Cisco Security Advisories (openVuln API)**](https://developer.cisco.com/docs/psirt/) | Cisco advisories with affected releases and fixed versions.<br>**Data:** CVEs | Prioritize | RSS needs no sign-up. The API needs a registered application. JSON, XML and CSAF. | Check terms | Free. |

### Detection Rules and False Positive Filters

Rules that find attacker behavior, and lists that catch false alarms. Test them on your own logs first.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Emerging Threats (ET) Open**](https://community.emergingthreats.net/) | Network detection rules for current threats. Includes rules built from Spamhaus DROP, DShield and CINS Army.<br>**Data:** Network rules | Detect | No sign-up. Suricata and Snort rules. Updated daily. | Yes | Free. Most rules are BSD licensed and an older range is GPL. ET Pro is paid. [Source](https://community.emergingthreats.net/t/licensing-of-third-party-rules/2396) |
| [**Sigma Rules**](https://github.com/SigmaHQ/sigma) | Thousands of log detection rules you can convert for most SIEMs.<br>**Data:** Log rules | Detect, hunt | GitHub. YAML. | Yes | Free with attribution (Detection Rule License 1.1). |
| [**YARA Forge**](https://yarahq.github.io/) | YARA rules from 45+ repositories, checked, cleaned of duplicates and packed into three sizes. Start with the core set.<br>**Data:** YARA rules | Detect, hunt | GitHub. YARA, released weekly. | With conditions | Free. Each rule keeps its author's license. [Source](https://github.com/YARAHQ/yara-forge) |
| [**Elastic Detection Rules**](https://github.com/elastic/detection-rules) | Elastic's rules for endpoint, cloud, identity and network logs.<br>**Data:** Log rules | Detect, hunt | GitHub. TOML, built for Elastic Security. | With conditions | Free (Elastic License 2.0). You cannot offer it as a managed service. |
| [**Splunk Security Content**](https://github.com/splunk/security_content) | Splunk's detections, grouped into analytic stories.<br>**Data:** Log rules | Detect, hunt | GitHub. YAML, built for Splunk. | Yes | Free (Apache 2.0). |
| [**MISP Warninglists**](https://github.com/MISP/misp-warninglists) | Well-known services and address ranges that often cause false positives, including AWS, Azure, Google Cloud and the Tranco top sites. A match is a warning, not proof that something is safe.<br>**Data:** Known-good lists | Reduce false positives | GitHub. JSON, built into MISP. | Yes | Free (CC0). |

### Sharing Communities and Threat Context

Groups, platforms and reference data that add context.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**LevelBlue Open Threat Exchange (OTX)**](https://otx.alienvault.com/) | Community platform, formerly AlienVault OTX, with millions of indicators.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | Free account. API, SDK and STIX/TAXII. | No | Free for non-commercial use only. The terms also bar redistribution. [Source](https://www.levelblue.com/legal/otx-eula-terms) |
| [**MISP Default Feeds**](https://www.misp-project.org/feeds/) | 111 public feeds from 54 providers, ready to load into MISP. They include URLhaus, ThreatFox, IPsum, blocklist.de, PhishTank and OpenPhish, so check for repeats and for each feed's terms.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, enrich | MISP, CSV and text. | With conditions | Free. Each feed keeps its own terms. [Source](https://github.com/MISP/MISP/blob/2.5/app/files/feed-metadata/defaults.json) |
| [**CIRCL OSINT Feed**](https://www.circl.lu/doc/misp/feed-osint/) | Threat events curated by Luxembourg's CIRCL. Also in the MISP default feeds, so load it once.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | No sign-up. MISP format. | Check terms | Free. |
| [**Shadowserver Reports**](https://www.shadowserver.org/what-we-do/network-reporting/get-reports/) | Daily reports on exposed or compromised systems in your own network.<br>**Data:** Your own exposed systems | Find exposures | Request access. Email or API. | Yes | Free. |
| [**CISA Automated Indicator Sharing (AIS)**](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/automated-indicator-sharing-ais) | Two-way exchange of threat indicators between government and industry.<br>**Data:** IPs, Domains, URLs, File hashes | Detect | Join as a participant. TAXII 2.1. | Yes | Free. The US law that protects sharing runs to March 19, 2027 unless Congress extends it. |
| [**Member ISACs**](https://www.nationalisacs.org/members) | Sector groups that share threat information with members.<br>**Data:** Reports | Investigate | Membership. | With conditions | Varies by group. |
| [**Ransomware.live**](https://www.ransomware.live/) | Victims and groups seen on ransomware leak sites. These are criminals' claims, so confirm them before you act.<br>**Data:** Ransomware claims | Investigate | Free API key for the PRO API, with STIX 2.1 over TAXII 2.1. RSS. | With conditions | Free. The API without a key is for personal use only. Read the terms before business use. [Source](https://www.ransomware.live/api) |
| [**RansomLook**](https://www.ransomlook.io/) | Open source tracker of ransomware leak sites, notes and groups. A second source to compare with Ransomware.live. Posts are unverified claims.<br>**Data:** Ransomware claims | Investigate | No sign-up to browse. Website, RSS and API. | Yes | Free with attribution (CC BY 4.0). [Source](https://www.ransomlook.io/about) |
| [**TweetFeed**](https://tweetfeed.live/) | Indicators that researchers post on X, collected automatically and not verified.<br>**Data:** IPs, Domains, URLs, File hashes | Investigate | No sign-up. CSV, JSON, RSS, MISP, STIX and API. Refreshed every 15 minutes. | Yes | Free for any use (CC0). [Source](https://github.com/0xDanielLopez/TweetFeed#balance_scale-license) |
| [**IBM X-Force Exchange**](https://exchange.xforce.ibmcloud.com/) | Threat research, reputation data and shared collections.<br>**Data:** IPs, Domains, URLs, File hashes | Investigate | Free IBMid for the website. The API needs a paid plan, with a 30-day trial. | Paid plan | Free website access. API is paid. [Source](https://www.ibm.com/support/pages/node/7233123) |

### Lookup Tools and Sandboxes

Check one address, file, link or domain at a time.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**VirusTotal**](https://www.virustotal.com/) | Checks files, URLs, domains and IP addresses against many security engines.<br>**Data:** IPs, Domains, URLs, File hashes | Investigate | Free API key. 500 requests a day, 4 a minute. | Paid plan | The free API is barred from commercial products, and from business workflows that add no new files. [Source](https://docs.virustotal.com/reference/public-vs-premium-api) |
| [**urlscan.io**](https://urlscan.io/) | Scans a web page and shows what it loads, with searchable past scans.<br>**Data:** URLs, Domains, IPs | Investigate | Website and API. | Check terms | Free and paid. |
| [**Hybrid Analysis**](https://hybrid-analysis.com/) | Sandbox reports on suspicious files and URLs. Whatever you submit may be shared publicly.<br>**Data:** Files, URLs, File hashes | Investigate | Website, API and a public JSON feed. | No | Free, but barred from commercial use and from serving clients. [Source](https://hybrid-analysis.com/terms) |
| [**YARAify (abuse.ch)**](https://yaraify.abuse.ch/) | Scans files against a large set of YARA rules, and hosts community rules.<br>**Data:** YARA rules, Files | Investigate | Website and API. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**Shodan**](https://www.shodan.io/) | Shows internet-facing devices, open ports and services. Being listed does not mean a system is compromised.<br>**Data:** IPs, Domains | Investigate, find exposures | Free account with basic search. Website and API. | Paid plan | Free and paid. Commercial use comes with the paid API plans. [Source](https://account.shodan.io/billing) |
| [**Censys**](https://platform.censys.io/) | Shows internet-facing hosts, services and certificates.<br>**Data:** IPs, Domains, Certificates | Investigate, find exposures | Free account with monthly credits. Website and API. | Paid plan | Free accounts are barred from commercial use, including internal business use. [Source](https://censys.com/terms-of-service/) |
| [**Have I Been Pwned**](https://haveibeenpwned.com/API/v3) | Shows which breaches exposed an email address, password or a domain you have verified.<br>**Data:** Emails, Passwords, Domains | Investigate, find exposures | Website and API. Passwords API needs no key. Email and domain lookups by API need a paid key. | With conditions | Free and paid. Breach data needs attribution (CC BY 4.0). |
| [**Cisco Talos Intelligence Center**](https://talosintelligence.com/reputation_center) | IP address and domain reputation.<br>**Data:** IPs, Domains | Investigate | Website. | Check terms | Free. |
| [**MxToolbox**](https://mxtoolbox.com/problem/blacklist/) | Checks whether a mail server is on email blocklists.<br>**Data:** IPs, Domains | Investigate | Website. | Check terms | Free and paid. |
| [**IPVoid**](https://www.ipvoid.com/ip-blacklist-check/) | Checks an IP address against 80+ blocklists.<br>**Data:** IPs | Investigate | Website. | Check terms | Free. API is paid. |
| [**Pulsedive**](https://pulsedive.com/) | Indicator search with risk and context.<br>**Data:** IPs, Domains, URLs | Enrich | Free account. API and bulk feed are paid add-ons. | Check terms | Free and paid. |
| [**RIPEstat**](https://stat.ripe.net/) | Shows who announces an IP range, its routing history and its RPKI status. Useful when you suspect a route hijack.<br>**Data:** IP ranges, ASNs | Investigate | No sign-up for normal use. Website and JSON API. | With conditions | Free. Products and reports built on its routing data must credit RIPE NCC with its logo and a link. [Source](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/commercial-use/) |

### Reference Data and Directories

Background knowledge and lists of other sources. These are not feeds of indicators.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**MITRE ATT&CK**](https://attack.mitre.org/resources/attack-data-and-tools/) | Attacker tactics and techniques. Reference data, not indicators.<br>**Data:** Attacker techniques | Reference | STIX and Excel. | Yes | Free, including commercial use. Keep MITRE's copyright notice and license. [Source](https://github.com/mitre-attack/attack-stix-data/blob/master/LICENSE.txt) |
| [**Malpedia**](https://malpedia.caad.fkie.fraunhofer.de/) | Reference library of malware families, reports and YARA rules from Fraunhofer FKIE.<br>**Data:** Malware families, YARA rules | Investigate | Website. Samples and non-public rules need an invitation. | No | Free, non-commercial (CC BY-NC-SA 3.0). Material that is not public is TLP:AMBER by default. [Source](https://malpedia.caad.fkie.fraunhofer.de/usage/tos) |
| [**MANRS Observatory**](https://observatory.manrs.org/) | Shows how well networks follow routing security practices.<br>**Data:** IP ranges, ASNs | Reference | Website. | Check terms | Free. |
| [**threatfeeds.io**](https://threatfeeds.io/) (partly outdated) | Directory of free feeds. Some of its listings no longer work.<br>**Data:** Links to feeds | Reference | Website. | Check terms | Free. |

### Commercial Threat Intelligence

Paid services with analyst research, support and wider coverage. These are three well-known examples, not a ranking or a full list. Neither Anshu Gupta nor SVCI (Silicon Valley CISO Investments) holds a private investment or advisory role in any vendor listed on this page.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Google Threat Intelligence**](https://cloud.google.com/security/products/threat-intelligence) | Combines Mandiant research, VirusTotal and Google data.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | Platform and API. | Paid plan | Paid. |
| [**Recorded Future**](https://www.recordedfuture.com/) | Risk-scored intelligence on threats, vulnerabilities and third parties.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, prioritize | Platform and API. | Paid plan | Paid. |
| [**CrowdStrike Threat Intelligence**](https://www.crowdstrike.com/en-us/platform/threat-intelligence/) | Adversary tracking, reports and indicators.<br>**Data:** IPs, Domains, URLs, File hashes | Detect, investigate | Platform and API. | Paid plan | Paid. |

## Tips

- Start with a need. Match each feed to a threat, a system and an action before you load it.
- Read the terms first. Free to download does not always mean free for business use.
- Run a new feed in alert mode before you block with it. Keep an allowlist and a way to roll back.
- Take care with shared IP addresses. Cloud, CDN, VPN and mobile networks put many users behind one address. Do not allowlist a whole cloud provider either, because attackers rent from them too.
- Expire old indicators. IP addresses often change hands.
- Do not count copies as proof. FireHOL, IPsum and the MISP default feeds repeat many lists shown here, so three matches can be one sighting. Remove duplicates and keep the original source.
- Treat an empty feed and a failed download differently. Keep the last good copy, with an age limit, and alert on sudden changes in size.
- Never upload confidential files or private links to public scanners. Other people may be able to see them.
- Follow Traffic Light Protocol (TLP) labels when you share. They set who may see the data. They are not a license.
- Fetch no more often than the provider updates. Some block heavy users.

## What Changed in 2026

- **April:** NVD began enriching priority CVEs first. Others may have no NVD severity score, so check CISA Vulnrichment or the CVE record. [Source](https://www.nist.gov/itl/nvd)
- **June:** CISA replaced BOD 22-01 with BOD 26-04. KEV due dates for US federal agencies now depend on risk. [Source](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk)
- **August:** Microsoft stopped selling Defender Threat Intelligence on its own. It is now part of Defender and Sentinel. [Source](https://mc.merill.net/message/MC1192257)
- **December:** Congress extended the US law that protects threat sharing to March 19, 2027. CISA's AIS relies on it. [Source](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/automated-indicator-sharing-ais)
- **December:** VulnCheck gave free accounts an NVD-compatible API and a list of C2 servers. [Source](https://www.vulncheck.com/press/community-25000-members-nvd-api-c2-intelligence)

## FAQ

**Which threat feeds can a business use for free?**

30 entries on this list are marked "Yes" under Business use. Good ones to start with are CISA KEV, Spamhaus DROP, ET Open, Sigma, MISP Warninglists and the GitHub Advisory Database. Some require attribution, so read the terms before you build on them.

**Which free feeds restrict business use?**

OTX, OpenPhish's community feed, Google Safe Browsing, C2IntelFeeds, Malpedia, Hybrid Analysis, the DShield block list, Spamhaus DNS Blocklists, VirusTotal's free API, and free accounts at AbuseIPDB and Censys do. URLhaus, ThreatFox and MalwareBazaar are free for not-for-profit use, and business use may need a paid plan. Binary Defense bars resale and paid services.

**Do KEV due dates apply to my company?**

Only if you are a US federal civilian agency or run systems for one. Everyone else can use KEV to decide what to fix first. In June 2026, CISA replaced the directive behind the dates (BOD 22-01) with BOD 26-04, which sets deadlines by risk.

**Do abuse.ch feeds need an account?**

Yes for URLhaus, ThreatFox and MalwareBazaar. Downloads need a free Auth-Key from auth.abuse.ch.

**Why is Feodo Tracker empty?**

abuse.ch says takedowns of Emotet in 2021 and Operation Endgame in 2024 left no active servers for the malware it tracks. An empty list is a valid result, not an error. ThreatFox and C2IntelFeeds cover newer C2 servers.

**Which feeds repeat each other?**

FireHOL Level 1 includes DShield, Spamhaus DROP and Feodo Tracker. IPsum draws on DShield, CINS Army, blocklist.de and Binary Defense. ET Open includes rules built from Spamhaus DROP, DShield and CINS Army. The MISP default feeds include IPsum, URLhaus, ThreatFox, blocklist.de, PhishTank, OpenPhish and the CIRCL OSINT feed. OSV.dev includes OpenSSF Malicious Packages and the GitHub Advisory Database, and the CVE List includes CISA Vulnrichment. Load the original or the combined list, not both, unless you remove duplicates.

**What is the difference between a threat feed and a lookup tool?**

A feed is data you load into a firewall, SIEM or detection tool. A lookup tool answers questions about one indicator at a time. This list also covers detection rules, advisories, sharing groups and reference data.

## Suggest or Correct a Feed

[Fill in the short form](https://github.com/anshug/awesome-threat-feeds/issues/new?template=suggest-a-feed.yml) with the link, the terms and what should change. For a pull request, edit `data.json` and run `python3 build.py`, which rebuilds the README, web page and CSV.

## Weekly Link Check

A [GitHub Action](.github/workflows/link-check.yml) checks every link once a week. It opens an issue when a page is gone, or when a listed GitHub repo is archived or has had no changes for 90 days. It does not test the data inside each feed.

## License

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can use, share and adapt the list, including commercially, with attribution. For example: "Awesome Threat Feeds by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/), licensed under CC BY 4.0", with a link to the license and a note if you changed it. This license covers the list itself. The linked feeds, rules and tools keep their own terms, and a listing here does not give you permission to use, resell or redistribute them.

Copyright 2026 [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). A listing is not an endorsement. Provided as is, without warranty of any kind.
