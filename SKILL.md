---
name: synergy-weaver
description: >-
  This skill should be used when the user asks to "integrate new tools",
  "connect my skills", "weave synergies", "find integration points",
  "整合工具", "串接技能", "技能連攜", "ecosystem integration",
  "hook up new plugin", "make tools work together", "synergy check",
  "integration audit", "連動檢查", or when new skills/tools/plugins
  are installed and need to be woven into the existing ecosystem.
version: 0.2.0
tools: Read, Write, Edit, Bash, Glob, Grep, Task
argument-hint: "new tool/skill names to integrate, or 'audit' for full ecosystem scan"
---

# Synergy Weaver

Actively discover and create integrations between skills, agents, hooks, MCPs, and plugins.
Not visualization (that's skill-graph). Not cleanup (that's skill-curator). This skill
**builds the bridges** — creates hook chains, bridge scripts, cross-references, and launcher
commands that make 1+1 > 2.

## State Machine

```
  trigger ──► SCAN ──► PROPOSE ──► PRESENT ──► EXECUTE ──► VERIFY
                │          │           │           │
          (scan_ecosystem  │      (table of    (A) hook_chain addition
           → 6 surfaces:   │       proposals:  (B) skill cross-reference
           hooks/skills/   │       type/src/   (C) agent mapping update
           agents/mcps/    │       target/     (D) launcher script
           plugins/cli)    │       priority)   (E) triggers index rebuild
                           │
                    (heuristics:
                     workflow chains /
                     hook coverage /
                     agent affinity /
                     new tool checklist)

  VERIFY: JSON valid → scripts executable → bidirectional refs → triggers count
```

## Agent Delegation

- **Scan phase**: `explorer` agent — scan ecosystem files, extract integration surfaces
- **Execute phase**: `worker` agent — create bridge scripts, update configs, edit SKILL.md files
- **Verify phase**: `reviewer` agent — validate all changes, check JSON, test scripts

```
Main context (orchestrator)
  └─ Task(subagent_type: explorer, "Scan ecosystem: run scan_ecosystem.py, return summary")
  └─ [Analyze proposals] — main context decides which integrations to create
  └─ Task(subagent_type: worker, "Execute integration: [specific changes]")
  └─ Task(subagent_type: reviewer, "Verify: JSON valid, scripts executable, refs bidirectional")
```

## Integration Surfaces

The ecosystem has 6 integration surfaces. Each is a connection point where tools can
be woven together:

| Surface | Config Location | What Connects |
|---------|----------------|---------------|
| **Hooks** | `~/.claude/settings.json` → hooks | Event-driven scripts triggered by Claude Code lifecycle |
| **Skills** | `~/.claude/skills/*/SKILL.md` → ## Integration | Cross-references between skills |
| **Agents** | `~/.claude/agents/AGENT-SKILL-MAP.md` | Skill-to-agent delegation mappings |
| **MCPs** | `~/.claude.json` → mcpServers | External tool servers |
| **Plugins** | `~/.claude/settings.json` → enabledPlugins | Official Claude Code plugins |
| **CLI Tools** | `~/.local/bin/` or Homebrew | Shell commands and launchers |

## Workflow

### Phase 1: SCAN — Map the Ecosystem

Run the ecosystem scanner to get a structured view of all integration surfaces:

```bash
python3 ~/.claude/skills/synergy-weaver/scripts/scan_ecosystem.py
```

Returns JSON with: hooks (event types, scripts), skills (count, cross-refs, integration sections),
agents (inventory, mappings), mcps (servers), plugins (enabled), cli_tools (installed),
unconnected (skills without integration sections, one-way references).

### Phase 2: PROPOSE — Discover Synergies

Pipe the scan into the proposal engine:

```bash
python3 ~/.claude/skills/synergy-weaver/scripts/scan_ecosystem.py \
  | python3 ~/.claude/skills/synergy-weaver/scripts/propose_synergies.py
```

Returns proposals sorted by priority (high/medium/low) with specific actions.

Beyond automated proposals, apply these discovery heuristics:

#### Heuristic 1: Workflow Chains
If skill A produces output that skill B consumes, create a chain:
- `playground` (visual config) → `frontend-design` (implementation)
- `tdd` (GREEN phase) → `code-review-interceptor` (checkpoint)
- `four-step-debug` (FIX) → `tdd` (regression test)
- `blueprint` (plan) → `executor` (implementation)
- `brainstorming` (ideas) → `spec-kit` (specification)

#### Heuristic 2: Hook Event Coverage
Every hook event type should be considered for:
- **Observability**: Does `observability-bridge.sh` cover this event?
- **Voice notify**: Should CRITICAL findings trigger voice?
- **Memory**: Should this event be captured for recall?

#### Heuristic 3: Agent Affinity
Skills sharing the same primary agent benefit from cross-referencing:
- Same-agent skills can share context more efficiently
- Worker-heavy skills should know about each other's outputs

