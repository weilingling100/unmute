"""2.4 · extra Tap to Understand chunks and Echo wordings, added after the episodes are written."""
from story_kit import L


def tag(pk, surface, cid, note):
    for n in pk["nodes"].values():
        for o in [n, *(n.get("opts") or [])]:
            if surface in (o.get("text") or "") and "tr" in o:
                if not any(g[0] == surface for g in o.get("gl", [])):
                    o.setdefault("gl", []).append([surface, cid, note])
                return
    raise KeyError(f"{pk['id']}: '{surface}' not found")


def tag_card(deck, surface, cid, note):
    for c in deck["cards"]:
        try:
            return tag(c, surface, cid, note)
        except KeyError:
            pass
    raise KeyError(f"{deck['id']}: '{surface}' not found")


def alt(pk, nid, *alts):
    pk["nodes"][nid]["alts"] = list(alts)


TAGS = {
    "passport-layover": [("absolutely not", "absolutely-not", "坚决不行。"), ("Oh thank God", "thank-god", "谢天谢地。"), ("sensible", "sensible", "明智的、稳妥的（有时略显无聊）。"),
                         ("transfers", "transfer", "（地铁、航班）换乘、中转。"), ("very consistent", "consistent", "反讽：非常一致。"), ("a TED talk", "ted-talk", "TED 演讲——这里指“大道理”。"),
                         ("slight problem", "slight-problem", "“有个小问题”——通常并不小。"), ("Not for tourists", "not-for-tourists", "“不是给游客的”——当地人的推荐。"),
                         ("twelve percent less insane", "percent", "用夸张的数字开玩笑。"), ("supervises", "supervise", "监督——开玩笑地说猫。")],
    "passport-sakura": [("I walk slow and I complain fast", "complain", "幽默的自我介绍。"), ("Most people say", "most-people", "“大多数人会……”。"), ("grumpy", "grumpy", "脾气暴躁的、爱发牢骚的。"),
                        ("lol", "lol", "laugh out loud，“哈哈”。"), ("personally offended", "offended", "“被冒犯了”——夸张地表示不服气。"),
                        ("Many things have changed", "have-changed", "很多东西都变了。"), ("Smart question", "smart-question", "“问得好”。"), ("a good sign", "good-sign", "好兆头。"),
                        ("He's not entirely joking", "half-joking", "半开玩笑。"), ("That's enough feelings", "enough-feelings", "“感情抒发够了”——不好意思时的收尾。"), ("I have a reputation", "reputation", "我是有名声要维护的。")],
    "textme-s2-e4": [("cultural emergency", "emergency", "把小事说成紧急情况，开玩笑。"), ("patted my cheek", "pat", "轻拍。"), ("follow-up question", "follow-up", "追问。"),
                     ("taking notes", "taking-notes", "“我在记笔记”——表示认真听。"), ("bigger topic", "bigger", "更大的话题。"), ("very you", "very-you", "“很像你”。"),
                     ("cultural consultant", "consultant", "顾问——开玩笑的头衔。"), ("out of respect", "out-of-respect", "出于尊重。"), ("who am I", "who-am-i", "“我是谁”——惊讶于自己的变化。"),
                     ("extremely normal about it", "normal-about", "“我会表现得很正常”——其实很紧张。")],
    "textme-s2-e5": [("embarrassing is my whole brand", "on-brand", "“丢人是我的招牌”。"), ("two-person job", "two-person", "需要两个人做的事。"), ("I'll allow it", "allow-it", "“我允许了”——开玩笑的宽容。"),
                     ("in session", "in-session", "（会议）正在进行。"), ("very adult", "very-adult", "很成熟、很成年人的方式。"), ("it's a problem", "a-problem", "自嘲：这是个问题（指自己太投入）。")],
    "office-s2-e2": [("No promises", "no-promises", "不保证。"), ("I'm just saying", "just-saying", "我只是说说。"), ("Not mad", "not-mad", "“没生气”——让对方放心。")],
}
CARD_TAGS = {
    "jp-events": [("glows like a religious object", "glow", "像圣物一样发光——夸张。"), ("You have no regrets", "no-regrets", "毫不后悔。"), ("Thoroughly", "thoroughly", "彻底地、仔细地。"),
                  ("It was always going to end this way", "always-going", "“结局早就注定了”。"), ("good service is just the job", "just-the-job", "好服务只是本分。")],
}


