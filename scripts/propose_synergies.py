#!/usr/bin/env python3
"""Analyze ecosystem scan results and propose synergy integrations.

Usage:
    python3 scan_ecosystem.py | python3 propose_synergies.py

Reads scan JSON from stdin, outputs proposed integrations as JSON.
"""

import json
import sys
from collections import defaultdict


# Known synergy patterns — rules for discovering non-obvious integrations
SYNERGY_RULES = [
    {
        "name": "tdd_review_chain",
        "description": "TDD skills should chain into code review",
        "if_has": ["tdd-enforcer", "test-driven-development"],
        "should_connect": "code-review-interceptor",
        "type": "skill_chain",
    },
    {
        "name": "debug_tdd_chain",
        "description": "Debug fix phase should use TDD regression-first",
        "if_has": ["four-step-debug", "systematic-debugging"],
        "should_connect": "tdd-enforcer",
        "type": "skill_chain",
    },
    {
        "name": "playground_design_chain",
        "description": "Playground visual output feeds into frontend-design",
        "if_has": ["playground"],
        "should_connect": "frontend-design",
        "type": "skill_chain",
    },
    {
        "name": "forge_review_chain",
        "description": "Forge execute phase should trigger code-review-interceptor",
        "if_has": ["forge", "executor"],
        "should_connect": "code-review-interceptor",
        "type": "skill_chain",
    },
    {
        "name": "observability_coverage",
        "description": "All hook event types should have observability bridge",
        "type": "hook_coverage",
    },
    {
        "name": "voice_critical_events",
        "description": "Voice notify should trigger on CRITICAL review findings",
        "if_has": ["code-review-interceptor"],
        "type": "hook_enhancement",
    },
    {
        "name": "skill_integration_section",
        "description": "Skills in the same domain should cross-reference each other",
        "type": "cross_reference",
    },
]


def analyze_skill_chains(scan: dict) -> list:
    """Find missing skill-to-skill chains."""
    proposals = []
    skills = set(scan.get("skills", {}).get("skills", []))
    cross_refs = scan.get("skills", {}).get("cross_refs", {})

    for rule in SYNERGY_RULES:
        if rule["type"] != "skill_chain":
            continue

        sources = [s for s in rule["if_has"] if s in skills]
        target = rule.get("should_connect", "")

        if not sources or target not in skills:
            continue

        # Check if connection already exists
        for src in sources:
            refs = cross_refs.get(src, [])
            if target not in refs:
                proposals.append({
                    "type": "skill_chain",
                    "source": src,
                    "target": target,
                    "rule": rule["name"],
                    "description": rule["description"],
                    "action": f"Add {target} to {src}'s ## Integration section",
                    "priority": "medium",
                })

    return proposals


def analyze_hook_coverage(scan: dict) -> list:
    """Find hook event types missing observability bridge."""
    proposals = []
    hooks = scan.get("hooks", {})
    events = hooks.get("events", {})
    scripts = hooks.get("scripts", [])

    has_obs = any("observability-bridge" in s for s in scripts)
    if not has_obs:
        proposals.append({
            "type": "hook_bridge",
            "description": "No observability bridge found. Install hooks observability.",
            "action": "Create observability-bridge.sh and register in all event types",
            "priority": "high",
        })
        return proposals

    # Check each event type has the bridge
    for event_type in events:
        # We'd need to check individual entries, but this is a heuristic
        pass

    return proposals


def analyze_missing_integrations(scan: dict) -> list:
    """Find skills that should have integration sections but don't."""
    proposals = []
    unconnected = scan.get("unconnected", {})

    # Group skills by domain for potential connections
    domain_groups = defaultdict(list)
    domain_keywords = {
        "debug": ["debug", "debugging", "four-step"],
        "test": ["tdd", "test", "verification"],
        "review": ["review", "audit", "interceptor"],
        "design": ["design", "frontend", "playground", "canvas", "theme"],
        "media": ["video", "audio", "image", "ocr", "stt", "tts"],
        "document": ["doc", "pdf", "pptx", "xlsx", "docx", "readme", "changelog"],
        "research": ["search", "intel", "research", "meeting"],
        "cli": ["headless", "interactive", "codex", "gemini", "claude-code"],
        "skill-meta": ["skill-", "create-skill", "optimizer", "curator", "catalog"],
    }

    for skill in scan.get("skills", {}).get("skills", []):
        for domain, keywords in domain_keywords.items():
            if any(kw in skill for kw in keywords):
                domain_groups[domain].append(skill)
                break

    # For each domain group, check if members reference each other
    cross_refs = scan.get("skills", {}).get("cross_refs", {})
    for domain, members in domain_groups.items():
        if len(members) < 2:
            continue
        for skill in members:
            refs = cross_refs.get(skill, [])
            unlinked = [m for m in members if m != skill and m not in refs]
            if unlinked:
                proposals.append({
                    "type": "cross_reference",
                    "source": skill,
                    "targets": unlinked,
                    "domain": domain,
                    "description": f"{skill} should reference same-domain skills: {', '.join(unlinked)}",
                    "action": f"Add cross-references in {skill}'s ## Integration section",
                    "priority": "low",
                })

    return proposals


def analyze_one_way_refs(scan: dict) -> list:
    """Find one-directional references that should be bidirectional."""
    proposals = []
    one_way = scan.get("unconnected", {}).get("one_way_references", {})

    for target, sources in one_way.items():
        proposals.append({
            "type": "bidirectional_ref",
            "target": target,
            "sources": sources,
            "description": f"{target} is referenced by {', '.join(sources)} but doesn't reference back",
            "action": f"Add back-references from {target} to {', '.join(sources)}",
            "priority": "low",
        })

    return proposals


def main():
    scan = json.loads(sys.stdin.read())

    proposals = []
    proposals.extend(analyze_skill_chains(scan))
    proposals.extend(analyze_hook_coverage(scan))
    proposals.extend(analyze_missing_integrations(scan))
    proposals.extend(analyze_one_way_refs(scan))

    # Sort by priority
    priority_order = {"high": 0, "medium": 1, "low": 2}
    proposals.sort(key=lambda p: priority_order.get(p.get("priority", "low"), 3))

    result = {
        "total_proposals": len(proposals),
        "by_type": {
            t: len([p for p in proposals if p["type"] == t])
            for t in set(p["type"] for p in proposals)
        },
        "proposals": proposals,
    }

    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
