![Awesome Threat Feeds: threat intelligence feeds, blocklists and lookup tools. By Anshu Gupta, with the Tejas, G-CISO and Fixin Security logos.](assets/banner.jpg)

# Awesome Threat Feeds

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/anshug/awesome-threat-feeds)](https://github.com/anshug/awesome-threat-feeds/stargazers)

**63 threat intelligence feeds, blocklists and lookup tools, with what each one provides, how to get it and whether you can use it at work.**

**[Web page](https://anshug.github.io/awesome-threat-feeds/)** | [Where to start](#where-to-start) | [Feeds](#feeds) | [Tips](#tips) | [FAQ](#faq) | [Suggest a feed](#suggest-or-correct-a-feed)

If the list helps you, please star the repo. It helps other defenders find it.

Curated by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Also on [anshugupta.com](https://www.anshugupta.com/resources/threat-feeds), [Fixin Security](https://www.fixinsecurity.com/threat-feeds.html) and [Tejas Cyber Network](https://www.tejascybernetwork.com/resource/threat-feeds).

Checked 27 December 2026. Terms are summarized from each provider's own pages. They change, so read them before you rely on a feed.

## Where to Start

- **Patch first:** CISA KEV, then EPSS for everything KEV does not cover.
- **Block:** Spamhaus DROP. It is free for anyone and rarely blocks good traffic.
- **Detect:** ET Open rules in Suricata or Snort.
- **Check your own network:** Shadowserver's free daily reports.
- **Share and enrich:** OTX or the MISP default feeds.

## Feeds

### Malware and Command and Control

Malware URLs, files, certificates and command and control (C2) servers.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**URLhaus (abuse.ch)**](https://urlhaus.abuse.ch/) | Web addresses that distribute malware. | Block, detect | Free Auth-Key. CSV, JSON, MISP, RPZ, Snort and Suricata. Refreshed every 5 minutes. | Free for not-for-profit use. Business use may need a paid plan. |
| [**ThreatFox (abuse.ch)**](https://threatfox.abuse.ch/) | IP addresses, domains, URLs and hashes tied to malware. Indicators expire after 6 months. | Detect, investigate | Free Auth-Key. JSON, CSV, MISP, RPZ and Suricata. | Free for not-for-profit use. Business use may need a paid plan. |
| [**MalwareBazaar (abuse.ch)**](https://bazaar.abuse.ch/) | Malware samples and file hashes shared by the community. | Detect, investigate | Free Auth-Key. CSV, text, MISP and API. Recent additions refresh every 5 minutes. | Free for not-for-profit use. Business use may need a paid plan. |
| [**YARAify (abuse.ch)**](https://yaraify.abuse.ch/) | Scans files against a large set of YARA rules, and hosts community rules. | Investigate | Website and API. | Free for not-for-profit use. Business use may need a paid plan. |
| [**SSL Blacklist (abuse.ch)**](https://sslbl.abuse.ch/) | Certificate and JA3 fingerprints linked to malware. Its botnet IP list was retired in January 2025. | Detect | CSV and Suricata. | Free for not-for-profit use. Business use may need a paid plan. |
| [**Feodo Tracker (abuse.ch)**](https://feodotracker.abuse.ch/) | Botnet C2 servers for Emotet, QakBot and related malware. Currently empty after law enforcement takedowns. | Block | Text, JSON and Suricata. | Free for not-for-profit use. Business use may need a paid plan. |
| [**C2IntelFeeds**](https://github.com/drb-ra/C2IntelFeeds) | C2 IP addresses and domains found by internet scanning, in verified and unverified lists. | Detect, block | GitHub. Text, CSV and JSON, with 7, 30 and 90-day windows. | Free, non-commercial only (CC BY-NC-SA 4.0). |
| [**Malpedia**](https://malpedia.caad.fkie.fraunhofer.de/) | Reference library of malware families, reports and YARA rules from Fraunhofer FKIE. | Investigate | Website. Samples and non-public rules need an invitation. | Free. |
| [**MalShare**](https://malshare.com/) | Public repository of malware samples. | Investigate | Free API key, 2,000 calls a day. | Free. |
| [**Hybrid Analysis**](https://hybrid-analysis.com/) | Sandbox reports on suspicious files and URLs. | Investigate | Website, API and a public JSON feed. | Free and paid. |
| [**ESET Malware IOCs**](https://github.com/eset/malware-ioc) | Indicators from ESET's published malware research. | Detect, investigate | GitHub. | Free. |
| [**Unit 42 Timely Threat Intel**](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel) | Indicators behind Palo Alto Networks Unit 42's social media posts on active threats. | Detect, investigate | GitHub. Text files. | Free, provided as is. |

### IP Blocklists and Reputation

Addresses seen attacking, scanning, spamming or under criminal control.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**Spamhaus DROP**](https://www.spamhaus.org/blocklists/do-not-route-or-peer/) | Networks controlled by spam and cybercrime operations, with very few false positives. | Block | No sign-up. JSON for IPv4, IPv6 and ASNs. Changes daily. | Free for anyone. Other Spamhaus data is paid or limited. |
| [**DShield (SANS Internet Storm Center)**](https://isc.sans.edu/) | The top 20 attacking /24 networks over the last three days, plus scan data. | Block, investigate | No sign-up. Text list and API in XML or JSON. | Free, no resale. Block list is non-commercial (CC BY-NC-SA). |
| [**CINS Army List**](https://cinsscore.com/) | About 15,000 IP addresses with poor reputation, from Sentinel sensors. | Block | No sign-up. Text. | Free. |
| [**blocklist.de**](https://www.blocklist.de/en/export.html) | IP addresses that attacked servers in the last 48 hours, grouped by service. | Block | No sign-up. Text, DNS and API. Refreshed every 30 minutes. | Free. |
| [**Binary Defense Banlist**](https://www.binarydefense.com/banlist.txt) | IP addresses from the Artillery threat feed. | Block | No sign-up. Text. | Free, but not for resale or paid services. |
| [**FireHOL IP Lists**](https://iplists.firehol.org/) | Combines and compares public IP lists. Level 1 includes private address ranges, so apply it only to internet-facing traffic. | Block | No sign-up. Text, on its website and GitHub. | Free. Each source list keeps its own terms. |
| [**IPsum**](https://github.com/stamparm/ipsum) | Merges 30+ public blocklists and shows how many list each IP address. | Block, enrich | GitHub. Text. Updated daily. | Free, public domain (Unlicense). |
| [**CrowdSec Blocklists**](https://www.crowdsec.net/blocklists) | IP addresses attacking CrowdSec users. | Block | Free account. Connects to major firewalls. | Top Attackers list is free. Others are paid. |
| [**AbuseIPDB**](https://www.abuseipdb.com/) | Community reports of abusive IP addresses. | Enrich, block | Free API key. 1,000 checks a day and a blocklist of up to 10,000 IPs. | Free and paid. |
| [**GreyNoise**](https://www.greynoise.io/) | Shows which IP addresses scan the whole internet, to help cut alert noise. | Enrich | Free account, up to 50 searches a week. | Free and paid. |
| [**Project Honey Pot**](https://www.projecthoneypot.org/list_of_ips.php) | IP addresses that harvest emails, send spam or attack websites. | Enrich, block | Website. Full lists need a free login. | Free. |
| [**Dataplane.org**](https://dataplane.org/) | Scanning and login attempts seen by 300+ sensors on six continents. | Detect, enrich | Downloadable signals. | Free, from a nonprofit. |
| [**Team Cymru Bogons**](https://www.team-cymru.com/bogon-networks) | Reserved and unallocated address space that should not appear on the internet. | Block | BGP, HTTP, DNS and other formats. | Free. |

### Phishing and Malicious Domains

Phishing pages, unsafe URLs and domains to block.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**OpenPhish**](https://openphish.com/phishing_feeds.html) | Live phishing URLs. | Detect | Community feed is a text file, updated every 12 hours. | Community feed is for personal use, not security operations. Paid for business. |
| [**PhishTank**](https://phishtank.org/) | Community-verified phishing URLs, run by Cisco Talos. | Block, investigate | Free key for automated downloads. CSV, XML and other formats, updated hourly. | Free. |
| [**PhishStats**](https://phishstats.info/) | Phishing URLs with scores, IP addresses and countries. | Detect, investigate | Free account and API, 150 requests a day. | Free and paid. |
| [**Phishing.Database**](https://github.com/Phishing-Database/Phishing.Database) | Phishing domains and links, tested to see which are still active. | Block | GitHub. Text. | Free. |
| [**CERT Polska Warning List**](https://cert.pl/en/warning-list/) | Phishing domains aimed at people in Poland. | Block | No sign-up. Updated around the clock. | Free. |
| [**HaGeZi Threat Intelligence Feeds**](https://github.com/hagezi/dns-blocklists) | Malware, phishing, scam and C2 domains for DNS filtering. | Block | GitHub. Several DNS and RPZ formats, in three sizes. | Free (GPL-3.0). |
| [**urlscan.io**](https://urlscan.io/) | Scans a web page and shows what it loads, with searchable past scans. | Investigate | Website and API. | Free and paid. |
| [**Google Safe Browsing**](https://developers.google.com/safe-browsing) | Google's lists of phishing and malware sites. | Block, enrich | API key. | Free, non-commercial only. |
| [**Google Web Risk**](https://cloud.google.com/web-risk) | The commercial version of Safe Browsing. | Block, enrich | Google Cloud API. | Paid, with 100,000 free lookups a month. |

### Vulnerabilities and Exploitation

What to patch first.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**CISA Known Exploited Vulnerabilities (KEV)**](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Vulnerabilities confirmed as exploited in the wild, with due dates. | Prioritize | No sign-up. CSV and JSON. | Free for any use (CC0). |
| [**Exploit Prediction Scoring System (EPSS)**](https://www.first.org/epss/) | Daily score for how likely each CVE is to be exploited, from FIRST. | Prioritize | No sign-up. Daily CSV and API. | Free. |
| [**VulnCheck KEV**](https://www.vulncheck.com/kev) | A broader list of exploited vulnerabilities, with evidence. | Prioritize | Free community account. | Free. Other products are paid. |
| [**National Vulnerability Database (NVD)**](https://nvd.nist.gov/vuln/data-feeds) | CVE details, severity scores and affected products, from NIST. | Enrich | API and JSON files. | Free. |
| [**CVE List**](https://github.com/CVEProject/cvelistV5) | The official CVE records. | Enrich | GitHub. JSON, updated through the day. | Free. |
| [**European Vulnerability Database (EUVD)**](https://euvd.enisa.europa.eu/) | ENISA's vulnerability database, including exploited and critical lists. | Prioritize, enrich | No sign-up. API. | Free. |
| [**OSV.dev**](https://osv.dev/) | Vulnerabilities in open source packages. | Enrich | No sign-up. API and scanner. | Free. |
| [**GitHub Advisory Database**](https://github.com/github/advisory-database) | Security advisories for open source packages. | Enrich | GitHub. OSV format JSON. | Free (CC BY 4.0). |

### Sharing Communities and Threat Context

Groups, platforms and reference data that add context.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**LevelBlue Open Threat Exchange (OTX)**](https://otx.alienvault.com/) | Community platform, formerly AlienVault OTX, with millions of indicators. | Detect, investigate | Free account. API, SDK and STIX/TAXII. | Free. |
| [**MISP Default Feeds**](https://www.misp-project.org/feeds/) | 111 public feeds from 54 providers, ready to load into MISP. | Detect, enrich | MISP, CSV and text. | Free. Each feed keeps its own terms. |
| [**CIRCL OSINT Feed**](https://www.circl.lu/doc/misp/feed-osint/) | Threat events curated by Luxembourg's CIRCL. | Detect, investigate | No sign-up. MISP format. | Free. |
| [**Emerging Threats (ET) Open**](https://community.emergingthreats.net/) | Network detection rules for current threats. | Detect | No sign-up. Suricata and Snort rules. | Free. ET Pro is paid. |
| [**Shadowserver Reports**](https://www.shadowserver.org/what-we-do/network-reporting/get-reports/) | Daily reports on exposed or compromised systems in your own network. | Fix exposures | Request access. Email or API. | Free. |
| [**CISA Automated Indicator Sharing (AIS)**](https://www.cisa.gov/ais) | Two-way exchange of threat indicators between government and industry. | Detect | Join as a participant. | Free. |
| [**Member ISACs**](https://www.nationalisacs.org/members) | Sector groups that share threat information with members. | Investigate | Membership. | Varies by group. |
| [**Ransomware.live**](https://www.ransomware.live/) | Victims and groups seen on ransomware leak sites. | Investigate | Free API key. JSON and STIX/TAXII. | Free. Read the terms before business use. |
| [**MITRE ATT&CK**](https://attack.mitre.org/resources/attack-data-and-tools/) | Attacker tactics and techniques. Reference data, not indicators. | Map detections | STIX and Excel. | Free. |
| [**TweetFeed**](https://tweetfeed.live/) | Indicators that researchers post on X. | Investigate | No sign-up. CSV and API. | Free. |
| [**IBM X-Force Exchange**](https://exchange.xforce.ibmcloud.com/) | Threat research, reputation data and shared collections. | Investigate | Free IBMid. Website and API. | Free and paid. |
| [**Pulsedive**](https://pulsedive.com/) | Indicator search with risk and context. | Enrich | Free account. API and bulk feed are paid add-ons. | Free and paid. |
| [**threatfeeds.io**](https://threatfeeds.io/) | Directory of free feeds. Some of its listings no longer work. | Discover feeds | Website. | Free. |

### Lookup Tools

Check one address, file or domain at a time.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**VirusTotal**](https://www.virustotal.com/) | Checks files, URLs, domains and IP addresses against many security engines. | Investigate | Free API key. 500 requests a day, 4 a minute. | Free API is not for commercial products. Paid for business. |
| [**Cisco Talos Intelligence Center**](https://talosintelligence.com/reputation_center) | IP address and domain reputation. | Investigate | Website. | Free. |
| [**MxToolbox**](https://mxtoolbox.com/problem/blacklist/) | Checks whether a mail server is on email blocklists. | Investigate | Website. | Free and paid. |
| [**IPVoid**](https://www.ipvoid.com/ip-blacklist-check/) | Checks an IP address against 80+ blocklists. | Investigate | Website. | Free. API is paid. |
| [**MANRS Observatory**](https://observatory.manrs.org/) | Shows how well networks follow routing security practices. | Assess networks | Website. | Free. |

### Commercial Threat Intelligence

Paid services with analyst research, support and wider coverage.

| Feed | What it provides | Use it to | Access and formats | Cost and terms |
|---|---|---|---|---|
| [**Google Threat Intelligence**](https://cloud.google.com/security/products/threat-intelligence) | Combines Mandiant research, VirusTotal and Google data. | Detect, investigate | Platform and API. | Paid. |
| [**Recorded Future**](https://www.recordedfuture.com/) | Risk-scored intelligence on threats, vulnerabilities and third parties. | Detect, prioritize | Platform and API. | Paid. |
| [**CrowdStrike Threat Intelligence**](https://www.crowdstrike.com/en-us/platform/threat-intelligence/) | Adversary tracking, reports and indicators. | Detect, investigate | Platform and API. | Paid. |

## Tips

- Read the terms first. Many free feeds limit or ban business use.
- Run a new feed in alert mode before you block with it.
- Expire old indicators. IP addresses often change hands.
- Keep an allowlist of your own services and key partners.
- Fetch no more often than the provider updates. Some block heavy users.

## FAQ

**Which threat feeds can a business use for free?**

CISA KEV (CC0), Spamhaus DROP, IPsum (Unlicense) and the GitHub Advisory Database (CC BY 4.0) all state open terms. For other feeds, read the provider's terms first.

**Which free feeds restrict business use?**

OpenPhish's community feed, Google Safe Browsing, C2IntelFeeds, the DShield block list and VirusTotal's free API do. The free abuse.ch feeds are for not-for-profit use, and Binary Defense bars resale and paid services.

**Do abuse.ch feeds need an account?**

Yes for URLhaus, ThreatFox and MalwareBazaar. Downloads need a free Auth-Key from auth.abuse.ch.

**Why is Feodo Tracker empty?**

abuse.ch says takedowns of Emotet in 2021 and Operation Endgame in 2024 left no active servers for the malware it tracks. ThreatFox and C2IntelFeeds cover newer C2 servers.

**What is the difference between a threat feed and a lookup tool?**

A feed is data you load into a firewall, SIEM or detection tool. A lookup tool answers questions about one indicator at a time.

## Suggest or Correct a Feed

[Open an issue](https://github.com/anshug/awesome-threat-feeds/issues) with the link and what should change. For a pull request, edit `data.json` and run `python3 build.py`, which rebuilds the README and web page.

## License

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can use, share and adapt the list, including commercially, with attribution. For example: "Awesome Threat Feeds by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/), licensed under CC BY 4.0", with a link to the license and a note if you changed it. The feeds themselves keep their own terms.

Copyright 2026 [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). A listing is not an endorsement. Provided as is, without warranty of any kind.
