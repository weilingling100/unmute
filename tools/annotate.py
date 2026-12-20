"""Tap to Understand · merges per-line Chinese aid into episode/deck packs and builds the glossary pack.
Node fields written: tr = whole-line Chinese translation; gl = [[surface, chunkId, contextNote], ...]."""
from content_gloss import G
from content_gloss_ex import EX
from content_phrases import P
from content_zh_textme import L as L1
from content_zh_passport import L as L2
from content_gloss_s2 import G as G2
from content_gloss_office import G as G3
from content_gloss_sicily import G as G4
from content_gloss_office2 import G as G5
from content_gloss_passport2 import G as G6
from content_gloss_v24 import G as G7
from content_gloss_v25 import G as G8

# glossary modules -> their own phrase packs (one per content batch)
GLOSSARIES = [("phrases-story", "Story chunks · Season 1", G, EX), ("phrases-textme-s2", "Story chunks · Text Me Season 2", G2, {}), ("phrases-office-s1", "Story chunks · Office Hours Season 1", G3, {}), ("phrases-sicily", "Story chunks · Sicily in Winter", G4, {}), ("phrases-office-s1b", "Story chunks · Office Hours Season 1 (3–8)", G5, {}), ("phrases-passport2", "Story chunks · Passport trips 3–8", G6, {}), ("phrases-v24", "Story chunks · 2.4 (Text Me, Office Hours, Passport)", G7, {}), ("phrases-v25", "Story chunks · Maple Street & Between the Lines", G8, {})]
ALL_G = {**G, **G2, **G3, **G4, **G5, **G6, **G7, **G8}

LINES = {**L1, **L2}
CORE = {p[0] for p in P}


def cid(i):
    return i if i.startswith("p.") else "g." + i


def _check_inline(obj, where, problems, used):
    """Lines written with L(...): Chinese is already on the line; normalise chunk ids and check them."""
    if not obj.get("tr"):
        problems.append(f"{where}: no Chinese for {obj.get('text')!r}")
    gl = []
    for surface, i, ctx in obj.get("gl", []):
        full = cid(i)
        if full not in CORE and i not in ALL_G:
            problems.append(f"{where}: unknown chunk {i}")
        if surface not in obj["text"] and "{slot}" not in obj["text"]:
            problems.append(f"{where}: {surface!r} not found in {obj['text']!r}")
        if not ctx:
            problems.append(f"{where}: chunk {i} has no context note")
        gl.append([surface, full, ctx])
        used.add(full)
    if gl:
        obj["gl"] = gl
    else:
        obj.pop("gl", None)
    for k, a in enumerate(obj.get("alts", [])):
        _check_inline(a, f"{where}~alt{k + 1}", problems, used)


def _apply(obj, text, where, problems, used):
    if "tr" in obj:
        return _check_inline(obj, where, problems, used)
    if text not in LINES:
        problems.append(f"{where}: no Chinese for {text!r}")
        return
    tr, chunks = LINES[text]
    obj["tr"] = tr
    gl = []
    for surface, i, ctx in chunks:
        full = cid(i)
        if full not in CORE and i not in ALL_G:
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


def glossary_packs(used, problems):
    out = []
    for pid, title, table, ex_extra in GLOSSARIES:
        items = []
        for i, (text, en, zh, reg, tone, ex) in table.items():
            if "g." + i not in used:
                problems.append(f"glossary {i} is never used in a story line")
            ex = ex or ex_extra.get(i, "")
            if not ex:
                problems.append(f"glossary {i} has no example")
            items.append({"id": "g." + i, "text": text, "en": en, "zh": zh, "reg": reg, "tone": tone, "ex": ex, "lex": True})
        out.append({"id": pid, "type": "phrases", "version": 1, "title": title, "items": items})
    tables = [G, G2, G3, G4, G5, G6, G7, G8]
    dup = {k for i, a in enumerate(tables) for b in tables[i + 1:] for k in set(a) & set(b)}
    if dup:
        problems.append(f"glossary ids defined twice: {sorted(dup)} (reuse the existing entry instead)")
    return out


def glossary_pack(used, problems):
    return glossary_packs(used, problems)[0]
