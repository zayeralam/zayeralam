#!/usr/bin/env python3
"""Generate a real, animated GitHub contribution calendar GIF.

The data comes from GitHub's GraphQL contributionCalendar. Only dates and
aggregate contribution counts are used; repository names and private metadata
are never requested or stored.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

USERNAME = "zayeralam"
API_URL = "https://api.github.com/graphql"
WIDTH = 1160
HEIGHT = 248
CELL = 12
GAP = 5
STEP = CELL + GAP
GRID_X = 104
GRID_Y = 78
PALETTE = {
    0: "#20252B",
    1: "#4A535E",
    2: "#707C89",
    3: "#A5AFBA",
    4: "#E1E6EB",
}
BG = "#0D1117"
FG = "#E6EDF3"
MUTED = "#8B949E"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"]
        if bold else
        ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
         "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"]
    )
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def fetch_calendar(token: str) -> dict:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": USERNAME}}).encode()
    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/vnd.github+json",
            "User-Agent": "zayeralam-profile-contribution-graph",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL returned HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach GitHub GraphQL: {exc}") from exc

    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL error: " + json.dumps(result["errors"]))
    try:
        calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    except (KeyError, TypeError) as exc:
        raise RuntimeError(f"No contribution calendar returned for {USERNAME}") from exc
    if not calendar.get("weeks"):
        raise RuntimeError("GitHub returned an empty contribution calendar")
    return calendar


def intensity(count: int, thresholds: tuple[int, int, int]) -> int:
    if count <= 0:
        return 0
    if count <= thresholds[0]:
        return 1
    if count <= thresholds[1]:
        return 2
    if count <= thresholds[2]:
        return 3
    return 4


def build_gif(calendar: dict, output: Path) -> None:
    weeks = calendar["weeks"][-53:]
    days = []
    counts = []
    for week_index, week in enumerate(weeks):
        for day in week["contributionDays"]:
            day_date = date.fromisoformat(day["date"])
            count = int(day["contributionCount"])
            days.append((week_index, day_date.weekday(), day_date, count))
            if count > 0:
                counts.append(count)

    if not days:
        raise RuntimeError("Contribution calendar contained no days")

    # Use real count quantiles so the four intensity levels adapt to the profile.
    counts.sort()
    if counts:
        thresholds = tuple(
            counts[min(len(counts) - 1, int((len(counts) - 1) * q))]
            for q in (0.25, 0.60, 0.85)
        )
    else:
        thresholds = (1, 2, 3)

    total = int(calendar.get("totalContributions", sum(item[3] for item in days)))
    active_days = sum(1 for item in days if item[3] > 0)
    busiest = max(item[3] for item in days)

    title_font = font(19, True)
    body_font = font(12)
    small_font = font(10)
    number_font = font(25, True)

    # Convert Python Monday=0 to GitHub calendar Sunday=0.
    cells = [(week, (weekday + 1) % 7, day, count) for week, weekday, day, count in days]
    max_week = max(week for week, _, _, _ in cells)
    by_week: dict[int, list[tuple[int, date, int]]] = defaultdict(list)
    for week, weekday, day, count in cells:
        by_week[week].append((weekday, day, count))

    month_positions = {}
    for week, weekday, day, count in cells:
        if weekday == 0:
            month_positions.setdefault((day.year, day.month), week)

    frames = []
    durations = []
    reveal_steps = list(range(0, max_week + 1, 3))
    if not reveal_steps or reveal_steps[-1] != max_week:
        reveal_steps.append(max_week)

    for revealed_week in reveal_steps:
        image = Image.new("RGB", (WIDTH, HEIGHT), BG)
        draw = ImageDraw.Draw(image)

        draw.text((GRID_X, 20), "CONTRIBUTION ACTIVITY", font=small_font, fill=MUTED)
        draw.text((GRID_X, 38), "A year of work, day by day.", font=title_font, fill=FG)
        draw.text((WIDTH - 290, 27), f"{total:,}", font=number_font, fill=FG)
        draw.text((WIDTH - 288, 58), "CONTRIBUTIONS", font=small_font, fill=MUTED)

        # Month labels are aligned to the first visible Sunday of each month.
        last_month_x = -100
        for (year, month), week in sorted(month_positions.items(), key=lambda item: item[1]):
            x = GRID_X + week * STEP
            if x - last_month_x >= 48:
                draw.text((x, GRID_Y - 22), date(year, month, 1).strftime("%b").upper(),
                          font=small_font, fill=MUTED)
                last_month_x = x

        for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
            draw.text((GRID_X - 42, GRID_Y + row * STEP), label, font=small_font, fill=MUTED)

        for week, entries in by_week.items():
            if week > revealed_week:
                continue
            for weekday, day, count in entries:
                x = GRID_X + week * STEP
                y = GRID_Y + weekday * STEP
                level = intensity(count, thresholds)
                draw.rounded_rectangle(
                    (x, y, x + CELL, y + CELL),
                    radius=3,
                    fill=PALETTE[level],
                )

        # A restrained moving marker makes the reveal visibly animated.
        marker_x = GRID_X + min(revealed_week + 1, max_week) * STEP + CELL + 4
        draw.line((marker_x, GRID_Y - 4, marker_x, GRID_Y + 7 * STEP - GAP + 4),
                  fill="#D8DEE6", width=2)

        draw.text((GRID_X, 205), f"{active_days} active days", font=body_font, fill=MUTED)
        draw.text((GRID_X + 160, 205), f"Peak day: {busiest}", font=body_font, fill=MUTED)
        draw.text((WIDTH - 245, 205), "LESS", font=small_font, fill=MUTED)
        legend_x = WIDTH - 202
        for level in range(5):
            x = legend_x + level * 20
            draw.rounded_rectangle((x, 205, x + CELL, 205 + CELL), radius=3,
                                   fill=PALETTE[level])
        draw.text((WIDTH - 78, 205), "MORE", font=small_font, fill=MUTED)

        frames.append(image)
        durations.append(115)

    # Hold the complete calendar briefly before the animation loops.
    for _ in range(4):
        frames.append(frames[-1].copy())
        durations.append(450)

    output.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        output,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=2,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="assets/contribution-graph.gif")
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        return 2
    calendar = fetch_calendar(token)
    output = Path(args.output)
    build_gif(calendar, output)
    print(f"Generated {output} ({output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
