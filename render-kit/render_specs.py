"""Vyrenderuje zadané specy do posts/. Použitie: python render-kit/render_specs.py specs/2026-W50.json [specs/2026-W50-MM.json ...]"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for s in sys.argv[1:]:
    if not os.path.isfile(s):
        continue
    d = json.load(open(s, encoding="utf-8"))
    w = d["week"]
    if s.endswith("-MM.json"):
        out = f"posts/{w}/MM"
        shutil.rmtree(out, ignore_errors=True)
        subprocess.run([sys.executable, os.path.join(HERE, "render_mm.py"), s, out, "jpg"], check=True)
    else:
        for p in d["posts"]:
            shutil.rmtree(f"posts/{w}/{p['sk']}", ignore_errors=True)
        subprocess.run([sys.executable, os.path.join(HERE, "render_wb.py"), s, "posts"], check=True)
