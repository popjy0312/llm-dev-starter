"""Check local documentation links, shared skills and client wiring without network access."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path(".agents/skills")
# Inline Markdown links and single-line reference definitions, including <paths with spaces>.
LINK = re.compile(r'(?:\]\(\s*|^\s{0,3}\[[^\]]+\]:\s*)(?:<([^>]+)>|([^\s)]+))')


def markdown(path):
    """Read ATX headings and links outside fenced blocks and inline code spans."""
    anchors = set()
    links = []
    fence = ""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            token = marker[1]
            if not fence:
                fence = token
            elif token.startswith(fence) and not line[marker.end():].strip():
                fence = ""
            continue
        if fence:
            continue
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading:
            slug = re.sub(r"[^\w -]", "", heading[1].lower()).replace(" ", "-")
            anchor = slug
            suffix = 0
            while anchor in anchors:
                suffix += 1
                anchor = f"{slug}-{suffix}"
            anchors.add(anchor)
        prose = re.sub(r"(`+).*?\1", "", line)
        for match in LINK.finditer(prose):
            links.append((number, match[1] or match[2]))
    return anchors, links


def check_skill(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return ["missing YAML frontmatter"]
    header = "\n".join(lines[1:lines.index("---", 1)])
    name = re.search(r"^name:[ \t]+(.+)$", header, re.MULTILINE)
    description = re.search(r"^description:[ \t]+(.+)$", header, re.MULTILINE)
    errors = []
    if not name or name[1].strip().strip("\"'") != path.parent.name:
        errors.append("skill name must match its folder")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name) or len(path.parent.name) > 64:
        errors.append("invalid skill name")
    if not description or not description[1].strip().strip("\"'"):
        errors.append("missing skill description")
    elif re.fullmatch(r"[>|][+-]?", description[1].strip()):
        if not re.match(r"\s*\n[ \t]+\S", header[description.end():]):
            errors.append("empty multiline skill description")
    return errors


def check(root):
    errors = []
    skills = root / SKILLS
    pages = {root / "AGENTS.md", root / "README.md"}
    for folder in (root / "docs", skills):
        if not folder.resolve().is_relative_to(root):
            errors.append(f"{folder.relative_to(root)}: directory outside repository")
            continue
        pages.update(folder.rglob("*.md"))
        if folder == skills and folder.is_dir():
            for child in folder.iterdir():
                if not child.resolve().is_relative_to(root):
                    errors.append(f"{child.relative_to(root)}: skill outside repository")
                elif child.is_dir():
                    pages.add(child / "SKILL.md")

    parsed = {}
    for path in sorted(pages):
        label = path.relative_to(root)
        if not path.resolve().is_relative_to(root) or not path.is_file():
            errors.append(f"{label}: missing file or target outside repository")
            continue
        parsed[path.resolve()] = markdown(path)
        if path.name == "SKILL.md" and path.parent.parent == skills:
            errors.extend(f"{label}: {error}" for error in check_skill(path))

    for page, (_, links) in parsed.items():
        for number, href in links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            relative = unquote(url.path)
            target = page
            if relative:
                start = root if relative.startswith("/") else page.parent
                target = (start / relative.lstrip("/")).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{page.relative_to(root)}:{number}: missing or outside repository: {href}")
            elif url.fragment and target in parsed and unquote(url.fragment) not in parsed[target][0]:
                errors.append(f"{page.relative_to(root)}:{number}: missing heading: {href}")

    aliases = {
        "CLAUDE.md": "AGENTS.md",
        "GEMINI.md": "AGENTS.md",
        ".claude/CLAUDE.md": "AGENTS.md",
        ".gemini/GEMINI.md": "AGENTS.md",
        ".claude/skills": SKILLS,
        ".gemini/skills": SKILLS,
    }
    if not (root / ".claude/skills").is_symlink():
        errors.append(".claude/skills: missing shared skills symlink")
    for alias, canonical in aliases.items():
        path = root / alias
        if path.is_symlink() and (not path.exists() or path.resolve() != (root / canonical).resolve()):
            errors.append(f"{alias}: expected alias to {canonical}")
        elif canonical == "AGENTS.md" and path.exists() and not path.is_symlink():
            errors.append(f"{alias}: shadows the shared AGENTS.md")

    settings = root / ".gemini/settings.json"
    if settings.is_symlink() or settings.exists():
        if not settings.resolve().is_relative_to(root) or not settings.is_file():
            errors.append(".gemini/settings.json: invalid repository configuration file")
            return errors
        config = json.loads(settings.read_text(encoding="utf-8"))
        context = config.get("context") if isinstance(config, dict) else None
        names = context.get("fileName") if isinstance(context, dict) else None
        if "AGENTS.md" not in (names if isinstance(names, list) else [names]):
            errors.append(".gemini/settings.json: context.fileName must include AGENTS.md")
    return errors


if __name__ == "__main__":
    try:
        failures = check(ROOT)
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(str(exc))
    if failures:
        sys.exit("\n".join(failures))
    print("Repository documentation, skill metadata and agent wiring checks passed.")
