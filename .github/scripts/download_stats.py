"""Download counts of the suite's releases, per app.

Every package the launcher installs or updates is a release asset of this repository, so GitHub's
download count is a signal of interest: installs plus updates, not distinct people (an app updated
three times counts four). GitHub only keeps a running total per asset, and a deleted release takes its
count with it: run daily by .github/workflows/download-stats.yml, which keeps the snapshots on the
"stats" branch, so the trend survives:

- downloads.csv, per app, one snapshot a week;
- versions.csv, per app and version, every day: how fast a new version is picked up. In its first
  week each version is compared with the earlier ones at the same age (public GitHub counts of the
  update downloads, no telemetry: a measure of distribution speed, not of installed copies).

    python3 .github/scripts/download_stats.py [downloads.csv [versions.csv]]

Without files it only prints the totals. GITHUB_TOKEN, when set, raises the API rate limit.
"""

import csv
import datetime
import json
import os
import re
import sys
import urllib.request
from collections import Counter

REPO = os.environ.get("GITHUB_REPOSITORY", "rouges78/Rouges-Suite")


def releases():
    page = 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "download-stats"},
        )
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req) as resp:
            batch = json.load(resp)
        yield from batch
        if len(batch) < 100:
            return
        page += 1


TAG = re.compile(r"^(.*)-v(\d+(?:\.\d+)*)$")
WEEK = 7


def per_version():
    """{(app, version): (published day, downloads)} from the tags ("pdfking-v0.1.7")."""
    out = {}
    for rel in releases():
        m = TAG.match(rel["tag_name"])
        app, version = (m.group(1), m.group(2)) if m else (rel["tag_name"], "")
        day = (rel.get("published_at") or rel.get("created_at") or "")[:10]
        out[(app, version)] = (day, sum(a["download_count"] for a in rel["assets"]))
    return out


def totals(versions):
    """Downloads per app, all its versions together."""
    count = Counter()
    for (app, _), (_, n) in versions.items():
        count[app] += n
    return count


def key(version):
    return tuple(int(x) for x in version.split(".")) if version else ()


def read_versions(path):
    """{(app, version): (published, [(date, downloads), ...])} from versions.csv."""
    seen = {}
    if path and os.path.exists(path):
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                entry = seen.setdefault((row["app"], row["version"]), (row["published"], []))
                entry[1].append((row["date"], int(row["downloads"])))
    return seen


def at_age(published, snapshots, days):
    """Downloads of a version `days` after it was published, from the snapshot of that day (or the
    next, when a daily run was missed); None when there is none."""
    day = datetime.date.fromisoformat(published) + datetime.timedelta(days=days)
    late = (day + datetime.timedelta(days=1)).isoformat()
    return next((n for d, n in snapshots if day.isoformat() <= d <= late), None)


def adoption(history, today):
    """Markdown lines: each app's newest version in its first week, against the earlier versions at
    the same age."""
    newest = {}
    for (app, version), (published, _) in history.items():
        if version and (app not in newest or key(version) > key(newest[app])):
            newest[app] = version
    rows = []
    for app, version in sorted(newest.items()):
        published, snaps = history[(app, version)]
        if not published or not snaps:
            continue
        age = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(published)).days
        if age > WEEK:
            continue
        now = snaps[-1][1]
        earlier = [
            n
            for (a, v), (p, s) in history.items()
            if a == app and v and key(v) < key(version) and p
            for n in [at_age(p, s, age)]
            if n is not None
        ]
        if earlier:
            mean = sum(earlier) / len(earlier)
            mark = " (slower)" if now < mean else ""
            rows.append(f"| {app} | {version} | {age} | {now}{mark} | {mean:.0f} ({len(earlier)}) |")
        else:
            rows.append(f"| {app} | {version} | {age} | {now} | no earlier data |")
    if not rows:
        return []
    return [
        "",
        "## New versions, first week",
        "",
        "| App | Version | Days | Downloads | Earlier versions at that age |",
        "|---|---|--:|--:|--:|",
        *rows,
    ]


def previous(path):
    """The last snapshot in the file: {app: downloads}, and its date."""
    last, date = {}, None
    if os.path.exists(path):
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                if row["date"] != date:
                    last, date = {}, row["date"]
                last[row["app"]] = int(row["downloads"])
    return last, date


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    vpath = sys.argv[2] if len(sys.argv) > 2 else None
    versions = per_version()
    now = totals(versions)
    before, since = previous(path) if path else ({}, None)
    today = datetime.date.today().isoformat()

    head = f"| App | Downloads | Since {since} |" if since else "| App | Downloads |"
    lines = [f"## Downloads, {today}", "", head, "|---|--:|" + ("--:|" if since else "")]
    for app, n in sorted(now.items(), key=lambda kv: -kv[1]):
        row = f"| {app} | {n} |"
        if since:
            row += f" {n - before.get(app, 0):+d} |"
        lines.append(row)
    total = sum(now.values())
    lines.append(f"| **all** | **{total}** |" + (f" **{total - sum(before.values()):+d}** |" if since else ""))
    lines += ["", "Installs plus updates done by the launcher, not distinct people."]

    if vpath:
        history = read_versions(vpath)
        fresh = not os.path.exists(vpath) or os.path.getsize(vpath) == 0
        taken = any(d == today for _, snaps in history.values() for d, _ in snaps)
        if not taken:
            with open(vpath, "a", newline="") as f:
                w = csv.writer(f)
                if fresh:
                    w.writerow(["date", "app", "version", "published", "downloads"])
                for (app, version), (published, n) in sorted(versions.items()):
                    w.writerow([today, app, version, published, n])
                    history.setdefault((app, version), (published, []))[1].append((today, n))
        lines += adoption(history, today)
    print("\n".join(lines))

    # The per-app table keeps one snapshot a week, as before the daily runs.
    weekly = not since or (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(since)).days >= WEEK
    if path and since != today and weekly:
        new = not os.path.exists(path) or os.path.getsize(path) == 0
        with open(path, "a", newline="") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["date", "app", "downloads"])
            for app, n in sorted(now.items()):
                w.writerow([today, app, n])


if __name__ == "__main__":
    main()
