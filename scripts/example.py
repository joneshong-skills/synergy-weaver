#!/usr/bin/env python3
"""Example: Quick ecosystem health check.

Usage:
    python3 example.py

Runs scan_ecosystem.py → propose_synergies.py and prints a summary.
"""

import json
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parent
PYTHON = sys.executable


def main():
    # Run scan
    scan_result = subprocess.run(
        [PYTHON, str(SCRIPTS_DIR / "scan_ecosystem.py")],
        capture_output=True, text=True,
    )
    if scan_result.returncode != 0:
        print(f"Scan failed: {scan_result.stderr}", file=sys.stderr)
        sys.exit(1)

    scan = json.loads(scan_result.stdout)

    # Run propose
    propose_result = subprocess.run(
        [PYTHON, str(SCRIPTS_DIR / "propose_synergies.py")],
        input=scan_result.stdout,
        capture_output=True, text=True,
    )
    if propose_result.returncode != 0:
        print(f"Propose failed: {propose_result.stderr}", file=sys.stderr)
        sys.exit(1)

    proposals = json.loads(propose_result.stdout)

    # Print summary
    skills = scan.get("skills", {})
    hooks = scan.get("hooks", {})
    agents = scan.get("agents", {})
    mcps = scan.get("mcps", {})

    total = skills.get("count", 0)
    with_int = len(skills.get("with_integration", []))
    pct = (with_int / total * 100) if total else 0

    print("=== Ecosystem Health ===")
    print(f"Skills:       {total} ({with_int} with ## Integration = {pct:.0f}%)")
    print(f"Hook events:  {hooks.get('event_types', 0)} types, {hooks.get('total_entries', 0)} entries")
    print(f"Agents:       {agents.get('count', 0)} ({agents.get('mapped_skills', 0)} mapped)")
    print(f"MCPs:         {mcps.get('count', 0)} servers")
    print(f"CLI tools:    {', '.join(scan.get('cli_tools', {}).get('installed', []))}")
    print()
    print(f"=== Proposals: {proposals['total_proposals']} ===")
    for t, c in proposals.get("by_type", {}).items():
        print(f"  {t}: {c}")

    high = [p for p in proposals.get("proposals", []) if p.get("priority") == "high"]
    if high:
        print(f"\n=== HIGH Priority ({len(high)}) ===")
        for p in high:
            print(f"  - {p.get('description', '')}")


if __name__ == "__main__":
    main()
