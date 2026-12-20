"""Content report (Echo): how often each phrase appears, in which worlds and relations, slang density, episode sizes.
Printed by build_content.py; warnings never block the build."""
from collections import defaultdict


def _lines(pack):
    nodes = pack.get("nodes") or {}
    if pack["type"] == "deck":
        nodes = {f"{c['id']}:{k}": n for c in pack["cards"] for k, n in c["nodes"].items()}
    for nid, n in nodes.items():
        if n["t"] in ("msg", "say", "scene") and n.get("text"):
            yield n, (pack.get("cast", {}).get(n.get("from") or n.get("th") or "", {}) or {}).get("rel") or pack.get("rel") or "other"
        for o in n.get("opts", []) if n["t"] == "choice" else []:
            yield o, (pack.get("cast", {}).get(n.get("th") or "", {}) or {}).get("rel") or pack.get("rel") or "other"


def report(stories, phrase_packs, verbose=False):
    phrases = {it["id"]: it for p in phrase_packs for it in p["items"]}
    seen = defaultdict(lambda: {"n": 0, "worlds": set(), "ctx": set(), "alts": 0})
    print("\nEpisode report")
    for p in stories:
        lines = slang = chunks = alts = words = 0
        for obj, rel in _lines(p):
            lines += 1
            words += len(obj["text"].split())
            for variant, is_alt in [(obj, False)] + [(a, True) for a in obj.get("alts", [])]:
                for g in variant.get("gl", []):
                    s = seen[g[1]]
                    if is_alt:
                        s["alts"] += 1
                        alts += 1
                        continue
                    s["n"] += 1; s["worlds"].add(p.get("world", p["id"])); s["ctx"].add(f"{p.get('world', 'deck')}/{rel}")
                    chunks += 1
                    if phrases.get(g[1], {}).get("reg") == "slang":
                        slang += 1
        warn = []
        if p["type"] == "episode" and not 300 <= words <= (4000 if p.get("stops") else 2000):
            warn.append(f"{words} words across all branches (aim 300–2000; trips up to 4000)")
        if slang > 4:
            warn.append(f"{slang} slang chunks (aim ≤ 4)")
        print(f"  {p['id']:<20} {lines:>4} lines {words:>5} words  {chunks:>3} chunks  {alts:>2} echo alts  {slang} slang" + ("  ⚠ " + "; ".join(warn) if warn else ""))
    multi = [i for i, s in seen.items() if len(s["ctx"]) >= 2]
    worlds2 = [i for i, s in seen.items() if len(s["worlds"]) >= 2]
    orphans = [i for i, s in seen.items() if s["n"] == 1 and not s["alts"]]
    print(f"\nEcho: {len(seen)} phrases used · {len(multi)} in 2+ situations · {len(worlds2)} in 2+ worlds · {len(orphans)} seen only once (no echo yet)")
    if verbose:
        for i in sorted(worlds2):
            print("  ", i, sorted(seen[i]["ctx"]))
