#!/usr/bin/env python3
"""Refresh the Contributions section in README.md from GitHub PR data.

Queries every PR authored by the configured user, drops pull requests in the
user's own repos, and rewrites the block between the contribution markers.
Run by .github/workflows/contributions.yml; safe to run locally with a token.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
USER = os.environ.get("GITHUB_USER", "saswatdutta1310")
README = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "README.md")
START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"


def api(path):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def search_prs():
    query = f"author:{USER} type:pr"
    items, page = [], 1
    while page <= 10:
        query_str = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
        data = api(f"/search/issues?{query_str}")
        items.extend(data["items"])
        if len(items) >= data.get("total_count", 0) or page >= 10:
            break
        page += 1
    return items


def repo_full(item):
    return item["repository_url"].split("/repos/")[-1]


def when(item):
    pr = item.get("pull_request") or {}
    return pr.get("merged_at") or pr.get("closed_at") or item["created_at"]


def classify(item):
    pr = item.get("pull_request") or {}
    if pr.get("merged_at"):
        return "merged"
    return "open" if item["state"] == "open" else "closed"


def fmt_date(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return dt.astimezone(timezone.utc).strftime("%d %b %Y")


def clean(title):
    return (title.replace("`", "").replace("|", "\\|").replace("]", "\\]")
            .replace("[", "\\[")[:96])


def line(item):
    return (f"- [#{item['number']} {clean(item['title'])}]({item['html_url']})"
            f" · {repo_full(item)} · {fmt_date(when(item))}")


def render(merged, opened, closed):
    out = [
        START,
        f"**External pull requests:** {len(merged)} merged · {len(opened)} open · {len(closed)} closed",
        "",
        "_Own-repo pull requests excluded._",
        "",
    ]
    for label, group in (("Merged", merged), ("Open", opened)):
        out.append(f"**{label}**")
        out.extend(line(i) for i in group)
        out.append("")
    out.append(f"Closed without merging: {len(closed)}")
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out)


def main():
    if not TOKEN:
        print("GITHUB_TOKEN/GH_TOKEN not set", file=sys.stderr)
        return 1

    items = [i for i in search_prs() if "pull_request" in i]
    mine = {i["id"] for i in items if repo_full(i).startswith(f"{USER}/")}
    external = [i for i in items if i["id"] not in mine]

    groups = {"merged": [], "open": [], "closed": []}
    for item in external:
        groups[classify(item)].append(item)
    for key in groups:
        groups[key].sort(key=when, reverse=True)

    block = render(groups["merged"], groups["open"], groups["closed"])

    with open(README, encoding="utf-8") as fh:
        readme = fh.read()

    if START in readme and END in readme:
        readme = re.sub(rf"{START}\n.*?\n{END}", block + "\n" + END, readme, flags=re.S)
    else:
        anchor = "\n<div align=\"center\">"
        if anchor not in readme:
            anchor = "\n<!-- snake -->"
        readme = readme.replace(anchor, f"\n{block}\n{anchor}", 1)

    with open(README, "w", encoding="utf-8") as fh:
        fh.write(readme)

    print(f"merged={len(groups['merged'])} open={len(groups['open'])} "
          f"closed={len(groups['closed'])} excluded_own={len(mine)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())