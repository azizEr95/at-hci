"""Find the template texts that still need to be replaced ("TODO:").

Every text in the Project Deliverables pages that a team must replace starts
with "TODO:", e.g. *(TODO: Paste URL here)*. This script, run by the docs
workflow after `gitbuilding build-html`:

1. Lists each TODO left in the Project Deliverables pages, as warnings in the Actions run and as a
   table in the run's summary (it never fails the build).
2. Highlights the TODO texts in the built site (_site/*.html), so they stand
   out when you read your published pages.

Before you submit, the list should be empty.

Run from the docs/ folder:  python scripts/check_todos.py
"""

import os
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent
SITE = DOCS / "_site"
MARK = "TODO:"
TEMPLATE_TITLE = "Project Name"
# The Project Deliverables pages (the Course Guide pages have no TODOs)
PAGES = [
    "concept-haptic-interaction.md",
    "electronics-software.md",
    "3d-modelling-assembly.md",
    "demo-results.md",
]

HIGHLIGHT_CSS = """
<style>
  em.todo {
    background: #fef9c3;
    color: #6b5a1e;
    font-style: italic;
    padding: 0 3px;
    border-radius: 3px;
    box-decoration-break: clone;
    -webkit-box-decoration-break: clone;
  }
</style>
"""


def find_todos():
    """Return (file, line number, text) for every TODO in the deliverable pages."""
    found = []
    for md in (DOCS / name for name in PAGES):
        if not md.is_file():
            continue
        for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"\(TODO:\s*([^)*|]{0,80})", line):
                found.append((md.name, n, m.group(1).strip()))
    # The project name and the team go in buildconf.yaml (Title, Authors)
    conf = DOCS / "buildconf.yaml"
    if conf.is_file():
        for n, line in enumerate(conf.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip() == "Title: " + TEMPLATE_TITLE:
                found.append((conf.name, n, "Set Title to your project name"))
            if "Student Team Name" in line:
                found.append((conf.name, n, "Replace Student Team Name with your team name (your names are optional)"))
    return found


def report(found):
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for name, n, text in found:
        if in_actions:
            print(f"::warning file=docs/{name},line={n},title=TODO left::{text}")
        else:
            print(f"docs/{name}:{n}: TODO: {text}")
    print(f"{len(found)} TODO text(s) left to replace in docs/.")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary:
        return
    with open(summary, "a", encoding="utf-8") as out:
        if not found:
            out.write("## Template texts: all replaced\n\nNo `TODO:` left in `docs/`.\n")
            return
        counts = {}
        for name, _, _ in found:
            counts[name] = counts.get(name, 0) + 1
        out.write(f"## Template texts left to replace: {len(found)}\n\n")
        out.write("Replace every *(TODO: …)* text with your own, and set your project name and team in `docs/buildconf.yaml`, before you submit.\n\n")
        out.write("| Page | TODOs left |\n| :--- | ---: |\n")
        for name, c in counts.items():
            out.write(f"| `docs/{name}` | {c} |\n")


def highlight_site():
    if not SITE.is_dir():
        return
    for page in SITE.glob("*.html"):
        html = page.read_text(encoding="utf-8")
        marked = html.replace(f"<em>({MARK}", f'<em class="todo">({MARK}')
        if marked != html:
            marked = marked.replace("</head>", HIGHLIGHT_CSS + "</head>", 1)
            page.write_text(marked, encoding="utf-8")


if __name__ == "__main__":
    report(find_todos())
    highlight_site()