def apply(pks):
    e = {p["id"]: p for p in pks}
    for pid, tags in TAGS.items():
        if pid in e:
            for t in tags:
                tag(e[pid], *t)
    for pid, tags in CARD_TAGS.items():
        if pid in e:
            for t in tags:
                tag_card(e[pid], *t)
    # Echo
    if "textme-s2-e4" in e:
        p = e["textme-s2-e4"]
        alt(p, "c1c", L("ngl that's the nicest thing a landlord has ever done for me", "说实话，这是房东为我做过最好的事", ("ngl", "p.ngl", "not gonna lie，Ethan 也会用网络缩写。")))
        alt(p, "r_space.2", L("it also doesn't help me at all. but I hear you", "也完全帮不到我。但我明白你的意思", ("I hear you", "p.i-hear-you", "接住你的话，但不同意也不反驳。")))
        alt(p, "m_tight", L("no worries. the air mattress will wait. it's very patient", "没关系。充气床垫会等你的。它很有耐心", ("no worries", "p.no-worries", "朋友之间的“没事”。")))
        alt(p, "f_back", L("thank you. that tracks. that's kind of why I'm telling you first", "谢谢你。说得通。这也是我先告诉你的原因", ("that tracks", "p.that-tracks", "“这就说得通了”。")))
    if "textme-s2-e5" in e:
        p = e["textme-s2-e5"]
        alt(p, "r_rule", L("deal. no pressure, but midnight decisions are now a two-person job", "成交。不给你压力，不过半夜的决定从此要两个人一起做", ("no pressure", "p.no-pressure", "其实是认真的规矩。")))
        alt(p, "m_a", L("ok that's a real answer. lowkey proud of you", "好，这是个真实的回答。有点为你骄傲", ("lowkey", "p.lowkey", "“有点、偷偷地”——其实很骄傲。")))
        alt(p, "f_joke", L("never. I'm swamped, but cheese consulting is remote now. I'll invoice you", "永远不会。我是很忙，不过奶酪咨询现在改远程了。我会给你开发票", ("I'm swamped", "p.swamped", "忙得要命。"), ("invoice", "invoice", "开账单。")))
    if "office-s2-e1" in e:
        p = e["office-s2-e1"]
        alt(p, "l_yes", L("No worries if not — but thank you! You're a rock star. 🌟", "不行也没关系——不过谢谢你！你是超级明星。🌟", ("No worries", "p.no-worries", "上司的客气话。"), ("rock star", "rock-star", "夸人能干。")))
        alt(p, "v_no", L("I hear you, and I understand completely. March it is! The children will make a banner anyway.", "我明白，完全理解。那就三月！孩子们反正还是会做一条横幅的。", ("I hear you", "p.i-hear-you", "接受你的拒绝。")))
        alt(p, "g_ask.2", L("Say yes to things you'll still care about in five years. For everything else: can I take a rain check?", "对五年后你还会在乎的事说“好”。其他所有事：能改天吗？", ("can I take a rain check?", "p.rain-check", "工作里也能用的委婉推迟。")))
    if "office-s2-e2" in e:
        p = e["office-s2-e2"]
        alt(p, "n_dm", L("Yeah. My bad. I think I said yes to like six things my first week. T-shirts and photo booth — I've got it.", "嗯。是我不对。我觉得我第一周大概答应了六件事。T恤和拍照区——交给我。", ("My bad", "p.my-bad", "新同事轻松认错。"), ("I've got it", "ive-got-it", "交给我吧。")))
        alt(p, "f_get", L("Thank you. This is exactly right — and I appreciate the heads-up about the shop. I wish everyone did this.", "谢谢。这样完全正确——也谢谢你提前告诉我店家的情况。我希望每个人都这样做。", ("heads-up", "p.heads-up", "提前告知。")))
    if "passport-layover" in e:
        p = e["passport-layover"]
        alt(p, "l_join", L("Oh thank God. I'm down. I'm texting my mom that I made a responsible adult friend.", "谢天谢地。我加入。我要给我妈发消息，说我交了一个负责任的成年人朋友。", ("I'm down", "p.im-down", "爽快答应。")))
        alt(p, "m_tea", L("Tiny suitcase! Ha! No worries — no carpet. Only tea and the truth: you are a good negotiator.", "小箱子！哈！没关系——不买地毯。只有茶和真心话：你很会谈判。", ("No worries", "p.no-worries", "地毯商也很大度。")))
        alt(p, "lv_honest", L("Huh. That tracks. Nobody's said that to me. Everyone wants it to be a TED talk.", "嗯。说得通。从来没人这么跟我说过。每个人都希望它是一场 TED 演讲。", ("That tracks", "p.that-tracks", "被说中了。")))
    if "passport-sakura" in e:
        p = e["passport-sakura"]
        alt(p, "h_ok", L("omg that's so him. no way, he's smiling?? he hasn't really traveled since grandma. this means a lot", "天哪，太像他了。不会吧，他在笑？？奶奶走了以后他就没真正旅行过。这对我意义很大", ("no way", "p.no-way", "惊喜：“不会吧”。"), ("this means a lot", "means-a-lot", "意义重大。")))
        alt(p, "e_a", L("Don't. I mean it. I have a reputation. — Thank you.", "别说了。我是认真的。我是有名声要维护的。——谢谢你。", ("I mean it", "i-mean-it", "强调认真。")))
    return pks
