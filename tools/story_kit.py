"""Tiny authoring kit for Unmute episode packs.
Write stories as Python calls; build_content.py turns them into JSON content packs.
Node types: msg (a character's line), say (Narak's fixed line), choice, read (subtext question),
wait, gate, scene (narration), event (draw from a deck), ret (return from an event card), end.
"""
import json, os


def L(text, tr, *gl, **extra):
    """A line written together with its Chinese: L("English", "中文", ("surface", "chunk-id", "这里的意思"), ...).
    extra: x=[...], alts=[L(...), ...] (Echo: other wordings of the same line)."""
    d = {"text": text, "tr": tr, "gl": [list(g) for g in gl]}
    d.update(extra)
    return d


class Story:
    def __init__(self, **meta):
        self.meta = meta
        self.nodes = {}

    def _add(self, nid, node):
        assert nid not in self.nodes, f"duplicate node {nid}"
        self.nodes[nid] = node
        return nid

    def chat(self, nid, lines, nxt, th=None):
        """lines: [(speaker, text) or (speaker, text, {extra})]; speaker 'me' = Narak. Ids nid, nid.2, nid.3…"""
        ids = [nid if i == 0 else f"{nid}.{i+1}" for i in range(len(lines))]
        for i, ln in enumerate(lines):
            who, text = ln[0], ln[1]
            extra = ln[2] if len(ln) > 2 else {}
            nx = ids[i + 1] if i + 1 < len(lines) else nxt
            node = {"t": "say" if who == "me" else "msg", "next": nx}
            node.update(text if isinstance(text, dict) else {"text": text})
            if who != "me":
                node["from"] = who
            if th:
                node["th"] = th
            node.update(extra)
            self._add(ids[i], node)
        return nid

    def scene(self, nid, paragraphs, nxt, extra=None):
        ids = [nid if i == 0 else f"{nid}.{i+1}" for i in range(len(paragraphs))]
        for i, p in enumerate(paragraphs):
            node = {"t": "scene", "next": ids[i + 1] if i + 1 < len(paragraphs) else nxt}
            node.update(p if isinstance(p, dict) else {"text": p})
            if i == 0 and extra:
                node.update(extra)
            self._add(ids[i], node)
        return nid

    def choice(self, nid, opts, prompt=None, th=None, free=True):
        """opts: [(text, next, {tone, note, zh, x, set, fx, k})]"""
        out = []
        for o in opts:
            d = dict(o[0]) if isinstance(o[0], dict) else {"text": o[0]}
            d["next"] = o[1]
            if len(o) > 2:
                d.update(o[2])
            out.append(d)
        node = {"t": "choice", "opts": out, "free": free}
        if prompt:
            node["prompt"] = prompt
        if th:
            node["th"] = th
        return self._add(nid, node)

    def read(self, nid, q, readings, nxt, th=None, zh=None):
        """readings: [(text, 'likely'|'possible'|'unlikely', why)]"""
        node = {"t": "read", "q": q, "opts": [{"text": r[0], "fit": r[1], "why": r[2]} for r in readings], "next": nxt}
        if th:
            node["th"] = th
        if zh:
            node["zh"] = zh
        return self._add(nid, node)

    def wait(self, nid, label, hours, nxt, th=None):
        node = {"t": "wait", "label": label, "hours": hours, "next": nxt}
        if th:
            node["th"] = th
        return self._add(nid, node)

    def gate(self, nid, cond, then, otherwise):
        return self._add(nid, {"t": "gate", "if": cond, "then": then, "else": otherwise})

    def event(self, nid, deck, nxt):
        return self._add(nid, {"t": "event", "deck": deck, "next": nxt})

    def ret(self, nid):
        return self._add(nid, {"t": "ret"})

    def end(self, nid, title, text, hidden=False, zh=None):
        node = {"t": "end", "title": title, "text": text}
        if hidden:
            node["hidden"] = True
        if zh:
            node["zh"] = zh
        return self._add(nid, node)

    def pack(self):
        return {**self.meta, "nodes": self.nodes}


def write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
