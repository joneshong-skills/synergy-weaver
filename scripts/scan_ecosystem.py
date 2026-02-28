#!/usr/bin/env python3
"""Scan the Claude Code ecosystem and output a structured integration surface map.

Usage:
    python3 scan_ecosystem.py [--json] [--hooks-only] [--skills-only]

Output: JSON with hooks, skills, agents, mcps, plugins, cli_tools sections.
Each section includes counts and key identifiers for synergy analysis.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

CLAUDE_DIR = Path.home() / ".claude"
SKILLS_DIR = CLAUDE_DIR / "skills"
AGENTS_DIR = CLAUDE_DIR / "agents"
SETTINGS = CLAUDE_DIR / "settings.json"
CLAUDE_JSON = Path.home() / ".claude.json"


def scan_hooks() -> dict:
    """Scan settings.json for hook event types and scripts."""
    if not SETTINGS.exists():
        return {"event_types": 0, "total_entries": 0, "scripts": [], "events": {}}

    settings = json.loads(SETTINGS.read_text())
    hooks = settings.get("hooks", {})

    scripts = set()
    events = {}
    for event_type, entries in hooks.items():
        count = len(entries)
        events[event_type] = count
        for entry in entries:
            for h in entry.get("hooks", []):
                cmd = h.get("command", "")
                # Extract script path (first token or up to first space before args)
                script = cmd.split()[0] if cmd else ""
                if script:
                    scripts.add(script)

    return {
        "event_types": len(hooks),
        "total_entries": sum(len(v) for v in hooks.values()),
        "scripts": sorted(scripts),
        "events": events,
    }


def scan_skills() -> dict:
    """Scan all skills, extract names, integration sections, and cross-references."""
    if not SKILLS_DIR.exists():
        return {"count": 0, "skills": [], "with_integration": [], "cross_refs": {}}

    skills = []
    with_integration = []
    cross_refs = {}  # skill_name -> [referenced skill names]

    for d in sorted(SKILLS_DIR.iterdir()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        skill_md = d / "SKILL.md"
        if not skill_md.exists():
            continue

        name = d.name
        skills.append(name)

        content = skill_md.read_text()

        # Check for Integration section (handles variants like "## Integration with Other Skills")
        if re.search(r"^## Integration", content, re.MULTILINE):
            with_integration.append(name)

            # Extract cross-references from Integration section
            # Match "## Integration" followed by optional suffix (e.g., " with Other Skills")
            integration_match = re.search(
                r"^## Integration[^\n]*\n(.*?)(?=\n## |\Z)", content, re.MULTILINE | re.DOTALL
            )
            if integration_match:
                section = integration_match.group(1)
                # Find **skill-name** patterns
                refs = re.findall(r"\*\*([a-z][a-z0-9-]+)\*\*", section)
                # Filter to actual skill names
                refs = [r for r in refs if (SKILLS_DIR / r / "SKILL.md").exists()]
                if refs:
                    cross_refs[name] = refs

    return {
        "count": len(skills),
        "skills": skills,
        "with_integration": with_integration,
        "cross_refs": cross_refs,
    }


def scan_agents() -> dict:
    """Scan AGENT-SKILL-MAP.md for agent inventory."""
    map_file = AGENTS_DIR / "AGENT-SKILL-MAP.md"
    if not map_file.exists():
        return {"count": 0, "agents": []}

    content = map_file.read_text()
    # Extract agent names from the inventory table
    agents = re.findall(r"\| `(\w+)` \|", content)
    # Count mapped skills (lines with | in Skill → Agent Mapping tables)
    mapped = len(re.findall(r"\| (\w[\w-]+) \| (\w+) \|", content))

    return {
        "count": len(agents),
        "agents": agents,
        "mapped_skills": mapped,
    }


def scan_mcps() -> dict:
    """Scan for registered MCP servers."""
    servers = {}

    # Check ~/.claude.json (global)
    if CLAUDE_JSON.exists():
        try:
            data = json.loads(CLAUDE_JSON.read_text())
            for name, config in data.get("mcpServers", {}).items():
                servers[name] = config.get("type", "stdio")
        except (json.JSONDecodeError, KeyError):
            pass

    # Check project-level .claude/settings.local.json patterns
    # (skip for now, global is sufficient)

    return {
        "count": len(servers),
        "servers": list(servers.keys()),
    }


def scan_plugins() -> dict:
    """Scan for enabled plugins."""
    if not SETTINGS.exists():
        return {"count": 0, "plugins": []}

    settings = json.loads(SETTINGS.read_text())
    plugins = settings.get("enabledPlugins", {})
    enabled = [name for name, val in plugins.items() if val]

    return {
        "count": len(enabled),
        "plugins": enabled,
    }


def scan_cli_tools() -> dict:
    """Check which CLI tools are installed."""
    tools = {}
    for tool in ["cs", "recall", "bun", "claude", "codex", "gemini", "uv", "python3"]:
        result = subprocess.run(["which", tool], capture_output=True, text=True)
        tools[tool] = result.returncode == 0

    return {"installed": [k for k, v in tools.items() if v]}


def find_unconnected() -> dict:
    """Identify skills without integration sections and hooks without full coverage."""
    skills_data = scan_skills()
    hooks_data = scan_hooks()

    no_integration = [
        s for s in skills_data["skills"] if s not in skills_data["with_integration"]
    ]

    # Skills that are referenced by others but don't reference back
    all_refs = {}
    for src, targets in skills_data["cross_refs"].items():
        for t in targets:
            all_refs.setdefault(t, []).append(src)

    one_way = {}
    for target, sources in all_refs.items():
        target_refs = skills_data["cross_refs"].get(target, [])
        missing_back = [s for s in sources if s not in target_refs]
        if missing_back:
            one_way[target] = missing_back

    return {
        "skills_without_integration": no_integration[:20],  # Cap at 20
        "one_way_references": one_way,
    }


def main():
    args = set(sys.argv[1:])

    result = {}

    if "--hooks-only" in args:
        result["hooks"] = scan_hooks()
    elif "--skills-only" in args:
        result["skills"] = scan_skills()
        result["unconnected"] = find_unconnected()
    else:
        result["hooks"] = scan_hooks()
        result["skills"] = scan_skills()
        result["agents"] = scan_agents()
        result["mcps"] = scan_mcps()
        result["plugins"] = scan_plugins()
        result["cli_tools"] = scan_cli_tools()
        result["unconnected"] = find_unconnected()

    if "--json" in args or True:  # Always JSON for now
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
