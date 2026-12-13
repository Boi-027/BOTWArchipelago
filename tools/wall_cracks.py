"""worlds/botw/data/logic.json: a chest or Korok Seed at a cracked wall (WallCrack, opened by a bomb) needs Remote Bombs.
Run after tools/logic_data.py (it rewrites logic.json from sources that don't know these walls).
Usage: botw_ap/.venv/Scripts/python -I tools/wall_cracks.py "<Savage Wind>/extracted"
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nin  # noqa: E402
from shops import field_units  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "worlds", "botw", "data")
BOMB = "Progressive Remote Bomb"
REACH = 4.0  # (metres, in 3D: the check is behind the crack, not just near one)


def main(ex):
    cracks, at = [], {}
    for _, _, _, raw in field_units(ex):
        for o in nin.byml(raw).get("Objs", []):
            t = [float(v) for v in o["Translate"]]
            if o["UnitConfigName"] == "WallCrack":
                cracks.append(t)
            at[int(o["HashId"]) & 0xFFFFFFFF] = t
    field = nin.byml(open(os.path.join(ex, "aoc1", "Map", "MainField", "Static.smubin"), "rb").read())
    korok = {k["Flag"]: [k["Translate"][a] for a in "XYZ"] for k in field["KorokLocation"]}
    locs = json.load(open(os.path.join(DATA, "locations.json"), encoding="utf8"))
    path = os.path.join(DATA, "logic.json")
    logic = json.load(open(path, encoding="utf8"))
    added = []
    for l in locs:
        if l["category"] not in ("Chest", "Korok"):
            continue
        tail = l["flag"].rsplit("_", 1)[-1]
        p = korok.get(l["flag"]) or (at.get(int(tail)) if tail.isdigit() else None)
        if p is None or min(math.dist(p, c) for c in cracks) > REACH:
            continue
        want = logic.setdefault(l["name"], {"all": [], "any": []})
        if BOMB not in want["all"]:
            want["all"] = sorted(want["all"] + [BOMB])
            added.append(l["name"])
    json.dump(logic, open(path, "w", encoding="utf8", newline="\n"), indent=0, sort_keys=True)
    print(f"wall cracks: {len(cracks)}; Remote Bombs added to {len(added)} checks")


if __name__ == "__main__":
    main(sys.argv[1])
