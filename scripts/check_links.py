#!/usr/bin/env python3
"""Check the links in data.json and write any problems to a report: python3 scripts/check_links.py report.md

Reports pages that are gone (404, 410 or no such host) and GitHub repos that are archived or
unchanged for 90 days. Sites that block automated checks are only counted, since a 403 does
not mean that a feed is down.
"""
import json, os, re, socket, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

STALE_DAYS = 90
UA = "awesome-threat-feeds link check (+https://github.com/anshug/awesome-threat-feeds)"


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read(2_000_000)


def check(url):
    """Return "ok", "gone: why" or "unclear: why"."""
    for attempt in (1, 2):
        try:
            get(url)
            return "ok"
        except urllib.error.HTTPError as e:
            result = f"gone: HTTP {e.code}" if e.code in (404, 410) else f"unclear: HTTP {e.code}"
        except urllib.error.URLError as e:
            result = "gone: no such host" if isinstance(e.reason, socket.gaierror) else f"unclear: {type(e.reason).__name__}"
        except Exception as e:
            result = f"unclear: {type(e).__name__}"
    return result


def repo_problem(url):
    m = re.match(r"https://github\.com/([^/]+/[^/#]+)", url)
    if not m:
        return None
    token = os.environ.get("GH_TOKEN")
    try:
        r = json.loads(get("https://api.github.com/repos/" + m[1], {"Authorization": "Bearer " + token} if token else {})[1])
    except Exception:
        return None
    if r.get("archived"):
        return "the repo is archived"
    days = (datetime.now(timezone.utc) - datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days
    return f"no changes for {days} days" if days > STALE_DAYS else None


def main(out):
    data = json.load(open("data.json", encoding="utf-8"))
    jobs = [(f["name"], u, u == f["url"]) for g in data["groups"] for f in g["feeds"] for u in (f["url"], f.get("src")) if u]
    with ThreadPoolExecutor(8) as pool:
        links = list(pool.map(lambda j: check(j[1]), jobs))
        repos = list(pool.map(lambda j: repo_problem(j[1]) if j[2] else None, jobs))  # a license file is not meant to change
    lines = [f"- **{n}**: {u} ({r})" for (n, u, _), r in zip(jobs, links) if r.startswith("gone")]
    lines += sorted({f"- **{n}**: {u} ({p})" for (n, u, _), p in zip(jobs, repos) if p})
    unclear = [(n, u, r) for (n, u, _), r in zip(jobs, links) if r.startswith("unclear")]
    print(f"{len(jobs)} links, {len(lines)} problems, {len(unclear)} could not be checked")
    for n, u, r in unclear:
        print(" ", n, u, r)
    body = ""
    if lines:
        body = "Please review these entries:\n\n" + "\n".join(lines) + f"\n\n{len(unclear)} other links could not be checked automatically. The workflow log lists them.\n"
    open(out, "w", encoding="utf-8").write(body)


if __name__ == "__main__":
    main(sys.argv[1])
