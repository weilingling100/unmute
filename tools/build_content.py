"""Build all content packs: python3 tools/build_content.py  (writes content/*.json + content/manifest.json)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from story_kit import write
from content_phrases import phrase_pack
from content_textme import packs as textme
from content_passport import run1, deck
from content_overheard import overheard_pack
from annotate import annotate, glossary_pack

ROOT = os.path.join(os.path.dirname(__file__), "..", "content")
files = []

def out(name, obj):
    write(os.path.join(ROOT, name), obj)
    files.append(name)

problems, used = [], set()
stories = [*textme(), run1(), deck()]
for p in stories:
    annotate(p, problems, used)
gloss = glossary_pack(used, problems)
if problems:
    sys.exit("Tap to Understand annotation problems:\n  " + "\n  ".join(problems))

out("phrases-core.json", phrase_pack())
out("phrases-story.json", gloss)
for p in stories:
    out(p["id"] + ".json", p)
out("overheard-core.json", overheard_pack())
write(os.path.join(ROOT, "manifest.json"), {
    "note": "Built-in content packs. Add a file name here, or import packs from Settings → Data & content. No code changes needed.",
    "packs": files,
})
print("wrote", len(files), "packs")
