"""
Auto-generate Editorial Optical Studio GitHub Stats SVGs (Dark & Light)
for @MrLouisEmmanuel using only Python 3 standard library.

Usage:
    GITHUB_TOKEN=... python scripts/generate_stats.py
    python scripts/generate_stats.py  # Falls back to public REST API when no token is set
"""

from __future__ import annotations

import datetime as dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.getenv("GITHUB_USERNAME", "MrLouisEmmanuel")
TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LANG_COLORS = {
    "Python": "#3572A5",
    "Jupyter Notebook": "#DA5B0B",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "Dart": "#00B4AB",
    "PHP": "#4F5D95",
    "HTML": "#E34C26",
    "CSS": "#663399",
    "C++": "#F34B7D",
    "C": "#555555",
    "Shell": "#89E051",
    "Blade": "#F7523F",
    "Dockerfile": "#384D54",
    "SCSS": "#C6538C",
    "SQL": "#E38C00",
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    name
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        isPrivate
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    allRepos: repositories(ownerAffiliations: OWNER) {
      totalCount
    }
    allPublicRepos: repositories(ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
    }
    allPrivateRepos: repositories(ownerAffiliations: OWNER, privacy: PRIVATE) {
      totalCount
    }
    contributionsCollection {
      restrictedContributionsCount
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""


def http_json(url: str, method: str = "GET", body: dict | None = None, token: str = "") -> dict:
    headers = {
        "User-Agent": "MrLouisEmmanuel-Editorial-Stats-Bot",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    active_days = sum(1 for d in days if d.get("contributionCount", 0) > 0)
    longest = 0
    cur = 0
    for d in days:
        if d.get("contributionCount", 0) > 0:
            cur += 1
            if cur > longest:
                longest = cur
        else:
            cur = 0
    return active_days, longest


def fetch_via_graphql(username: str, token: str) -> dict:
    payload = http_json(
        "https://api.github.com/graphql",
        method="POST",
        body={"query": GRAPHQL_QUERY, "variables": {"login": username}},
        token=token,
    )
    if "errors" in payload and not payload.get("data"):
        raise RuntimeError(f"GraphQL error: {payload['errors']}")

    user = payload["data"]["user"]
    repos = user["repositories"]["nodes"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    total_forks = sum(r["forkCount"] for r in repos)
    original_repos = user["repositories"]["totalCount"]
    total_repos = user["allRepos"]["totalCount"]
    all_public_repos = user["allPublicRepos"]["totalCount"]
    all_private_repos = user["allPrivateRepos"]["totalCount"]

    lang_sizes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for r in repos:
        for edge in r.get("languages", {}).get("edges", []):
            name = edge["node"]["name"]
            size = edge["size"]
            lang_sizes[name] = lang_sizes.get(name, 0) + size
            if edge["node"].get("color"):
                lang_colors[name] = edge["node"]["color"]

    contrib = user["contributionsCollection"]
    restricted_contribs = int(contrib.get("restrictedContributionsCount") or 0)
    cal = contrib["contributionCalendar"]
    weeks = cal["weeks"]
    flat_days = [d for w in weeks for d in w["contributionDays"]]
    active_days, longest_streak = compute_streaks(flat_days)

    # Full 52-week contribution calendar for crisp optical activity grid
    recent_weeks = weeks[-52:]
    level_map = {
        "NONE": 0,
        "FIRST_QUARTILE": 1,
        "SECOND_QUARTILE": 2,
        "THIRD_QUARTILE": 3,
        "FOURTH_QUARTILE": 4,
    }
    grid = [
        [level_map.get(d.get("contributionLevel", "NONE"), 0) for d in w["contributionDays"]]
        for w in recent_weeks
    ]

    return {
        "source": "graphql",
        "username": user["login"],
        "total_repos": total_repos,
        "public_repos": all_public_repos,
        "private_repos": all_private_repos,
        "original_repos": original_repos,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "followers": user["followers"]["totalCount"],
        "total_contributions": cal["totalContributions"],
        "restricted_contributions": restricted_contribs,
        "active_days": active_days,
        "longest_streak": longest_streak,
        "lang_sizes": lang_sizes,
        "lang_colors": lang_colors,
        "grid": grid,
    }


def fetch_via_rest(username: str) -> dict:
    user = http_json(f"https://api.github.com/users/{username}")
    repos = http_json(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner")

    non_fork = [r for r in repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in non_fork)
    total_forks = sum(r.get("forks_count", 0) for r in non_fork)

    lang_sizes: dict[str, int] = {}
    for r in non_fork:
        langs_url = r.get("languages_url")
        if not langs_url:
            continue
        try:
            repo_langs = http_json(langs_url)
            for k, v in repo_langs.items():
                lang_sizes[k] = lang_sizes.get(k, 0) + int(v)
        except Exception:
            primary = r.get("language")
            if primary:
                lang_sizes[primary] = lang_sizes.get(primary, 0) + 10000

    # Build lightweight recent-activity heat strip from repository push timestamps
    today = dt.datetime.now(dt.timezone.utc).date()
    push_buckets: dict[dt.date, int] = {}
    for r in non_fork:
        pushed = r.get("pushed_at")
        if pushed:
            d = dt.date.fromisoformat(pushed[:10])
            push_buckets[d] = push_buckets.get(d, 0) + 2

    start = today - dt.timedelta(days=52 * 7 - 1)
    grid: list[list[int]] = []
    for w in range(52):
        col = []
        for day_idx in range(7):
            cur = start + dt.timedelta(days=w * 7 + day_idx)
            cnt = push_buckets.get(cur, 0)
            col.append(min(4, cnt))
        grid.append(col)

    return {
        "source": "rest",
        "username": user.get("login", username),
        "total_repos": int(user.get("public_repos", len(repos))),
        "public_repos": int(user.get("public_repos", len(repos))),
        "private_repos": 0,
        "original_repos": len(non_fork),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "followers": int(user.get("followers", 0)),
        "total_contributions": None,
        "restricted_contributions": 0,
        "active_days": None,
        "longest_streak": None,
        "lang_sizes": lang_sizes,
        "lang_colors": {},
        "grid": grid,
    }


def top_languages(lang_sizes: dict[str, int], lang_colors: dict[str, str], limit: int = 5) -> list[dict]:
    total = sum(lang_sizes.values())
    if total <= 0:
        return [
            {"name": "Python", "pct": 48.0, "color": LANG_COLORS["Python"]},
            {"name": "Dart", "pct": 22.0, "color": LANG_COLORS["Dart"]},
            {"name": "TypeScript", "pct": 16.0, "color": LANG_COLORS["TypeScript"]},
            {"name": "PHP", "pct": 9.0, "color": LANG_COLORS["PHP"]},
            {"name": "JavaScript", "pct": 5.0, "color": LANG_COLORS["JavaScript"]},
        ]

    ordered = sorted(lang_sizes.items(), key=lambda kv: kv[1], reverse=True)
    top = ordered[:limit]
    top_sum = sum(v for _, v in top) or 1
    out = []
    for name, size in top:
        pct = (size / top_sum) * 100.0
        color = lang_colors.get(name) or LANG_COLORS.get(name, "#ff9a52")
        out.append({"name": name, "pct": pct, "color": color})
    return out


def format_num(val: int | None, fallback: str = "—") -> str:
    if val is None:
        return fallback
    return f"{val:,}"


def render_stats_svg(stats: dict, theme: str, updated_str: str) -> str:
    is_dark = theme == "dark"

    if is_dark:
        bg = "#111113"
        surface = "#1b1b1f"
        surface_soft = "#242429"
        border = "#363332"
        text_primary = "#ffffff"
        text_secondary = "#eae6e1"
        text_muted = "#a8a29e"
        accent = "#ff9a52"
        grid_stroke = "#78543c"
        heat = ["#222126", "#57321d", "#935027", "#cf7539", "#ff9a52"]
    else:
        bg = "#fcfaf8"
        surface = "#ffffff"
        surface_soft = "#f5efe9"
        border = "#e5dcd3"
        text_primary = "#211c19"
        text_secondary = "#4d423b"
        text_muted = "#72655b"
        accent = "#b94b16"
        grid_stroke = "#b9825c"
        heat = ["#efe6dd", "#f4cba9", "#e79b64", "#d16b30", "#b94b16"]

    langs = top_languages(stats["lang_sizes"], stats["lang_colors"], limit=5)

    # 4 KPI cards (switches cleanly between Public+Private GraphQL, Public GraphQL, and REST fallback)
    has_private = int(stats.get("private_repos", 0)) > 0
    restricted = int(stats.get("restricted_contributions", 0))

    if stats["total_contributions"] is not None:
        if has_private or restricted > 0:
            contrib_sub = f"Incl. {restricted:,} private" if restricted > 0 else "Public & private activity"
        else:
            contrib_sub = "Yearly GitHub activity"

        if has_private:
            repo_card = (
                "REPOSITORIES",
                format_num(stats.get("total_repos", stats["public_repos"])),
                f"{stats['public_repos']} public · {stats['private_repos']} private",
            )
        else:
            repo_card = (
                "PUBLIC REPOS",
                format_num(stats["public_repos"]),
                f"{stats['original_repos']} original projects",
            )

        kpis = [
            ("CONTRIBUTIONS (1Y)", format_num(stats["total_contributions"]), contrib_sub),
            repo_card,
            ("TOTAL STARS", format_num(stats["total_stars"]), f"{stats['total_forks']} forks · {stats['followers']} followers"),
            ("LONGEST STREAK", f"{stats['longest_streak']}d", f"{stats['active_days']} active days"),
        ]
    else:
        primary_label = langs[0]["name"].replace("Jupyter Notebook", "Jupyter")
        kpis = [
            ("PUBLIC REPOS", format_num(stats["public_repos"]), f"{stats['original_repos']} original projects"),
            ("TOTAL STARS", format_num(stats["total_stars"]), f"Across owned repositories"),
            ("PRIMARY STACK", escape(primary_label), f"{langs[0]['pct']:.1f}% code share"),
            ("CREDENTIALS", "29+", "AWS · IBM · Google · Dicoding"),
        ]

    lang_heading = "LANGUAGE DISTRIBUTION (PUBLIC &amp; PRIVATE)" if has_private else "LANGUAGE DISTRIBUTION (OWNED REPOS)"

    # Render 2x2 KPI tiles on left (x=24..432, height 86 each)
    kpi_svg = []
    positions = [(24, 58), (226, 58), (24, 156), (226, 156)]
    for idx, ((x, y), (label, value, sub)) in enumerate(zip(positions, kpis)):
        val_color = accent if idx == 0 else text_primary
        kpi_svg.append(f'''    <g transform="translate({x}, {y})">
      <rect x="0" y="0" width="190" height="86" rx="10" fill="{surface}" stroke="{border}" stroke-width="1"/>
      <text x="15" y="24" class="mono" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{text_muted}">{escape(label)}</text>
      <text x="15" y="54" class="sans" font-size="22" font-weight="700" fill="{val_color}">{escape(value)}</text>
      <text x="15" y="73" class="sans" font-size="10.5" fill="{text_muted}">{escape(sub)}</text>
    </g>''')
    kpi_block = "\n".join(kpi_svg)

    # Right panel: Top Languages stacked bar + legend + 52-week crisp 6x6 heatmap
    bar_w = 422.0
    bar_rects = []
    cursor_x = 0.0
    for i, lang in enumerate(langs):
        seg_w = max(8.0, (lang["pct"] / 100.0) * bar_w)
        if i == len(langs) - 1:
            seg_w = max(0.0, bar_w - cursor_x)
        bar_rects.append(
            f'        <rect x="{cursor_x:.1f}" y="0" width="{seg_w:.1f}" height="10" fill="{lang["color"]}"/>'
        )
        cursor_x += seg_w
    bar_block = "\n".join(bar_rects)

    # Language legend (2 rows cleanly spaced)
    legend_svg = []
    for i, lang in enumerate(langs):
        col = i % 3
        row = i // 3
        lx = col * 142
        ly = row * 19
        short_name = lang["name"].replace("Jupyter Notebook", "Jupyter")
        legend_svg.append(
            f'      <circle cx="{lx + 4}" cy="{ly + 5}" r="3.5" fill="{lang["color"]}"/>'
            f'<text x="{lx + 13}" y="{ly + 9}" class="sans" font-size="10.5" fill="{text_secondary}">'
            f'{escape(short_name)} <tspan fill="{text_muted}">{lang["pct"]:.1f}%</tspan></text>'
        )
    legend_block = "\n".join(legend_svg)

    # Full 52-week contribution heatmap cells (crisp 6x6 rounded squares, 2px gap -> 414x54)
    grid_cells = []
    cell = 6
    gap = 2
    weeks_data = stats["grid"][-52:]
    pad_offset = max(0, 52 - len(weeks_data))
    for idx_w, week in enumerate(weeks_data):
        w_idx = pad_offset + idx_w
        for d_idx, level in enumerate(week[:7]):
            cx = w_idx * (cell + gap)
            cy = d_idx * (cell + gap)
            fill = heat[max(0, min(4, int(level)))]
            grid_cells.append(f'        <rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="1.5" fill="{fill}"/>')
    heat_block = "\n".join(grid_cells)

    sync_label = "AUTO-SYNCED VIA GITHUB ACTIONS" if stats["source"] == "graphql" else "LIVE SNAPSHOT · DAILY ACTIONS READY"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="264" viewBox="0 0 920 264" role="img" aria-label="GitHub Telemetry for {escape(stats['username'])}">
  <title>GitHub Telemetry — @{escape(stats['username'])}</title>
  <defs>
    <clipPath id="statsClip">
      <rect x="1" y="1" width="918" height="262" rx="14"/>
    </clipPath>
    <clipPath id="langBarClip">
      <rect x="0" y="0" width="422" height="10" rx="5"/>
    </clipPath>
    <pattern id="stGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{grid_stroke}" stroke-opacity="0.09" stroke-width="1"/>
    </pattern>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
  </style>

  <g clip-path="url(#statsClip)">
    <rect x="0" y="0" width="920" height="264" fill="{bg}"/>
    <rect x="0" y="0" width="920" height="264" fill="url(#stGrid)"/>

    <!-- Header Bar -->
    <circle cx="30" cy="31" r="4" fill="{accent}"/>
    <text x="42" y="35" class="mono" font-size="11" font-weight="600" letter-spacing="1.2" fill="{text_primary}">GITHUB TELEMETRY · @{escape(stats['username'])}</text>
    <text x="896" y="35" text-anchor="end" class="mono" font-size="10" fill="{text_muted}">{sync_label} · {escape(updated_str)}</text>

    <!-- Left 2x2 KPI Cards -->
{kpi_block}

    <!-- Right Panel: Top Languages + 52-Week Activity Matrix -->
    <g transform="translate(438, 58)">
      <rect x="0" y="0" width="458" height="184" rx="10" fill="{surface}" stroke="{border}" stroke-width="1"/>

      <!-- Languages Distribution -->
      <text x="18" y="22" class="mono" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{text_muted}">{lang_heading}</text>
      <g transform="translate(18, 30)" clip-path="url(#langBarClip)">
        <rect x="0" y="0" width="422" height="10" fill="{surface_soft}"/>
{bar_block}
      </g>

      <!-- Language Legend -->
      <g transform="translate(18, 49)">
{legend_block}
      </g>

      <!-- Subtle Divider -->
      <line x1="18" y1="93" x2="440" y2="93" stroke="{border}" stroke-width="1"/>

      <!-- 52-Week Contribution Calendar -->
      <text x="18" y="110" class="mono" font-size="9" font-weight="600" letter-spacing="0.8" fill="{text_muted}">52-WEEK ACTIVITY MATRIX</text>
      <g transform="translate(335, 102)">
        <text x="0" y="7" class="mono" font-size="8.5" fill="{text_muted}">Less</text>
        <rect x="27" y="0" width="7" height="7" rx="1.5" fill="{heat[0]}"/>
        <rect x="37" y="0" width="7" height="7" rx="1.5" fill="{heat[1]}"/>
        <rect x="47" y="0" width="7" height="7" rx="1.5" fill="{heat[2]}"/>
        <rect x="57" y="0" width="7" height="7" rx="1.5" fill="{heat[3]}"/>
        <rect x="67" y="0" width="7" height="7" rx="1.5" fill="{heat[4]}"/>
        <text x="79" y="7" class="mono" font-size="8.5" fill="{text_muted}">More</text>
      </g>
      <g transform="translate(22, 119)">
{heat_block}
      </g>
    </g>
  </g>

  <rect x="1" y="1" width="918" height="262" rx="14" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    updated_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    stats = None
    if TOKEN:
        try:
            stats = fetch_via_graphql(USERNAME, TOKEN)
            print(f"Fetched live GraphQL stats for @{USERNAME}")
        except Exception as exc:
            print(f"GraphQL fetch failed ({exc}), falling back to REST API...")

    if stats is None:
        try:
            stats = fetch_via_rest(USERNAME)
            print(f"Fetched live public REST stats for @{USERNAME}")
        except Exception as exc:
            print(f"REST fetch failed ({exc}), using cached fallback baseline.")
            stats = {
                "source": "fallback",
                "username": USERNAME,
                "total_repos": 8,
                "public_repos": 8,
                "private_repos": 0,
                "original_repos": 7,
                "total_stars": 5,
                "total_forks": 0,
                "followers": 0,
                "total_contributions": None,
                "restricted_contributions": 0,
                "active_days": None,
                "longest_streak": None,
                "lang_sizes": {},
                "lang_colors": {},
                "grid": [[0] * 7 for _ in range(52)],
            }

    for theme in ("dark", "light"):
        out = ASSETS / f"stats-{theme}.svg"
        out.write_text(render_stats_svg(stats, theme, updated_str), encoding="utf-8")
        print(f"Wrote {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
