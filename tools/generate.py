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

# Atom One Dark / One Light palettes
THEMES = {
    "dark": {
        "bg": "#282c34",
        "titlebar": "#21252b",
        "border": "#181a1f",
        "line": "#2c313c",
        "fg": "#abb2bf",
        "comment": "#5c6370",
        "red": "#e06c75",
        "green": "#98c379",
        "yellow": "#e5c07b",
        "blue": "#61afef",
        "magenta": "#c678dd",
        "cyan": "#56b6c2",
        "orange": "#d19a66",
        "wall": "#3e4451",
    },
    "light": {
        "bg": "#fafafa",
        "titlebar": "#eaeaeb",
        "border": "#dbdbdc",
        "line": "#f0f0f1",
        "fg": "#383a42",
        "comment": "#a0a1a7",
        "red": "#e45649",
        "green": "#50a14f",
        "yellow": "#c18401",
        "blue": "#4078f2",
        "magenta": "#a626a4",
        "cyan": "#0184bc",
        "orange": "#986801",
        "wall": "#d9d9dc",
    },
}

DOTS = ("#ff5f56", "#ffbd2e", "#27c93f")
LANG_COLORS = {"Go": "#00ADD8", "JavaScript": "#f1e05a", "TypeScript": "#3178c6"}


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def fmt(x):
    return ("%.3f" % x).rstrip("0").rstrip(".")


def tspans(segs, t):
    out = []
    for seg in segs:
        text, color = seg[0], seg[1]
        bold = len(seg) > 2 and seg[2]
        extra = ' font-weight="bold"' if bold else ""
        out.append(f'<tspan fill="{t[color]}"{extra}>{escape(text)}</tspan>')
    return "".join(out)


def window(t, W, H, bar, rx=12):
    """Rounded window with a macOS-style title bar. Returns (defs, shapes)."""
    defs = f'<clipPath id="win"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="{rx}"/></clipPath>'
    dots = "".join(
        f'<circle cx="{20 + i * 20}" cy="{bar / 2}" r="6" fill="{c}"/>' for i, c in enumerate(DOTS)
    )
    shapes = (
        f'<g clip-path="url(#win)">'
        f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>'
        f'<rect width="{W}" height="{bar}" fill="{t["titlebar"]}"/>'
        f'<rect y="{bar - 1}" width="{W}" height="1" fill="{t["border"]}"/>'
        f"{dots}</g>"
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="{rx}" fill="none" stroke="{t["border"]}" stroke-width="1"/>'
    )
    return defs, shapes


# --------------------------------------------------------------------------
# Header
# --------------------------------------------------------------------------

# each line: (segments, kind). kind: n normal, a active (highlighted), r ready (cursor)
HEADER_LINES = [
    ([("YUSEF-OS", "magenta", True), (" v2002.26", "orange"), ("   ", "fg"), ("(c) 2002-2026", "comment")], "n"),
    ([("$ ", "green"), ("boot", "blue"), (" --profile", "cyan"), (" yuseferi", "yellow")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   lang/", "comment"), ("pascal", "blue")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   lang/", "comment"), ("c-cpp", "blue")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   lang/", "comment"), ("php", "blue")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   lang/", "comment"), ("java", "blue")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   lang/", "comment"), ("python", "blue"),
      (" ............ ", "comment"), ("classic AI, ML", "yellow")], "n"),
    ([("[", "comment"), ("ACTIVE", "green", True), ("]", "comment"), (" lang/", "comment"), ("go", "blue", True),
      (" ................ ", "comment"), ("primary", "yellow", True)], "a"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   degree/", "comment"), ("msc-software-engineering", "blue"),
      (" ..... ", "comment"), ("2007", "orange")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   degree/", "comment"), ("msc-artificial-intelligence", "blue"),
      (" ... ", "comment"), ("2014", "orange")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   ", "fg"), ("llm-tooling", "blue"),
      (" ............ ", "comment"), ("online", "green")], "n"),
    ([("[ ", "comment"), ("OK", "green", True), (" ]", "comment"), ("   ", "fg"), ("agentic-ops", "blue"),
      (" ........... ", "comment"), ("agent orchestrator", "yellow")], "n"),
    ([("> ", "cyan"), ("ready", "green", True)], "r"),
]


