"""Builds dist/BotW AP Launcher.exe: one file with the launcher, the overlay tools, the world's data and the payload
(the Archipelago build of Savage Wind and botw.apworld). No game files go in: they are read from the player's own.

    botw_ap/.venv/Scripts/python launcher/build_launcher.py
"""
import ast
import glob
import hashlib
import os
import shutil
import subprocess
import sys

import PyInstaller.__main__

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOOLS = os.path.join(ROOT, "tools")
PAYLOAD = os.path.join(HERE, "payload")

# the payload's apworld is made here (a copy left from an older version would be installed over the player's newer one)
subprocess.run([sys.executable, os.path.join(ROOT, "build.py"), PAYLOAD], check=True)
exe = open(os.path.join(PAYLOAD, "savagewind.exe"), "rb").read()
ver = open(os.path.join(PAYLOAD, "savagewind.exe.version")).read().strip()
if hashlib.sha256(exe).hexdigest() != open(os.path.join(PAYLOAD, "savagewind.exe.sha256")).read().strip():
    sys.exit("payload/savagewind.exe isn't the one its .sha256 names")
if ver.encode() not in exe:
    sys.exit(f"payload/savagewind.exe isn't Savage Wind {ver}")
# (a local build and Python's caches hold the paths, so the user name, of the PC they were made on: the exe is GitHub's)
if os.path.basename(os.path.expanduser("~")).encode() in exe:
    sys.exit("payload/savagewind.exe has this PC's paths in it: take the one from the savagewind-<version> release")
for d in glob.glob(os.path.join(TOOLS, "__pycache__")) + glob.glob(os.path.join(ROOT, "worlds", "**", "__pycache__"), recursive=True):
    shutil.rmtree(d)

# the tools run with runpy, so PyInstaller can't see what they import: every module they name goes in by hand
mods = set()
for p in glob.glob(os.path.join(TOOLS, "*.py")):
    for node in ast.walk(ast.parse(open(p, encoding="utf8").read())):
        if isinstance(node, ast.Import):
            mods.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            mods.add(node.module)

sep = os.pathsep
args = [os.path.join(HERE, "launcher.py"), "--name", "BotW AP Launcher", "--onefile", "--windowed", "--noconfirm",
        "--icon", os.path.join(HERE, "payload", "launcher.ico"),
        "--paths", HERE, "--paths", TOOLS,
        "--add-data", f"{TOOLS}{sep}tools",
        "--add-data", f"{os.path.join(ROOT, 'worlds', 'botw')}{sep}worlds/botw",
        "--add-data", f"{os.path.join(HERE, 'payload')}{sep}payload",
        "--collect-submodules", "evfl", "--collect-all", "oead",
        "--exclude-module", "__pycache__",
        "--distpath", os.path.join(ROOT, "dist"), "--workpath", os.path.join(ROOT, "build", "launcher"),
        "--specpath", os.path.join(ROOT, "build")]
for m in sorted(mods):
    args += ["--hidden-import", m]
print("hidden imports:", ", ".join(sorted(mods)))
PyInstaller.__main__.run(args)
print("->", os.path.join(ROOT, "dist", "BotW AP Launcher.exe"))
sys.exit(0)
