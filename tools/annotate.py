"""Tap to Understand · merges per-line Chinese aid into episode/deck packs and builds the glossary pack.
Node fields written: tr = whole-line Chinese translation; gl = [[surface, chunkId, contextNote], ...]."""
from content_gloss import G
from content_gloss_ex import EX
from content_phrases import P
from content_zh_textme import L as L1
from content_zh_passport import L as L2

LINES = {**L1, **L2}
CORE = {p[0] for p in P}


def cid(i):
    return i if i.startswith("p.") else "g." + i


def _apply(obj, text, where, problems, used):
    if text not in LINES:
        problems.append(f"{where}: no Chinese for {text!r}")
        return
    tr, chunks = LINES[text]
    obj["tr"] = tr
    gl = []
    for surface, i, ctx in chunks:
        full = cid(i)
        if full not in CORE and i not in G:
            problems.append(f"{where}: unknown chunk {i}")
        if surface not in text:
            problems.append(f"{where}: {surface!r} not found in {text!r}")
        gl.append([surface, full, ctx])
        used.add(full)
    if gl:
        obj["gl"] = gl


def annotate(pack, problems, used):
    def walk(nodes, prefix):
        for nid, n in nodes.items():
            if n["t"] in ("msg", "say", "scene") and n.get("text"):
                _apply(n, n["text"], f"{prefix}{nid}", problems, used)
            if n["t"] == "choice":
                for k, o in enumerate(n["opts"]):
                    _apply(o, o["text"], f"{prefix}{nid}#{k}", problems, used)
    if pack["type"] == "episode":
        walk(pack["nodes"], pack["id"] + ":")
    elif pack["type"] == "deck":
        for c in pack["cards"]:
            walk(c["nodes"], f"{pack['id']}/{c['id']}:")
    return pack


def glossary_pack(used, problems):
    items = []
    for i, (text, en, zh, reg, tone, ex) in G.items():
        if "g." + i not in used:
            problems.append(f"glossary {i} is never used in a story line")
        ex = ex or EX.get(i, "")
        if not ex:
            problems.append(f"glossary {i} has no example")
        items.append({"id": "g." + i, "text": text, "en": en, "zh": zh, "reg": reg, "tone": tone, "ex": ex, "lex": True})
    return {"id": "phrases-story", "type": "phrases", "version": 1, "title": "Story chunks · Tap to Understand", "items": items}
