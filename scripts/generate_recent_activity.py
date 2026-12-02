#!/usr/bin/env python3
"""Build a live SVG card from the user's recent public GitHub events."""
import json
import sys
import urllib.error
import urllib.request
import xml.sax.saxutils as xml
from datetime import datetime, timezone
from pathlib import Path

USER = "zayeralam"
URL = f"https://api.github.com/users/{USER}/events/public?per_page=100"
OUT = Path("dist/recent-activity.svg")
WIDTH, HEIGHT = 980, 390
GREEN, TEXT, MUTED = "#39d353", "#e6edf3", "#8b949e"
PANEL, BORDER = "#161b22", "#30363d"

def fetch_events():
    request = urllib.request.Request(URL, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "zayeralam-profile-activity-feed",
    })
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.load(response)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"GitHub Events API request failed: {exc}") from exc
    if not isinstance(data, list):
        raise RuntimeError("GitHub Events API returned an unexpected response.")
    return [item for item in data if isinstance(item, dict)]

def describe(event):
    kind = str(event.get("type") or "Activity")
    repo = str((event.get("repo") or {}).get("name") or "GitHub")
    payload = event.get("payload") or {}
    if kind == "PushEvent":
        count = len(payload.get("commits") or [])
        return f"Pushed {count} {'commit' if count == 1 else 'commits'}", repo
    if kind == "PullRequestEvent":
        action = str(payload.get("action") or "updated")
        number = (payload.get("pull_request") or {}).get("number")
        return f"Pull request {action}" + (f" #{number}" if number else ""), repo
    if kind == "IssuesEvent":
        action = str(payload.get("action") or "updated")
        number = (payload.get("issue") or {}).get("number")
        return f"Issue {action}" + (f" #{number}" if number else ""), repo
    if kind == "IssueCommentEvent":
        return "Commented on an issue or pull request", repo
    if kind == "CreateEvent":
        ref_type = str(payload.get("ref_type") or "item")
        ref = str(payload.get("ref") or "")
        return f"Created {ref_type}" + (f" {ref}" if ref else ""), repo
    if kind == "ReleaseEvent":
        tag = (payload.get("release") or {}).get("tag_name")
        return "Published release" + (f" {tag}" if tag else ""), repo
    if kind == "ForkEvent":
        return "Forked repository", repo
    if kind == "WatchEvent":
        return "Starred repository", repo
    if kind == "PublicEvent":
        return "Made repository public", repo
    if kind == "DeleteEvent":
        return f"Deleted {payload.get('ref_type') or 'reference'}", repo
    return kind.removesuffix("Event").replace(" ", "") or "Activity", repo

def text(x, y, value, size, color, weight=400, anchor="start"):
    safe = xml.escape(str(value))
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
            f'font-family="Inter,Segoe UI,Arial,sans-serif" font-size="{size}" '
            f'font-weight="{weight}">{safe}</text>')

def render(events):
    items = events[:6]
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Recent public GitHub activity for {USER}">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="{PANEL}" stroke="{BORDER}"/>',
        text(28, 42, "Recent public activity", 21, TEXT, 650),
        text(WIDTH-28, 40, "AUTO-UPDATED", 11, GREEN, 650, "end"),
        f'<line x1="28" y1="58" x2="{WIDTH-28}" y2="58" stroke="{BORDER}"/>',
    ]
    if not items:
        out.append(text(28, 105, "No recent public events were returned by GitHub.", 14, MUTED))
    for index, event in enumerate(items):
        y = 88 + index * 47
        title, repository = describe(event)
        created = str(event.get("created_at") or "")
        try:
            date = datetime.fromisoformat(created.replace("Z", "+00:00")).strftime("%d %b %Y")
        except ValueError:
            date = "Date unavailable"
        out.extend([
            f'<circle cx="36" cy="{y-4}" r="5" fill="{GREEN}"/>',
            text(54, y, title, 14, TEXT, 600),
            text(54, y+18, repository, 12, MUTED),
            text(WIDTH-28, y+3, date, 12, MUTED, 400, "end"),
        ])
    out.extend([
        f'<line x1="28" y1="{HEIGHT-36}" x2="{WIDTH-28}" y2="{HEIGHT-36}" stroke="{BORDER}"/>',
        text(28, HEIGHT-15, f"Source: github.com/{USER} · Updated {updated}", 10, MUTED),
        "</svg>",
    ])
    return "\n".join(out)

def main():
    try:
        events = fetch_events()
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(render(events), encoding="utf-8")
    except (RuntimeError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"Generated {OUT} from {len(events)} public events.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
