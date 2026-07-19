# Synergy Weaver Reference Guide

## Integration Surfaces

The Claude Code ecosystem has 6 integration surfaces:

| Surface | Config | Add new entry |
|---------|--------|---------------|
| Hooks | `~/.claude/settings.json` → hooks | Add event + command |
| Skills | `~/.claude/skills/*/SKILL.md` | Add `## Integration` section |
| Agents | `~/.claude/agents/AGENT-SKILL-MAP.md` | Add table row |
| MCPs | `~/.claude.json` → mcpServers | Add server config |
| Plugins | `~/.claude/settings.json` → enabledPlugins | Add plugin name |
| CLI Tools | `~/.local/bin/` or Homebrew | Install + PATH |

## Integration Patterns

### Pattern A: Hook Chain
```
settings.json → hooks → EventType → [{matcher, hooks: [{command}]}]
```
Bridge script template: fast-fail if target not running, pipe stdin to target.

### Pattern B: Skill Cross-Reference
```
SKILL.md → ## Integration → - **other-skill** — connection description
```
Always bidirectional: if A references B, B should reference A.

### Pattern C: Workflow Chain
```
skill-A (output) → skill-B (input)
```
Examples:
- playground → frontend-design
- tdd-enforcer GREEN → code-review-interceptor
- four-step-debug FIX → tdd-enforcer regression
- blueprint → executor
- brainstorming → spec-kit

### Pattern D: Launcher Script
Combine multiple tools into one command (e.g., `cso` = observability + claude-squad).

### Pattern E: Triggers Index
After skill changes: `~/.local/bin/python3 ~/.claude/data/skill-index/build-triggers.py`

## Ecosystem Health Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| Integration coverage | skills with ## Integration / total skills | > 50% |
| Hook event coverage | events with observability / total event types | 100% |
| Bidirectional refs | bidirectional / total cross-refs | 100% |
| Agent mapping | mapped skills / total skills | 100% |

## Common Synergy Rules

1. **TDD → Review**: After tests pass, review code quality
2. **Debug → TDD**: Fix phase starts with regression test
3. **Playground → Frontend**: Visual config → production implementation
4. **Forge → Review**: Execute phase includes review checkpoint
5. **Observability everywhere**: All hook events should be tracked
6. **Voice for CRITICAL**: High-severity findings trigger voice notify