def header(theme_name):
    t = THEMES[theme_name]
    bar = 38
    cw, fs, lh = 8.4, 14, 24
    x0, y0 = 28, bar + 36
    W = 900
    H = y0 + (len(HEADER_LINES) - 1) * lh + 26
    start, per_line = 0.5, 0.5

    css = [
        f"text{{font-family:{FONT};font-size:{fs}px;white-space:pre}}",
        "@keyframes reveal{from{transform:translateX(0)}to{transform:translateX(100%)}}",
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}",
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}",
        ".cur{animation:blink 1s steps(1) infinite}",
        ".dot{animation:pulse 1.4s ease-in-out infinite}",
        "@media (prefers-reduced-motion:reduce){.cover,.cur,.dot{animation:none!important}.cover{display:none}.cur,.dot{opacity:1}}",
    ]

    defs, shapes = window(t, W, H, bar)
    title = "yuseferi — zsh — 100×%d" % len(HEADER_LINES)
    title_el = (
        f'<text x="{W / 2}" y="{bar / 2 + 5}" text-anchor="middle" fill="{t["comment"]}" '
        f'style="font-size:13px">{escape(title)}</text>'
    )

    body, covers = [], []
    n = len(HEADER_LINES)
    for i, (segs, kind) in enumerate(HEADER_LINES):
        y = y0 + i * lh
        text = "".join(sg[0] for sg in segs)
        tl = len(text) * cw
        delay = start + i * per_line
        dur = max(0.25, min(0.5, len(text) * 0.014))
        line_bg = t["line"] if kind == "a" else t["bg"]
        if kind == "a":
            body.append(f'<rect x="0" y="{y - fs - 2}" width="{W}" height="{lh}" fill="{t["line"]}"/>')
        body.append(
            f'<text x="{x0}" y="{y}" textLength="{fmt(tl)}" lengthAdjust="spacing">{tspans(segs, t)}</text>'
        )
        covers.append(
            f'<rect class="cover" x="{x0 - 2}" y="{y - fs - 1}" width="{fmt(tl + 6)}" height="{lh - 2}" fill="{line_bg}" '
            f'style="animation:reveal {fmt(dur)}s steps({len(text)},end) {fmt(delay)}s forwards"/>'
        )
        if kind == "a":
            body.append(
                f'<circle class="dot" cx="{fmt(x0 + tl + 16)}" cy="{y - 4}" r="4" fill="{t["green"]}" opacity="0" '
                f'style="animation-delay:{fmt(delay + dur)}s"/>'
            )
        if kind == "r":
            body.append(
                f'<rect class="cur" x="{fmt(x0 + tl + 4)}" y="{y - 13}" width="9" height="16" fill="{t["blue"]}" opacity="0" '
                f'style="animation-delay:{fmt(delay + dur)}s"/>'
            )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal boot sequence: Yusef Mohamadi, Senior Software Engineer and Solution Architect. Languages loaded: Pascal, C/C++, PHP, Java, Python, Go (primary). M.Sc. in Software Engineering 2007. M.Sc. in Artificial Intelligence 2014. LLM tooling online. AgenticOps: AI agent orchestrator.">
