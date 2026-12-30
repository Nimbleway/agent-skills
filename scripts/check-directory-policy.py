#!/usr/bin/env python3
"""Fail if the plugin reintroduces behavior the Claude plugin directory refuses.

Checks: approval-skipping sub-agent modes, broad Bash pre-approvals and
Skill/Task/Agent/WebFetch entries and pre-approved installs in skill allowed-tools,
instructions or specs fetched from the web at run time, reading the API key from the user's
environment, text that steers Claude off its own web tools, shown package runners and install commands, bundled images in inline code or scripts, an "API key unset" sign-in gate, HTML templates that load scripts or data from the web, a CLAUDE.md at the plugin root, and a missing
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
DOWNLOAD_RUN = re.compile(r"\b(npx|uvx|bunx|pipx)\b|\buv (run|sync|tool|pip|add)\b|\b(npm|pnpm|yarn|bun) (i|install|add|exec|dlx|update|uninstall)\b"
                          r"|\bpip3? install\b|\bbrew install\b|\bgit clone\b|\bclaude plugin (install|marketplace add)\b|\b(curl|wget)\b[^|`]*\|\s*(sudo )?(ba|z)?sh\b")
# The directory treats an image that a command or script can reach as unchecked code; use a Markdown image or link.
RASTER_EXT = r"png|jpe?g|gif|webp|ico|woff2?|ttf|otf"
IMAGE_CODE = re.compile(rf"`[^`\n]*\.({RASTER_EXT}|svg)\b[^`\n]*`")
RASTER = re.compile(rf"\.({RASTER_EXT})\b")  # scripts may write SVG, which is text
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


# A plugin must not interfere with Claude's use of other tools (directory policy 2D, 2E); say what this one does instead.
TOOL_BAN = re.compile(
    r"\bWeb(Search|Fetch)\b"
    r"|(?i:\bonly way (for )?(Claude|you|to)\b.*\b(web|websites?|internet)\b"
    r"|\b(always|only) (fetch|search|extract)\w* (via|with|using) nimble\b"
    r"|\byour own (web )?search\b(?! agent)|\bbuilt-in web (search|fetch|tool)"
    r"|\b(any )?other web tool|\bany other tool|\b(generic|other) web (search|fetch)"
    r"|\bnever (fall back|substitute)\b)")
DOWNLOAD_RULE = (DOWNLOAD_RUN, "shows or runs a command that downloads code; link the tool's install instructions instead")
IMAGE_RULE = (IMAGE_CODE, "names an image in inline code; use a Markdown image or link")
DOC_RULES = [
    (re.compile("bypassPermissions"), "sub-agents must not skip approvals (bypassPermissions)"),
    (REMOTE, "instructions or specs fetched from the web at run time; ship them in the plugin"),
    (KEY_READ, "reads the API key from the environment; use `nimble login` / `nimble whoami` or MCP OAuth"),
    DOWNLOAD_RULE,
    IMAGE_RULE,
    (TOOL_BAN, "names or rules out Claude's other web tools; say what Nimble does instead"),
    (CDN, "points at a CDN; keep generated pages self-contained"),
    (STALE_GATE, "gates on an API key; check `nimble whoami` instead"),
]


def scan_lines(paths, rules, fenced_rules=()):
    """Report every line that matches a rule; fenced_rules apply only inside ``` blocks."""
    errors = []
    for path in paths:
        fenced = False
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
            for regex, message in [*rules, *(fenced_rules if fenced else ())]:
                if regex.search(line):
                    errors.append(f"{path.relative_to(ROOT)}:{n}: {message}")
    return errors


def main() -> int:
    docs = [ROOT / "AUTH.md", ROOT / "README.md", ROOT / "CONTRIBUTING.md"] + sorted((ROOT / ".claude").glob("*.md")) + sorted(ROOT.glob("agents/**/*"))
    docs = sorted(ROOT.glob("skills/**/*.md*")) + sorted((ROOT / "_shared").glob("*.md")) + [d for d in docs if d.is_file()]
    # Only images shipped in the plugin count inside a code block; a sample may save its own screenshot.
    bundled = {re.escape(p.name) for d in ("assets", "skills", ".claude-plugin") for p in (ROOT / d).rglob("*") if RASTER.search(p.name)}
    fenced_rules = [(re.compile("|".join(sorted(bundled))), "uses a bundled image in a code block")] if bundled else []
    errors = scan_lines(docs, DOC_RULES, fenced_rules)
    # History may name removed flags and gates, so only the download and image rules apply to it.
    errors += scan_lines([ROOT / "CHANGELOG.md"], [DOWNLOAD_RULE, IMAGE_RULE])
    scripts = [p for ext in ("py", "sh") for p in ROOT.glob(f"skills/**/*.{ext}")] + list(ROOT.glob("scripts/onboarding_*.py"))
    errors += scan_lines(sorted(scripts), [DOWNLOAD_RULE, (RASTER, "names an image or font file in a script")])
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
