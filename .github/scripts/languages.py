"""Build assets/languages.svg: share of code (by bytes) per language across all public repos.

Run by .github/workflows/languages.yml. Needs GITHUB_TOKEN and USERNAME in the environment.
"""
import datetime
import json
import os
import sys
import urllib.request
from html import escape

USERNAME = os.environ.get("USERNAME", "Adityaachaudhary")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.environ.get("OUT", "assets/languages.svg")
TOP_N = 8
# Notebook files are mostly saved output, so their byte counts would swamp real code.
EXCLUDE = {s.strip() for s in os.environ.get("EXCLUDE", "Jupyter Notebook").split(",") if s.strip()}

COLORS = {
    "TypeScript": "#3178C6", "JavaScript": "#F1E05A", "Python": "#3572A5", "Java": "#B07219",
    "HTML": "#E34C26", "CSS": "#663399", "SCSS": "#C6538C", "Shell": "#89E051", "C": "#555555",
    "C++": "#F34B7D", "C#": "#178600", "Go": "#00ADD8", "Rust": "#DEA584", "PLpgSQL": "#336790",
    "Solidity": "#AA6746", "Blade": "#F7523F", "PHP": "#4F5D95", "Dockerfile": "#384D54",
    "Vue": "#41B883", "Svelte": "#FF3E00", "Kotlin": "#A97BFF", "Dart": "#00B4AB",
    "Batchfile": "#C1F12E", "MDX": "#FCB32C", "Astro": "#FF5A03",
}
FALLBACK = ["#00D9FF", "#A371F7", "#4C8DFF", "#3FB950", "#F778BA", "#D29922"]


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-languages"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def collect():
    totals, repos, page = {}, 0, 1
    while True:
        batch = get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&page={page}")
        if not batch:
            break
        for repo in batch:
            if repo.get("fork"):
                continue
            langs = get(repo["languages_url"])
            if langs:
                repos += 1
            for lang, size in langs.items():
                if lang not in EXCLUDE:
                    totals[lang] = totals.get(lang, 0) + size
        page += 1
    return totals, repos


def render(totals, repos):
    total = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    top, rest = ranked[:TOP_N], ranked[TOP_N:]
    items = [(name, size / total * 100) for name, size in top]
    other = sum(size for _, size in rest) / total * 100
    if other >= 0.05:
        items.append(("Other", other))

    fallback = iter(FALLBACK)
    colors = {n: COLORS.get(n) or (next(fallback, "#8B949E") if n != "Other" else "#8B949E") for n, _ in items}

    W, bar_x, bar_w, bar_y = 820, 32, 756, 92
    rows = (len(items) + 1) // 2
    H = 140 + rows * 30 + 24

    segs, x = [], bar_x
    for i, (name, pct) in enumerate(items):
        w = bar_w * pct / 100
        segs.append(f'<rect class="seg" style="animation-delay:{i*0.08:.2f}s" x="{x:.2f}" y="{bar_y}" width="{max(w, 0):.2f}" height="14" fill="{colors[name]}"/>')
        x += w

    legend = []
    for i, (name, pct) in enumerate(items):
        col, row = i % 2, i // 2
        lx, ly = 32 + col * 392, 148 + row * 30
        legend.append(
            f'<g class="leg" style="animation-delay:{0.3 + i*0.06:.2f}s">'
            f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{colors[name]}"/>'
            f'<text x="{lx + 20}" y="{ly}" class="name">{escape(name)}</text>'
            f'<text x="{lx + 360}" y="{ly}" class="pct" text-anchor="end">{pct:.1f}%</text></g>'
        )

    today = datetime.date.today().strftime("%d %b %Y")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">Languages across {repos} public repositories</title>
  <style>
    .title {{ font: 700 20px 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif; fill: #FFFFFF; }}
    .sub {{ font: 400 13px 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif; fill: #8B949E; }}
    .name {{ font: 500 15px 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif; fill: #C9D1D9; }}
    .pct {{ font: 600 14px 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace; fill: #00D9FF; }}
    .seg {{ transform-box: fill-box; transform-origin: left; animation: grow .7s ease-out both; }}
    .leg {{ animation: fade .5s ease-out both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    @keyframes fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .seg, .leg {{ animation: none; }} }}
  </style>
  <defs><clipPath id="bar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="14" rx="7"/></clipPath></defs>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>
  <text x="32" y="46" class="title">Languages across my repositories</text>
  <text x="32" y="70" class="sub">Share of code by size · {repos} public repos · updated {today}</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="14" rx="7" fill="#21262D"/>
  <g clip-path="url(#bar)">{"".join(segs)}</g>
  {"".join(legend)}
</svg>
'''


def main():
    if len(sys.argv) > 1:  # local preview: python languages.py sample.json
        totals, repos = json.load(open(sys.argv[1])), 40
    else:
        totals, repos = collect()
    if not totals:
        sys.exit("No language data found; leaving the existing card untouched.")
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(totals, repos))
    print(f"Wrote {OUT}: {len(totals)} languages across {repos} repos")


if __name__ == "__main__":
    main()
