#!/usr/bin/env python3
"""Rebuild README.md, index.html and sitemap.xml from data.json: python3 build.py

Update the "checked" date in data.json when you re-verify the feeds.
"""
import html, json
from datetime import date

D = json.load(open("data.json", encoding="utf-8"))
c = date.fromisoformat(D["checked"])
UPDATED = f"{c.day} {c:%B %Y}"
SITE = "https://anshug.github.io/awesome-threat-feeds/"
E = html.escape
slug = lambda s: "".join(x if x.isalnum() else "-" for x in s.lower())
feeds = [f for g in D["groups"] for f in g["feeds"]]
COLS = [("name", "Feed"), ("provides", "What it provides"), ("use", "Use it to"), ("access", "Access and formats"), ("terms", "Cost and terms")]

md = ht = ""
for g in D["groups"]:
    md += f'### {g["name"]}\n\n{g["about"]}\n\n|' + "|".join(f" {t} " for _, t in COLS) + "|\n|" + "---|" * len(COLS) + "\n"
    ht += f'<section class="rg" id="{slug(g["name"])}"><h3>{E(g["name"])} <small>{len(g["feeds"])}</small></h3><p class="ab">{E(g["about"])}</p><table><thead><tr>' + "".join(f"<th>{t}</th>" for _, t in COLS) + "</tr></thead><tbody>\n"
    for f in g["feeds"]:
        md += f'| [**{f["name"]}**]({f["url"]}) | ' + " | ".join(f[k] for k, _ in COLS[1:]) + " |\n"
        ht += f'<tr><td data-l="Feed"><a class="tn" href="{E(f["url"])}" rel="noopener">{E(f["name"])}</a></td>' + "".join(f'<td data-l="{t}">{E(f[k])}</td>' for k, t in COLS[1:]) + "</tr>\n"
    md += "\n"
    ht += "</tbody></table></section>\n"

V = {
    "README.md": {"LIST": md.rstrip(), "START": "\n".join(f"- **{a}:** {b}" for a, b in D["start"]), "TIPS": "\n".join(f"- {t}" for t in D["tips"]),
                  "FAQ": "\n\n".join(f"**{q}**\n\n{a}" for q, a in D["faq"])},
    "index.html": {"LIST": ht.rstrip(), "START": "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in D["start"]), "TIPS": "".join(f"<li>{E(t)}</li>" for t in D["tips"]),
                   "FAQ": "\n".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in D["faq"]),
                   "JUMP": "".join(f'<a href="#{slug(g["name"])}">{E(g["name"])}</a>' for g in D["groups"])},
}
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Dataset", "name": "Awesome Threat Feeds", "url": SITE, "dateModified": D["checked"],
     "description": f"{len(feeds)} threat intelligence feeds, blocklists and lookup services, with formats, access, cost and usage terms.",
     "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True,
     "creator": {"@type": "Person", "name": "Anshu Gupta", "url": "https://www.linkedin.com/in/fromanshu/"},
     "sameAs": "https://github.com/anshug/awesome-threat-feeds"},
    {"@type": "ItemList", "numberOfItems": len(feeds), "itemListElement": [{"@type": "ListItem", "position": i, "name": f["name"], "url": f["url"]} for i, f in enumerate(feeds, 1)]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in D["faq"]]}]}
for f, v in V.items():
    s = open("templates/" + f, encoding="utf-8").read()
    for k, x in {**v, "UPDATED": UPDATED, "COUNT": str(len(feeds)), "LD": json.dumps(ld, ensure_ascii=False)}.items():
        s = s.replace("{{" + k + "}}", x)
    open(f, "w", encoding="utf-8").write(s)
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc><lastmod>{D["checked"]}</lastmod></url></urlset>\n')
print(len(feeds), "feeds, checked", UPDATED)
