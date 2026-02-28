### 2026-02-22 — Scanner regex must support Integration header variants
- **Discovery**: 6 skills use "## Integration with Other Skills" instead of "## Integration"
- **Pattern**: Batch script silently failed for these; manual spot-check caught the issue
- **Rule**: Use `^## Integration[^\n]*\n` regex pattern, not `^## Integration\n`, to handle all variants
