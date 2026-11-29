#!/usr/bin/env python3
"""The gate of the gen-rsdc-skill skill: the files that a run must not change.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py --record
  python gate.py --compare <Working Dir>/step_0.yaml

--record, in Step 0, prints the fingerprint of each guarded file as JSON: Step 0 saves it in
step_0.yaml as `fingerprints`.
--compare, in Step 12, reads `fingerprints` from that step_0.yaml, and compares each one with the
file now.
--common gives the root of the common skill group; without it, the root is the skill group that
holds this script.

The guarded files are the RSDC standard, the RSDC template and its twin, the Source Scanner and the
RSDC Checker. A fingerprint is the first 12 hex digits of the SHA-256 of the bytes of the file.
Each rule gives one line for each file, [PASS] or [FAIL], and the last line gives the verdict.
Exit status: 0 no FAIL; 2 a FAIL; 1 a bad argument or a step_0.yaml that cannot be read.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

GUARDED = {
    'RSDC standard': 'references/RSDC-Standard.md',
    'RSDC template': 'skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md',
    'RSDC template twin': 'skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp-tw.md',
    'Source Scanner': 'skills/compile-skill/scripts/scan_source.py',
    'RSDC Checker': 'scripts/check_rsdc.py',
}


def fingerprint(path: Path):
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()[:12]
    except OSError:
        return None


def recorded(step0: Path) -> dict:
    """The fingerprints of step_0.yaml: the lines under `fingerprints:`, as `  <path>: <hash>`."""
    try:
        text = step0.read_text(encoding='utf-8')
    except OSError as e:
        sys.exit(f'cannot read {step0}: {e}')
    m = re.search(r'^fingerprints:\s*\n((?:[ \t]+.*\n?)*)', text, re.M)
    if not m:
        sys.exit(f'{step0} has no fingerprints: Step 0 saves them from gate.py --record')
    out = {}
    for ln in m.group(1).splitlines():
        if (kv := re.match(r"\s+['\"]?([^'\":]+)['\"]?:\s*['\"]?([0-9a-f]+|null)['\"]?\s*$", ln)):
            out[kv.group(1)] = None if kv.group(2) == 'null' else kv.group(2)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the gen-rsdc-skill skill.')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--record', action='store_true', help='print the fingerprints, for step_0.yaml')
    g.add_argument('--compare', type=Path, help='the step_0.yaml whose fingerprints are compared')
    ap.add_argument('--common', type=Path, help='the root of the common skill group')
    a = ap.parse_args()
    common = (a.common or Path(__file__).resolve().parents[3]).resolve()
    now = {rel: fingerprint(common / rel) for rel in GUARDED.values()}
    if a.record:
        print(json.dumps(now, indent=1))
        return 0
    before = recorded(a.compare)
    fails = 0
    for name, rel in GUARDED.items():
        if rel not in before:
            print(f'[FAIL] rule 1: {rel} - step_0.yaml has no fingerprint of the {name}: run Step 0 again')
            fails += 1
        elif before[rel] == now[rel]:
            print(f'[PASS] rule 1: {rel} is as Step 0 recorded it')
        else:
            print(f'[FAIL] rule 1: {rel} changed during the run ({before[rel]} -> {now[rel]}) - '
                  f'the run must not change the {name}: tell the user, and settle the change in a change of its own')
            fails += 1
    print(f'verdict: {"FAIL" if fails else "PASS"} - {len(GUARDED)} file(s), {fails} failure(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
