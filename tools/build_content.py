"""Build all content packs: python3 tools/build_content.py  (writes content/*.json + content/manifest.json)

Versions: `version` = story STRUCTURE (nodes, choices, flags). Change it only when the graph changes;
a saved run of that episode then restarts. `rev` = content REVISION (typos, translations, notes, examples):
bump it for every fix — saved runs keep going and show the corrected text.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from story_kit import write
from content_phrases import phrase_pack
from content_textme import packs as textme
from content_textme_s2 import packs as textme_s2
from content_office import packs as office, world as office_world
from content_passport import run1, deck
from content_office2 import packs as office2
from content_passport2 import packs as passport2
from content_textme_s2b import packs as textme_s2b
from content_office3 import packs as office3
from content_passport3 import packs as passport3
import post24
import content_maple, content_lines, post25
from content_sicily import packs as sicily
import json
from content_overheard import overheard_pack
from annotate import annotate, glossary_packs
from report import report

ROOT = os.path.join(os.path.dirname(__file__), "..", "content")
files = []

def out(name, obj):
    write(os.path.join(ROOT, name), obj)
    files.append(name)

problems, used = [], set()
stories = [*textme(), *textme_s2(), *office(), *office2(), *textme_s2b(), *office3(), run1(), deck(), *sicily(), *passport2(), *passport3()]
stories = post24.apply(stories)
new_worlds = [content_maple.world(), content_lines.world()]
_new = post25.apply([p for p in content_maple.packs() + content_lines.packs() if p.get('type') != 'world'])
from content_phrases import P as _P
from annotate import ALL_G as _ALL
post25.core_zh.update({row[0]: row[3] for row in _P})
print("auto-tagged", post25.auto_tag(_new, _ALL, [(row[0], row[1]) for row in _P]), "recurring phrases in Maple Street / Between the Lines")
stories += _new
for p in stories:
    annotate(p, problems, used)
glosses = glossary_packs(used, problems)
if problems:
    sys.exit("Content problems:\n  " + "\n  ".join(problems))

out("phrases-core.json", phrase_pack())
for g in glosses:
    out(g["id"] + ".json", g)
out("world-office.json", office_world())
for w in new_worlds:
    out(w["id"] + ".json", w)
for p in stories:
    out(p["id"] + ".json", p)
out("overheard-core.json", overheard_pack())
write(os.path.join(ROOT, "manifest.json"), {
    "note": "Built-in content packs. Add a file name here, or import packs from Settings → Data & content. No code changes needed.",
    "packs": files,
})
print("wrote", len(files), "packs")

# Standalone expansion bundle: one JSON file that Settings → Data & content can import as is.
DIST = os.path.join(os.path.dirname(__file__), "..", "dist")
os.makedirs(DIST, exist_ok=True)
bundle = [p for p in stories if p["id"].startswith(("passport-sicily", "sicily-"))] + [g for g in glosses if g["id"] == "phrases-sicily"]
with open(os.path.join(DIST, "unmute-passport-sicily-in-winter.json"), "w", encoding="utf-8") as f:
    json.dump(bundle, f, ensure_ascii=False)
print("bundle: dist/unmute-passport-sicily-in-winter.json ·", len(bundle), "packs")
report(stories, [phrase_pack(), *glosses], verbose="-v" in sys.argv)
