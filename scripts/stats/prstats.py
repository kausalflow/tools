#!/usr/bin/env python3
"""Summarise the repository's pull requests into data/prstats.json for the /stats/ page.

Usage: prstats.py [--repo kausalflow/tools] [--out data/prstats.json]

Reads every pull request through the GitHub REST API (GITHUB_TOKEN or GH_TOKEN, if set, raises the
rate limit). The site build reads the file and publishes it at /prstats.json. Tool counts are not
computed here: the page works those out from the content itself.
"""
import argparse
import datetime as dt
import json
import os
import statistics
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
API = "https://api.github.com"


def fetch_prs(repo):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "kausalflow-tools-stats"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    prs, page = [], 1
    while True:
        r = requests.get(
            f"{API}/repos/{repo}/pulls",
            params={"state": "all", "per_page": 100, "page": page},
            headers=headers,
            timeout=30,
        )
        r.raise_for_status()
        batch = r.json()
        prs.extend(batch)
        if len(batch) < 100:
            return prs
        page += 1


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def month(d):
    return d.strftime("%Y-%m")


def median_days(deltas):
    return round(statistics.median(deltas), 1) if deltas else None


def summarise(prs, now):
    totals = {"opened": 0, "merged": 0, "closed_unmerged": 0, "open": 0}
    open_status = {"ready": 0, "needs_info": 0, "draft": 0, "other": 0}
    open_age = {"under_7_days": 0, "7_to_30_days": 0, "over_30_days": 0}
    monthly = {}
    merge_days, merge_days_90 = [], []
    submissions = {"from_form": 0, "from_people": 0}
    oldest_open = None

    for pr in prs:
        created, merged, closed = ts(pr["created_at"]), ts(pr.get("merged_at")), ts(pr.get("closed_at"))
        labels = {l["name"] for l in pr.get("labels", [])}
        totals["opened"] += 1
        bot = pr["user"]["type"] == "Bot" or pr["user"]["login"].endswith("[bot]")
        submissions["from_form" if bot and "triage" in labels else "from_people"] += 1
        monthly.setdefault(month(created), {"opened": 0, "merged": 0, "closed": 0})["opened"] += 1

        if merged:
            totals["merged"] += 1
            monthly.setdefault(month(merged), {"opened": 0, "merged": 0, "closed": 0})["merged"] += 1
            days = (merged - created).total_seconds() / 86400
            merge_days.append(days)
            if (now - merged).days <= 90:
                merge_days_90.append(days)
        elif closed:
            totals["closed_unmerged"] += 1
            monthly.setdefault(month(closed), {"opened": 0, "merged": 0, "closed": 0})["closed"] += 1
        else:
            totals["open"] += 1
            if pr.get("draft"):
                open_status["draft"] += 1
            elif "needs-info" in labels:
                open_status["needs_info"] += 1
            elif "ready" in labels:
                open_status["ready"] += 1
            else:
                open_status["other"] += 1
            age = (now - created).days
            open_age["under_7_days" if age < 7 else "7_to_30_days" if age <= 30 else "over_30_days"] += 1
            if oldest_open is None or created < ts(oldest_open["created"]):
                oldest_open = {"number": pr["number"], "title": pr["title"], "url": pr["html_url"], "created": pr["created_at"], "age_days": age}

    decided = totals["merged"] + totals["closed_unmerged"]
    return {
        "generated": now.isoformat(timespec="seconds"),
        "totals": totals,
        "merge_rate": round(totals["merged"] / decided, 3) if decided else None,
        "open_status": open_status,
        "open_age": open_age,
        "oldest_open": oldest_open,
        "median_days_to_merge": median_days(merge_days),
        "median_days_to_merge_90d": median_days(merge_days_90),
        "submissions": submissions,
        "monthly": [{"month": m, **monthly[m]} for m in sorted(monthly)],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="kausalflow/tools")
    ap.add_argument("--out", default=str(ROOT / "data" / "prstats.json"))
    args = ap.parse_args()
    try:
        prs = fetch_prs(args.repo)
    except requests.RequestException as e:
        print(f"could not read pull requests: {e}", file=sys.stderr)
        return 1
    out = summarise(prs, dt.datetime.now(dt.timezone.utc))
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n")
    t = out["totals"]
    print(f"{t['opened']} PRs: {t['merged']} merged, {t['closed_unmerged']} closed, {t['open']} open")
    return 0


if __name__ == "__main__":
    sys.exit(main())
