![Awesome Threat Feeds: what each feed provides, how to get it and whether you can use it at work. By Anshu Gupta, with the Tejas, G-CISO and Fixin Security logos.](assets/banner.jpg)

# Awesome Threat Feeds

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/anshug/awesome-threat-feeds)](https://github.com/anshug/awesome-threat-feeds/stargazers)

**78 threat feeds, detection rules, advisories and lookup tools, with what each one provides, how to get it and whether you can use it at work.**

**[Web page](https://anshug.github.io/awesome-threat-feeds/)** | [Where to start](#where-to-start) | [Feeds](#feeds) | [Tips](#tips) | [FAQ](#faq) | [Suggest a feed](#suggest-or-correct-a-feed)

If the list helps you, please star the repo. It helps other defenders find it.

Curated by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Also on [anshugupta.com](https://www.anshugupta.com/resources/threat-feeds), [Fixin Security](https://www.fixinsecurity.com/threat-feeds.html) and [Tejas Cyber Network](https://www.tejascybernetwork.com/resource/threat-feeds).

Checked 27 December 2026. Terms are summarized from each provider's own pages. They change, so read them before you rely on a feed.

## Where to Start

- **Patch first:** CISA KEV and your vendors' advisories. Then use EPSS, weighed against your exposure and business impact. A CVE missing from KEV can still be exploited.
- **Block:** Spamhaus DROP. It is free for business and rarely blocks good traffic. Run it in alert mode first and keep a way to roll back.
- **Detect:** ET Open for network traffic and Sigma for logs.
- **Check your own network:** Shadowserver's free daily reports.
- **Share and enrich:** OTX or the MISP default feeds, with MISP Warninglists to catch false positives.

## Feeds

"Block" marks a feed to consider for blocking after you test it. Under Business use, "Yes" means the license or terms allow it, sometimes with attribution. "Check terms" means I have not confirmed it, so read the terms or ask the provider.

Download the list as [CSV](feeds.csv) or [JSON](data.json), or filter it on the [web page](https://anshug.github.io/awesome-threat-feeds/#list).

### Malware and Command and Control

Malware URLs, files, certificates and command and control (C2) servers.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**URLhaus (abuse.ch)**](https://urlhaus.abuse.ch/) | Web addresses that distribute malware. | Block, detect | Free Auth-Key. CSV, JSON, MISP, RPZ, Snort and Suricata. Refreshed every 5 minutes. | With conditions | Free for not-for-profit use. Business use may need a paid plan. [Source](https://abuse.ch/terms-of-use/) |
| [**ThreatFox (abuse.ch)**](https://threatfox.abuse.ch/) | IP addresses, domains, URLs and hashes tied to malware. Indicators expire after 6 months. | Detect, investigate | Free Auth-Key. JSON, CSV, MISP, RPZ and Suricata. | With conditions | Free for not-for-profit use. Business use may need a paid plan. [Source](https://abuse.ch/terms-of-use/) |
| [**MalwareBazaar (abuse.ch)**](https://bazaar.abuse.ch/) | Malware samples and file hashes shared by the community. | Detect, investigate | Free Auth-Key. CSV, text, MISP and API. Recent additions refresh every 5 minutes. | With conditions | Free for not-for-profit use. Business use may need a paid plan. [Source](https://abuse.ch/terms-of-use/) |
| [**YARAify (abuse.ch)**](https://yaraify.abuse.ch/) | Scans files against a large set of YARA rules, and hosts community rules. | Investigate | Website and API. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**SSL Blacklist (abuse.ch)**](https://sslbl.abuse.ch/) | Certificate and JA3 fingerprints linked to malware. JA3 entries are not tested against normal traffic. The botnet IP list was retired in January 2025. | Detect | CSV and Suricata. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**Feodo Tracker (abuse.ch)**](https://feodotracker.abuse.ch/) | Botnet C2 servers for Emotet, QakBot and related malware. The service runs, but the list is empty after law enforcement takedowns. | Detect | Text, JSON and Suricata. | Yes | Free for any use, including commercial (CC0). [Source](https://abuse.ch/terms-of-use/) |
| [**C2IntelFeeds**](https://github.com/drb-ra/C2IntelFeeds) | C2 IP addresses and domains found by internet scanning. The verified lists remove known benign systems. The unverified lists may contain false positives. | Detect, block | GitHub. Text, CSV and JSON, with 7, 30 and 90-day windows. | No | Free, non-commercial only (CC BY-NC-SA 4.0). |
| [**Malpedia**](https://malpedia.caad.fkie.fraunhofer.de/) | Reference library of malware families, reports and YARA rules from Fraunhofer FKIE. | Investigate | Website. Samples and non-public rules need an invitation. | Check terms | Free. |
| [**MalShare**](https://malshare.com/) | Public repository of malware samples. | Investigate | Free API key, 2,000 calls a day. | Check terms | Free. |
| [**Hybrid Analysis**](https://hybrid-analysis.com/) | Sandbox reports on suspicious files and URLs. | Investigate | Website, API and a public JSON feed. | Check terms | Free and paid. |
| [**ESET Malware IOCs**](https://github.com/eset/malware-ioc) | Indicators from ESET's published malware research. | Detect, investigate | GitHub. | Yes | Free (BSD 2-Clause). |
| [**Unit 42 Timely Threat Intel**](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel) | Indicators behind Palo Alto Networks Unit 42's social media posts on active threats. | Detect, investigate | GitHub. Text files. | Yes | Free (GPL-3.0), provided as is. |
| [**OpenSSF Malicious Packages**](https://github.com/ossf/malicious-packages) | Reports of malicious open source packages, such as typosquats and hijacked releases. | Detect, block | GitHub. OSV format JSON. Also in OSV.dev, so remove duplicates. | Yes | Free (Apache 2.0). |
| [**Volexity Threat Intel**](https://github.com/volexity/threat-intel) | Indicators and rules behind Volexity's published research, sorted by year and post. | Detect, investigate | GitHub. CSV, YARA, Snort and Suricata. | Yes | Free (BSD 2-Clause). |

### IP Blocklists and Reputation

Addresses seen attacking, scanning, spamming or under criminal control.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Spamhaus DROP**](https://www.spamhaus.org/blocklists/do-not-route-or-peer/) | Networks controlled by spam and cybercrime operations, with very few false positives. | Block | No sign-up. JSON for IPv4, IPv6 and ASNs. Changes daily. | Yes | Free for any size or type of business. Credit Spamhaus if you put it in a product. |
| [**Spamhaus DNS Blocklists**](https://www.spamhaus.org/blocklists/) | IP and domain reputation for filtering email. The PBL part lists addresses that should not send mail directly, not malicious ones. | Block, enrich | DNS queries through your own resolver. | Paid plan | Free for low-volume, non-commercial use. Paid for other use. [Source](https://www.spamhaus.org/blocklists/dnsbl-fair-use-policy/) |
| [**DShield (SANS Internet Storm Center)**](https://isc.sans.edu/) | The top 20 attacking /24 networks over the last three days, plus scan data. | Block, investigate | No sign-up. Text list and API in XML or JSON. | No | Free, no resale. Block list is non-commercial (CC BY-NC-SA). |
| [**CINS Army List**](https://cinsscore.com/) | About 15,000 IP addresses with poor reputation, from Sentinel sensors. | Block | No sign-up. Text. | Check terms | Free. |
| [**blocklist.de**](https://www.blocklist.de/en/export.html) | IP addresses that attacked servers in the last 48 hours, grouped by service. | Block | No sign-up. Text, DNS and API. Refreshed every 30 minutes. | Check terms | Free. |
| [**Binary Defense Banlist**](https://www.binarydefense.com/banlist.txt) | IP addresses from the Artillery threat feed. | Block | No sign-up. Text. | With conditions | Free, but not for resale or paid services. |
| [**FireHOL IP Lists**](https://iplists.firehol.org/) | Combines and compares public IP lists. Level 1 includes private address ranges, so apply it only to internet-facing traffic. | Block | No sign-up. Text, on its website and GitHub. | With conditions | Free. Each source list keeps its own terms. |
| [**IPsum**](https://github.com/stamparm/ipsum) | Merges 30+ public blocklists and shows how many list each IP address. | Block, enrich | GitHub. Text. Updated daily. | With conditions | Free. The Unlicense covers the project, but the 30+ source lists keep their own terms. |
| [**CrowdSec Blocklists**](https://www.crowdsec.net/blocklists) | IP addresses attacking CrowdSec users. | Block | Free account. Connects to major firewalls. | With conditions | Top Attackers list is free. Others are paid. |
| [**AbuseIPDB**](https://www.abuseipdb.com/) | Community reports of abusive IP addresses. | Enrich, block | Free API key. 1,000 checks a day and a blocklist of up to 10,000 IPs. | Check terms | Free and paid. |
| [**GreyNoise**](https://www.greynoise.io/) | Shows which IP addresses scan the whole internet, to help cut alert noise. Many scanners are harmless. | Enrich | Free account, up to 50 searches a week. | Check terms | Free and paid. |
| [**Project Honey Pot**](https://www.projecthoneypot.org/list_of_ips.php) | IP addresses that harvest emails, send spam or attack websites. | Enrich, block | Website. Full lists need a free login. | Check terms | Free. |
| [**Dataplane.org**](https://dataplane.org/) | Scanning and login attempts seen by 300+ sensors on six continents. | Detect, enrich | Downloadable signals. | Check terms | Free, from a nonprofit. |
| [**Team Cymru Bogons**](https://www.team-cymru.com/bogon-networks) | Reserved and unallocated address space that should not appear on the internet. | Block | BGP, HTTP, DNS and other formats. | Check terms | Free. |
| [**Tor Exit List**](https://check.torproject.org/torbulkexitlist) | Exit addresses of the Tor network. Using Tor is not malicious in itself. | Enrich, investigate | No sign-up. Text. | Check terms | Free. |

### Phishing and Malicious Domains

Phishing pages, unsafe URLs and domains to block.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**OpenPhish**](https://openphish.com/phishing_feeds.html) | Live phishing URLs. | Detect | Community feed is a text file, updated every 12 hours. | Paid plan | Community feed is for personal use, not security operations. Paid for business. |
| [**PhishTank**](https://phishtank.org/) | Community-verified phishing URLs, run by Cisco Talos. | Block, investigate | Free key for automated downloads. CSV, XML and other formats, updated hourly. | Check terms | Free download. The site links to Cisco's license agreement and states no separate data license. [Source](https://phishtank.org/developer_info.php) |
| [**PhishStats**](https://phishstats.info/) | Phishing URLs with scores, IP addresses and countries. | Detect, investigate | Free account and API, 150 requests a day. | Check terms | Free and paid. |
| [**Phishing.Database**](https://github.com/Phishing-Database/Phishing.Database) | Phishing domains and links, tested to see which are still active. | Block | GitHub. Text. | Yes | Free (MIT). |
| [**CERT Polska Warning List**](https://cert.pl/en/warning-list/) | Phishing domains aimed at people in Poland. | Block | No sign-up. Updated around the clock. | Check terms | Free. |
| [**HaGeZi Threat Intelligence Feeds**](https://github.com/hagezi/dns-blocklists) | Malware, phishing, scam and C2 domains for DNS filtering. | Block | GitHub. Several DNS and RPZ formats, in three sizes. | Yes | Free (GPL-3.0). |
| [**Infoblox Threat Intelligence**](https://github.com/infobloxopen/threat-intelligence) | Domains and other indicators from Infoblox research into DNS threat actors. | Detect, block | GitHub. CSV and MISP JSON. | Yes | Free with attribution (CC BY 4.0). |
| [**urlscan.io**](https://urlscan.io/) | Scans a web page and shows what it loads, with searchable past scans. | Investigate | Website and API. | Check terms | Free and paid. |
| [**Google Safe Browsing**](https://developers.google.com/safe-browsing) | Google's lists of phishing and malware sites. | Block, enrich | API key. | No | Free, non-commercial only. |
| [**Google Web Risk**](https://cloud.google.com/web-risk) | The commercial version of Safe Browsing, for checking URLs. | Block, enrich | Google Cloud API. | Yes | Paid, with 100,000 free lookups a month. |

### Vulnerabilities and Exploitation

What to patch first.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**CISA Known Exploited Vulnerabilities (KEV)**](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Vulnerabilities confirmed as exploited in the wild. Due dates bind US federal civilian agencies only, under directive BOD 26-04 since June 2026. | Prioritize | No sign-up. CSV and JSON. | Yes | Free for any use (CC0). [Source](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) |
| [**Exploit Prediction Scoring System (EPSS)**](https://www.first.org/epss/) | Daily estimate from FIRST of how likely each CVE is to be exploited in the next 30 days. It does not measure severity or your own risk. | Prioritize | No sign-up. Daily CSV and API. | Check terms | Free. |
| [**VulnCheck KEV**](https://www.vulncheck.com/kev) | A broader list of exploited vulnerabilities, with evidence. | Prioritize | Free community account. | Check terms | Free. Other products are paid. |
| [**National Vulnerability Database (NVD)**](https://nvd.nist.gov/vuln/data-feeds) | CVE details, severity scores and affected products, from NIST. Since April 2026 it enriches priority CVEs first, so others may lack NVD data. | Enrich | API and JSON 2.0 files. | Check terms | Free. [Source](https://www.nist.gov/itl/nvd) |
| [**CVE List**](https://github.com/CVEProject/cvelistV5) | The official CVE records, written by the organizations that assign them. | Enrich | GitHub. JSON, updated through the day. | Check terms | Free. |
| [**European Vulnerability Database (EUVD)**](https://euvd.enisa.europa.eu/) | ENISA's vulnerability database, including exploited and critical lists. | Prioritize, enrich | No sign-up. API. | Check terms | Free. |
| [**OSV.dev**](https://osv.dev/) | Vulnerabilities in open source packages. | Enrich | No sign-up. API and scanner. | With conditions | Free. Each source database keeps its own license. |
| [**GitHub Advisory Database**](https://github.com/github/advisory-database) | Security advisories for open source packages. | Enrich | GitHub. OSV format JSON. | Yes | Free (CC BY 4.0). |

### Government and Vendor Advisories

Official alerts and fixes. Follow the vendors whose products you run.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**CISA Cybersecurity Advisories**](https://www.cisa.gov/news-events/cybersecurity-advisories) | Alerts and joint advisories on active threats, plus industrial control system and medical device advisories. Some include indicators. | Detect, prioritize | No sign-up. Website, email and RSS. | Check terms | Free. |
| [**CISA CSAF Advisories**](https://github.com/cisagov/CSAF) | CISA's IT and industrial system advisories in machine-readable form, plus some republished from vendors. | Prioritize | GitHub. CSAF 2.0 JSON. | Check terms | Free. |
| [**UK NCSC Reports and Advisories**](https://www.ncsc.gov.uk/information/rss-feeds) | Threat reports, alerts and guidance from the UK's National Cyber Security Centre. | Investigate, prioritize | No sign-up. RSS. | Check terms | Free. |
| [**Microsoft Security Update Guide**](https://msrc.microsoft.com/update-guide) | Microsoft's own record of its vulnerabilities, affected versions and fixes. | Prioritize | No API key. CVRF API, CSAF files and RSS. | Check terms | Free. |
| [**Cisco Security Advisories (openVuln API)**](https://developer.cisco.com/docs/psirt/) | Cisco advisories with affected releases and fixed versions. | Prioritize | RSS needs no sign-up. The API needs a registered application. JSON, XML and CSAF. | Check terms | Free. |

### Detection Rules and False Positive Filters

Rules that find attacker behavior, and lists that catch false alarms. Test them on your own logs first.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Emerging Threats (ET) Open**](https://community.emergingthreats.net/) | Network detection rules for current threats. | Detect | No sign-up. Suricata and Snort rules. | Check terms | Free. ET Pro is paid. |
| [**Sigma Rules**](https://github.com/SigmaHQ/sigma) | Thousands of log detection rules you can convert for most SIEMs. | Detect, hunt | GitHub. YAML. | Yes | Free with attribution (Detection Rule License 1.1). |
| [**Elastic Detection Rules**](https://github.com/elastic/detection-rules) | Elastic's rules for endpoint, cloud, identity and network logs. | Detect, hunt | GitHub. TOML, built for Elastic Security. | With conditions | Free (Elastic License 2.0). You cannot offer it as a managed service. |
| [**Splunk Security Content**](https://github.com/splunk/security_content) | Splunk's detections, grouped into analytic stories. | Detect, hunt | GitHub. YAML, built for Splunk. | Yes | Free (Apache 2.0). |
| [**MISP Warninglists**](https://github.com/MISP/misp-warninglists) | Well-known services and address ranges that often cause false positives. A match is a warning, not proof that something is safe. | Reduce false positives | GitHub. JSON, built into MISP. | Yes | Free (CC0). |

### Sharing Communities and Threat Context

Groups, platforms and reference data that add context.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**LevelBlue Open Threat Exchange (OTX)**](https://otx.alienvault.com/) | Community platform, formerly AlienVault OTX, with millions of indicators. | Detect, investigate | Free account. API, SDK and STIX/TAXII. | Check terms | Free. |
| [**MISP Default Feeds**](https://www.misp-project.org/feeds/) | 111 public feeds from 54 providers, ready to load into MISP. | Detect, enrich | MISP, CSV and text. | With conditions | Free. Each feed keeps its own terms. |
| [**CIRCL OSINT Feed**](https://www.circl.lu/doc/misp/feed-osint/) | Threat events curated by Luxembourg's CIRCL. | Detect, investigate | No sign-up. MISP format. | Check terms | Free. |
| [**Shadowserver Reports**](https://www.shadowserver.org/what-we-do/network-reporting/get-reports/) | Daily reports on exposed or compromised systems in your own network. | Fix exposures | Request access. Email or API. | Yes | Free. |
| [**CISA Automated Indicator Sharing (AIS)**](https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/automated-indicator-sharing-ais) | Two-way exchange of threat indicators between government and industry. | Detect | Join as a participant. TAXII 2.1. | Yes | Free. The US law that protects sharing runs to March 19, 2027 unless Congress extends it. |
| [**Member ISACs**](https://www.nationalisacs.org/members) | Sector groups that share threat information with members. | Investigate | Membership. | With conditions | Varies by group. |
| [**Ransomware.live**](https://www.ransomware.live/) | Victims and groups seen on ransomware leak sites. These are criminals' claims, so confirm them before you act. | Investigate | Free API key for the PRO API, with STIX 2.1 over TAXII 2.1. RSS. | With conditions | Free. The API without a key is for personal use only. Read the terms before business use. [Source](https://www.ransomware.live/api) |
| [**MITRE ATT&CK**](https://attack.mitre.org/resources/attack-data-and-tools/) | Attacker tactics and techniques. Reference data, not indicators. | Map detections | STIX and Excel. | Yes | Free. |
| [**TweetFeed**](https://tweetfeed.live/) | Indicators that researchers post on X. | Investigate | No sign-up. CSV and API. | Check terms | Free. |
| [**IBM X-Force Exchange**](https://exchange.xforce.ibmcloud.com/) | Threat research, reputation data and shared collections. | Investigate | Free IBMid. Website and API. | Check terms | Free and paid. |
| [**Pulsedive**](https://pulsedive.com/) | Indicator search with risk and context. | Enrich | Free account. API and bulk feed are paid add-ons. | Check terms | Free and paid. |
| [**threatfeeds.io**](https://threatfeeds.io/) | Directory of free feeds. Some of its listings no longer work. | Discover feeds | Website. | Check terms | Free. |

### Lookup Tools

Check one address, file or domain at a time.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**VirusTotal**](https://www.virustotal.com/) | Checks files, URLs, domains and IP addresses against many security engines. | Investigate | Free API key. 500 requests a day, 4 a minute. | Paid plan | The free API is barred from commercial products, and from business workflows that add no new files. [Source](https://docs.virustotal.com/reference/public-vs-premium-api) |
| [**Have I Been Pwned**](https://haveibeenpwned.com/API/v3) | Shows which breaches exposed an email address, password or a domain you have verified. | Investigate, monitor | Website and API. Passwords API needs no key. Email and domain lookups by API need a paid key. | With conditions | Free and paid. Breach data needs attribution (CC BY 4.0). |
| [**Cisco Talos Intelligence Center**](https://talosintelligence.com/reputation_center) | IP address and domain reputation. | Investigate | Website. | Check terms | Free. |
| [**MxToolbox**](https://mxtoolbox.com/problem/blacklist/) | Checks whether a mail server is on email blocklists. | Investigate | Website. | Check terms | Free and paid. |
| [**IPVoid**](https://www.ipvoid.com/ip-blacklist-check/) | Checks an IP address against 80+ blocklists. | Investigate | Website. | Check terms | Free. API is paid. |
| [**MANRS Observatory**](https://observatory.manrs.org/) | Shows how well networks follow routing security practices. | Assess networks | Website. | Check terms | Free. |

### Commercial Threat Intelligence

Paid services with analyst research, support and wider coverage. These are three well-known examples, not a ranking.

| Feed | What it provides | Use it to | Access and formats | Business use | Cost and terms |
|---|---|---|---|---|---|
| [**Google Threat Intelligence**](https://cloud.google.com/security/products/threat-intelligence) | Combines Mandiant research, VirusTotal and Google data. | Detect, investigate | Platform and API. | Paid plan | Paid. |
| [**Recorded Future**](https://www.recordedfuture.com/) | Risk-scored intelligence on threats, vulnerabilities and third parties. | Detect, prioritize | Platform and API. | Paid plan | Paid. |
| [**CrowdStrike Threat Intelligence**](https://www.crowdstrike.com/en-us/platform/threat-intelligence/) | Adversary tracking, reports and indicators. | Detect, investigate | Platform and API. | Paid plan | Paid. |

## Tips

- Start with a need. Match each feed to a threat, a system and an action before you load it.
- Read the terms first. Free to download does not always mean free for business use.
- Run a new feed in alert mode before you block with it. Keep an allowlist and a way to roll back.
- Take care with shared IP addresses. Cloud, CDN, VPN and mobile networks put many users behind one address.
- Expire old indicators. IP addresses often change hands.
- Do not count copies as proof. Many lists repeat each other, so five listings can be one sighting.
- Treat an empty feed and a failed download differently. Keep the last good copy, with an age limit, and alert on sudden changes in size.
- Never upload confidential files or private links to public scanners. Other people may be able to see them.
- Follow Traffic Light Protocol (TLP) labels when you share. They set who may see the data. They are not a license.
- Fetch no more often than the provider updates. Some block heavy users.

## FAQ

**Which threat feeds can a business use for free?**

These state terms that allow it: CISA KEV, Spamhaus DROP, Infoblox, ESET, Volexity, the GitHub Advisory Database, OpenSSF Malicious Packages, Sigma, MISP Warninglists, and abuse.ch's SSL Blacklist, Feodo Tracker and YARAify. Some require attribution. Read the terms before you build on them.

**Which free feeds restrict business use?**

OpenPhish's community feed, Google Safe Browsing, C2IntelFeeds, the DShield block list, Spamhaus DNS Blocklists and VirusTotal's free API do. URLhaus, ThreatFox and MalwareBazaar are free for not-for-profit use, and business use may need a paid plan. Binary Defense bars resale and paid services.

**Do KEV due dates apply to my company?**

Only if you are a US federal civilian agency or run systems for one. Everyone else can use KEV to decide what to fix first. In June 2026, CISA replaced the directive behind the dates (BOD 22-01) with BOD 26-04, which sets deadlines by risk.

**Do abuse.ch feeds need an account?**

Yes for URLhaus, ThreatFox and MalwareBazaar. Downloads need a free Auth-Key from auth.abuse.ch.

**Why is Feodo Tracker empty?**

abuse.ch says takedowns of Emotet in 2021 and Operation Endgame in 2024 left no active servers for the malware it tracks. An empty list is a valid result, not an error. ThreatFox and C2IntelFeeds cover newer C2 servers.

**What is the difference between a threat feed and a lookup tool?**

A feed is data you load into a firewall, SIEM or detection tool. A lookup tool answers questions about one indicator at a time. This list also covers detection rules, advisories, sharing groups and reference data.

## Suggest or Correct a Feed

[Fill in the short form](https://github.com/anshug/awesome-threat-feeds/issues/new?template=suggest-a-feed.yml) with the link, the terms and what should change. For a pull request, edit `data.json` and run `python3 build.py`, which rebuilds the README, web page and CSV.

## License

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can use, share and adapt the list, including commercially, with attribution. For example: "Awesome Threat Feeds by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/), licensed under CC BY 4.0", with a link to the license and a note if you changed it. This license covers the list itself. The linked feeds, rules and tools keep their own terms, and a listing here does not give you permission to use, resell or redistribute them.

Copyright 2026 [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). A listing is not an endorsement. Provided as is, without warranty of any kind.
