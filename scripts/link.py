"""Link the manual modes and selected extras into one standalone project."""

import argparse
import os
import re
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1]
MODES = ("low", "mid", "high")
AGENTS = ("harnessia-orchestrator", "harnessia-developer", "harnessia-reviewer")


def links(project, client, extras=(), agents=False):
    defaults = [f"harnessia-develop-{mode}" for mode in MODES]
    for name in dict.fromkeys([*defaults, *extras]):
        if not re.fullmatch(r"harnessia-[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            raise SystemExit(f"Invalid skill ID: {name}")
        skill = SOURCE / "skills" / name
        if not (skill / "SKILL.md").is_file():
            raise SystemExit(f"Missing skill: {skill}")
        if client in ("claude", "both"):
            yield project / ".claude/skills" / name, skill
        if client in ("opencode", "both"):
            yield project / ".opencode/skills" / name, skill
            command = SOURCE / "adapters/opencode" / f"{name}.md"
            if not command.is_file():
                raise SystemExit(f"Missing command: {command}")
            yield project / ".opencode/commands" / command.name, command
    if agents:
        for name in AGENTS:
            if client in ("opencode", "both"):
                agent = SOURCE / "agents" / f"{name}.md"
                yield project / ".opencode/agents" / agent.name, agent
            if client in ("claude", "both") and name != "harnessia-orchestrator":
                agent = SOURCE / "adapters/claude" / f"{name}.md"
                yield project / ".claude/agents" / agent.name, agent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("link", "check", "unlink"))
    parser.add_argument("project", type=Path, help="Existing project root")
    parser.add_argument("--client", choices=("opencode", "claude", "both"), required=True)
    parser.add_argument("--skill", action="append", default=[], help="Additional manual skill ID (repeatable)")
    parser.add_argument("--agents", action="store_true", help="Include optional specialist roles")
    args = parser.parse_args()
    project = args.project.expanduser().resolve(strict=True)
    if not project.is_dir() or project.is_relative_to(SOURCE):
        parser.error("Choose an existing project outside the skills repository")
    if (project / "SPACE.md").exists():
        parser.error("Use the Space's capability selection and preparation instead")

    pending = []
    for target, source in links(project, args.client, args.skill, args.agents):
        if not source.exists() or not source.resolve().is_relative_to(SOURCE):
            parser.error(f"Missing or external source: {source}")
        for directory in (target.parent.parent, target.parent):
            if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                parser.error(f"Unsafe directory: {directory}")
            if (directory / ".harnessia-generated").exists():
                parser.error(f"Managed directory: {directory}")
        relative = os.path.relpath(source, target.parent)
        if target.is_symlink():
            if os.readlink(target) != relative:
                parser.error(f"Link belongs to another installation: {target}")
            if args.action == "unlink":
                pending.append((target, relative))
        elif target.exists():
            parser.error(f"Will not overwrite: {target}")
        elif args.action == "check":
            parser.error(f"Missing link: {target}")
        elif args.action == "link":
            pending.append((target, relative))

    # Validate all targets before creating or removing the first link.
    for target, relative in pending:
        if args.action == "link":
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(relative)
        elif target.is_symlink() and os.readlink(target) == relative:
            target.unlink()
    print(f"{args.client}: {args.action} OK ({len(pending)} links changed)")


if __name__ == "__main__":
    main()
