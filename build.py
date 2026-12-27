#!/usr/bin/env python3
"""Rebuild README.md, index.html, feeds.csv and sitemap.xml from data.json: python3 build.py

Each feed has name, url, provides, use, access, terms and work (business use), types (kinds of data),
signup, updates (how often), status, formats and an optional src, the page that backs up the row.
"No known issue" means the listed page was reachable and nothing said the feed had stopped. It is not a test of the data.
legend, stacks, stack_note, decisions and changes fill the sections of the same kind on the page.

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
OK = "No known issue"
assert [w for w, _ in D["legend"]] == WORK
assert len({f["name"] for f in feeds}) == len({f["url"] for f in feeds}) == len(feeds), "duplicate name or link"
assert f'{sum(f["work"] == "Yes" for f in feeds)} entries' in D["faq"][0][1], "update the Yes count in the first FAQ"
uses = sorted({u.strip().capitalize() for f in feeds for u in f["use"].split(",")})

types = sorted({t.strip() for f in feeds for t in f["types"].split(",")}, key=str.lower)
types = [t for t in types if sum(t.lower() in [x.strip().lower() for x in f["types"].split(",")] for f in feeds) > 1]
fmts = sorted({t.strip() for f in feeds for t in f["formats"].split(",")}, key=str.lower)
fmts = [t for t in fmts if sum(t in f["formats"].split(", ") for f in feeds) > 1]
link = {f["name"]: f["url"] for f in feeds} | {g["name"]: "#" + slug(g["name"]) for g in D["groups"]}

md = ht = ""
for g in D["groups"]:
    md += f'### {g["name"]}\n\n{g["about"]}\n\n|' + "|".join(f" {t} " for _, t in COLS) + "|\n|" + "---|" * len(COLS) + "\n"
    ht += f'<section class="rg" id="{slug(g["name"])}"><h3 id="h-{slug(g["name"])}">{E(g["name"])} <small>{len(g["feeds"])}</small></h3><p class="ab">{E(g["about"])}</p><table aria-labelledby="h-{slug(g["name"])}"><thead><tr>' + "".join(f'<th scope="col">{t}</th>' for _, t in COLS) + "</tr></thead><tbody>\n"
    for f in g["feeds"]:
        md += f'| [**{f["name"]}**]({f["url"]})' + (f' ({f["status"].lower()})' if f["status"] != OK else "") + " | " + " | ".join(f[k] + (f'<br>**Data:** {f["types"]}' if k == "provides" else "") for k, _ in COLS[1:]) + (f' [Source]({f["src"]})' if f.get("src") else "") + " |\n"
        ht += f'<tr data-t="{E(f["types"].lower())}" data-s="{f["signup"].lower()}" data-f="{E(f["formats"].lower())}" data-x="{E((f["types"] + " " + f["formats"]).lower())}{" nosignup" if f["signup"] == "None" else ""}"><td data-l="Feed"><a class="tn" href="{E(f["url"])}" rel="noopener">{E(f["name"])}</a>' + (f' <span class="fmt">{E(f["status"])}</span>' if f["status"] != OK else "") + '</td>' + "".join(f'<td data-l="{t}">' + (f'<span class="pill p{WORK.index(f[k])}">{f[k]}</span>' if k == "work" else E(f[k])) + (f'<span class="ty"><b>Data:</b> {E(f["types"])}</span>' if k == "provides" else "") + (f' <a href="{E(f["src"])}" rel="noopener" aria-label="Source for {E(f["name"])}">Source</a>' if k == "terms" and f.get("src") else "") + "</td>" for k, t in COLS[1:]) + "</tr>\n"
    md += "\n"
    ht += "</tbody></table></section>\n"

V = {
    "README.md": {"LEGEND": "\n".join(f"- **{a}:** {b}" for a, b in D["legend"]), "STACKNOTE": D["stack_note"],
                  "DECISIONS": "\n".join(f"| **{a}** | {b} | {c} |" for a, b, c in D["decisions"]),
                  "LIST": md.rstrip(), "START": "\n".join(f"- **{a}:** {b}" for a, b in D["start"]), "TIPS": "\n".join(f"- {t}" for t in D["tips"]),
                  "STACKS": "\n\n".join(f"**{a}.** {b}\n\n" + "\n".join(f"- [{n}]({link[n]})" for n in l) for a, b, l in D["stacks"]),
                  "CHANGES": "\n".join(f"- **{m}:** {t} [Source]({u})" for m, t, u in D["changes"]),
                  "FAQ": "\n\n".join(f"**{q}**\n\n{a}" for q, a in D["faq"])},
    "index.html": {"LEGEND": "".join(f'<div><dt><span class="pill p{i}">{a}</span></dt><dd>{E(b)}</dd></div>' for i, (a, b) in enumerate(D["legend"])), "STACKNOTE": E(D["stack_note"]),
                   "DECISIONS": "".join(f"<div><h3>{E(a)}</h3><p>{E(b)}</p><p><b>Record:</b> {E(c)}</p></div>" for a, b, c in D["decisions"]),
                   "LIST": ht.rstrip(), "START": "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in D["start"]), "TIPS": "".join(f"<li>{E(t)}</li>" for t in D["tips"]),
                   "STACKS": "".join(f"<div><h3>{E(a)}</h3><p>{E(b)}</p><ul>" + "".join(f'<li><a href="{E(link[n])}">{E(n)}</a></li>' for n in l) + "</ul></div>" for a, b, l in D["stacks"]),
                   "CHANGES": "".join(f'<li><b>{m}:</b> {E(t)} <a href="{E(u)}" rel="noopener">Source</a></li>' for m, t, u in D["changes"]),
                   "FORMATS": "".join(f"<option>{E(t)}</option>" for t in fmts),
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
    w.writerow(["Category", "Name", "URL"] + [t for _, t in COLS[1:]] + ["Data types", "Sign-up", "Updates", "Status", "Formats", "Source", "Checked"])
    for g in D["groups"]:
        for f in g["feeds"]:
            w.writerow([g["name"], f["name"], f["url"]] + [f[k] for k, _ in COLS[1:]] + [f["types"], f["signup"], f["updates"], f["status"], f["formats"], f.get("src", ""), D["checked"]])
print(len(feeds), "feeds, checked", UPDATED)
