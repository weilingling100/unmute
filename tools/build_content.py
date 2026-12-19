"""Build all content packs: python3 tools/build_content.py  (writes content/*.json + content/manifest.json)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from story_kit import write
from content_phrases import phrase_pack
from content_textme import packs as textme
from content_passport import run1, deck
from content_overheard import overheard_pack

ROOT = os.path.join(os.path.dirname(__file__), "..", "content")
files = []

def out(name, obj):
    write(os.path.join(ROOT, name), obj)
    files.append(name)

out("phrases-core.json", phrase_pack())
for p in textme():
    out(p["id"] + ".json", p)
out("passport-run1.json", run1())
out("eu-events.json", deck())
out("overheard-core.json", overheard_pack())
write(os.path.join(ROOT, "manifest.json"), {
    "note": "Built-in content packs. Add a file name here, or import packs from Settings → Data & content. No code changes needed.",
    "packs": files,
})
print("wrote", len(files), "packs")
