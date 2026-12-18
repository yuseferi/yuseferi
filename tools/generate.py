#!/usr/bin/env python3
"""Generates the SVG assets (header, A* divider, project cards) for the profile README.

Run from the repository root:  python3 tools/generate.py
"""
import heapq
import os
import random
import textwrap
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
CARDS = os.path.join(ASSETS, "cards")

FONT = "'SF Mono','JetBrains Mono',Menlo,Consolas,'DejaVu Sans Mono','Liberation Mono',monospace"

THEMES = {
    "dark": {
        "bg": "#0c0a06",
        "bezel": "#2a2113",
        "fg": "#ffb000",
        "dim": "#a06d00",
        "faint": "#5a3d00",
        "hi": "#ffd37a",
        "glow": True,
        "scan": 0.22,
    },
    "light": {
        "bg": "#f4efdc",
        "bezel": "#cfc6a6",
        "fg": "#1d5c2b",
        "dim": "#5f8a68",
        "faint": "#a9bda9",
        "hi": "#0b3d18",
        "glow": False,
        "scan": 0.06,
    },
}


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def fmt(x):
    return ("%.3f" % x).rstrip("0").rstrip(".")


# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------

HEADER_LINES = [
    # (text, style) style: n normal, d dim, a active, h highlight
    ("YUSEF-OS v2002.26   (c) 2002-2026", "h"),
    ("$ boot --profile yuseferi", "n"),
    ("[ OK ]   lang/pascal-delphi", "d"),
    ("[ OK ]   lang/c-cpp", "d"),
    ("[ OK ]   lang/php", "d"),
    ("[ OK ]   lang/java", "d"),
    ("[ OK ]   lang/python ............ classic AI, ML", "n"),
    ("[ACTIVE] lang/go ................ primary", "a"),
    ("[ OK ]   degree/msc-software-engineering ..... 2007", "n"),
    ("[ OK ]   degree/msc-artificial-intelligence ... 2014", "n"),
    ("[ OK ]   llm-tooling ............ online", "n"),
    ("> ready", "h"),
]


