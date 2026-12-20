#!/usr/bin/env python3
"""Refresh the Contributions section in README.md from merged PR data.

Queries merged pull requests authored by the configured user, drops pull
requests in the user's own repos, and rewrites the block between the
contribution markers. Merged-only by design: open and closed PRs are not
part of the profile view. Run by .github/workflows/contributions.yml.
"""

import json
import os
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
    query = f"author:{USER} type:pr is:merged"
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


def merged_at(item):
    return (item.get("pull_request") or {}).get("merged_at") or item["created_at"]


def clean(title):
    return (title.replace("`", "").replace("|", "\\|").replace("]", "\\]")
            .replace("[", "\\[")[:96])


def line(item):
    return (f"- [#{item['number']} {clean(item['title'])}]({item['html_url']})"
            f" · {repo_full(item)}")


def render(merged):
    out = [
        START,
        f"**{len(merged)} merged pull requests** (external repos)",
        "",
    ]
    out.extend(line(i) for i in merged)
    return "\n".join(out)


def main():
    if not TOKEN:
        print("GITHUB_TOKEN/GH_TOKEN not set", file=sys.stderr)
        return 1

    items = [i for i in search_prs() if "pull_request" in i]
    mine = {i["id"] for i in items if repo_full(i).startswith(f"{USER}/")}
    merged = [i for i in items if i["id"] not in mine]
    merged.sort(key=merged_at, reverse=True)

    block = render(merged)

    with open(README, encoding="utf-8") as fh:
        readme = fh.read()

    anchor = readme.find('\n<div align="center">')
    if anchor == -1:
        anchor = readme.find("\n<!-- snake -->")
    if anchor == -1:
        anchor = len(readme)

    start = readme.find(START)
    if start != -1 and start < anchor:
        # Replace everything from the marker to the snake block, so a stale
        # second copy can never survive a regeneration.
        readme = readme[:start] + block + "\n\n<!-- contributions:end -->\n" + readme[anchor:]
    else:
        readme = readme[:anchor] + "\n" + block + "\n\n<!-- contributions:end -->\n" + readme[anchor:]

    with open(README, "w", encoding="utf-8") as fh:
        fh.write(readme)

    print(f"merged={len(merged)} excluded_own={len(mine)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())