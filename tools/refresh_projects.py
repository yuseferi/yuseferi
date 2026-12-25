#!/usr/bin/env python3
"""Refresh selected projects from GitHub's public repository metadata.

Run with GITHUB_TOKEN for a higher API rate limit: python3 tools/refresh_projects.py
The IDs keep a curated selection stable across repository renames.
"""
import html
import json
import os
from pathlib import Path
import re
import sys
from urllib.request import Request, urlopen

import generate

ROOT = Path(generate.ROOT)
README = ROOT / "README.md"
OWNER = "yuseferi"
PROJECT_IDS = (
    1222383700,  # opencode-litellm
    1490380861,  # opencode-model-orchestrator
    1474977749,  # token-defrag
    1477148140,  # drawchi
    1146914984,  # ruhzeit (formerly pausa)
    651079785,   # zax
    859364089,   # envyaml
    1200877976,  # scheduler
)
START = "<!-- PROJECTS:START -->"
END = "<!-- PROJECTS:END -->"


def fetch_project(repo_id):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "yuseferi-profile-refresh"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    request = Request(f"https://api.github.com/repositories/{repo_id}", headers=headers)
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    name = data["name"]
    if (data["id"] != repo_id or data["private"] or data["owner"]["login"].lower() != OWNER.lower()
            or not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name in (".", "..")):
        raise ValueError(f"Repository {repo_id} is not a valid public {OWNER} project")
    # Normalize whitespace and exclude XML-invalid control characters.
    description = " ".join("".join(c for c in (data.get("description") or "")
                                   if c.isprintable() or c.isspace()).split())
    language = data.get("language") or "Project"
    return name, language, description or "No description provided."


def project_markup(projects):
    lines = []
    for name, _language, description in projects:
        name = html.escape(name, quote=True)
        label = html.escape(f"{name}: {description}", quote=True)
        lines.append(
            f'<a href="https://github.com/{OWNER}/{name}"><picture>'
            f'<source media="(prefers-color-scheme: dark)" srcset="assets/cards/{name}-dark.svg">'
            f'<img src="assets/cards/{name}-light.svg" alt="{label}" width="49%">'
            f'</picture></a>'
        )
    return "\n".join(lines)


def refresh():
    readme = README.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
        raise ValueError("Expected exactly one ordered pair of project markers")
    # Fetch and validate everything before changing files, so API errors preserve the profile.
    projects = [fetch_project(repo_id) for repo_id in PROJECT_IDS]
    markup = project_markup(projects)
    for name, language, description in projects:
        for theme in generate.THEMES:
            generate.card(theme, name, language, description)
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    README.write_text(before + START + "\n" + markup + "\n" + END + after, encoding="utf-8")
    print(f"Refreshed {len(projects)} projects")


if __name__ == "__main__":
    try:
        refresh()
    except Exception as exc:
        print(f"Project refresh failed: {exc}", file=sys.stderr)
        sys.exit(1)
