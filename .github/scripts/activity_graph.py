"""Render a dark contribution activity graph (SVG) from GitHub's contribution calendar.

Usage: python activity_graph.py calendar.json out.svg [days]
calendar.json is the raw `gh api graphql` response for
user { contributionsCollection { contributionCalendar { weeks { contributionDays { date contributionCount }}}}}
"""
import json
import sys
from datetime import date

BG, LINE, AREA, POINT, TEXT, GRID = "#080C14", "#00E5FF", "#00E5FF", "#FF6B35", "#E6F1FB", "#1C2433"
W, H = 1000, 320
L, R, T, B = 60, 25, 55, 50


def load_days(path):
    data = json.load(open(path))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    days.sort()
    return days


def render(days, title):
    n = len(days)
    counts = [c for _, c in days]
    top = max(max(counts), 4)
    step = max(1, -(-top // 4))  # ceil(top / 4)
    top = step * 4
    pw, ph = W - L - R, H - T - B

    def x(i):
        return L + (pw * i / (n - 1) if n > 1 else pw / 2)

    def y(c):
        return T + ph - ph * c / top

    pts = [(x(i), y(c)) for i, c in enumerate(counts)]
    line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area = f"M{pts[0][0]:.1f},{T + ph} L" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + f" L{pts[-1][0]:.1f},{T + ph} Z"

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Ubuntu, sans-serif">',
        '<defs><linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{AREA}" stop-opacity="0.35"/><stop offset="100%" stop-color="{AREA}" stop-opacity="0"/>'
        "</linearGradient></defs>",
        f'<rect width="{W}" height="{H}" rx="10" fill="{BG}"/>',
        f'<text x="{W / 2}" y="32" text-anchor="middle" fill="{LINE}" font-size="18" font-weight="600">{title}</text>',
    ]
    for k in range(5):
        v = step * k
        gy = y(v)
        out.append(f'<line x1="{L}" y1="{gy:.1f}" x2="{W - R}" y2="{gy:.1f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{L - 10}" y="{gy + 4:.1f}" text-anchor="end" fill="{TEXT}" font-size="11" opacity="0.7">{v}</text>')
    label_every = max(1, n // 10)
    for i, (d, _) in enumerate(days):
        if i % label_every == 0 or i == n - 1:
            dd = date.fromisoformat(d)
            out.append(f'<text x="{x(i):.1f}" y="{H - B + 20}" text-anchor="middle" fill="{TEXT}" font-size="11" opacity="0.7">{dd.strftime("%b %d")}</text>')
    out.append(f'<path d="{area}" fill="url(#fill)"/>')
    out.append(f'<polyline points="{line}" fill="none" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>')
    for (px, py), (d, c) in zip(pts, days):
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{POINT}"><title>{d}: {c} contributions</title></circle>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 31
    today = date.today().isoformat()
    days = [d for d in load_days(src) if d[0] <= today][-n:]
    total = sum(c for _, c in days)
    svg = render(days, f"Contribution activity · last {n} days · {total} contributions")
    with open(dst, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    main()
