![Awesome Threat Feeds: what each feed provides, how to get it and whether you can use it at work. By Anshu Gupta, with the Tejas, G-CISO and Fixin Security logos.](assets/banner.jpg)

# Awesome Threat Feeds

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/anshug/awesome-threat-feeds)](https://github.com/anshug/awesome-threat-feeds/stargazers)

**{{COUNT}} threat feeds, detection rules, advisories and lookup tools, with what each one provides, how to get it and whether you can use it at work.**

**[Web page](https://anshug.github.io/awesome-threat-feeds/)** | [Where to start](#where-to-start) | [Starter stacks](#starter-stacks) | [Feeds](#feeds) | [Tips](#tips) | [FAQ](#faq) | [Suggest a feed](#suggest-or-correct-a-feed)

If the list helps you, please star the repo. It helps other defenders find it.

Curated by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). Also on [anshugupta.com](https://www.anshugupta.com/resources/threat-feeds), [Fixin Security](https://www.fixinsecurity.com/threat-feeds.html) and [Tejas Cyber Network](https://www.tejascybernetwork.com/resource/threat-feeds).

Checked {{UPDATED}}. Terms are summarized from each provider's own pages. They change, so read them before you rely on a feed. Links are checked weekly, but the data inside each feed is not monitored.

## Where to Start

{{START}}

## Starter Stacks

{{STACKNOTE}}

{{STACKS}}

## From Match to Decision

| Situation | What to do | What to record |
|---|---|---|
{{DECISIONS}}

## Feeds

"Block" marks a feed to consider for blocking after you test it. It is not a sign that you may use it at work, so check Business use too.

What the Business use labels mean:

{{LEGEND}}

Download the full list as [CSV](feeds.csv) or [JSON](data.json), or filter it on the [web page](https://anshug.github.io/awesome-threat-feeds/#list).

{{LIST}}

## Tips

{{TIPS}}

Preparing for AI-driven attacks such as ARTEX? The [ARTEX Defense Hub](https://anshug.github.io/artex-defense-hub/) has detection rules, a hardening checklist and a response playbook.

## What Changed in 2026

{{CHANGES}}

## FAQ

{{FAQ}}

## Suggest or Correct a Feed

[Fill in the short form](https://github.com/anshug/awesome-threat-feeds/issues/new?template=suggest-a-feed.yml) with the link, the terms and what should change. For a pull request, edit `data.json` and run `python3 build.py`, which rebuilds the README, web page and CSV.

## Weekly Link Check

A [GitHub Action](.github/workflows/link-check.yml) checks every link once a week. It opens an issue when a page is gone, or when a listed GitHub repo is archived or has had no changes for 90 days. It does not test the data inside each feed. In the CSV and JSON, "No known issue" means the last review found no sign that a feed had stopped.

## License

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You can use, share and adapt the list, including commercially, with attribution. For example: "Awesome Threat Feeds by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/), licensed under CC BY 4.0", with a link to the license and a note if you changed it. This license covers the list itself. The linked feeds, rules and tools keep their own terms, and a listing here does not give you permission to use, resell or redistribute them.

Copyright 2026 [Anshu Gupta](https://www.linkedin.com/in/fromanshu/). A listing is not an endorsement. Provided as is, without warranty of any kind.
