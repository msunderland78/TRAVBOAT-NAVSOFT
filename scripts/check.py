#!/usr/bin/env python3
"""Validate the navigation scaffold without reading secrets or contacting hosts."""

from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], check=True,
        text=True, capture_output=True,
    ).stdout


def main():
    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != ROOT:
        raise ValueError("Initialize the independent navigation repository first")

    errors = []
    visible = set(filter(None, git(
        "ls-files", "--cached", "--others", "--exclude-standard", "-z"
    ).split("\0")))
    required = {
        "README.md", "AGENTS.md", ".gitignore", "Makefile",
        "docs/handoff.md", "docs/integration.md", "docs/operations.md",
        "docs/roadmap.md", "docs/decisions/README.md", "config/README.md",
        "deployment/compose/README.md", "deployment/opencpn/README.md",
        "deployment/qtVlm/README.md", "scripts/commit-ai.sh", "scripts/sync.sh",
        "scripts/check.py", "Deploy OpenCPN on Ubuntu Webtop.txt",
    }
    errors.extend(f"Required source is missing or ignored: {p}"
                  for p in sorted(required - visible))

    private = [
        "GLOBAL.env", "GLOBAL.env.backup", ".env", ".env.production",
        "config/private.env", "local/installation.yaml", "secrets/token",
        "certs/private.key", "data/profile", "charts/chart.000",
        "captures/input.nmea", "logs/service.log", "backups/restore.tar",
        "tmp/work", "capture.pcapng",
    ]
    result = subprocess.run(
        ["git", "-C", str(ROOT), "check-ignore", "--no-index", "--stdin"],
        input="\n".join(private) + "\n", text=True, capture_output=True,
    )
    if result.returncode not in (0, 1):
        raise ValueError("Unable to check Git exclusions")
    ignored = set(result.stdout.splitlines())
    errors.extend(f"Private path is not ignored: {p}" for p in private if p not in ignored)
    errors.extend(f"Ignored path is tracked: {p}" for p in git(
        "ls-files", "--cached", "--ignored", "--exclude-standard", "-z"
    ).split("\0") if p)
    for example in (".env.example", "config/opencpn.env.example"):
        result = subprocess.run(
            ["git", "-C", str(ROOT), "check-ignore", "--no-index", example],
            text=True, capture_output=True,
        )
        if result.returncode != 1:
            errors.append(f"Safe example path cannot be tracked: {example}")

    # Parent links are optional in a standalone clone, required in this workspace.
    parent_present = (ROOT.parent.parent / "config/projects.json").is_file()
    skipped = 0
    link_count = 0
    for relative in sorted(visible):
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"Source missing from worktree: {relative}")
            continue
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\]\((<[^>]+>|[^\s)]+)\)", path.read_text()):
            target = target.strip("<>")
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            destination = (path.parent / unquote(parts.path)).resolve()
            if ROOT not in destination.parents and destination != ROOT and not parent_present:
                skipped += 1
                continue
            link_count += 1
            if not destination.exists():
                errors.append(f"Broken local link in {relative}: {target}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"OK: independent Git root, {len(required)} required files, Git exclusions, "
          f"and {link_count} local documentation links.")
    if skipped:
        print(f"Standalone checkout: skipped {skipped} references to the absent parent.")
    print("No remote, hardware, application, or comprehensive secret validation performed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Check could not complete: {type(exc).__name__}", file=sys.stderr)
        sys.exit(1)
