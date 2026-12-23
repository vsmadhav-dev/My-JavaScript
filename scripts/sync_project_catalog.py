#!/usr/bin/env python3
"""Keep the README and static project website in sync with root-level projects."""

import argparse
import html
import re
from pathlib import Path
from urllib.parse import quote


README_START = "<!-- PROJECT-CATALOG:AUTO:START -->"
README_END = "<!-- PROJECT-CATALOG:AUTO:END -->"
HTML_START = "<!-- PROJECT-CATALOG:AUTO:START -->"
HTML_END = "<!-- PROJECT-CATALOG:AUTO:END -->"


def project_title(filename):
    name = Path(filename).stem
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    name = re.sub(r"[_-]+", " ", name)
    return " ".join(word.capitalize() for word in name.split())


def html_pages(root):
    pages = {}
    for path in sorted(root.glob("*.html")):
        content = path.read_text(encoding="utf-8")
        for source in re.findall(r'<script\b[^>]*\bsrc=["\']([^"\']+)["\']', content, re.I):
            if source.startswith(("http://", "https://", "//")):
                continue
            source = Path(source.split("?", 1)[0]).name
            title_match = re.search(r"<title\b[^>]*>(.*?)</title>", content, re.I | re.S)
            title = html.unescape(re.sub(r"<[^>]+>", "", title_match.group(1))).strip() if title_match else ""
            pages.setdefault(source, (path.name, title or project_title(path.name)))
    return pages


def linked_files(markdown):
    return set(re.findall(r"\]\(([^)#]+)", markdown))


def existing_website_files(root, index):
    hrefs = set(re.findall(r'<a\b[^>]*\bhref=["\']([^"\']+)["\']', index, re.I))
    for page in tuple(hrefs):
        if not page.endswith(".html"):
            continue
        try:
            page_content = (root / page).read_text(encoding="utf-8")
        except OSError:
            continue
        hrefs.update(re.findall(r'<script\b[^>]*\bsrc=["\']([^"\']+)["\']', page_content, re.I))
    return {Path(path).name for path in hrefs if not path.startswith(("http://", "https://", "//"))}


def category_for(title, is_browser):
    if is_browser:
        return "browser"
    lowered = title.lower()
    if any(word in lowered for word in ("array", "sum", "chunk", "union", "sort", "truth", "element", "splice")):
        return "arrays"
    if any(word in lowered for word in ("text", "word", "string", "email", "name", "sentence", "url", "html", "letter")):
        return "text"
    if any(word in lowered for word in ("number", "math", "factorial", "lcm", "dna", "rsa", "pyramid", "password")):
        return "math"
    return "systems"


def auto_projects(root, readme, index):
    readme_files = linked_files(readme)
    website_files = existing_website_files(root, index)
    pages = html_pages(root)
    projects = []
    for source in sorted(root.glob("*.js"), key=lambda path: path.name.casefold()):
        if source.name == "script.js":
            continue
        if source.name in readme_files and source.name in website_files:
            continue
        title = project_title(source.name)
        page = pages.get(source.name)
        entry = page[0] if page else source.name
        if entry in website_files and source.name in website_files:
            continue
        if entry in readme_files and source.name in readme_files:
            continue
        description = (
            f"Open the browser-based {page[1]} application."
            if page
            else f"JavaScript project: {title}."
        )
        projects.append(
            {
                "title": page[1] if page else title,
                "source": source.name,
                "entry": entry,
                "description": description,
                "browser": bool(page),
            }
        )
    return projects


def replace_region(text, start, end, content):
    pattern = re.compile(
        r"(?m)^([ \t]*)" + re.escape(start) + r".*?^[ \t]*" + re.escape(end) + r"[ \t]*",
        re.S,
    )

    def replacement(match):
        indent = match.group(1)
        body = content.rstrip()
        if indent and body:
            body = "\n".join(f"{indent}{line}" if line else "" for line in body.splitlines())
        return f"{indent}{start}\n{body}\n{indent}{end}"

    updated, count = pattern.subn(replacement, text, count=1)
    if count != 1:
        raise ValueError(f"Expected exactly one generated region between {start} and {end}")
    return updated


def build_outputs(root):
    readme_path = root / "README.md"
    index_path = root / "index.html"
    readme = readme_path.read_text(encoding="utf-8")
    index = index_path.read_text(encoding="utf-8")
    readme_base = replace_region(readme, README_START, README_END, "")
    index_base = replace_region(index, HTML_START, HTML_END, "")
    projects = auto_projects(root, readme_base, index_base)
    cards = []
    base_card_count = len(re.findall(r'class="project-card\b', index_base))
    for number, project in enumerate(projects, start=base_card_count + 1):
        title = html.escape(project["title"], quote=True)
        entry = html.escape(project["entry"], quote=True)
        category = category_for(project["title"], project["browser"])
        action = "Open app" if project["browser"] else "View source"
        card = (
            f'<a class="project-card" data-category="{category}" data-name="{title}" '
            f'href="{entry}"><span class="card-number">{number:02}</span>'
            f'<span class="card-icon">JS</span><h3>{title}</h3>'
            f'<p>{html.escape(project["description"])}</p>'
            f'<span class="card-link">{action} <b>↗</b></span></a>'
        )
        cards.append(card)
    readme_rows = [
        "| Project | Entry point | Implementation | Function |",
        "| --- | --- | --- | --- |",
    ]
    for project in projects:
        title = project["title"].replace("|", r"\|")
        entry = quote(project["entry"], safe="/")
        source = quote(project["source"], safe="/")
        readme_rows.append(
            f"| {title} | [`{entry}`]({entry}) | [`{source}`]({source}) | {project['description']} |"
        )

    updated_readme = replace_region(readme, README_START, README_END, "\n".join(readme_rows))
    updated_index = replace_region(index, HTML_START, HTML_END, "\n".join(cards))
    total = len(re.findall(r'class="project-card\b', updated_index))
    updated_index, count = re.subn(
        r'(<span id="project-count">)\d+ projects(</span>)',
        rf"\g<1>{total} projects\g<2>",
        updated_index,
        count=1,
    )
    if count != 1:
        raise ValueError("Could not update the project count in index.html")
    return updated_readme, updated_index


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    readme, index = build_outputs(args.root.resolve())
    (args.root / "README.md").write_text(readme, encoding="utf-8")
    (args.root / "index.html").write_text(index, encoding="utf-8")


if __name__ == "__main__":
    main()
