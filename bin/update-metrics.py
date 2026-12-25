#!/usr/bin/env python3
"""Refresh data/metrics.yaml from the public sources behind the About and Project pages.

Four live headline metrics, matching https://pgsty.com/report/ (GitHub Star Overview)
and https://www.star-history.com/<user>:

  stars           personal_stars + org_stars across all public repos (forks retained)
  personal_stars  sum of stargazers over every public repo `user` owns
                  https://api.github.com/users/<user>/repos?type=owner
  org_stars       sum of stargazers over every public repo under `org`
                  https://api.github.com/orgs/<org>/repos?type=public
  followers       https://api.github.com/users/<user>
  commits         annual public commits on Star History (currentYear)
                  https://www.star-history.com/<user>
  rank            global Top Committer position on Star History (currentYear)
                  https://www.star-history.com/<user>

The build fetches the same sources itself (layouts/_partials/metrics.html) and
only falls back to data/metrics.yaml when it cannot reach them, so running this
keeps a fresh fallback checked in for offline or rate-limited builds.

Usage:
  python3 bin/update-metrics.py            # report the drift, write nothing
  python3 bin/update-metrics.py --write    # rewrite data/metrics.yaml
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "data" / "metrics.yaml"
TIMEOUT = 20
HEADERS = {"User-Agent": "vonng.com-metrics", "Accept": "application/vnd.github+json"}


def get(url, accept="application/vnd.github+json"):
    headers = {**HEADERS, "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read().decode("utf-8")


def repo_stars(endpoint):
    """Sum stargazers over every public repo returned by a paginated GitHub API endpoint."""
    total, page = 0, 1
    sep = "&" if "?" in endpoint else "?"
    while True:
        repos = json.loads(get(f"{endpoint}{sep}per_page=100&page={page}"))
        total += sum(r["stargazers_count"] for r in repos)
        if len(repos) < 100:
            return total
        page += 1


def followers(user):
    return json.loads(get(f"https://api.github.com/users/{user}"))["followers"]


def star_history(user):
    """Read currentYear rank and commits from https://www.star-history.com/<user>."""
    html = get(f"https://www.star-history.com/{user.lower()}", accept="text/html")
    m = re.search(
        r"window\.__STATIC_PROPS__\s*=\s*(\{.*?\})\s*;?\s*</script>",
        html,
        re.S,
    )
    if m:
        props = json.loads(m.group(1))
        cur_year = str(props.get("currentYear", ""))
        ranks = props.get("ranks") or []
        chosen = next(
            (r for r in ranks if str(r.get("year", "")) == cur_year),
            ranks[-1] if ranks else None,
        )
        if chosen and "rank" in chosen and "commits" in chosen:
            return int(chosen["rank"]), int(chosen["commits"])
    found = re.search(r"Top Committer #(\d+)", html)
    if not found:
        raise ValueError("no rank/commits found on the Star History page")
    raise ValueError(f"found rank #{found.group(1)} but missing commits in __STATIC_PROPS__")


def main():
    text = FILE.read_text()
    keys = ("stars", "personal_stars", "org_stars", "followers", "commits", "rank")
    current = {
        key: int(re.search(rf"^{key}:\s*(\d+)", text, re.M).group(1))
        for key in keys
    }
    user = re.search(r"^user:\s*(\S+)", text, re.M).group(1)
    org_match = re.search(r"^org:\s*(\S+)", text, re.M)
    org = org_match.group(1) if org_match else ""

    fresh = dict(current)
    failed = False

    personal_ok, org_ok = False, not bool(org)
    try:
        fresh["personal_stars"] = repo_stars(
            f"https://api.github.com/users/{user}/repos?type=owner"
        )
        personal_ok = True
    except (urllib.error.URLError, ValueError, KeyError, TimeoutError) as err:
        print(f"  {'personal_stars':<15} FAILED: {err}", file=sys.stderr)
        failed = True

    if org:
        try:
            fresh["org_stars"] = repo_stars(
                f"https://api.github.com/orgs/{org}/repos?type=public"
            )
            org_ok = True
        except (urllib.error.URLError, ValueError, KeyError, TimeoutError) as err:
            print(f"  {'org_stars':<15} FAILED: {err}", file=sys.stderr)
            failed = True
    else:
        fresh["org_stars"] = 0

    if personal_ok and org_ok:
        fresh["stars"] = fresh["personal_stars"] + fresh["org_stars"]

    try:
        fresh["followers"] = followers(user)
    except (urllib.error.URLError, ValueError, KeyError, TimeoutError) as err:
        print(f"  {'followers':<15} FAILED: {err}", file=sys.stderr)
        failed = True

    try:
        fresh["rank"], fresh["commits"] = star_history(user)
    except (urllib.error.URLError, ValueError, KeyError, TimeoutError) as err:
        print(f"  {'star_history':<15} FAILED: {err}", file=sys.stderr)
        failed = True

    for key in keys:
        was, now = current[key], fresh[key]
        arrow = "  (unchanged)" if was == now else f"  <- {was}"
        print(f"  {key:<15} {now}{arrow}")

    if "--write" not in sys.argv:
        print("\nnothing written; pass --write to update data/metrics.yaml")
        return 1 if failed else 0
    if fresh == current:
        print("\ndata/metrics.yaml is already current")
        return 1 if failed else 0

    today = datetime.now(timezone.utc).date().isoformat()
    text = re.sub(r"^updated:.*$", f"updated: {today}", text, count=1, flags=re.M)
    for key, value in fresh.items():
        text = re.sub(rf"^({key}:\s*)\d+", rf"\g<1>{value}", text, count=1, flags=re.M)
    FILE.write_text(text)
    print(f"\ndata/metrics.yaml updated ({today})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