<defs><style>{"".join(css)}</style>{defs}</defs>
{shapes}
{title_el}
<g>{"".join(body)}</g>
<g clip-path="url(#win)">{"".join(covers)}</g>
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
    parts.append(f'<g fill="{t["wall"]}">')
    for (c, r) in sorted(walls):
        parts.append(f'<rect x="{c * CELL + 1}" y="{r * CELL + 1}" width="{CELL - 2}" height="{CELL - 2}"/>')
    parts.append("</g>")
    # visited
    parts.append(f'<g class="vis" fill="{t["blue"]}">')
    for b in sorted(visit_buckets):
        for (c, r) in visit_buckets[b]:
            parts.append(
                f'<rect x="{c * CELL + 1}" y="{r * CELL + 1}" width="{CELL - 2}" height="{CELL - 2}" opacity="0" '
                f'style="animation:v{b} {fmt(CYCLE)}s linear infinite"/>'
            )
    parts.append("</g>")
    # path
    parts.append(f'<g class="pth" fill="{t["green"]}">')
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
        f'<circle class="m" cx="{sx}" cy="{sy}" r="4" fill="none" stroke="{t["yellow"]}" stroke-width="1.5"/>'
        f'<circle class="m" cx="{gx}" cy="{gy}" r="4" fill="{t["red"]}"/>'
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
    ("opencode-model-orchestrator", "JavaScript",
     "Route OpenCode V2 subagents to different models, guard tool calls and track estimated savings."),
    ("token-defrag", "Go",
     "Send less repeated context from Claude Code and OpenCode. Live rewriting is opt-in. No telemetry."),
    ("drawchi", "Go",
     "Local-first Excalidraw workspace with version history, offline mode and GitHub or Google Drive sync."),
    ("ruhzeit", "Go",
     "Formerly Pausa: private break reminders, with meeting detection on macOS and Windows/Linux lite builds."),
    ("zax", "Go",
     "Context-aware logging for Go. Carry Uber Zap fields across the whole request lifecycle via context.Context."),
    ("envyaml", "Go",
     "YAML configuration loader with environment-variable placeholders, so secrets stay out of your config files."),
    ("scheduler", "Go",
     "Distributed job scheduler with delayed tasks, retries and lease-based recovery."),
]


def card(theme_name, name, lang, desc):
    t = THEMES[theme_name]
    W, H, bar = 440, 176, 32
    cw = 7.8  # font-size 13
    lines = textwrap.wrap(desc, 50)[:4]
    css = (
        f"text{{font-family:{FONT};font-size:13px;white-space:pre}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".cur{animation:blink 1s steps(1) infinite}"
        "@media (prefers-reduced-motion:reduce){.cur{animation:none}}"
    )
    defs, shapes = window(t, W, H, bar, rx=10)
    # smaller dots for the card title bar
    shapes = shapes.replace('r="6"', 'r="4.5"').replace(
        'cx="20"', 'cx="16"').replace('cx="40"', 'cx="31"').replace('cx="60"', 'cx="46"')
    lc = LANG_COLORS.get(lang, t["cyan"])
    out = [
        f'<text x="64" y="21" textLength="{fmt((len(name) + 2) * cw)}" lengthAdjust="spacing">'
        f'{tspans([("~/", "comment"), (name, "blue", True)], t)}</text>',
        f'<circle cx="{W - 16 - len(lang) * cw - 12}" cy="16" r="4" fill="{lc}"/>',
        f'<text x="{W - 16 - len(lang) * cw}" y="21" fill="{t["fg"]}" textLength="{fmt(len(lang) * cw)}" lengthAdjust="spacing">{escape(lang)}</text>',
        f'<text x="16" y="{bar + 26}" textLength="{fmt(len("$ describe") * cw)}" lengthAdjust="spacing">'
        f'{tspans([("$ ", "green"), ("describe", "blue")], t)}</text>',
    ]
    y = bar + 50
    for ln in lines:
        out.append(
            f'<text x="16" y="{y}" fill="{t["fg"]}" textLength="{fmt(len(ln) * cw)}" lengthAdjust="spacing">{escape(ln)}</text>'
        )
        y += 20
    foot = "-rw-r--r--  yuseferi  public"
    out.append(
        f'<text x="16" y="{H - 14}" fill="{t["comment"]}" textLength="{fmt(len(foot) * cw)}" lengthAdjust="spacing">{foot}</text>'
    )
    out.append(f'<rect class="cur" x="{fmt(16 + len(foot) * cw + 8)}" y="{H - 25}" width="8" height="13" fill="{t["blue"]}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(name)} ({escape(lang)}): {escape(desc)}">
<defs><style>{css}</style>{defs}</defs>
{shapes}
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
