#!/usr/bin/env python3
"""Replace the sample numbers in data.json with new made-up values.

Used by an hourly scheduled task to test that updates pushed to GitHub
show up on the GitHub Pages site. The numbers are random, not real data.
"""
import json
import random
from datetime import datetime, timezone
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "data.json"
data = json.loads(path.read_text())

data["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
for team in data["teams"]:
    team["open"] = random.randint(5, 80)
    team["metPct"] = random.randint(45, 99)

# Keep the one-team-per-line layout of the original file.
rows = ",\n".join(
    "    { "
    + f'"name": {json.dumps(t["name"])},'.ljust(23)
    + f' "open": {t["open"]}, "metPct": {t["metPct"]} }}'
    for t in data["teams"]
)
path.write_text(
    "{\n"
    f'  "updated": {json.dumps(data["updated"])},\n'
    f'  "note": {json.dumps(data["note"])},\n'
    '  "teams": [\n'
    f"{rows}\n"
    "  ]\n"
    "}\n"
)
for t in data["teams"]:
    print(f'{t["name"]}: open {t["open"]}, met {t["metPct"]}%')
