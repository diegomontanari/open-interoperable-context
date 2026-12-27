#!/usr/bin/env python3
"""Open Interoperable Context: optional helper. Python 3.9+, no dependencies.

  oic.py init <folder>                      create a context folder
  oic.py new <folder> <id> "<what it is>"   add a project
  oic.py handoff <folder> <id> <agent>      create an empty handoff
  oic.py packet <folder> <id> [note ...]    print one project, and only the notes you name
  oic.py check <folder>                     validate a context folder
"""
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "template"
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
ENTRY = re.compile(
    r"- \[(fact|decided|proposed|rejected|open)\] \d{4}-\d{2}-\d{2} · .+ \(source: .+\)"
)
HANDOFF_NAME = re.compile(r"\d{4}-\d{2}-\d{2}-\d{4}-[a-z0-9]+(-[a-z0-9]+)*(-\d+)?\.md")
SECTIONS = [
    "Goal",
    "Where it stands",
    "Outputs",
    "Decided by the person",
    "Tried and dropped",
    "Not verified or open",
    "Next step",
]
SECRET = re.compile(
    r"sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)


class ContextError(Exception):
    """A problem the person can fix, shown without a traceback."""


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def check_slug(value):
    if not SLUG.fullmatch(value):
        raise ContextError(f"'{value}' must be lowercase words joined by hyphens")


def project_dir(root, project):
    check_slug(project)
    path = root / "projects" / project
    if not path.is_dir():
        raise ContextError(f"no project '{project}' in {root}")
    return path


def handoffs(project):
    return sorted((project / "handoffs").glob("*.md"))


def output_problems(root, project, text):
    """Outputs need a path, and files inside the context folder must exist."""
    match = re.search(r"^## Outputs\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    for line in match[1].splitlines() if match else []:
        if not line.startswith("- "):
            continue
        path = re.search(r"`([^`]+)`", line)
        if not path or "://" in path[1]:
            yield f"output has no file path: {line[2:]}"
        elif path[1].startswith("outputs/") and not (project / path[1]).exists():
            yield f"{path[1]} does not exist"
        elif path[1].startswith("projects/") and not (root / path[1]).exists():
            yield f"{path[1]} does not exist"


def init(root):
    if root.exists() and any(root.iterdir()):
        raise ContextError(f"{root} is not empty, nothing was changed")
    shutil.copytree(TEMPLATE, root, dirs_exist_ok=True)
    return f"created {root}\nnext: fill in profile/, then add a project with 'new'"


def new(root, project, summary):
    check_slug(project)
    registry = root / "projects.md"
    target = root / "projects" / project
    if not registry.is_file():
        raise ContextError(f"{root} is not a context folder")
    if target.exists():
        raise ContextError(f"project '{project}' already exists")
    shutil.copytree(root / "projects" / "_template", target)
    (target / "handoffs" / "HANDOFF.md").unlink()
    today = f"{datetime.now():%Y-%m-%d}"
    for name in ("manifest.md", "state.md"):
        text = read(target / name).replace("<project-id>", project)
        (target / name).write_text(text.replace("YYYY-MM-DD", today), encoding="utf-8")
    summary = " ".join(summary.split()).replace("|", "\\|")
    row = f"| [{project}](projects/{project}/manifest.md) | {summary} | active |\n"
    registry.write_text(read(registry).rstrip("\n") + "\n" + row, encoding="utf-8")
    return f"created {target}"


def handoff(root, project, agent):
    target = project_dir(root, project)
    check_slug(agent)
    now = datetime.now()
    text = read(root / "projects" / "_template" / "handoffs" / "HANDOFF.md")
    text = text.replace("<project-id>", project).replace("<agent>", agent)
    text = text.replace("YYYY-MM-DD HH:MM", f"{now:%Y-%m-%d %H:%M}")
    (target / "handoffs").mkdir(exist_ok=True)
    stem = f"{now:%Y-%m-%d-%H%M}-{agent}"
    attempt = 1
    while True:
        suffix = "" if attempt == 1 else f"-{attempt}"
        path = target / "handoffs" / f"{stem}{suffix}.md"
        try:
            # "x" fails if the file exists, so parallel agents cannot overwrite each other
            with path.open("x", encoding="utf-8") as file:
                file.write(text)
            return str(path)
        except FileExistsError:
            attempt += 1


def packet(root, project, *notes):
    target = project_dir(root, project)
    files = [root / "profile" / "rules.md", root / "profile" / "about.md"]
    files += [target / name for name in ("manifest.md", "state.md", "memory.md")]
    files += [p for p in handoffs(target) if frontmatter(read(p)).get("status") == "open"]
    # Notes from outside the folder go by file name, so the packet does not reveal local paths
    parts = [(path.relative_to(root).as_posix(), path) for path in files]
    parts += [(Path(note).name, Path(note).expanduser()) for note in notes]
    for label, path in parts:
        if not path.is_file():
            raise ContextError(f"{path} is not a file")
        if SECRET.search(read(path)):
            raise ContextError(f"{label} looks like it contains a secret, no packet was made")
    intro = (
        f"# Context packet: {project}\n\n"
        "You are continuing this project from another tool. This is all you have been given.\n"
        "If you need something else, ask for it by name. Do not guess.\n"
        "Follow the rules and the boundaries. A `proposed` entry is not a decision.\n"
        "First say where the project stands and what you would do next.\n"
        "When I say \"hand off\", reply with one Markdown file with these sections: "
        + ", ".join(SECTIONS) + ".\n"
        "Then give me the complete content of every file you made, so I can save it myself.\n\n"
        "Included:\n" + "\n".join(f"- {label}" for label, _ in parts)
    )
    bodies = [f"<!-- {label} -->\n\n{read(path).strip()}" for label, path in parts]
    return "\n\n---\n\n".join([intro] + bodies)


def check_project(root, project, problems):
    def report(path, message):
        problems.append(f"{path.relative_to(root).as_posix()}: {message}")

    for name in ("manifest.md", "state.md", "memory.md"):
        if not (project / name).is_file():
            report(project / name, "missing")
    if (project / "manifest.md").is_file():
        meta = frontmatter(read(project / "manifest.md"))
        if meta.get("id") != project.name:
            report(project / "manifest.md", f"id should be '{project.name}'")
        if not meta.get("status"):
            report(project / "manifest.md", "status is missing")
        if not DATE.fullmatch(meta.get("updated", "")):
            report(project / "manifest.md", "updated should be YYYY-MM-DD")
    if (project / "memory.md").is_file():
        for number, line in enumerate(read(project / "memory.md").splitlines(), 1):
            if line.startswith("- ") and not ENTRY.fullmatch(line):
                report(project / "memory.md", f"line {number} needs a kind, a date and a source")
    for path in handoffs(project):
        text = read(path)
        meta = frontmatter(text)
        if not HANDOFF_NAME.fullmatch(path.name):
            report(path, "name should be YYYY-MM-DD-HHMM-<agent>.md")
        if meta.get("project") != project.name:
            report(path, f"project should be '{project.name}'")
        if not meta.get("from"):
            report(path, "from is missing")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", meta.get("date", "")):
            report(path, "date should be YYYY-MM-DD HH:MM")
        if meta.get("status") not in ("open", "consolidated"):
            report(path, "status should be open or consolidated")
        found = re.findall(r"^## (.+)$", text, re.M)
        for section in SECTIONS:
            if section not in found:
                report(path, f"section '{section}' is missing")
        for problem in output_problems(root, project, text):
            report(path, problem)


def check(root):
    problems = []
    for name in ("AGENTS.md", "projects.md", "profile/about.md", "profile/rules.md"):
        if not (root / name).is_file():
            problems.append(f"{name}: missing")
    registry = read(root / "projects.md") if (root / "projects.md").is_file() else ""
    listed = set(re.findall(r"\(projects/([^/)]+)/manifest\.md\)", registry))
    folders = {p.name: p for p in (root / "projects").glob("*") if p.is_dir() and p.name != "_template"}
    problems += [f"projects.md: '{name}' has no folder" for name in sorted(listed - set(folders))]
    problems += [f"projects.md: '{name}' is not listed" for name in sorted(set(folders) - listed)]
    for name in sorted(folders):
        check_project(root, folders[name], problems)
    for folder in sorted((root / "history").glob("*/*")):
        if folder.is_dir() and folder.parent.name != "_template":
            label = folder.relative_to(root).as_posix()
            if not (folder / "IMPORT.md").is_file():
                problems.append(f"{label}: IMPORT.md is missing")
            elif frontmatter(read(folder / "IMPORT.md")).get("complete") not in ("yes", "partial", "unknown"):
                problems.append(f"{label}/IMPORT.md: complete should be yes, partial or unknown")
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if path.is_file() and ".git" not in relative.parts:
            if SECRET.search(path.read_text(encoding="utf-8", errors="ignore")):
                problems.append(f"{relative.as_posix()}: looks like it contains a secret")
    if problems:
        raise ContextError("\n".join(problems) + f"\n{len(problems)} problem(s)")
    return f"ok: {len(folders)} project(s)"


# command: (function, fewest arguments, most arguments)
COMMANDS = {
    "init": (init, 1, 1),
    "new": (new, 3, 3),
    "handoff": (handoff, 3, 3),
    "packet": (packet, 2, float("inf")),
    "check": (check, 1, 1),
}


def main(args):
    command, fewest, most = COMMANDS.get(args[0] if args else "", (None, 0, 0))
    if command is None or not fewest <= len(args) - 1 <= most:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    root = Path(args[1]).expanduser()
    try:
        if command is not init and not root.is_dir():
            raise ContextError(f"{root} is not a folder")
        print(command(root, *args[2:]))
    except ContextError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
