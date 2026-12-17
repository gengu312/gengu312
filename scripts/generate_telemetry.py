#!/usr/bin/env python3
"""Generate Editorial Geek dark & light GitHub telemetry SVG cards for @gengu312.

Uses only the Python standard library so GitHub Actions requires zero pip installs.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import subprocess
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "gengu312")
ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

EXCLUDED_LANG_REPOS = {
    "cc-src-backup",
    "before-you-install-t3code",
    "gengu312",
}

EXCLUDED_LANGS = {"HTML", "CSS", "SCSS", "Dockerfile", "Shell", "Makefile"}

LANG_PALETTE = {
    "TypeScript": "#ff4f17",
    "Python": "#10b981",
    "JavaScript": "#f59e0b",
    "Java": "#3b82f6",
    "Vue": "#14b8a6",
    "Astro": "#f97316",
    "C++": "#8b5cf6",
    "C": "#64748b",
    "C#": "#6366f1",
    "Swift": "#f05138",
    "AutoHotkey": "#22c55e",
    "Go": "#06b6d4",
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    createdAt
    followers {
      totalCount
    }
    allPublicRepos: repositories(privacy: PUBLIC, ownerAffiliations: OWNER, first: 100) {
      totalCount
    }
    sourceRepos: repositories(privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false, first: 100) {
      totalCount
      nodes {
        name
        stargazerCount
        primaryLanguage {
          name
        }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalRepositoryContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


def get_token() -> str:
    for env_key in ("GH_STATS_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val
    try:
        out = subprocess.check_output(["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL)
        return out.strip()
    except Exception as exc:
        raise RuntimeError("Missing GITHUB_TOKEN / gh auth token") from exc


def fetch_github_data(token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-profile-telemetry",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    if "errors" in body:
        raise RuntimeError(f"GraphQL errors: {body['errors']}")
    return body["data"]["user"]


def compute_metrics(user: dict) -> dict:
    created_year = int(user["createdAt"][:4])
    public_repos = user["allPublicRepos"]["totalCount"]
    source_nodes = user["sourceRepos"]["nodes"]
    original_repos = user["sourceRepos"]["totalCount"]

    cal = user["contributionsCollection"]["contributionCalendar"]
    total_contribs = cal["totalContributions"]

    weeks = cal["weeks"]
    weekly_totals: list[int] = []
    active_days = 0
    for w in weeks[-52:]:
        days = w["contributionDays"]
        w_sum = sum(d["contributionCount"] for d in days)
        weekly_totals.append(w_sum)
        active_days += sum(1 for d in days if d["contributionCount"] > 0)

    # Compute repo-normalized language weights across original code repos so no single large repo skews %
    lang_scores: dict[str, float] = {}
    for repo in source_nodes:
        if repo["name"] in EXCLUDED_LANG_REPOS:
            continue
        edges = [
            e for e in repo.get("languages", {}).get("edges", [])
            if e["node"]["name"] not in EXCLUDED_LANGS and e["size"] > 0
        ]
        if not edges:
            prim = (repo.get("primaryLanguage") or {}).get("name")
            if prim and prim not in EXCLUDED_LANGS:
                lang_scores[prim] = lang_scores.get(prim, 0.0) + 1.0
            continue
        repo_total = sum(e["size"] for e in edges)
        weight = 1.0 + 0.25 * math.log10(max(repo_total, 1000) / 1000.0)
        for e in edges:
            lname = e["node"]["name"]
            share = (e["size"] / repo_total) * weight
            lang_scores[lname] = lang_scores.get(lname, 0.0) + share

    sorted_langs = sorted(lang_scores.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = sorted_langs[:6]
    top_sum = sum(v for _, v in top_langs) or 1.0
    langs_formatted = []
    for lname, score in top_langs:
        pct = round(score / top_sum * 100.0, 1)
        langs_formatted.append(
            {
                "name": lname,
                "pct": pct,
                "color": LANG_PALETTE.get(lname, "#767c8c"),
            }
        )
    # Adjust rounding residual on first item so bars sum to 100.0%
    if langs_formatted:
        diff = round(100.0 - sum(item["pct"] for item in langs_formatted), 1)
        langs_formatted[0]["pct"] = round(langs_formatted[0]["pct"] + diff, 1)

    updated_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")
    return {
        "created_year": created_year,
        "public_repos": public_repos,
        "original_repos": original_repos,
        "total_contribs": total_contribs,
        "active_days": active_days,
        "weekly_totals": weekly_totals,
        "peak_week": max(weekly_totals) if weekly_totals else 0,
        "langs": langs_formatted,
        "updated_date": updated_date,
    }


def render_svg(metrics: dict, mode: str) -> str:
    is_dark = mode == "dark"
    bg = "#090a0d" if is_dark else "#f4f1ea"
    surface = "#101217" if is_dark else "#fbf9f5"
    elevated = "#161921" if is_dark else "#e6e1d5"
    fg_primary = "#f3f1eb" if is_dark else "#121316"
    fg_secondary = "#b5b9c4" if is_dark else "#393d46"
    fg_muted = "#767c8c" if is_dark else "#686d78"
    hairline_hex = "#f3f1eb" if is_dark else "#121316"
    hairline_op = "0.10" if is_dark else "0.12"
    grid_op = "0.032" if is_dark else "0.042"
    accent = "#ff4f17" if is_dark else "#dc3b08"
    signal = "#10b981" if is_dark else "#047857"

    # Build 52-week waveform bars (x=54..566, width=512, 52 bars: bar_w=7, pitch=9.85)
    weeks = metrics["weekly_totals"]
    max_w = max(max(weeks, default=1), 1)
    bars_svg = []
    base_y = 224
    max_h = 46
    for idx, val in enumerate(weeks):
        bx = 54 + idx * 9.8
        if val == 0:
            bh = 4
            bcol = elevated
            bop = "0.95"
        else:
            ratio = val / max_w
            bh = max(7, round(ratio * max_h, 1))
            if ratio >= 0.78:
                bcol = accent
                bop = "0.95"
            elif ratio >= 0.40:
                bcol = "#10b981" if is_dark else "#059669"
                bop = "0.90"
            else:
                bcol = "#047857" if is_dark else "#34d399"
                bop = "0.75"
        by = round(base_y - bh, 1)
        bars_svg.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="6.8" height="{bh:.1f}" rx="2" fill="{bcol}" fill-opacity="{bop}"/>'
        )
    bars_block = "\n      ".join(bars_svg)

    # Build stacked language bar (x=638..1146, total width=508)
    bar_x = 638.0
    total_bar_w = 508.0
    stacked_rects = []
    cur_x = bar_x
    for i, item in enumerate(metrics["langs"]):
        seg_w = max(6.0, round((item["pct"] / 100.0) * total_bar_w, 1))
        if i == len(metrics["langs"]) - 1:
            seg_w = round(bar_x + total_bar_w - cur_x, 1)
        stacked_rects.append(
            f'<rect x="{cur_x:.1f}" y="98" width="{max(seg_w - 2.0, 2.0):.1f}" height="12" rx="3" fill="{item["color"]}"/>'
        )
        cur_x += seg_w
    stacked_block = "\n      ".join(stacked_rects)

    # Language legend 2 columns x 3 rows
    legend_items = []
    for idx, item in enumerate(metrics["langs"]):
        col = idx % 2
        row = idx // 2
        lx = 638 + col * 258
        ly = 140 + row * 32
        legend_items.append(
            f'<rect x="{lx}" y="{ly - 9}" width="10" height="10" rx="2.5" fill="{item["color"]}"/>'
            f'<text x="{lx + 18}" y="{ly}" fill="{fg_primary}" font-family="\'Bricolage Grotesque\', -apple-system, \'Segoe UI\', sans-serif" font-size="13" font-weight="600">{item["name"]}</text>'
            f'<text x="{lx + 242}" y="{ly}" text-anchor="end" fill="{fg_muted}" font-family="\'JetBrains Mono\', \'SF Mono\', ui-monospace, monospace" font-size="12" font-weight="600">{item["pct"]:.1f}%</text>'
        )
    legend_block = "\n      ".join(legend_items)

    contribs_fmt = f"{metrics['total_contribs']:,}"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="256" viewBox="0 0 1200 256" fill="none" role="img" aria-label="GitHub Telemetry and Language Mix for @{USERNAME}">
  <defs>
    <pattern id="telGrid_{mode}" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M 48 0 L 0 0 0 48" fill="none" stroke="{hairline_hex}" stroke-opacity="{grid_op}" stroke-width="1"/>
    </pattern>
    <clipPath id="telClip_{mode}">
      <rect x="1" y="1" width="1198" height="254" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#telClip_{mode})">
    <rect x="0" y="0" width="1200" height="256" fill="{bg}"/>
    <rect x="0" y="0" width="1200" height="256" fill="url(#telGrid_{mode})"/>

    <!-- Header Strip -->
    <line x1="32" y1="48" x2="1168" y2="48" stroke="{hairline_hex}" stroke-opacity="{hairline_op}" stroke-width="1"/>
    <rect x="36" y="21" width="14" height="2" fill="{accent}"/>
    <text x="58" y="26" fill="{accent}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, Menlo, Consolas, monospace" font-size="11" font-weight="700" letter-spacing="1.5">TELEMETRY // GITHUB ACTIVITY &amp; CODEBASE MIX</text>
    <circle cx="956" cy="22" r="3.5" fill="{signal}"/>
    <text x="1164" y="26" text-anchor="end" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, Menlo, Consolas, monospace" font-size="11">AUTO-SYNC · {metrics["updated_date"]}</text>

    <!-- Left Card: Activity Metrics & 52-Week Cadence -->
    <g>
      <rect x="36" y="62" width="548" height="176" rx="10" fill="{surface}" stroke="{hairline_hex}" stroke-opacity="{hairline_op}" stroke-width="1"/>

      <!-- 4 Tabular KPI Columns -->
      <text x="54" y="86" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10" letter-spacing="0.8">YEARLY CONTRIBS</text>
      <text x="54" y="114" fill="{accent}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="24" font-weight="800">{contribs_fmt}</text>

      <text x="206" y="86" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10" letter-spacing="0.8">ACTIVE DAYS (1Y)</text>
      <text x="206" y="114" fill="{fg_primary}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="24" font-weight="800">{metrics["active_days"]}</text>

      <text x="358" y="86" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10" letter-spacing="0.8">PUBLIC REPOS</text>
      <text x="358" y="114" fill="{fg_primary}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="24" font-weight="800">{metrics["public_repos"]}</text>

      <text x="484" y="86" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10" letter-spacing="0.8">SINCE</text>
      <text x="484" y="114" fill="{signal}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="24" font-weight="800">{metrics["created_year"]}</text>

      <line x1="54" y1="130" x2="564" y2="130" stroke="{hairline_hex}" stroke-opacity="{hairline_op}" stroke-width="1"/>
      <text x="54" y="150" fill="{fg_secondary}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10.5" font-weight="600">52-WEEK CONTRIBUTION CADENCE</text>
      <text x="564" y="150" text-anchor="end" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10.5">PEAK WEEK: {metrics["peak_week"]}</text>

      {bars_block}
    </g>

    <!-- Right Card: Language Footprint -->
    <g>
      <rect x="616" y="62" width="548" height="176" rx="10" fill="{surface}" stroke="{hairline_hex}" stroke-opacity="{hairline_op}" stroke-width="1"/>
      <text x="638" y="86" fill="{fg_secondary}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10.5" font-weight="600" letter-spacing="0.6">CORE LANGUAGE MIX · ORIGINAL PUBLIC REPOS</text>
      <text x="1146" y="86" text-anchor="end" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10.5">{metrics["original_repos"]} SOURCES</text>

      {stacked_block}

      {legend_block}

      <line x1="638" y1="214" x2="1146" y2="214" stroke="{hairline_hex}" stroke-opacity="{hairline_op}" stroke-width="1"/>
      <text x="638" y="229" fill="{fg_muted}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10">STACK FOCUS: AGENT &amp; MCP · FULL-STACK WEB · EDGE &amp; VISION</text>
      <text x="1146" y="229" text-anchor="end" fill="{accent}" font-family="'JetBrains Mono', 'SF Mono', ui-monospace, monospace" font-size="10" font-weight="600">@{USERNAME}</text>
    </g>
  </g>

  <rect x="1" y="1" width="1198" height="254" rx="14" stroke="{hairline_hex}" stroke-opacity="0.14" stroke-width="1.5"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    token = get_token()
    user = fetch_github_data(token)
    metrics = compute_metrics(user)
    (ASSETS_DIR / "telemetry-dark.svg").write_text(render_svg(metrics, "dark"), encoding="utf-8")
    (ASSETS_DIR / "telemetry-light.svg").write_text(render_svg(metrics, "light"), encoding="utf-8")
    print(
        f"Generated telemetry SVGs: contribs={metrics['total_contribs']}, "
        f"active_days={metrics['active_days']}, public_repos={metrics['public_repos']}, "
        f"langs={[(x['name'], x['pct']) for x in metrics['langs']]}"
    )


if __name__ == "__main__":
    main()
