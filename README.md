<h1 align="center">Synergy Weaver</h1>

<p align="center">
  <a href="README.md"><b>English</b></a> |
  <a href="README.zh.md">繁體中文</a>
</p>

<p align="center">
  <a href="https://github.com/joneshong-skills/synergy-weaver/blob/main/LICENSE"><img src="https://img.shields.io/github/license/joneshong-skills/synergy-weaver?style=flat-square" alt="License"></a>
  <a href="https://github.com/joneshong-skills/synergy-weaver/stargazers"><img src="https://img.shields.io/github/stars/joneshong-skills/synergy-weaver?style=flat-square" alt="Stars"></a>
  <img src="https://img.shields.io/badge/version-0.2.0-blue?style=flat-square" alt="Version">
</p>

<p align="center">Actively discover and create integrations between skills, agents, hooks, MCPs, and plugins -- building the bridges that make 1+1 > 2.</p>

---

## Features

- **6-Surface Ecosystem Scanning** -- scans hooks, skills, agents, MCPs, plugins, and CLI tools to map all integration points
- **Automated Synergy Proposals** -- generates prioritized integration proposals using workflow chain, hook coverage, agent affinity, and new-tool heuristics
- **Bidirectional Cross-Referencing** -- ensures every A-to-B connection has a matching B-to-A reference
- **Hook Chain & Bridge Script Generation** -- creates event-driven hook entries and bridge scripts for piping data between services
- **Agent-Delegated Execution** -- uses explorer, worker, and reviewer sub-agents for scan, execute, and verify phases
- **Triggers Index Rebuild** -- automatically rebuilds the skill triggers index after integration changes

## Usage

**Trigger phrases**: "integrate new tools", "connect my skills", "weave synergies", "find integration points", "synergy check", "integration audit"

```
# Full ecosystem audit
synergy-weaver audit

# Integrate a newly installed tool
synergy-weaver smart-search

# Scan and propose synergies
~/.local/bin/python3 ~/.claude/skills/synergy-weaver/scripts/scan_ecosystem.py \
  | ~/.local/bin/python3 ~/.claude/skills/synergy-weaver/scripts/propose_synergies.py
```

## Workflow

1. **SCAN** -- Run `scan_ecosystem.py` to map all 6 integration surfaces into structured JSON
2. **PROPOSE** -- Pipe scan output through `propose_synergies.py` to generate prioritized proposals; apply discovery heuristics (workflow chains, hook coverage, agent affinity, new tool checklist)
3. **PRESENT** -- Display proposals as a table with type, source, target, action, and priority; show ecosystem health metrics in audit mode
4. **EXECUTE** -- Build bridges: hook chain additions, skill cross-references, agent mapping updates, launcher scripts, triggers index rebuilds
5. **VERIFY** -- Validate JSON, check script executability, confirm bidirectional references, verify triggers count

## Integration

| Skill | Relationship |
|-------|-------------|
| **skill-graph** | Visualizes the connections this skill creates |
| **skill-curator** | Finds duplicates and merges; synergy-weaver finds gaps and bridges |
| **skill-lifecycle** | Synergy-weaver is the "integration audit" phase in the lifecycle pipeline |
| **forge** | When forge installs new components, invoke synergy-weaver to integrate them |
| **sync-config** | After weaving connections, sync-config propagates changes to other CLIs |

## Installation

1. Clone or copy the skill directory to `~/.claude/skills/synergy-weaver/`
2. Ensure `scripts/scan_ecosystem.py` and `scripts/propose_synergies.py` are present
3. The skill is auto-discovered by Claude Code via `SKILL.md`

## License

[MIT](LICENSE)