def header(theme_name):
    t = THEMES[theme_name]
    W, H = 900, 384
    cw = 8.4  # character width at font-size 14
    fs = 14
    x0, y0, lh = 44, 62, 24
    start, per_line = 0.5, 0.55

    css = [
        f"text{{font-family:{FONT};font-size:{fs}px;white-space:pre}}",
        ".n{fill:%s}.d{fill:%s}.h{fill:%s;font-weight:bold}.a{fill:%s;font-weight:bold}"
        % (t["fg"], t["dim"], t["hi"], t["hi"]),
        "@keyframes reveal{from{transform:translateX(0)}to{transform:translateX(100%)}}",
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}",
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}",
        ".cur{animation:blink 1s steps(1) infinite}",
        ".dot{animation:pulse 1.4s ease-in-out infinite}",
        "@media (prefers-reduced-motion:reduce){.cover,.cur,.dot{animation:none!important}.cover{display:none}.cur,.dot{opacity:1}}",
    ]

    body = []
    covers = []
    n = len(HEADER_LINES)
    for i, (text, style) in enumerate(HEADER_LINES):
        y = y0 + i * lh
        tl = len(text) * cw
        delay = start + i * per_line
        dur = max(0.25, min(0.5, len(text) * 0.014))
        last = i == n - 1
        body.append(
            f'<text class="{style}" x="{x0}" y="{y}" textLength="{fmt(tl)}" lengthAdjust="spacing">{escape(text)}</text>'
        )
        # cover rect hides the text, then slides away in character steps
        cov_w = tl + 6
        covers.append(
            f'<rect class="cover" x="{x0 - 2}" y="{y - fs}" width="{fmt(cov_w)}" height="{lh - 2}" fill="{t["bg"]}" '
            f'style="animation:reveal {fmt(dur)}s steps({len(text)},end) {fmt(delay)}s forwards"/>'
        )
        if style == "a":
            # pulsing marker after the active line, hidden until the line is typed
            body.append(
                f'<circle class="dot" cx="{fmt(x0 + tl + 16)}" cy="{y - 4}" r="4" fill="{t["hi"]}" opacity="0" '
                f'style="animation-delay:{fmt(delay + dur)}s"/>'
            )
        if last:
            cx = x0 + tl + 4
            body.append(
                f'<rect class="cur" x="{fmt(cx)}" y="{y - 13}" width="9" height="16" fill="{t["hi"]}" opacity="0" '
                f'style="animation-delay:{fmt(delay + dur)}s"/>'
            )

    glow = ""
    glow_attr = ""
    if t["glow"]:
        glow = (
            '<filter id="glow" x="-5%" y="-5%" width="110%" height="110%">'
            '<feGaussianBlur stdDeviation="1.6" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        )
        glow_attr = ' filter="url(#glow)"'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal boot sequence: Yusef Mohamadi, Staff Software Engineer. Languages loaded: Pascal/Delphi, C/C++, PHP, Java, Python, Go (primary). M.Sc. in Software Engineering 2007. M.Sc. in Artificial Intelligence 2014. LLM tooling online.">
<defs>
<style>{"".join(css)}</style>
{glow}
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity="{t["scan"]}"/></pattern>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity="{0.45 if theme_name == "dark" else 0.12}"/></radialGradient>
<clipPath id="screen"><rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="22"/></clipPath>
</defs>
<rect width="{W}" height="{H}" rx="28" fill="{t["bezel"]}"/>
<g clip-path="url(#screen)">
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" fill="{t["bg"]}"/>
<g{glow_attr}>
{"".join(body)}
</g>
{"".join(covers)}
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" fill="url(#scan)"/>
<rect x="10" y="10" width="{W - 20}" height="{H - 20}" fill="url(#vig)"/>
</g>
</svg>
'''
    write(os.path.join(ASSETS, f"header-{theme_name}.svg"), svg)


# --------------------------------------------------------------------------
# A* divider
# --------------------------------------------------------------------------

COLS, ROWS, CELL = 90, 7, 10
CYCLE = 14.0
EXPAND_END = 6.0
PATH_START, PATH_END = 6.4, 8.6
HOLD_UNTIL = 12.2
FADE_END = 13.2
BUCKET = 0.1


def build_grid(seed):
    rng = random.Random(seed)
    walls = set()
    # vertical wall segments with a gap, so the path has to wiggle
    for c in range(12, COLS - 6, 13):
        gap = rng.randrange(ROWS)
        for r in range(ROWS):
            if abs(r - gap) > 0 and rng.random() < 0.85:
                walls.add((c, r))
    # a few scattered blocks
    for _ in range(25):
        walls.add((rng.randrange(6, COLS - 6), rng.randrange(ROWS)))
    start, goal = (1, ROWS // 2), (COLS - 2, ROWS // 2)
    walls.discard(start)
    walls.discard(goal)
    return walls, start, goal


def astar(walls, start, goal):
    def h(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    openq = [(h(start), 0, start)]
    came = {}
    g = {start: 0}
    closed = []
    seen = set()
    while openq:
        _, gc, cur = heapq.heappop(openq)
        if cur in seen:
            continue
        seen.add(cur)
        closed.append(cur)
        if cur == goal:
            path = [cur]
            while cur in came:
                cur = came[cur]
                path.append(cur)
            return closed, path[::-1]
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nb = (cur[0] + dx, cur[1] + dy)
            if not (0 <= nb[0] < COLS and 0 <= nb[1] < ROWS) or nb in walls:
                continue
            ng = gc + 1
            if ng < g.get(nb, 1 << 30):
                g[nb] = ng
                came[nb] = cur
                heapq.heappush(openq, (ng + h(nb), ng, nb))
    return closed, None


def find_grid():
    for seed in range(1, 200):
        walls, s, gl = build_grid(seed)
        closed, path = astar(walls, s, gl)
        if path and 60 < len(closed) < 330:
            return walls, s, gl, closed, path
    raise SystemExit("no suitable grid found")


def bucketize(t):
    return int(t / BUCKET)


def divider(theme_name, grid):
    t = THEMES[theme_name]
    walls, start, goal, closed, path = grid
    W, H = COLS * CELL, ROWS * CELL

    nclosed = len(closed)
    visit_buckets = {}
    cells_visit = []
    for i, (c, r) in enumerate(closed):
        tm = 0.2 + (EXPAND_END - 0.2) * i / max(1, nclosed - 1)
        b = bucketize(tm)
        visit_buckets.setdefault(b, []).append((c, r))
    path_buckets = {}
    npath = len(path)
    for i, (c, r) in enumerate(path):
        tm = PATH_START + (PATH_END - PATH_START) * i / max(1, npath - 1)
        b = bucketize(tm)
        path_buckets.setdefault(b, []).append((c, r))

    pc = lambda x: fmt(100.0 * x / CYCLE)
    css = []
    for b in sorted(visit_buckets):
        tm = b * BUCKET
        css.append(
            f"@keyframes v{b}{{0%,{pc(tm)}%{{opacity:0}}{pc(tm + 0.12)}%{{opacity:1}}{pc(tm + 0.7)}%,{pc(HOLD_UNTIL)}%{{opacity:.28}}{pc(FADE_END)}%,100%{{opacity:0}}}}"
        )
    for b in sorted(path_buckets):
        tm = b * BUCKET
        css.append(
            f"@keyframes p{b}{{0%,{pc(tm)}%{{opacity:0}}{pc(tm + 0.15)}%,{pc(HOLD_UNTIL)}%{{opacity:1}}{pc(FADE_END)}%,100%{{opacity:0}}}}"
        )
    css.append("@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.35}}")
    css.append(".m{animation:blink 1.2s steps(1) infinite}")
    css.append(
        "@media (prefers-reduced-motion:reduce){g.vis rect{animation:none!important;opacity:.28}g.pth rect{animation:none!important;opacity:1}.m{animation:none}}"
    )

    parts = []
    # walls
    parts.append(f'<g fill="{t["faint"]}">')
    for (c, r) in sorted(walls):
        parts.append(f'<rect x="{c * CELL + 1}" y="{r * CELL + 1}" width="{CELL - 2}" height="{CELL - 2}"/>')
    parts.append("</g>")
    # visited
    parts.append(f'<g class="vis" fill="{t["dim"]}">')
    for b in sorted(visit_buckets):
        for (c, r) in visit_buckets[b]:
            parts.append(
                f'<rect x="{c * CELL + 1}" y="{r * CELL + 1}" width="{CELL - 2}" height="{CELL - 2}" opacity="0" '
                f'style="animation:v{b} {fmt(CYCLE)}s linear infinite"/>'
            )
    parts.append("</g>")
    # path
    parts.append(f'<g class="pth" fill="{t["hi"]}">')
    for b in sorted(path_buckets):
        for (c, r) in path_buckets[b]:
            parts.append(
                f'<rect x="{c * CELL + 2}" y="{r * CELL + 2}" width="{CELL - 4}" height="{CELL - 4}" opacity="0" '
                f'style="animation:p{b} {fmt(CYCLE)}s linear infinite"/>'
            )
    parts.append("</g>")
    # start and goal markers
    sx, sy = start[0] * CELL + CELL / 2, start[1] * CELL + CELL / 2
    gx, gy = goal[0] * CELL + CELL / 2, goal[1] * CELL + CELL / 2
    parts.append(
        f'<circle class="m" cx="{sx}" cy="{sy}" r="4" fill="none" stroke="{t["fg"]}" stroke-width="1.5"/>'
        f'<circle class="m" cx="{gx}" cy="{gy}" r="4" fill="{t["fg"]}"/>'
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Animated A-star search expanding across a grid of obstacles and drawing the shortest path">
<style>{"".join(css)}</style>
{"".join(parts)}
</svg>
'''
    write(os.path.join(ASSETS, f"astar-{theme_name}.svg"), svg)


# --------------------------------------------------------------------------
# Project cards
# --------------------------------------------------------------------------

PROJECTS = [
    ("opencode-litellm", "TypeScript",
     "OpenCode CLI (v1 and v2) and Desktop plugin for LiteLLM proxy, with auto-detection and dynamic model discovery."),
    ("token-defrag", "Go",
     "Send less repeated context from Claude Code and OpenCode. Live rewriting is opt-in. No telemetry."),
    ("drawchi", "Go",
     "Every diagram, versioned. A local-first Excalidraw workspace with version history, conflict-safe sync and offline mode."),
    ("zax", "Go",
     "Context-aware logging for Go. Carry Uber Zap fields across the whole request lifecycle via context.Context."),
    ("envyaml", "Go",
     "YAML configuration loader with environment-variable placeholders, so secrets stay out of your config files."),
    ("pausa", "Go",
     "Break reminder app for macOS built with Go and Wails. Take mindful breaks, protect your health."),
]


def card(theme_name, name, lang, desc):
    t = THEMES[theme_name]
    W, H = 440, 176
    cw = 7.8  # font-size 13
    lines = textwrap.wrap(desc, 50)[:4]
    ytitle = 34
    css = (
        f"text{{font-family:{FONT};font-size:13px;white-space:pre}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".cur{animation:blink 1s steps(1) infinite}"
        "@media (prefers-reduced-motion:reduce){.cur{animation:none}}"
    )
    out = [
        f'<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{t["bg"]}" stroke="{t["faint"]}" stroke-width="1.5"/>',
        f'<rect x="0.75" y="0.75" width="{W - 1.5}" height="30" rx="10" fill="{t["bezel"]}"/>',
        f'<rect x="0.75" y="20" width="{W - 1.5}" height="11" fill="{t["bezel"]}"/>',
        f'<text x="16" y="21" fill="{t["hi"]}" font-weight="bold" textLength="{fmt((len(name) + 2) * cw)}" lengthAdjust="spacing">~/{escape(name)}</text>',
        f'<text x="{W - 16 - (len(lang) + 6) * cw}" y="21" fill="{t["dim"]}" textLength="{fmt((len(lang) + 6) * cw)}" lengthAdjust="spacing">lang: {escape(lang)}</text>',
        f'<text x="16" y="{ytitle + 22}" fill="{t["dim"]}" textLength="{fmt(len("$ describe") * cw)}" lengthAdjust="spacing">$ describe</text>',
    ]
    y = ytitle + 46
    for ln in lines:
        out.append(
            f'<text x="16" y="{y}" fill="{t["fg"]}" textLength="{fmt(len(ln) * cw)}" lengthAdjust="spacing">{escape(ln)}</text>'
        )
        y += 20
    foot = "-rw-r--r--  yuseferi  public"
    out.append(
        f'<text x="16" y="{H - 14}" fill="{t["dim"]}" textLength="{fmt(len(foot) * cw)}" lengthAdjust="spacing">{foot}</text>'
    )
    out.append(f'<rect class="cur" x="{fmt(16 + len(foot) * cw + 8)}" y="{H - 25}" width="8" height="13" fill="{t["hi"]}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(name)} ({escape(lang)}): {escape(desc)}">
<style>{css}</style>
{"".join(out)}
</svg>
'''
    write(os.path.join(CARDS, f"{name}-{theme_name}.svg"), svg)


def main():
    grid = find_grid()
    for theme in THEMES:
        header(theme)
        divider(theme, grid)
        for name, lang, desc in PROJECTS:
            card(theme, name, lang, desc)
    print("generated assets in", ASSETS)


if __name__ == "__main__":
    main()
