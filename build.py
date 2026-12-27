#!/usr/bin/env python3
"""Rebuild README.md, index.html, feeds.csv and sitemap.xml from data.json: python3 build.py

Each feed has name, url, provides, use, access, terms and work (business use), types (kinds of data),
signup, updates (how often), status (blank unless there is a problem) and an optional src, the page that backs up the row.

Update the "checked" date in data.json when you re-verify the feeds.
"""
import csv, html, json
from datetime import date

D = json.load(open("data.json", encoding="utf-8"))
c = date.fromisoformat(D["checked"])
UPDATED = f"{c.day} {c:%B %Y}"
SITE = "https://anshug.github.io/awesome-threat-feeds/"
E = html.escape
slug = lambda s: "".join(x if x.isalnum() else "-" for x in s.lower())
feeds = [f for g in D["groups"] for f in g["feeds"]]
COLS = [("name", "Feed"), ("provides", "What it provides"), ("use", "Use it to"), ("access", "Access and formats"), ("work", "Business use"), ("terms", "Cost and terms")]
WORK = ["Yes", "With conditions", "Check terms", "Paid plan", "No"]
SIGN = ["None", "Free account or key", "Membership or approval", "Paid account", "Varies"]
for f in feeds:
    assert f["work"] in WORK and f["signup"] in SIGN and f["types"], f["name"]
uses = sorted({u.strip().capitalize() for f in feeds for u in f["use"].split(",")})

types = sorted({t.strip() for f in feeds for t in f["types"].split(",")}, key=str.lower)
types = [t for t in types if sum(t.lower() in [x.strip().lower() for x in f["types"].split(",")] for f in feeds) > 1]

md = ht = ""
for g in D["groups"]:
    md += f'### {g["name"]}\n\n{g["about"]}\n\n|' + "|".join(f" {t} " for _, t in COLS) + "|\n|" + "---|" * len(COLS) + "\n"
    ht += f'<section class="rg" id="{slug(g["name"])}"><h3>{E(g["name"])} <small>{len(g["feeds"])}</small></h3><p class="ab">{E(g["about"])}</p><table><thead><tr>' + "".join(f'<th scope="col">{t}</th>' for _, t in COLS) + "</tr></thead><tbody>\n"
    for f in g["feeds"]:
        md += f'| [**{f["name"]}**]({f["url"]})' + (f' ({f["status"].lower()})' if f["status"] else "") + " | " + " | ".join(f[k] + (f'<br>**Data:** {f["types"]}' if k == "provides" else "") for k, _ in COLS[1:]) + (f' [Source]({f["src"]})' if f.get("src") else "") + " |\n"
        ht += f'<tr data-t="{E(f["types"].lower())}" data-s="{f["signup"].lower()}"><td data-l="Feed"><a class="tn" href="{E(f["url"])}" rel="noopener">{E(f["name"])}</a>' + (f' <span class="fmt">{E(f["status"])}</span>' if f["status"] else "") + '</td>' + "".join(f'<td data-l="{t}">{E(f[k])}' + (f'<span class="ty"><b>Data:</b> {E(f["types"])}</span>' if k == "provides" else "") + (f' <a href="{E(f["src"])}" rel="noopener" aria-label="Source for {E(f["name"])}">Source</a>' if k == "terms" and f.get("src") else "") + "</td>" for k, t in COLS[1:]) + "</tr>\n"
    md += "\n"
    ht += "</tbody></table></section>\n"

V = {
    "README.md": {"LIST": md.rstrip(), "START": "\n".join(f"- **{a}:** {b}" for a, b in D["start"]), "TIPS": "\n".join(f"- {t}" for t in D["tips"]),
                  "FAQ": "\n\n".join(f"**{q}**\n\n{a}" for q, a in D["faq"])},
    "index.html": {"LIST": ht.rstrip(), "START": "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in D["start"]), "TIPS": "".join(f"<li>{E(t)}</li>" for t in D["tips"]),
                   "FAQ": "\n".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in D["faq"]),
                   "TYPES": "".join(f"<option>{E(t)}</option>" for t in types), "SIGNS": "".join(f"<option>{t}</option>" for t in SIGN),
                   "USES": "".join(f"<option>{E(u)}</option>" for u in uses), "WORKS": "".join(f"<option>{w}</option>" for w in WORK),
                   "JUMP": "".join(f'<a href="#{slug(g["name"])}">{E(g["name"])}</a>' for g in D["groups"])},
}
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Dataset", "name": "Awesome Threat Feeds", "url": SITE, "dateModified": D["checked"],
     "description": f"{len(feeds)} threat feeds, detection rules, advisories and lookup tools, with formats, access, cost and business-use terms.",
     "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True,
     "creator": {"@type": "Person", "name": "Anshu Gupta", "url": "https://www.linkedin.com/in/fromanshu/"},
     "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + "feeds.csv"}, {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITE + "data.json"}],
     "sameAs": "https://github.com/anshug/awesome-threat-feeds"},
    {"@type": "ItemList", "numberOfItems": len(feeds), "itemListElement": [{"@type": "ListItem", "position": i, "name": f["name"], "url": f["url"]} for i, f in enumerate(feeds, 1)]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in D["faq"]]}]}
for f, v in V.items():
    s = open("templates/" + f, encoding="utf-8").read()
    for k, x in {**v, "UPDATED": UPDATED, "COUNT": str(len(feeds)), "LD": json.dumps(ld, ensure_ascii=False)}.items():
        s = s.replace("{{" + k + "}}", x)
    open(f, "w", encoding="utf-8").write(s)
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc><lastmod>{D["checked"]}</lastmod></url></urlset>\n')
with open("feeds.csv", "w", newline="", encoding="utf-8") as o:
    w = csv.writer(o, lineterminator="\n")
    w.writerow(["Category", "Name", "URL"] + [t for _, t in COLS[1:]] + ["Data types", "Sign-up", "Updates", "Status", "Source", "Checked"])
    for g in D["groups"]:
        for f in g["feeds"]:
            w.writerow([g["name"], f["name"], f["url"]] + [f[k] for k, _ in COLS[1:]] + [f["types"], f["signup"], f["updates"], f["status"], f.get("src", ""), D["checked"]])
print(len(feeds), "feeds, checked", UPDATED)
