"""2.5 · extra chunks and Echo wordings for Maple Street and Between the Lines."""
from story_kit import L
from post24 import alt


def tag_all(pk, surface, cid, note):
    hits = 0
    for n in pk["nodes"].values():
        for o in [n, *(n.get("opts") or [])]:
            if surface in (o.get("text") or "") and "tr" in o and not any(g[0] == surface for g in o.get("gl", [])):
                o.setdefault("gl", []).append([surface, cid, note]); hits += 1
    if not hits:
        raise KeyError(f"{pk['id']}: '{surface}' not found")


TAGS = {
    "lines-e1": [("Love that.", "love-that", "真喜欢还是客气？看她接下来做什么。"), ("Mostly", "mostly-joke", "“基本上”——玩笑里藏着一点真话。")],
    "lines-e2": [("It's a choice", "its-a-choice", "“这是一种选择”——我可不会这么做。"), ("quote", "per-quote", "“原话是”。"), ("no worries", "p.no-worries", "嘴上说别担心，其实很担心。")],
    "lines-e3": [("Interesting choice", "its-a-choice", "“有意思的选择”——通常是批评，但要看下文。"), ("very brave", "brave", "说衣服“勇敢”= 我可不敢穿。")],
    "lines-e5": [("That happened", "that-happened", "冷幽默：搞砸了，过去吧。"), ("cool cool cool", "cool-cool", "飞快地说三遍 cool——其实慌了。")],
    "lines-e8": [("we should grab coffee sometime", "grab-coffee", "通常是客套，但要看语境。")],
    "lines-e9": [("It's fine", "its-fine", "说两遍“没事”，就是有事。")],
    "lines-e10": [("Big night", "big-night", "大日子。"), ("Love that.", "love-that", "这一次是真心的那种。")],
}


def apply(pks):
    e = {p["id"]: p for p in pks}
    for pid, tags in TAGS.items():
        for t in tags:
            tag_all(e[pid], *t)
    alt(e["maple-e1"], "j_yes", L("10am. no pressure, but wear comfortable shoes. it's going to be emotional", "上午10点。不给你压力，不过穿舒服的鞋。会很激动人心的", ("no pressure", "p.no-pressure", "朋友间的随口一说。")))
    alt(e["maple-e3"], "i_polite", L("No worries, hon! It's my favorite day of the year. Don't tell Christmas.", "没事的，亲爱的！这是我一年里最喜欢的一天。别告诉圣诞节。", ("No worries", "p.no-worries", "邻居之间的客气话。"), ("hon", "hon", "honey 的简称。")))
    alt(e["maple-e4"], "b_solo", L("lowkey just yourself and an appetite. ok and maybe rolls. store-bought is GREAT", "其实就带你自己和好胃口。好吧，也许再带点面包卷。现成的最好了", ("lowkey", "p.lowkey", "“其实、有点”——年轻人口头禅。"), ("store-bought", "store-bought", "店里买的。")))
    alt(e["maple-e7"], "r_card", L("Oh, no worries — found it. Refund or exchange? Honestly, get the newer one. This model is, um, a known situation.", "哦，没关系——找到了。退款还是换货？说实话，换个新款吧。这个型号嘛，嗯，是个众所周知的问题。", ("no worries", "p.no-worries", "店员的“没事”。"), ("a known situation", "known-situation", "委婉地说有问题。")))
    alt(e["maple-e9"], "a_jess", L("I've got her. Heads-up: go keep an eye on the punch. Somebody's been looking at it funny.", "我来照顾她。提醒一下：去盯着潘趣酒。有人一直用奇怪的眼神看着它。", ("Heads-up", "p.heads-up", "提前告知。"), ("keep an eye on", "keep-eye", "盯着。")))
    alt(e["lines-e1"], "lunch_ok", L("Great! I'm down. Taco truck. It's the only thing I know in this city, so prepare to be underwhelmed.", "太好了！走吧。卷饼餐车。那是我在这座城市唯一知道的地方，所以准备好失望吧。", ("I'm down", "p.im-down", "爽快答应。"), ("underwhelmed", "underwhelmed", "失望。")))
    alt(e["lines-e5"], "gb_fix", L("…the setup. oh my god. ngl the setup is two pages too long. you're right", "……铺垫。天哪。说实话，铺垫长了两页。你说得对", ("ngl", "p.ngl", "not gonna lie。"), ("the setup", "setup", "笑话的铺垫。")))
    alt(e["lines-e6"], "ap_yes.2", L("Hey. That's fair, and thank you. Honestly, the fact that you came over means more than the joke. It was a pretty good joke, though.", "嘿。你说得对，谢谢你。说真的，你特意过来比那个笑话本身更有意义。不过那笑话还挺好笑的。", ("That's fair", "p.fair", "接受道歉。")))
    alt(e["lines-e8"], "g_stay", L("You think? …Okay. Let me circle back on that. Thanks for the nine-dollar coffee. I mean, I paid. But thanks.", "你觉得？……好吧。我回头再想想。谢谢这杯九美元的咖啡。我是说，是我付的钱。不过还是谢谢。", ("circle back", "p.circle-back", "职场用语，这里用在了生活里。")))
    return pks


def auto_tag(pks, glossary, core):
    """Tag multi-word phrases that already have a glossary or core entry, so they recur (Echo) across worlds."""
    import re
    cands = []
    for cid, v in glossary.items():
        ph = v[0]
        if any(ch in ph for ch in "()/…?!"):
            continue
        ph = ph.strip(" .,")
        if len(ph.split()) >= 2:
            cands.append((ph, cid))
    for cid, ph in core:
        ph = ph.strip(" .,?!")
        if len(ph.split()) >= 2 and not any(ch in ph for ch in "()/…"):
            cands.append((ph, cid))
    skip = {"p.youre-on", "on-it", "call-it", "and-everything", "kind-of"}   # same words, different meaning here
    cands = [c for c in cands if c[1] not in skip]
    cands.sort(key=lambda c: -len(c[0]))
    added = 0
    for pk in pks:
        for n in pk["nodes"].values():
            for o in [n, *(n.get("opts") or [])]:
                t = o.get("text") or ""
                if "tr" not in o or not isinstance(t, str):
                    continue
                have = o.setdefault("gl", [])
                for ph, cid in cands:
                    if any(g[1] == cid for g in have):
                        continue
                    m = re.search(r"(?<![A-Za-z'])" + re.escape(ph) + r"(?![A-Za-z'])", t, re.I)
                    if m and not any(m.group(0) in g[0] or g[0] in m.group(0) for g in have):
                        have.append([m.group(0), cid, glossary[cid][2] if cid in glossary else core_zh.get(cid, "")])
                        added += 1
    return added


core_zh = {}
