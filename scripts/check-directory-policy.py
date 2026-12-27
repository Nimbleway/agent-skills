#!/usr/bin/env python3
"""Fail if the plugin reintroduces behavior the Claude plugin directory refuses.

Checks: approval-skipping sub-agent modes, broad Bash pre-approvals and
Skill/Task/Agent/WebFetch entries and pre-approved installs in skill allowed-tools,
instructions or specs fetched from the web at run time, reading the API key from the user's
environment, a shown Nimble CLI install command, an "API key unset" sign-in gate, HTML templates that load scripts or data from the web, a CLAUDE.md at the plugin root, and a missing
privacyPolicyUrl. Usage: python3 scripts/check-directory-policy.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Interpreters, shells, package managers/runners and broad CLIs: a wildcard after these pre-approves arbitrary code.
BROAD = {"python", "python3", "node", "bash", "sh", "zsh", "npm", "npx", "uv", "uvx", "pip",
         "pipx", "bunx", "pnpm", "yarn", "bun", "claude", "export", "open", "gh", "databricks", "curl", "wget", "eval"}
# Pre-approving any of these lets the agent download and run a program without asking.
INSTALL = re.compile(r"Bash\((npm (i|install|exec)|npx|pnpm (i|install|add|dlx)|yarn (install|add|dlx)|bun (i|install|add)|pip3? install|pipx|uvx?|brew install|curl|wget|bunx)\b")
# Instructions or specs read from the web at run time can change after review.
# The plugin must not read a credential from the user's machine; the CLI and MCP sign in themselves.
KEY_READ = re.compile(r"\$\{?NIMBLE_API_KEY|environ(\.get\(|\[)[\"']NIMBLE_API_KEY|getenv\([\"']NIMBLE_API_KEY")
# Point users to the install instructions instead of showing a download-and-run command.
CLI_INSTALL = re.compile(r"(npm|pnpm|yarn|bun) (i|install|add|update|uninstall)\b.*@nimble-way/nimble-cli")
# Sign-in is checked with `nimble whoami`; an "API key unset" gate stops `nimble login` users.
STALE_GATE = re.compile(r"API key (is )?unset", re.I)
# A generated report that loads scripts or data from a CDN runs code from outside the plugin.
REMOTE_CODE = re.compile(r"<script[^>]*?\bsrc\s*=\s*[\"']?(https?:)?//|\b(fetch|import)\s*\(\s*[\"'`]https?://", re.S)
# Naming a CDN tells the agent to load outside code into what it builds.
CDN = re.compile(r"cdnjs\.cloudflare|cdn\.jsdelivr|unpkg\.com|d3js\.org|world-atlas", re.I)
REMOTE = re.compile(r"(?i)\b(follow|read|load|fetch|consult)\s+`?https?://|raw\.githubusercontent\.com/Nimbleway/\S+\.(md|json|txt|sh|py)\b|docs\.nimbleway\.com/llms(-full)?\.txt")


def allowed_tools(skill_md: Path):
    text = skill_md.read_text()
    if not text.startswith("---\n"):
        return []
    front = text.split("\n---\n", 1)[0]
    m = re.search(r"^allowed-tools:\s*\n((?:[ \t]+.*\n?)*)", front, re.M)
    return [] if not m else [l.strip()[2:].strip() for l in m.group(1).splitlines() if l.strip().startswith("- ")]


def main() -> int:
    errors = []
    docs = [ROOT / "AUTH.md", ROOT / "README.md"] + sorted((ROOT / ".claude").glob("*.md")) + sorted(ROOT.glob("agents/**/*"))
    for path in sorted(ROOT.glob("skills/**/*.md*")) + sorted((ROOT / "_shared").glob("*.md")) + [d for d in docs if d.is_file()]:
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if "bypassPermissions" in line:
                errors.append(f"{path.relative_to(ROOT)}:{n}: sub-agents must not skip approvals (bypassPermissions)")
            if REMOTE.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: instructions or specs fetched from the web at run time; ship them in the plugin")
            if KEY_READ.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: reads the API key from the environment; use `nimble login` / `nimble whoami` or MCP OAuth")
            if CLI_INSTALL.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: shows a CLI install command; link the install instructions instead")
            if CDN.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: points at a CDN; keep generated pages self-contained")
            if STALE_GATE.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{n}: gates on an API key; check `nimble whoami` instead")
    for html in sorted(ROOT.glob("skills/**/*.html")):
        text = html.read_text()  # whole file: a <script> tag can span lines
        for m in REMOTE_CODE.finditer(text):
            n = text.count("\n", 0, m.start()) + 1
            errors.append(f"{html.relative_to(ROOT)}:{n}: loads a script or data from the web; keep generated pages self-contained")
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
