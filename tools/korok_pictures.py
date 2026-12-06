"""The in-game map's Korok pictures: each Korok Seed's screenshot from Zelda Dungeon's wiki (their work: fetched on this
machine at Set up, never shipped), shrunk to a small JPEG named by the check's flag hash, into <Savage Wind>/ap_pictures
(outside the overlay, so a rebuild keeps them). runtime/ui/ap_client.mm shows the one under the cursor.
tools/korok_pictures.json: which picture is which Korok (matched by place once, from Zelda Dungeon's map).
Usage: python -I tools/korok_pictures.py "<Savage Wind folder>\""""
import hashlib
import io
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WIKI = "https://www.zeldadungeon.net/wiki/images"
WIDTH = 480  # (the stored picture: sharp at the hover panel's size; ~40 KB each)


def url(name):
    h = hashlib.md5(name.encode()).hexdigest()  # (MediaWiki's folders: the file name's md5)
    return f"{WIKI}/{h[0]}/{h[:2]}/{name}"


def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": "BotW-AP-launcher"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def fetch(job):
    name, dest = job
    try:
        im = get(url(name))  # (the full screenshot, shrunk here: their thumbnails are only 200 wide)
        if im.width > WIDTH:
            im = im.resize((WIDTH, round(WIDTH * im.height / im.width)), Image.LANCZOS)
        im.save(dest + ".part", "JPEG", quality=90)
        os.replace(dest + ".part", dest)
        return True
    except Exception as e:  # (one missing picture is no reason to stop Set up)
        print(f"  {name}: {e}")
        return False


def main(sw):
    out = os.path.join(sw, "ap_pictures")
    os.makedirs(out, exist_ok=True)
    locs = json.load(open(os.path.join(HERE, "..", "worlds", "botw", "data", "locations.json"), encoding="utf8"))
    hashes = {l["name"]: l["hash"] for l in locs}
    pics = json.load(open(os.path.join(HERE, "korok_pictures.json"), encoding="utf8"))
    jobs = [(f, os.path.join(out, f"{hashes[n]:08x}.jpg")) for n, f in pics.items() if n in hashes]
    todo = [j for j in jobs if not os.path.exists(j[1]) or Image.open(j[1]).width < WIDTH]  # (older, smaller ones too)
    print(f"Korok pictures: {len(jobs) - len(todo)} already here, fetching {len(todo)}")
    with ThreadPoolExecutor(4) as pool:
        got = sum(pool.map(fetch, todo))
    print(f"Korok pictures: {got} of {len(todo)} fetched -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