#### Heuristic 4: New Tool Integration
When a new tool is installed, check:
1. Does it need a hook entry? (lifecycle events → settings.json)
2. Does it need a launcher script? (CLI tool → `~/.local/bin/`)
3. Does it need agent mapping? (skill → AGENT-SKILL-MAP.md)
4. Does it need cross-references? (related skills → ## Integration)
5. Does it need MCP registration? (server → `~/.claude.json`)

### Phase 3: PRESENT — Show the Integration Plan

Present proposals to the user as a table:

```
| # | Type | Source → Target | Action | Priority |
|---|------|----------------|--------|----------|
| 1 | hook_chain | observability → PreCompact | Add bridge hook | high |
| 2 | skill_chain | tdd → code-review-interceptor | Add cross-ref | medium |
| 3 | launcher | cs + observability | Create cso command | medium |
```

For audit mode, also show the current ecosystem health:
- Hook event coverage %
- Skills with integration sections %
- Agent mapping completeness %
- One-way references that should be bidirectional

### Phase 4: EXECUTE — Build the Bridges

For each approved proposal, execute the appropriate integration pattern:

#### Pattern A: Hook Chain Addition
Add a new hook entry to `settings.json`:
1. Read current settings.json
2. Add the hook entry to the appropriate event type
3. Validate JSON
4. If the hook needs a bridge script, create it in `~/.claude/hooks/`

Bridge script template (for hooks that pipe data to an external service):
```bash
#!/usr/bin/env bash
set -u
trap 'echo "{}"; exit 0' EXIT
# Fast-fail if target not running
if ! curl -s --connect-timeout 1 -o /dev/null http://localhost:PORT/health 2>/dev/null; then
    exit 0
fi
INPUT=""
if [ ! -t 0 ]; then INPUT=$(cat); fi
if [ -n "$INPUT" ]; then
    echo "$INPUT" | COMMAND 2>/dev/null || true
fi
```

#### Pattern B: Skill Cross-Reference
Update a skill's `## Integration` section:
1. Read the target SKILL.md
2. If no `## Integration` section exists, add one before `## Continuous Improvement`
3. Add the cross-reference line: `- **target-skill** — description of the connection`
4. Ensure bidirectional: update the other skill too

#### Pattern C: Agent Mapping Update
Update `~/.claude/agents/AGENT-SKILL-MAP.md`:
1. Identify the correct table section for the new skill
2. Add a row: `| skill-name | primary-agent | fallback | Delegation pattern |`

#### Pattern D: Launcher Script
Create a CLI launcher in `~/.local/bin/`:
1. Write the script combining multiple tool launches
2. `chmod +x`
3. Test with `--help` or health check

#### Pattern E: Triggers Index Rebuild
After any skill changes:
```bash
python3 ~/.claude/data/skill-index/build-triggers.py
```

### Phase 5: VERIFY — Test Everything

Run verification checks:

1. **JSON validation**: `python3 -c "import json; json.load(open(path))"`
2. **Script executability**: `test -x script_path`
3. **Cross-reference completeness**: Re-run `scan_ecosystem.py` and compare
4. **Bidirectional check**: For each A→B reference, verify B→A exists
5. **Triggers index**: Confirm skill count increased appropriately

## Quick Reference: Integration Checklist for New Tools

When integrating a newly installed tool, run through this checklist:

- [ ] **Hook coverage**: Add to relevant event types in settings.json
- [ ] **Bridge script**: Create if it needs event data piped to an external service
- [ ] **AGENT-SKILL-MAP.md**: Add skill mapping if it's a new skill
- [ ] **Cross-references**: Add ## Integration section referencing related skills
- [ ] **Launcher script**: Create if it should auto-start with other tools
- [ ] **Triggers index**: Rebuild after adding new skills
- [ ] **Memory update**: Record the integration in MEMORY.md

## Integration

- **skill-graph** — Visualizes the connections this skill creates. Run skill-graph after weaving to see the updated ecosystem map.
- **skill-curator** — Finds duplicates and merges; synergy-weaver finds gaps and bridges. Complementary.
- **skill-lifecycle** — synergy-weaver is the "integration audit" phase in the lifecycle pipeline.
- **forge** — When forge installs new components, invoke synergy-weaver to integrate them.
- **sync-config** — After weaving new connections, sync-config propagates changes to Gemini/Codex CLIs.

## Additional Resources

### Scripts
- **`scripts/scan_ecosystem.py`** — Scans all 6 integration surfaces, outputs structured JSON
- **`scripts/propose_synergies.py`** — Analyzes scan output, proposes integrations by priority

## Continuous Improvement

After each invocation:

1. **New synergy rules**: If a non-obvious integration pattern was discovered, add it to
   `propose_synergies.py` SYNERGY_RULES list.
2. **New heuristics**: If a discovery heuristic proved useful, document it in Phase 2.
3. **Record** — Append lesson to `lessons.md`.

### lessons.md Entry Format

```
### YYYY-MM-DD — Brief title
- **Discovery**: What synergy was found
- **Pattern**: How it was connected
- **Rule**: Generalizable integration pattern
```
