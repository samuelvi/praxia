"""Build or verify the local, searchable section index. Python 3.9+, no dependencies."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote

from link import MODES, SOURCE


INDEX = SOURCE / "INDEX.tsv"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def field(text, key, path):
    header, separator, _ = text.removeprefix("---\n").partition("\n---\n")
    values = re.findall(rf"^{key}:\s*(.+)$", header, re.MULTILINE)
    require(text.startswith("---\n") and separator and len(values) == 1,
            f"{path}: expected one {key} in frontmatter")
    value = values[0].strip()
    return json.loads(value) if value.startswith('"') else value


def documents():
    yield Path("README.md"), "readme"
    for folder, kind in (("skills", "skill"), ("adapters/opencode", "command"),
                         ("references", "guide"), ("templates", "template")):
        for path in sorted((SOURCE / folder).rglob("*.md")):
            yield path.relative_to(SOURCE), kind


def sections(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith(("```", "~~~")):
            if fence is None:
                fence = line[:3]
            elif line.startswith(fence):
                fence = None
        elif not fence and (match := re.match(r"^(#{1,6}) (.+)", line)):
            yield number, len(match[1]), match[2].strip()


def build():
    docs = {path: (kind, (SOURCE / path).read_text(encoding="utf-8"))
            for path, kind in documents()}
    names = {f"harnessia-develop-{mode}" for mode in MODES}
    for kind, expected in (
        ("skill", {Path("skills") / name / "SKILL.md" for name in names}),
        ("command", {Path("adapters/opencode") / f"{name}.md" for name in names}),
    ):
        require({p for p, (k, _) in docs.items() if k == kind} == expected,
                f"Unexpected or missing {kind}: expected {sorted(map(str, expected))}")

    rows = ["kind\tpath\tlines\ttopic"]
    anchors = {}
    for path, (kind, text) in docs.items():
        if kind in ("skill", "command"):
            name = path.parent.name if kind == "skill" else path.stem
            description = field(text, "description", path)
            if kind == "skill":
                require(field(text, "name", path) == name and
                        field(text, "disable-model-invocation", path) == "true",
                        f"{path}: incorrect ID or invocation policy")
                require(f"`/{name}`" in docs[Path("README.md")][1], f"{name}: missing README entry")
            else:
                skill = Path("skills") / name / "SKILL.md"
                require(description == field(docs[skill][1], "description", skill),
                        f"{path}: description differs from skill")
                require(re.findall(r"Load the skill `([^`]+)`", text) == [name]
                        and text.count("$ARGUMENTS") == 1, f"{path}: invalid forwarding")
            rows.append(f"{kind}\t{path.as_posix()}\t-\t{description}")
            continue

        headings = list(sections(text))
        require(headings and headings[0][1] == 1, f"{path}: missing title")
        anchors[path] = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                         for _, _, title in headings}
        for i, (start, level, title) in enumerate(headings):
            if level > 3:
                continue
            end = next((line - 1 for line, depth, _ in headings[i + 1:] if depth <= level),
                       len(text.splitlines()))
            rows.append(f"{kind}\t{path.as_posix()}\t{start}-{end}\t{title}")

    for path, (_, text) in docs.items():
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            if link.startswith(("https://", "http://")):
                continue
            dest, _, anchor = unquote(link).partition("#")
            target = (SOURCE / path.parent / dest).resolve() if dest else SOURCE / path
            require(target.is_relative_to(SOURCE) and (target == INDEX or target.exists()),
                    f"{path}: broken link {link}")
            if anchor:
                require(anchor in anchors.get(target.relative_to(SOURCE), ()), f"{path}: broken anchor {link}")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without writing")
    options = parser.parse_args()
    content = build().encode()
    if options.check:
        require(INDEX.is_file() and INDEX.read_bytes() == content,
                "Stale INDEX.tsv: run python3 -B scripts/catalog.py")
    elif not INDEX.exists() or INDEX.read_bytes() != content:
        INDEX.write_bytes(content)
    print(f"INDEX.tsv: {len(content.splitlines()) - 1} entries OK")
