#!/usr/bin/env python3
"""Fail if the plugin reintroduces behavior the Claude plugin directory refuses.

Checks: approval-skipping sub-agent modes, broad Bash pre-approvals and
Skill/Task/Agent/WebFetch entries and pre-approved installs in skill allowed-tools,
instructions or specs fetched from the web at run time, a CLAUDE.md at the plugin root, and
a missing privacyPolicyUrl. Usage: python3 scripts/check-directory-policy.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Interpreters, shells, package managers/runners and broad CLIs: a wildcard after these pre-approves arbitrary code.
BROAD = {"python", "python3", "node", "bash", "sh", "zsh", "npm", "npx", "uv", "uvx", "pip",
         "pipx", "bunx", "claude", "export", "open", "gh", "databricks", "curl", "wget", "eval"}
# Pre-approving any of these lets the agent download and run a program without asking.
INSTALL = re.compile(r"Bash\((npm (i|install|exec)|npx|pnpm (add|dlx)|yarn (add|dlx)|pip3? install|pipx|uvx?|brew install|curl|wget|bunx)\b")
# Instructions or specs read from the web at run time can change after review.
REMOTE = re.compile(r"\bfollow\s+`?https?://|raw\.githubusercontent\.com/Nimbleway/\S+\.(md|json|txt|sh|py)\b|docs\.nimbleway\.com/llms(-full)?\.txt")


def allowed_tools(skill_md: Path):
    text = skill_md.read_text()
    if not text.startswith("---\n"):
        return []
    front = text.split("\n---\n", 1)[0]
    m = re.search(r"^allowed-tools:\s*\n((?:[ \t]+.*\n?)*)", front, re.M)
    return [] if not m else [l.strip()[2:].strip() for l in m.group(1).splitlines() if l.strip().startswith("- ")]


def main() -> int:
    errors = []
    for path in sorted(ROOT.glob("skills/**/*.md")) + sorted((ROOT / "_shared").glob("*.md")):
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if "bypassPermissions" in line:
                errors.append(f"{path.relative_to(ROOT)}:{n}: sub-agents must not skip approvals (bypassPermissions)")
            if REMOTE.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: instructions or specs fetched from the web at run time; ship them in the plugin")
    for skill_md in sorted(ROOT.glob("skills/*/SKILL.md")):
        for entry in allowed_tools(skill_md):
            rel = skill_md.relative_to(ROOT)
            if entry in ("Bash", "Bash(*)", "Skill", "Task", "Agent", "WebFetch"):  # Agent is Task's current name
                errors.append(f"{rel}: allowed-tools entry '{entry}' pre-approves too much")
            if INSTALL.match(entry):
                errors.append(f"{rel}: allowed-tools entry '{entry}' pre-approves a download")
            m = re.fullmatch(r"Bash\(([\w.-]+)(?: [^)]*)?:\*\)", entry)
            if m and m.group(1) in BROAD:
                errors.append(f"{rel}: allowed-tools entry '{entry}' is a broad shell pre-approval")
    if (ROOT / "CLAUDE.md").exists() or (ROOT / "CLAUDE.local.md").exists():
        errors.append("CLAUDE.md at the plugin root isn't loaded for installers; keep it in .claude/")
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    if not manifest.get("privacyPolicyUrl"):
        errors.append(".claude-plugin/plugin.json: privacyPolicyUrl is required (remote MCP server)")
    for e in errors:
        print(f"✗ {e}")
    print("Directory policy checks passed." if not errors else f"{len(errors)} directory policy issue(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
