"""Between the Lines · a parallel life: Narak spends a season as the language and culture consultant in a Los Angeles sitcom writers' room.
Mechanic: "takes". At key lines you choose how you take what someone said; the story follows your reading.
What they actually meant is revealed only at the end of the episode. Everyone here is fictional.
Season 1 "Pilot Season" (1–5), Season 2 "Picked Up" (6–10).
"""
from story_kit import Story, L

TEXT = {"mail": {"subject": "", "via": "Text"}}
SLACK = {"mail": {"subject": "", "via": "Writers' room chat"}}

CAST = {
    "dana": {"name": "Dana", "bio": "Showrunner. Deadpan. Says \"love that\" in at least four different ways.", "color": "#3D405B", "rel": "boss", "reg": ["neutral", "work", "casual", "playful"]},
    "theo": {"name": "Theo", "bio": "Head writer. Korean-American, from Fresno. Apologizes for his jokes before telling them. They're great.", "color": "#2A9D8F", "rel": "colleague", "reg": ["casual", "playful", "neutral", "work"]},
    "ruth": {"name": "Ruth", "bio": "64. Has written for eleven sitcoms. Roasts everyone. Brings soup when you're sick.", "color": "#9D4EDD", "rel": "colleague", "reg": ["casual", "playful", "neutral"]},
    "gabe": {"name": "Gabe", "bio": "26. Staff writer. First TV job. Says \"no worries!\" while visibly worrying.", "color": "#E76F51", "rel": "colleague", "reg": ["casual", "neutral", "slang", "playful"]},
    "kenji": {"name": "Kenji", "bio": "Writers' assistant. Takes every note. Says exactly what he means, which makes him dangerous.", "color": "#457B9D", "rel": "colleague", "reg": ["neutral", "work", "casual"]},
    "brad": {"name": "Brad", "bio": "From the network. Loves everything. Wants to change all of it.", "color": "#F4A261", "rel": "work", "reg": ["work", "neutral", "casual"]},
    "meilin": {"name": "Mei-Lin", "bio": "71. Plays the grandmother. Forty years in Hollywood. Has opinions about your opinions.", "color": "#B5838D", "rel": "colleague", "reg": ["neutral", "casual", "polite", "playful"]},
}


def world():
    return {"id": "world-lines", "type": "world", "world": "lines", "version": 1, "title": "Between the Lines",
            "tagline": "Sarcasm, jokes and what people really mean.",
            "blurb": "A parallel life: one season in a sitcom writers' room in Los Angeles. Everyone is funny. Nobody says what they mean. How you take it changes what happens next.",
            "colors": ["#5A189A", "#240046"], "order": 3, "ui": "story"}


def meta(n, title, tagline, when, cast_ids):
    season, order = (1, n) if n <= 5 else (2, n - 5)
    return dict(id=f"lines-e{n}", type="episode", world="lines", ui="story", version=1, rev=0, season=season,
                seasonTitle="Pilot Season" if season == 1 else "Picked Up", order=order,
                title=title, tagline=tagline, when=when, cast={k: CAST[k] for k in cast_ids}, rel="work", start="start")


def take(s, nid, said, said_tr, opts, meant, meant_zh):
    """A key line: you choose how you take it. opts: [(L(reading), next, {set…, "hit": True for the intended reading})]."""
    s.choice(nid, opts, free=False)
    s.nodes[nid].update({"take": True, "said": said, "saidTr": said_tr, "meant": meant, "meantZh": meant_zh, "prompt": "How do you take it?"})


# ---------------------------------------------------------------- 1
def ep1():
    s = Story(**meta(1, "Love that", "First day in a writers' room. Everyone is very nice. That's the problem.", "Monday, 10:00 AM", ["dana", "theo", "ruth", "gabe", "kenji"]))
    s.scene("start", [L("Burbank, a windowless room with a whiteboard, a bowl of almonds and seven people who are paid to be funny. The show is called Second Helpings: a family restaurant, three generations, one grandmother who only speaks Mandarin. That's why you're here.",
                        "伯班克，一间没有窗户的屋子，里面有一块白板、一碗杏仁，还有七个靠搞笑拿工资的人。这部剧叫《再来一份》：一家家庭餐馆，三代人，一位只说普通话的奶奶。这就是你来这儿的原因。")], "d1")
    s.chat("d1", [
        ("dana", L("Everyone, this is Narak, our language and culture consultant. She's going to make sure Grandma doesn't sound like a fortune cookie.", "各位，这是 Narak，我们的语言和文化顾问。她会确保奶奶说话听起来不像幸运饼干里的字条。", ("fortune cookie", "fortune-cookie", "幸运饼干——这里讽刺刻板、假中国味的台词。"))),
        ("ruth", L("Welcome. We're all very normal here. Gabe, stop eating the almonds one at a time, it's unsettling.", "欢迎。我们这儿的人都很正常。Gabe，别一颗一颗地吃杏仁了，看得人心里发毛。", ("unsettling", "unsettling", "让人不安的、心里发毛的。"))),
    ], "pitch")
    s.chat("pitch", [
        ("dana", L("Okay, scene four. Grandma catches her grandson ordering takeout from a competitor. Narak, any thoughts on what she'd say?", "好，第四场。奶奶发现孙子从竞争对手那儿点外卖。Narak，你觉得她会说什么？")),
    ], "c1")
    s.choice("c1", [
        (L("\"She wouldn't yell. She'd say, very calmly, 'Is their food good?' — and then not speak to him for three days.\"", "“她不会大喊大叫。她会非常平静地说：‘他们家的菜好吃吗？’——然后三天不跟他说话。”"), "p_quiet", {"tone": "a real detail", "set": {"pitch": "quiet"}}),
        (L("\"Maybe she throws a slipper at him? Every Chinese grandma has a slipper.\"", "“也许她拿拖鞋扔他？每个中国奶奶都有一只拖鞋。”"), "p_slipper", {"tone": "the classic", "set": {"pitch": "slipper"}}),
    ], prompt="Your first pitch")
    s.chat("p_quiet", [("dana", L("Love that.", "很喜欢。"))], "t1")
    s.chat("p_slipper", [("dana", L("Love that.", "很喜欢。"))], "t1b")
    take(s, "t1", "Love that.", "很喜欢。", [
        (L("She actually loves it.", "她是真的喜欢。"), "t1_yes", {"set": {"t1": "love"}, "hit": True}),
        (L("She's being polite. She hates it.", "她是出于礼貌。其实她很讨厌。"), "t1_no", {"set": {"t1": "hate"}}),
        (L("She's busy and didn't really listen.", "她太忙了，根本没认真听。"), "t1_busy", {"set": {"t1": "busy"}}),
    ], "She meant it. You can tell because she wrote it on the whiteboard and then asked a follow-up question. A \"love that\" with no follow-up is the one to worry about.",
       "她是真心的。看她把你的点子写到白板上、还追问了一句就知道了。说了“love that”却没有任何下文，那才需要担心。")
    take(s, "t1b", "Love that.", "很喜欢。", [
        (L("She actually loves it.", "她是真的喜欢。"), "t1_yes", {"set": {"t1": "love"}}),
        (L("She's being polite. She hates it.", "她是出于礼貌。其实她很讨厌。"), "t1_no", {"set": {"t1": "hate"}, "hit": True}),
        (L("She's busy and didn't really listen.", "她太忙了，根本没认真听。"), "t1_busy", {"set": {"t1": "busy"}}),
    ], "She didn't love it. She said it flat, didn't write it down and moved on in two seconds. In a writers' room, a \"love that\" with nothing after it is a polite no.",
       "她并不喜欢。她说得很平淡，没写下来，两秒钟就转到下一个话题了。在编剧室里，说完“love that”后面什么都没有，就是礼貌的拒绝。")
    s.scene("t1_yes", [L("You feel great about it. Theo gives you a thumbs-up across the table.", "你感觉很好。Theo 在桌子对面给你竖了个大拇指。")], "theo")
    s.scene("t1_no", [L("You spend the next ten minutes quietly convinced you're getting fired.", "接下来的十分钟里，你默默地确信自己要被开除了。")], "theo")
    s.scene("t1_busy", [L("You decide to repeat your idea later, louder.", "你决定待会儿再大声说一遍你的想法。")], "theo")
    s.chat("theo", [
        ("theo", L("(at the snack table) Hey. Sorry, this is probably a dumb question, and feel free to say no — but would you want to grab lunch? I have no friends here. That was a joke. Mostly.", "（在零食桌旁）嘿。抱歉，这可能是个蠢问题，你可以拒绝——不过你想一起吃午饭吗？我在这儿没朋友。开玩笑的。基本上是开玩笑。",
                  ("feel free to say no", "feel-free", "“你可以拒绝”——让邀请没压力。"))),
    ], "t2")
    take(s, "t2", "I have no friends here. That was a joke. Mostly.", "我在这儿没朋友。开玩笑的。基本上是开玩笑。", [
        (L("He's joking — he's just being funny.", "他在开玩笑——只是想逗人笑。"), "l_joke", {"set": {"t2": "joke"}}),
        (L("It's a joke, but part of it is true. He's a little lonely.", "是玩笑，但有一部分是真的。他有点孤单。"), "l_true", {"set": {"t2": "true"}, "hit": True}),
        (L("He's fishing for compliments.", "他在讨夸奖。", ("fishing for compliments", "fishing", "故意说自己不好，想让别人夸。")), "l_fish", {"set": {"t2": "fish"}}),
    ], "Self-deprecating jokes often carry a little truth. \"Mostly\" was the tell. Theo just moved from Fresno and eats lunch at his desk.",
       "自嘲的玩笑里常常藏着一点真话。那个“Mostly（基本上）”就是破绽。Theo 刚从弗雷斯诺搬来，每天在桌前吃午饭。")
    s.chat("l_joke", [("me", L("Ha! Sure, lunch sounds good.", "哈！好啊，一起吃午饭。"))], "lunch")
    s.chat("l_true", [("me", L("I'd love to. I don't have any friends here either. Not a joke at all.", "我很乐意。我在这儿也没朋友。完全不是开玩笑。"))], "lunch")
    s.chat("l_fish", [("me", L("Stop, you have plenty of friends. But yes, lunch.", "别这么说，你朋友多着呢。不过好啊，吃午饭。"))], "lunch")
    s.gate("lunch", ["t2=true"], "lunch_real", "lunch_ok")
    s.chat("lunch_real", [("theo", L("…Okay, that's the nicest thing anyone's said to me in Los Angeles. There's a taco truck. It's the only thing I know.", "……好吧，这是我在洛杉矶听过最暖心的话。有辆卖墨西哥卷饼的餐车。那是我在这儿唯一知道的地方。"))], "ruth")
    s.chat("lunch_ok", [("theo", L("Great! Taco truck. It's the only thing I know in this city, so prepare to be underwhelmed.", "太好了！墨西哥卷饼餐车。那是我在这座城市唯一知道的地方，所以准备好失望吧。", ("underwhelmed", "underwhelmed", "觉得没什么了不起的、失望（overwhelmed 的反义玩笑）。")))], "ruth")
    s.chat("ruth", [
        ("ruth", L("(as you leave) Oh, Narak? Great first day. You were so quiet. Very… mysterious.", "（你离开时）哦，Narak？第一天很棒。你好安静。非常……神秘。")),
    ], "t3")
    take(s, "t3", "You were so quiet. Very… mysterious.", "你好安静。非常……神秘。", [
        (L("A compliment. She likes mysterious people.", "是夸奖。她喜欢神秘的人。"), "r_compl", {"set": {"t3": "compliment"}}),
        (L("A tease — she wants you to speak up more.", "是调侃——她希望你多说话。"), "r_tease", {"set": {"t3": "tease"}, "hit": True}),
        (L("An insult. She doesn't like you.", "是侮辱。她不喜欢你。"), "r_insult", {"set": {"t3": "insult"}}),
    ], "Ruth teases everyone she likes. \"Mysterious\" was a nudge: in this room, you have to jump in. Quiet people get talked over.",
       "Ruth 会调侃所有她喜欢的人。“神秘”是在推你一把：在这间屋子里，你得主动插话。安静的人会被别人的声音盖过去。")
    s.chat("r_compl", [("me", L("Thank you! I'll stay mysterious.", "谢谢！我会继续保持神秘的。")), ("ruth", L("Please don't. We need you to talk.", "千万别。我们需要你开口。"))], "endg")
    s.chat("r_tease", [("me", L("Tomorrow I'll be loud and terrifying. Like you.", "明天我会又吵又吓人。像你一样。")), ("ruth", L("Ha! Oh, I like her.", "哈！哦，我喜欢她。"))], "endg")
    s.chat("r_insult", [("me", L("…Sorry. I'll try harder.", "……抱歉。我会更努力的。")), ("ruth", L("Oh, honey, no. That was me being nice. You'll get used to it.", "哦，亲爱的，不是的。那是我在表达友好。你会习惯的。"))], "endg")
    s.gate("endg", ["pitch=quiet", "t2=true", "t3=tease"], "end_room", "endg2")
    s.gate("endg2", ["t1=hate|busy"], "end_overthink", "end_first")
    s.end("end_room", "A seat at the table", "On Tuesday, there's a mug at your seat that says CONSULTANT in Ruth's handwriting, and Grandma's three days of silence is on the whiteboard in red. Dana circles it twice. No \"love that.\" Just the circle.", hidden=True,
          zh="周二，你的座位上放着一个马克杯，上面是 Ruth 手写的“顾问”。奶奶三天不说话的情节被用红笔写在了白板上。Dana 把它圈了两遍。没有说“love that”。只有那个圈。")
    s.end("end_overthink", "Overthinking it", "You replay \"love that\" in your head forty times on the drive home. Kenji texts at 9 PM: \"FYI she always says that. Means nothing. See you tomorrow.\"",
          zh="开车回家的路上，你在脑子里把“love that”重放了四十遍。晚上9点 Kenji 发来消息：“告诉你一下，她总这么说。没任何含义。明天见。”")
    s.end("end_first", "Day one", "Seven funny people, one bowl of almonds, a taco truck. You understood maybe sixty percent of the jokes. Tomorrow, sixty-five.",
          zh="七个有趣的人、一碗杏仁、一辆卷饼餐车。笑话你大概听懂了百分之六十。明天，争取百分之六十五。")
    return s.pack()


# ---------------------------------------------------------------- 2
def ep2():
    s = Story(**meta(2, "No pressure", "Gabe needs \"a quick favor.\" It's not quick. It's not a favor.", "Wednesday, 6:40 PM", ["gabe", "kenji", "dana", "theo"]))
    s.chat("start", [
        ("gabe", L("hey!! random, but could you take a quick look at my draft? just the grandma scenes. no pressure at all. whenever works!", "嘿！！有点突然，不过你能快速看一下我的草稿吗？就奶奶那几场戏。完全没压力。什么时候方便都行！"), TEXT),
        ("gabe", L("(it's due tomorrow at 9 lol)", "（明天早上9点要交 哈哈）"), TEXT),
    ], "t1")
    take(s, "t1", "no pressure at all. whenever works! (it's due tomorrow at 9 lol)", "完全没压力。什么时候方便都行！（明天早上9点要交 哈哈）", [
        (L("He means it — whenever works.", "他是认真的——什么时候都行。"), "g_later", {"set": {"t1": "later"}}),
        (L("There's a lot of pressure. He needs it tonight.", "压力很大。他今晚就需要。"), "g_tonight", {"set": {"t1": "tonight"}, "hit": True}),
    ], "\"No pressure\" + a deadline in parentheses + \"lol\" = a lot of pressure. The parentheses are where people put the truth.",
       "“没压力”加上括号里的截止时间，再加个“哈哈”，等于压力巨大。人们总是把真话放在括号里。")
    s.chat("g_later", [("me", L("of course! I'll look this weekend", "当然！我周末看看"), TEXT), ("gabe", L("oh. ok. totally. no worries!!", "哦。好。完全没问题。别担心！！"), TEXT)], "t2")
    s.choice("g_tonight", [
        (L("\"I can do the grandma scenes tonight — I have about an hour. Send them over.\"", "“奶奶那几场戏我今晚可以看——我大概有一个小时。发过来吧。”", ("Send them over", "send-over", "发过来。")), "h_hour", {"tone": "help, with a limit", "set": {"help": "hour"}}),
        (L("\"I can't tonight, sorry! But I can be in at 8 tomorrow and do a fast pass before 9.\"", "“今晚不行，抱歉！不过我明天8点能到，9点前快速过一遍。”", ("a fast pass", "pass", "pass 在这里指“过一遍、改一稿”。")), "h_morning", {"tone": "a different offer", "set": {"help": "morning"}}),
        (L("\"Sure! I'll read the whole thing tonight.\"", "“没问题！我今晚把整个剧本都看完。”"), "h_all", {"tone": "all of it", "set": {"help": "all"}}),
    ], prompt="Reply to Gabe")
    s.chat("h_hour", [("gabe", L("YOU'RE A LEGEND. sending now. ignore page 12. page 12 is a cry for help", "你是传奇。马上发。别看第12页。第12页是求救信号", ("a cry for help", "cry-help", "“求救信号”——自嘲写得很糟。")), TEXT)], "night")
    s.chat("h_morning", [("gabe", L("ok that's actually perfect. I'll bring coffee. what's your order? I'll memorize it. I'm a people pleaser, it's a whole thing", "好，这其实太完美了。我带咖啡。你喝什么？我会记住的。我是个讨好型人格，这是个老毛病", ("people pleaser", "people-pleaser", "讨好型人格。")), TEXT)], "night")
    s.chat("h_all", [("gabe", L("omg thank you. it's 47 pages. no rush!!", "天哪谢谢你。一共47页。不着急！！"), TEXT)], "t2")
    s.wait("night", "Later that night", 0, "t2")
    s.chat("t2", [
        ("kenji", L("Heads-up: Dana read Gabe's draft. She said, quote, \"It's a choice.\"", "提醒一下：Dana 看了 Gabe 的草稿。她的原话是：“这是一种选择。”", ("Heads-up", "p.heads-up", "提前告知。")), SLACK),
    ], "t2t")
    take(s, "t2t", "It's a choice.", "这是一种选择。", [
        (L("A neutral comment. She's thinking about it.", "中性的评价。她还在考虑。"), "k_neutral", {"set": {"t2": "neutral"}}),
        (L("Criticism. She thinks it's a bad choice.", "是批评。她觉得这是个糟糕的选择。"), "k_bad", {"set": {"t2": "bad"}, "hit": True}),
        (L("Praise. She likes bold choices.", "是夸奖。她喜欢大胆的选择。"), "k_good", {"set": {"t2": "good"}}),
    ], "\"It's a choice\" and \"interesting choice\" almost always mean \"I wouldn't have done that.\" Polite on the surface, clearly negative underneath.",
       "“这是一种选择”和“有意思的选择”几乎总是意味着“换我不会这么做”。表面客气，底下明显是否定。")
    s.chat("k_neutral", [("kenji", L("…It was not neutral. I've worked with her for four years. That was a three out of ten.", "……那可不是中性的。我跟她共事四年了。那是十分里的三分。"), SLACK)], "gabe2")
    s.chat("k_bad", [("kenji", L("Correct. That was a three out of ten.", "正确。那是十分里的三分。"), SLACK)], "gabe2")
    s.chat("k_good", [("kenji", L("No. Absolutely not. That was a three out of ten.", "不是。绝对不是。那是十分里的三分。"), SLACK)], "gabe2")
    s.chat("gabe2", [
        ("gabe", L("so I heard Dana said \"it's a choice\" 🙃 it's fine!! I'm fine. it's totally fine", "我听说 Dana 说了“这是一种选择”🙃 没事！！我没事。完全没事", ("it's fine", "its-fine", "说“没事”的时候，往往有事。")), TEXT),
    ], "c3")
    s.choice("c3", [
        (L("\"Gabe. It's not fine, and that's okay. Want to fix the grandma scenes together tomorrow at 8?\"", "“Gabe。不是没事，但这也没关系。明天8点要不要一起改奶奶那几场？”"), "f_help", {"tone": "honest & kind", "set": {"g3": "help"}}),
        (L("\"It IS fine. Dana says that about everything.\"", "“确实没事。Dana 对什么都这么说。”"), "f_lie", {"tone": "reassure", "set": {"g3": "reassure"}}),
        (L("\"Hey, at least it's a choice. Some drafts aren't even that.\"", "“嘿，至少它算是一种选择。有些草稿连选择都算不上。”"), "f_joke", {"tone": "a joke", "set": {"g3": "joke"}}),
    ], prompt="Gabe is \"fine\"")
    s.chat("f_help", [("gabe", L("…yeah. ok. thank you for not pretending. 8am. I'll bring two coffees", "……嗯。好。谢谢你没有装作没事。早上8点。我带两杯咖啡"), TEXT)], "endg")
    s.chat("f_lie", [("gabe", L("does she though?? she said \"love that\" to Theo today. Theo got a love that. I got a choice", "她真的是吗？？她今天对 Theo 说了“love that”。Theo 得到了一个 love that。我得到了一个选择"), TEXT)], "endg")
    s.chat("f_joke", [("gabe", L("HA. ok. that actually helped. dark, but helped", "哈。好吧。这真的有帮助。有点黑色幽默，但有帮助", ("dark", "dark-humor", "dark 指黑色幽默。")), TEXT)], "endg")
    s.gate("endg", ["t1=tonight", "help=hour|morning", "g3=help"], "end_pass", "endg2")
    s.gate("endg2", ["help=all"], "end_47", "end_fine")
    s.end("end_pass", "A fast pass", "Thursday, 8:52 AM. The grandma scenes are tighter, page 12 is gone, and Gabe hands in the draft with eight minutes to spare. At noon, Dana says one word to him: \"Better.\" He frames the Slack message.", hidden=True,
          zh="周四上午8:52。奶奶的戏更紧凑了，第12页删掉了，Gabe 提前八分钟交了稿。中午，Dana 只对他说了一个词：“好多了。”他把那条消息截图裱了起来。")
    s.end("end_47", "Forty-seven pages", "You read all forty-seven pages. It's 2 AM. You now know more about Gabe's childhood than Gabe's therapist. You learn the most expensive word in Hollywood: \"sure.\"",
          zh="你把四十七页全读完了。凌晨两点。你现在对 Gabe 童年的了解比他的心理咨询师还多。你学到了好莱坞最昂贵的一个词：“没问题”。")
    s.end("end_fine", "Totally fine", "Everyone is fine. Everyone says so. Nobody is.",
          zh="每个人都没事。每个人都这么说。其实谁都有事。")
    return s.pack()


# ---------------------------------------------------------------- 3
def ep3():
    s = Story(**meta(3, "Interesting choice", "The actress playing Grandma has read your notes. She'd like a word.", "Friday, 11:15 AM", ["meilin", "dana", "ruth", "kenji"]))
    s.scene("start", [L("Stage 9. A fake restaurant kitchen, a real wok and Mei-Lin, seventy-one, holding your script notes with two fingers like they're a dead fish.", "9号摄影棚。一个假的餐馆厨房、一口真的炒锅，还有71岁的 Mei-Lin，她用两根手指捏着你的剧本修改意见，像捏着一条死鱼。")], "m1")
    s.chat("m1", [
        ("meilin", L("So you're the consultant. I've been playing grandmothers since before you were born. I've played eleven of them. Three were fortune tellers.", "所以你就是那个顾问。在你出生之前我就开始演奶奶了。我演过十一个奶奶。其中三个是算命的。")),
        ("meilin", L("You changed my line \"Ancient wisdom says…\" to \"My mother always said…\". Interesting choice.", "你把我的台词“古老的智慧说……”改成了“我妈妈以前常说……”。有意思的选择。")),
    ], "t1")
    take(s, "t1", "Interesting choice.", "有意思的选择。", [
        (L("She hates the change.", "她讨厌这个改动。"), "m_hate", {"set": {"t1": "hate"}}),
        (L("She's testing you — she wants to hear why.", "她在考你——她想听你说为什么。"), "m_test", {"set": {"t1": "test"}, "hit": True}),
        (L("She loves it.", "她很喜欢。"), "m_love", {"set": {"t1": "love"}}),
    ], "Usually \"interesting choice\" is criticism. But Mei-Lin followed it with silence and eye contact — she was waiting for you to defend it. She'd spent forty years asking for exactly this change.",
       "通常“有意思的选择”是一种批评。但 Mei-Lin 说完之后沉默地看着你——她在等你为它辩护。这个改动，她已经要求了四十年。")
    s.choice("m_hate", [
        (L("\"I'm sorry — I'll change it back.\"", "“对不起——我改回去。”"), "m_back", {"tone": "back down", "set": {"defend": False}}),
        (L("\"I'm happy to talk about it. Can I tell you why I changed it?\"", "“我很乐意聊聊。我能告诉您我为什么改吗？”"), "m_why", {"tone": "stay open", "set": {"defend": True}}),
    ], prompt="Mei-Lin")
    s.chat("m_test", [("me", L("Nobody's grandmother talks about \"ancient wisdom.\" They talk about their mother. That's where the wisdom actually comes from.", "没有哪个奶奶会说“古老的智慧”。她们会说自己的妈妈。智慧真正就是从那儿来的。"))], "m_why2")
    s.nodes["m_test"]["set"] = {"defend": True}
    s.chat("m_love", [("me", L("Thank you! I'm so glad you like it.", "谢谢您！很高兴您喜欢。")), ("meilin", L("I didn't say I liked it. I said it was interesting. Explain.", "我没说我喜欢。我说的是有意思。解释一下。"))], "m_why")
    s.chat("m_back", [("meilin", L("Don't. Never apologize for a good note. Tell me why you made it.", "别改。永远不要为一个好意见道歉。告诉我你为什么这么改。"))], "m_why")
    s.chat("m_why", [("me", L("Because nobody's grandmother talks about \"ancient wisdom.\" They talk about their mother.", "因为没有哪个奶奶会说“古老的智慧”。她们会说自己的妈妈。"))], "m_why2")
    s.chat("m_why2", [
        ("meilin", L("…", "……")),
        ("meilin", L("In 1986 I asked a director to change that exact line. He said audiences \"expect\" it. I've been waiting thirty-nine years for someone to say what you just said.", "1986年，我请一位导演改的就是这句台词。他说观众“期待”这个。我等了三十九年，等一个人说出你刚才说的话。")),
    ], "ruth")
    s.chat("ruth", [
        ("ruth", L("(arriving with coffee) Oh good, you two met. Mei-Lin, be nice. She's new.", "（端着咖啡走过来）哦太好了，你们俩见过面了。Mei-Lin，对她好点。她是新来的。")),
        ("meilin", L("I'm always nice. Ruth, your blouse is very brave.", "我一向很好。Ruth，你这件衬衫真勇敢。")),
    ], "t2")
    take(s, "t2", "Your blouse is very brave.", "你这件衬衫真勇敢。", [
        (L("A compliment on Ruth's style.", "是在夸 Ruth 的穿衣风格。"), "b_compl", {"set": {"t2": "compliment"}}),
        (L("A playful insult between old friends.", "老朋友之间开玩笑的损话。"), "b_roast", {"set": {"t2": "roast"}, "hit": True}),
        (L("They're fighting.", "她们在吵架。"), "b_fight", {"set": {"t2": "fight"}}),
    ], "\"Brave\" about clothes means \"I would never wear that.\" Between two women who've known each other since 1991, it's affection.",
       "说衣服“勇敢”意思是“我绝对不会穿”。可在两个从1991年就认识的女人之间，这是亲昵。")
    s.chat("b_compl", [("ruth", L("Thank you, Mei-Lin. Your eyebrows are very confident.", "谢谢你，Mei-Lin。你的眉毛很自信。"))], "lunch")
    s.chat("b_roast", [("ruth", L("Thank you. Your eyebrows are very confident. — We did a show together in '91. She threw a wok at a producer.", "谢谢。你的眉毛很自信。——我们91年一起拍过一部剧。她朝一个制片人扔了口炒锅。"))], "lunch")
    s.chat("b_fight", [("ruth", L("Oh, we're not fighting. If we were fighting, you'd know. Things would be on fire.", "哦，我们没吵架。要是吵架，你会知道的。东西会着火的。"))], "lunch")
    s.chat("lunch", [
        ("meilin", L("You. Consultant. Have lunch with me on Monday. I'll tell you which of my lines are garbage.", "你。顾问。周一跟我吃午饭。我告诉你我哪些台词是垃圾。")),
    ], "c3")
    s.choice("c3", [
        (L("\"I'd love that. Bring the list.\"", "“好啊。把清单带来。”"), "l_yes", {"tone": "yes", "set": {"ml": "lunch"}}),
        (L("\"Only if you tell me about the wok.\"", "“前提是您给我讲讲那口炒锅的事。”"), "l_wok", {"tone": "tease back", "set": {"ml": "lunch", "wok": True}}),
    ], prompt="Lunch with Mei-Lin")
    s.chat("l_yes", [("meilin", L("It's a long list. Wear comfortable shoes.", "清单很长。穿双舒服的鞋。"))], "endg")
    s.chat("l_wok", [("meilin", L("(to Ruth) She teases back. Finally, someone with a spine.", "（对 Ruth）她会回嘴。总算来了个有骨气的。", ("with a spine", "spine", "有骨气、有主见。")))], "endg")
    s.gate("endg", ["t1=test", "t2=roast", "wok"], "end_wok", "endg2")
    s.gate("endg2", ["defend"], "end_mother", "end_garbage")
    s.end("end_wok", "The wok story", "Monday's lunch lasts three hours. The wok story is true, and better than you imagined. At the end, Mei-Lin writes a line on a napkin in Chinese and pushes it across the table: 我妈妈以前常说. \"For the script,\" she says. \"In my handwriting. So nobody changes it back.\"", hidden=True,
          zh="周一的午饭吃了三个小时。炒锅的故事是真的，而且比你想象的还精彩。最后，Mei-Lin 用中文在餐巾纸上写了一行字，推到你面前：我妈妈以前常说。“给剧本用的，”她说，“用我的笔迹。这样就没人能改回去了。”")
    s.end("end_mother", "My mother always said", "The line stays. On Friday's shoot, Mei-Lin adds something nobody wrote: a small pause before \"my mother,\" and the whole crew goes quiet.",
          zh="这句台词留下了。周五拍摄时，Mei-Lin 加了一个谁都没写的细节：在说“我妈妈”之前停顿了一下，整个剧组都安静了。")
    s.end("end_garbage", "The garbage list", "Mei-Lin's list has nineteen lines on it. Fourteen are, in fact, garbage. You fix them one at a time. She approves two.",
          zh="Mei-Lin 的清单上有十九句台词。其中十四句确实是垃圾。你一句一句地改。她批准了两句。")
    return s.pack()


# ---------------------------------------------------------------- 4
def ep4():
    s = Story(**meta(4, "Notes from the network", "Brad loves the show. Brad has a few small thoughts.", "Tuesday, 2:00 PM", ["brad", "dana", "theo", "kenji"]))
    s.chat("start", [
        ("brad", L("Guys! Love it. Huge fans. Seriously, the energy is incredible. Just a few small thoughts, totally take them or leave them.", "各位！太喜欢了。我们都是超级粉丝。真的，能量太棒了。只是有几个小想法，完全可以采纳也可以不采纳。", ("take them or leave them", "take-leave", "“采不采纳都行”——听起来很随意。"))),
        ("brad", L("What if Grandma spoke English? Like, sometimes. Or always. Just so audiences can connect with her.", "如果奶奶说英语呢？比如，有时候说。或者一直说。只是为了让观众能跟她产生共鸣。")),
    ], "t1")
    take(s, "t1", "Just a few small thoughts, totally take them or leave them.", "只是有几个小想法，完全可以采纳也可以不采纳。", [
        (L("They're optional suggestions.", "这些是可选的建议。"), "b_opt", {"set": {"t1": "optional"}}),
        (L("They're not optional. The network wants these changes.", "并不是可选的。电视网就是要这些改动。"), "b_req", {"set": {"t1": "required"}, "hit": True}),
    ], "\"Take them or leave them\" from the person who pays for the show means \"take them.\" The softer the wrapping, the bigger the note usually is.",
       "出钱的人说“采不采纳都行”，意思就是“采纳”。包装得越软，意见通常就越大。")
    s.chat("b_opt", [("dana", L("(quietly, to you) They're not optional. They never are.", "（小声对你说）它们不是可选的。从来都不是。"))], "dana")
    s.scene("b_req", [L("Dana's face doesn't move. She picks up a pen she won't use. Theo looks at you.", "Dana 的表情一动不动。她拿起一支不会用的笔。Theo 看着你。")], "dana")
    s.chat("dana", [("dana", L("Narak, you're the expert. What do you think about Grandma speaking English?", "Narak，你是专家。你觉得让奶奶说英语怎么样？"))], "c2")
    s.choice("c2", [
        (L("\"I hear the concern about connection. What if she understands everything in English but answers in Mandarin? That's very real in immigrant families — and the subtitles become the joke.\"", "“我理解您对共鸣的顾虑。如果她什么英语都听得懂，但用普通话回答呢？这在移民家庭里非常真实——而字幕本身就能成为笑点。”",
           ("I hear the concern", "hear-concern", "先承认对方的顾虑，再提方案——职场反驳的好开场。")), "n_alt", {"tone": "yes, and", "set": {"note": "alt"}}),
        (L("\"Honestly, that would ruin her. She's the heart of the show because she doesn't speak English.\"", "“说实话，那会毁了她。她是这部剧的灵魂，正是因为她不说英语。”"), "n_no", {"tone": "push back hard", "set": {"note": "no"}}),
        (L("\"That could work. Maybe some English.\"", "“那可能行得通。也许说一点英语。”"), "n_yes", {"tone": "agree", "set": {"note": "yes"}}),
    ], prompt="The big note")
    s.chat("n_alt", [
        ("brad", L("Ooh. Okay. I don't hate that. Subtitles as a character. That's very… prestige.", "哦。好吧。我不讨厌这个。把字幕当成一个角色。这很……高级。", ("I don't hate that", "dont-hate", "“我不讨厌”——美式说法，其实是“我挺喜欢”。"), ("prestige", "prestige", "高端、有格调（指高质量电视剧）。"))),
    ], "t2")
    s.chat("n_no", [
        ("brad", L("Love the passion. Love it. Let's take that offline.", "喜欢你的激情。真喜欢。我们私下再聊。", ("take that offline", "offline", "职场用语：会后私下再说——常常是想结束话题。"))),
    ], "t2b")
    s.chat("n_yes", [("brad", L("Great! See, everyone's aligned.", "太好了！看，大家意见一致。", ("aligned", "aligned", "职场用语：意见一致、达成共识。")))], "t2c")
    take(s, "t2", "I don't hate that.", "我不讨厌这个。", [
        (L("He likes it.", "他挺喜欢的。"), "w_like", {"set": {"t2": "like"}, "hit": True}),
        (L("He's barely tolerating it.", "他只是勉强能接受。"), "w_meh", {"set": {"t2": "meh"}}),
    ], "\"I don't hate that\" is classic American understatement — it usually means \"I like that a lot, and I'm surprised.\"",
       "“我不讨厌这个”是典型的美式轻描淡写——通常意思是“我挺喜欢的，而且有点意外”。")
    take(s, "t2b", "Love the passion. Let's take that offline.", "喜欢你的激情。我们私下再聊。", [
        (L("He's interested and wants to talk more later.", "他感兴趣，想以后再多聊。"), "w_later", {"set": {"t2": "later"}}),
        (L("He's shutting the topic down.", "他在结束这个话题。"), "w_shut", {"set": {"t2": "shut"}, "hit": True}),
    ], "\"Love the passion\" + \"let's take that offline\" = \"you're being too intense, let's stop.\" He wasn't planning a follow-up.",
       "“喜欢你的激情”加上“我们私下再聊”，等于“你有点太激动了，我们到此为止”。他并没打算再聊。")
    take(s, "t2c", "Great! See, everyone's aligned.", "太好了！看，大家意见一致。", [
        (L("Everyone agrees. Good meeting.", "大家都同意。会开得不错。"), "w_good", {"set": {"t2": "aligned"}}),
        (L("Only Brad thinks everyone agrees.", "只有 Brad 觉得大家意见一致。"), "w_brad", {"set": {"t2": "brad"}, "hit": True}),
    ], "\"Everyone's aligned\" was a statement, not a question — and Dana didn't nod. In meetings, silence from the boss is not agreement.",
       "“大家意见一致”是一句陈述，不是一个问题——而且 Dana 没有点头。在会上，老板的沉默不等于同意。")
    s.scene("w_like", [L("Brad writes \"SUBTITLES = CHARACTER\" in his notebook and underlines it three times. Dana exhales for the first time in twenty minutes.", "Brad 在笔记本上写下“字幕 = 角色”，划了三道线。Dana 二十分钟以来第一次松了口气。")], "after")
    s.scene("w_meh", [L("You spend the rest of the meeting trying to make the idea more appealing. Theo kicks you gently under the table: stop selling, you already won.", "接下来的会上你一直在努力把这个点子说得更有吸引力。Theo 在桌子底下轻轻踢了你一下：别推销了，你已经赢了。", ("stop selling", "stop-selling", "别再推销了（已经成交）。"))], "after")
    s.scene("w_later", [L("You send Brad a long email that evening. He replies with a thumbs-up emoji. That's it.", "那天晚上你给 Brad 发了一封长邮件。他回了一个点赞表情。就这样。")], "after")
    s.scene("w_shut", [L("You drop it. Later, Dana stops by your desk: \"Good instinct. We'll fight that one smarter.\"", "你没再坚持。后来 Dana 路过你的桌子：“直觉不错。这一仗我们要打得更聪明点。”")], "after")
    s.scene("w_good", [L("By Friday, the new draft has Grandma saying \"Okay, okay\" in English eleven times. Mei-Lin calls you. You let it go to voicemail.", "到周五，新稿里的奶奶用英语说了十一次“Okay, okay”。Mei-Lin 给你打电话。你没接，让它转到了语音信箱。")], "after")
    s.scene("w_brad", [L("After Brad leaves, Dana says, \"Okay. Now let's figure out how to say no to him in a way he thinks is yes.\"", "Brad 走后，Dana 说：“好。现在我们来想想，怎么用一种他以为是同意的方式拒绝他。”")], "after")
    s.chat("after", [("kenji", L("Meeting summary for the record: Brad loved it, Brad changed it, Brad left. Same as always.", "会议纪要备案：Brad 很喜欢，Brad 改了它，Brad 走了。和往常一样。", ("for the record", "for-the-record", "备案、郑重声明。")), SLACK)], "endg")
    s.gate("endg", ["note=alt", "t1=required", "t2=like"], "end_subtitles", "endg2")
    s.gate("endg2", ["note=yes"], "end_okay", "end_offline")
    s.end("end_subtitles", "Subtitles as a character", "Two weeks later, the network's official notes arrive. Item one: \"LOVE the subtitle idea — let's lean into it!\" Brad has forgotten it was yours. Dana hasn't. She forwards it to you with one word: \"Ha.\"", hidden=True,
          zh="两周后，电视网的正式意见到了。第一条：“超爱字幕的点子——我们就往这个方向发展！”Brad 已经忘了那是你的主意。Dana 没忘。她把邮件转给你，只写了一个字：“哈。”")
    s.end("end_okay", "Okay, okay", "Mei-Lin leaves you a voicemail. It's eleven seconds long. It's just her saying \"okay, okay\" in the most devastating tone you've ever heard.",
          zh="Mei-Lin 给你留了一条语音。十一秒长。只是她用你听过最致命的语气说着“okay, okay”。")
    s.end("end_offline", "Taken offline", "The note isn't dead. It's just resting. In this room, you learn, nothing is ever really decided in the meeting.",
          zh="这条意见没死。它只是在休息。在这间屋子里你学到了：没有什么事是真正在会上决定的。")
    return s.pack()


# ---------------------------------------------------------------- 5
def ep5():
    s = Story(**meta(5, "Table read", "The cast reads the script out loud for the first time. Jokes live or die in this room.", "Thursday, 10:00 AM", ["dana", "theo", "ruth", "gabe", "meilin", "brad", "kenji"]))
    s.scene("start", [L("The table read. Thirty people around folding tables: actors, writers, network people with laptops. The rule is simple and brutal: if it's funny, they laugh. If it's not, you hear the air conditioning.", "剧本围读。三十个人围着折叠桌：演员、编剧、拿着笔记本电脑的电视网的人。规则简单而残酷：好笑，他们就笑；不好笑，你就只能听见空调的声音。")], "r1")
    s.scene("r1", [L("Page 14. Your line — the one where Grandma answers the grandson's English in Mandarin and the subtitles say something completely different from his face. Mei-Lin delivers it. The room explodes.", "第14页。你写的那句——奶奶用普通话回答孙子的英语，字幕上的内容和他脸上的表情完全对不上。Mei-Lin 念了出来。全场炸了。")], "r2")
    s.scene("r2", [L("Page 22. Gabe's joke about a parking ticket. Silence. Someone coughs. You can hear the air conditioning.", "第22页。Gabe 关于停车罚单的笑话。一片沉默。有人咳嗽了一声。你能听见空调的声音。")], "break")
    s.chat("break", [
        ("ruth", L("(at the coffee machine) Well. That happened.", "（在咖啡机旁）好吧。这事发生了。")),
    ], "t1")
    take(s, "t1", "Well. That happened.", "好吧。这事发生了。", [
        (L("She's describing the table read. Neutral.", "她在描述围读。中性。"), "w_neu", {"set": {"t1": "neutral"}}),
        (L("Dry humor: something went badly and she's making light of it.", "冷幽默：有些事搞砸了，她在轻描淡写。"), "w_dry", {"set": {"t1": "dry"}, "hit": True}),
    ], "\"Well, that happened\" is deadpan for \"that went badly, and we're not going to talk about it too seriously.\" It lets everyone laugh at a failure instead of mourning it.",
       "“好吧，这事发生了”是冷面幽默，意思是“搞砸了，但我们别太当回事”。它让大家能笑对失败，而不是哀悼它。")
    s.chat("w_neu", [("ruth", L("It was a joke, honey. Gabe's parking ticket died on page 22 and we're holding a small funeral.", "那是个玩笑，亲爱的。Gabe 的停车罚单死在了第22页，我们正在办一场小型葬礼。"))], "gabe")
    s.chat("w_dry", [("me", L("Yeah. Page 22 is being buried with full honors.", "是啊。第22页正在以最高规格下葬。")), ("ruth", L("Ha! Look at you, doing jokes.", "哈！瞧你，都会讲笑话了。"))], "gabe")
    s.chat("gabe", [
        ("gabe", L("(staring at his script) cool cool cool. so that's my career. great. love that for me", "（盯着剧本）酷酷酷。所以这就是我的职业生涯了。很好。真为我自己高兴", ("love that for me", "love-for-me", "反讽：“真为我高兴”——其实是自嘲很惨。"))),
    ], "t2")
    take(s, "t2", "cool cool cool. love that for me", "酷酷酷。真为我自己高兴", [
        (L("He's joking around. He's fine.", "他在开玩笑。他没事。"), "gb_fine", {"set": {"t2": "fine"}}),
        (L("Self-deprecating sarcasm. He's genuinely upset.", "自嘲式反讽。他是真的难过。"), "gb_sad", {"set": {"t2": "sad"}, "hit": True}),
    ], "\"Cool cool cool\" said fast, plus \"love that for me\", is sarcasm aimed at himself. People joke loudest when it hurts most.",
       "飞快地说“酷酷酷”，再加上“真为我自己高兴”，是冲着自己的反讽。人们往往在最疼的时候笑话讲得最大声。")
    s.chat("gb_fine", [("me", L("Ha! Love that for you too.", "哈！我也为你高兴。")), ("gabe", L("…thanks.", "……谢谢。"))], "dana")
    s.choice("gb_sad", [
        (L("\"Every writer in that room has had a page 22. Ask Ruth about 1994.\"", "“屋里每个编剧都有过一个第22页。去问问 Ruth 1994年的事。”"), "gb_ruth", {"tone": "you're not alone", "set": {"g5": "ruth"}}),
        (L("\"It wasn't the joke. It was the setup. Want to fix it together?\"", "“问题不在笑点，在铺垫。要不要一起改？”", ("the setup", "setup", "笑话的铺垫（与 punchline 相对）。")), "gb_fix", {"tone": "fix it", "set": {"g5": "fix"}}),
    ], prompt="Gabe")
    s.chat("gb_ruth", [("ruth", L("(overhearing) 1994. A joke about a goose. Forty seconds of silence. I still dream about the goose. You'll be fine, kid.", "（听到了）1994年。一个关于鹅的笑话。四十秒的沉默。我到现在还会梦见那只鹅。你会没事的，孩子。"))], "dana")
    s.chat("gb_fix", [("gabe", L("…the setup. oh my god. the setup is two pages too long. you're right. you're so right", "……铺垫。天哪。铺垫长了两页。你说得对。你太对了"))], "dana")
    s.chat("dana", [
        ("dana", L("Okay. Notes. Page 14 — that's the show. That's what we're making. Page 22, we'll talk.", "好。意见。第14页——那就是这部剧。那就是我们要做的。第22页，我们再谈。")),
        ("brad", L("Love it! The network is very excited. We'll have news soon. Can't say more. Very soon.", "太喜欢了！电视网非常兴奋。我们很快会有消息。不能多说。很快。")),
    ], "t3")
    take(s, "t3", "We'll have news soon. Can't say more. Very soon.", "我们很快会有消息。不能多说。很快。", [
        (L("Good news is coming. He's hinting.", "好消息要来了。他在暗示。"), "n_good", {"set": {"t3": "good"}, "hit": True}),
        (L("Bad news. He's preparing you.", "坏消息。他在给你们打预防针。"), "n_bad", {"set": {"t3": "bad"}}),
        (L("He doesn't know anything.", "他什么都不知道。"), "n_none", {"set": {"t3": "none"}}),
    ], "When network people have bad news, they get quiet and formal. Brad was smiling and repeating \"very soon\" — he could barely keep it in.",
       "电视网的人有坏消息时，会变得安静、正式。Brad 却在笑，一直重复“很快”——他几乎憋不住了。")
    s.scene("n_good", [L("You catch Theo's eye. He mouths: \"pickup?\" You shrug. Your heart is doing something stupid.", "你和 Theo 对视了一眼。他用口型说：“续订？”你耸了耸肩。你的心在做一件很蠢的事。")], "endg")
    s.scene("n_bad", [L("You spend the drive home updating your résumé in your head.", "回家的路上，你在脑子里更新着简历。")], "endg")
    s.scene("n_none", [L("You decide not to think about it. You think about it all weekend.", "你决定不去想。结果你整个周末都在想。")], "endg")
    s.gate("endg", ["t1=dry", "t2=sad", "t3=good"], "end_pickup", "endg2")
    s.gate("endg2", ["g5=fix"], "end_setup", "end_air")
    s.end("end_pickup", "Picked up", "Monday, 7:02 AM. Group text from Dana, all caps, the first time anyone has ever seen her use capital letters: \"WE GOT THE SEASON.\" Gabe replies with a goose emoji. Ruth replies \"how dare you.\"", hidden=True,
          zh="周一早上7:02。Dana 发来群消息，全是大写字母——这是大家第一次见她用大写：“我们拿下这一季了。”Gabe 回了一个鹅的表情。Ruth 回复：“你怎么敢。”")
    s.end("end_setup", "Two pages shorter", "The parking ticket joke, with a shorter setup, gets a laugh at the next read. A small one. Gabe acts like it was a standing ovation.",
          zh="停车罚单的笑话缩短了铺垫，在下一次围读时得到了一声笑。很小的一声。Gabe 表现得好像那是全场起立鼓掌。")
    s.end("end_air", "The air conditioning", "You will never again hear an air conditioner without thinking of page 22.",
          zh="以后你每次听到空调的声音，都会想起第22页。")
    return s.pack()


# ---------------------------------------------------------------- 6
def ep6():
    s = Story(**meta(6, "The roast", "It's Theo's birthday. Tradition says you have to roast him. Gently. Ish.", "Friday, 5:00 PM", ["ruth", "theo", "dana", "gabe", "kenji"]))
    s.chat("start", [
        ("kenji", L("Reminder: Theo's birthday roast is at 5. Everyone prepares one joke about him. Rules: mean is fine, cruel is not. Ruth is the judge.", "提醒：Theo 的生日吐槽会5点开始。每人准备一个关于他的笑话。规则：损可以，狠不行。Ruth 当评委。", ("roast", "roast", "吐槽会：朋友之间用玩笑“损”主角，表示喜爱。"), ("mean is fine, cruel is not", "mean-cruel", "损人可以，伤人不行——吐槽的分寸。")), SLACK),
    ], "r1")
    s.chat("r1", [
        ("ruth", L("Okay. Theo. You apologize before every joke, which is smart, because they need it.", "好。Theo。你每讲一个笑话之前都要道歉，这很聪明，因为它们确实需要。")),
        ("theo", L("(laughing) That's fair! That's fair.", "（笑）说得对！说得对。")),
        ("dana", L("Theo, you're the only person I know who could get lost in a hallway. Twice. On the same day.", "Theo，你是我认识的唯一一个能在一条走廊里迷路的人。两次。同一天。")),
        ("gabe", L("Theo is so nice that when he gets a parking ticket, he writes a thank-you note.", "Theo 人好到收到停车罚单都要写一张感谢信。")),
        ("ruth", L("Narak. You're up.", "Narak。轮到你了。", ("You're up", "youre-up", "“轮到你了”。"))),
    ], "c1")
    s.choice("c1", [
        (L("\"Theo is so Korean-American that his mom calls him to ask if he's eaten, and he calls his therapist to ask why that makes him cry.\"", "“Theo 是如此典型的韩裔美国人：他妈妈打电话问他吃饭了没有，他就打电话问心理咨询师为什么这让他想哭。”"), "j_culture", {"tone": "affectionate & specific", "set": {"roast": "specific"}}),
        (L("\"Theo, you're the best writer in this room, which is the meanest thing I could say to everyone else.\"", "“Theo，你是这屋里最好的编剧——这是我能对其他所有人说的最损的话。”"), "j_twist", {"tone": "a roast that's a compliment", "set": {"roast": "twist"}}),
        (L("\"Theo's hair looks like he lost a fight with a ceiling fan.\"", "“Theo 的发型看起来像是跟吊扇打了一架，还打输了。”"), "j_hair", {"tone": "about looks", "set": {"roast": "looks"}}),
    ], prompt="Your roast")
    s.chat("j_culture", [("theo", L("(wheezing) That's — how do you KNOW that — that happened on Sunday —", "（笑到喘不过气）那是——你怎么知道的——那是上周日的事——"))], "judge")
    s.chat("j_twist", [("gabe", L("Wait. Wait. Did she just roast all of us?", "等等。等等。她刚才是不是把我们所有人都损了？")), ("dana", L("She did. Respect.", "她是。佩服。"))], "judge")
    s.chat("j_hair", [("theo", L("(laughing, touching his hair a little) Ha. Yeah. Ha.", "（笑着，轻轻摸了一下头发）哈。是啊。哈。"))], "judge")
    s.chat("judge", [("ruth", L("Hm. Not bad for a rookie.", "嗯。对新人来说还不错。", ("Not bad for a rookie", "rookie", "“对新手来说不错”——带保留的夸奖。")))], "t1")
    take(s, "t1", "Not bad for a rookie.", "对新人来说还不错。", [
        (L("Faint praise — she thinks it was weak.", "敷衍的夸奖——她觉得很弱。"), "jd_weak", {"set": {"t1": "weak"}}),
        (L("Real praise, wrapped in a tease. That's Ruth's highest compliment.", "真正的夸奖，裹着一层调侃。这是 Ruth 最高的赞美。"), "jd_high", {"set": {"t1": "high"}, "hit": True}),
    ], "Ruth never gives a plain compliment. \"Not bad\" from her is a gold medal; \"for a rookie\" is just packaging so nobody sees her being nice.",
       "Ruth 从不直接夸人。她说“还不错”就是金牌了；“对新人来说”只是包装，免得有人看到她在表达善意。")
    s.gate("jd_weak", ["roast=looks"], "looks", "jd_weak2")
    s.scene("jd_weak2", [L("You decide to work on your material. Kenji, who notices everything, slides you a sticky note: \"She liked it. Trust me.\"", "你决定好好打磨一下段子。什么都看在眼里的 Kenji 递给你一张便利贴：“她喜欢。相信我。”")], "cake")
    s.gate("jd_high", ["roast=looks"], "looks", "cake")
    s.chat("looks", [
        ("kenji", L("(quietly, later) Small thing. Theo's been self-conscious about his hair since the chemo two years ago. He'd never say anything. Just so you know.", "（后来小声说）有件小事。两年前化疗以后，Theo 一直对自己的头发很在意。他永远不会说出来。只是让你知道一下。", ("self-conscious", "self-conscious", "（对自己外表等）在意、不自在。"))),
    ], "c2")
    s.choice("c2", [
        (L("Find Theo and apologize, quietly.", "去找 Theo，私下道个歉。"), "ap_yes", {"tone": "apologize", "set": {"apology": True}}),
        (L("Don't make it a bigger thing than it was.", "别把它搞成更大的事。"), "ap_no", {"tone": "let it go"}),
    ], prompt="Kenji's note")
    s.chat("ap_yes", [
        ("me", L("Theo — the hair joke. I didn't know. I'm sorry.", "Theo——那个头发的笑话。我不知道。对不起。")),
        ("theo", L("Hey. Thank you. Honestly, the fact that you came over means more than the joke. It was a pretty good joke, though.", "嘿。谢谢你。说真的，你特意过来比那个笑话本身更有意义。不过那笑话还挺好笑的。")),
    ], "cake")
    s.scene("ap_no", [L("Theo laughs at the next joke, and the next. But he wears a baseball cap for the rest of the evening.", "Theo 听到后面的笑话也照样笑。但那天晚上剩下的时间里，他一直戴着一顶棒球帽。")], "cake")
    s.chat("cake", [
        ("theo", L("Okay, my turn. Thank you, everyone, for the abuse. Narak — you've been here six weeks and you already roast like a local. That's terrifying and I love it.", "好，轮到我了。谢谢大家的“虐待”。Narak——你来了才六个星期，吐槽起来就像个本地人了。这太吓人了，我很喜欢。", ("roast like a local", "like-local", "像本地人一样（吐槽）。"))),
    ], "t2")
    take(s, "t2", "You already roast like a local. That's terrifying and I love it.", "你吐槽起来就像个本地人了。这太吓人了，我很喜欢。", [
        (L("He's a little scared of you now.", "他现在有点怕你了。"), "tt_scared", {"set": {"t2": "scared"}}),
        (L("A big compliment, wrapped in a joke.", "一个大大的夸奖，裹在玩笑里。"), "tt_compl", {"set": {"t2": "compliment"}, "hit": True}),
    ], "\"Terrifying and I love it\" is a very American way to say \"you're impressive.\" The fear is the joke; the love is the point.",
       "“太吓人了，我很喜欢”是很美式的“你很厉害”。害怕是玩笑，喜欢才是重点。")
    s.scene("tt_scared", [L("You promise to roast him gently next year. He says, \"That's what scares me.\"", "你保证明年会温柔地吐槽他。他说：“这正是我害怕的。”")], "endg")
    s.scene("tt_compl", [L("You say, \"Thank you. Your hair looks great, by the way.\" Everyone laughs. Theo laughs hardest.", "你说：“谢谢。顺便说一句，你的发型很好看。”所有人都笑了。Theo 笑得最厉害。")], "endg")
    s.gate("endg", ["roast=specific|twist", "t1=high"], "end_judge", "endg2")
    s.gate("endg2", ["apology"], "end_cap", "end_cake")
    s.end("end_judge", "The judge's verdict", "Monday, on your desk: a gold paper crown with RUTH'S PICK written in Sharpie. Nobody has received the crown in three seasons. Gabe is openly jealous. Ruth denies everything.", hidden=True,
          zh="周一，你的桌上放着一顶金色纸王冠，上面用记号笔写着“RUTH 之选”。三季以来没人得到过这顶王冠。Gabe 毫不掩饰地嫉妒。Ruth 一概否认。")
    s.end("end_cap", "The cap comes off", "Before he leaves, Theo takes off the baseball cap and hangs it on your chair. \"You keep it,\" he says. \"I don't need it today.\"",
          zh="走之前，Theo 摘下棒球帽，挂在你的椅子上。“你留着吧，”他说，“我今天不需要它了。”")
    s.end("end_cake", "Cake", "The cake says HAPPY BIRTHDAY THEO (SORRY). Gabe ordered it. It's the best joke of the night.",
          zh="蛋糕上写着“生日快乐 THEO（抱歉）”。是 Gabe 订的。这是今晚最好的笑话。")
    return s.pack()


# ---------------------------------------------------------------- 7
def ep7():
    s = Story(**meta(7, "Per my last email", "Dana and Brad are having a polite email war. You're cc'd.", "Wednesday, 8:15 AM", ["dana", "brad", "kenji", "theo"]))
    s.chat("start", [
        ("brad", L("Hi Dana! Just circling back on the Grandma storyline. Not sure if my last email got buried? Would love an update when you get a chance! 😊", "嗨 Dana！只是再跟进一下奶奶的故事线。不确定我上一封邮件是不是被淹没了？你有空的时候很希望能更新一下进展！😊",
                  ("circling back", "p.circle-back", "职场用语：再回到这个话题。"), ("got buried", "buried", "（邮件）被淹没了——委婉地说“你没回我”。")), {"mail": {"subject": "Re: Re: Grandma arc", "via": "Email · cc: you"}}),
        ("dana", L("Hi Brad, per my last email, the Grandma storyline is staying as outlined. Happy to hop on a call if anything is unclear. Best, Dana", "Brad 你好，正如我上一封邮件所说，奶奶的故事线按大纲保持不变。如有任何不清楚的地方，很乐意通个电话。祝好，Dana",
                  ("per my last email", "per-last", "“正如我上封邮件所说”——职场里最客气的不耐烦。"), ("Happy to hop on a call", "hop-call", "“很乐意通个电话”。")), {"mail": {"subject": "Re: Re: Re: Grandma arc", "via": "Email · cc: you"}}),
    ], "t1")
    take(s, "t1", "Per my last email… Happy to hop on a call if anything is unclear.", "正如我上一封邮件所说……如有任何不清楚的地方，很乐意通个电话。", [
        (L("Dana is being helpful and offering a call.", "Dana 很乐于帮忙，主动提出通电话。"), "e_help", {"set": {"t1": "helpful"}}),
        (L("Dana is annoyed: \"I already answered this. Read it.\"", "Dana 很恼火：“我已经回答过了。去读一下。”"), "e_annoyed", {"set": {"t1": "annoyed"}, "hit": True}),
    ], "\"Per my last email\" is office code for \"I already told you this.\" \"If anything is unclear\" adds a polite edge: the problem isn't my email.",
       "“正如我上一封邮件所说”是办公室暗语，意思是“我已经告诉过你了”。“如有不清楚的地方”再加了一层客气的锋芒：问题不在我的邮件。")
    s.scene("e_help", [L("You think it's a nice offer. Then you see Kenji, across the room, slowly shaking his head.", "你觉得这是个好意。然后你看到屋子那头的 Kenji 慢慢地摇了摇头。")], "kenji")
    s.scene("e_annoyed", [L("You read it twice and feel the temperature of the room drop two degrees.", "你读了两遍，感觉屋里的温度降了两度。")], "kenji")
    s.chat("kenji", [
        ("kenji", L("This is round four. In round five, someone says \"going forward.\" In round six, someone cc's a lawyer. We're at DEFCON \"Best, Dana.\"", "这是第四回合。第五回合会有人说“今后”。第六回合会有人抄送律师。我们现在处于“祝好，Dana”级别的战备状态。", ("going forward", "going-forward", "“今后”——邮件里常用来立规矩。")), SLACK),
        ("kenji", L("Also: Brad wants your opinion. Separately. He just emailed you directly.", "另外：Brad 想听你的意见。单独地。他刚才直接给你发了邮件。"), SLACK),
    ], "brad2")
    s.chat("brad2", [
        ("brad", L("Hey Narak! Quick one — off the record, between us, do you think the Grandma arc is maybe a little too… niche? Just curious! No wrong answers!", "嗨 Narak！简单问一下——私下说，就我们俩之间，你觉得奶奶的故事线是不是有点太……小众了？只是好奇！没有错误答案！",
                  ("off the record", "off-record", "私下说、不作记录。"), ("No wrong answers", "no-wrong", "“没有错误答案”——常常是有的。")), {"mail": {"subject": "Quick q", "via": "Email"}}),
    ], "t2")
    take(s, "t2", "Off the record, between us… No wrong answers!", "私下说，就我们俩之间……没有错误答案！", [
        (L("A friendly, private chat. He just wants your honest view.", "友好的私下聊天。他只是想听你的真实看法。"), "b_friendly", {"set": {"t2": "friendly"}}),
        (L("He's looking for an ally against Dana — and your answer won't stay private.", "他在找对付 Dana 的盟友——而你的回答不会一直保密。"), "b_ally", {"set": {"t2": "ally"}, "hit": True}),
    ], "When someone with power emails you \"off the record\" in the middle of a conflict, assume it's on the record. Brad wanted to quote you in round five.",
       "当一个有权力的人在冲突中途给你发“私下说”的邮件，就当它是要记录在案的。Brad 想在第五回合引用你的话。")
    s.choice("b_friendly", [
        (L("\"Honestly, a little! Maybe it could be broader.\"", "“说实话，是有一点！也许可以更大众一点。”"), "r_agree", {"tone": "agree", "set": {"reply": "agree"}}),
        (L("\"I think the specificity is what makes it work — but that's really Dana's call.\"", "“我觉得正是这种具体性让它成立——不过这真的要由 Dana 来决定。”", ("Dana's call", "your-call", "某人说了算。")), "r_defer", {"tone": "loyal & polite", "set": {"reply": "defer"}}),
    ], prompt="Reply to Brad")
    s.choice("b_ally", [
        (L("Reply-all-safe answer: \"Great question! I'd love to discuss it with Dana and you together.\"", "一个可以被所有人看到的回答：“好问题！我很希望和 Dana 还有你一起讨论。”"), "r_safe", {"tone": "bring Dana in", "set": {"reply": "safe"}}),
        (L("Forward it to Dana with \"FYI.\"", "把它转发给 Dana，附上“供参考”。", ("FYI", "fyi", "for your information，供参考。")), "r_fwd", {"tone": "forward it", "set": {"reply": "forward"}}),
        (L("\"I think the specificity is what makes it work — but that's really Dana's call.\"", "“我觉得正是这种具体性让它成立——不过这真的要由 Dana 来决定。”"), "r_defer", {"tone": "loyal & polite", "set": {"reply": "defer"}}),
    ], prompt="Reply to Brad")
    s.chat("r_agree", [("brad", L("Thanks!! Super helpful. 😊", "谢谢！！超有帮助。😊"), {"mail": {"subject": "Re: Quick q", "via": "Email"}})], "r5")
    s.chat("r_defer", [("brad", L("Totally, totally. Thanks!", "当然，当然。谢谢！"), {"mail": {"subject": "Re: Quick q", "via": "Email"}})], "r5")
    s.chat("r_safe", [("brad", L("Ha — sure! Let's not make it a whole thing.", "哈——当然！别搞成什么大事。"), {"mail": {"subject": "Re: Quick q", "via": "Email"}})], "r5")
    s.chat("r_fwd", [("dana", L("Thank you. I'll handle it. Going forward, please send me anything like this.", "谢谢。我来处理。今后有这类事情请都发给我。"), {"mail": {"subject": "Fwd: Quick q", "via": "Email"}})], "r5")
    s.gate("r5", ["reply=agree"], "r5_bad", "r5_ok")
    s.chat("r5_bad", [
        ("brad", L("Dana, going forward, I think we should consider that even our own consultant feels the arc may be a bit niche. Best, Brad", "Dana，今后我认为我们应该考虑到，连我们自己的顾问都觉得这条故事线可能有点小众。祝好，Brad"), {"mail": {"subject": "Re: Re: Re: Re: Grandma arc", "via": "Email · cc: everyone"}}),
        ("theo", L("oh no. round five. and he quoted you", "哦不。第五回合。而且他引用了你的话"), SLACK),
    ], "fix")
    s.choice("fix", [
        (L("Walk into Dana's office and tell her exactly what you wrote and why.", "走进 Dana 的办公室，原原本本告诉她你写了什么、为什么。"), "fx_own", {"tone": "own it", "set": {"owned": True}}),
        (L("Reply-all to clarify: \"To clarify, I fully support the current arc.\"", "回复全部来澄清：“澄清一下，我完全支持现在的故事线。”"), "fx_all", {"tone": "clarify publicly", "set": {"owned": True}}),
    ], prompt="You've been quoted")
    s.chat("fx_own", [("dana", L("Thank you for telling me before I found out. That's the whole job, honestly. I'll handle Brad.", "谢谢你在我发现之前先告诉我。说实话，这就是整个工作的意义。Brad 我来处理。"))], "endg")
    s.chat("fx_all", [("kenji", L("Bold. Effective. Brad has gone quiet. Dana sent a single 👍. In this office that's a parade.", "大胆。有效。Brad 不说话了。Dana 发了一个👍。在这个办公室里这相当于一场游行。"), SLACK)], "endg")
    s.chat("r5_ok", [("kenji", L("Round five never came. Brad went quiet. I think you just ended a war without firing a shot.", "第五回合始终没来。Brad 不说话了。我觉得你一枪没开就结束了一场战争。", ("without firing a shot", "firing-shot", "不费一兵一卒。")), SLACK)], "endg")
    s.gate("endg", ["t1=annoyed", "t2=ally", "reply=safe|forward"], "end_ceasefire", "endg2")
    s.gate("endg2", ["owned"], "end_owned", "end_round")
    s.end("end_ceasefire", "Ceasefire", "Friday, Dana and Brad have lunch. Together. In person. Dana comes back and says, to no one in particular, \"Sometimes you just have to bring everyone into the same email.\" Then she looks at you.", hidden=True,
          zh="周五，Dana 和 Brad 一起吃了午饭。面对面地。Dana 回来以后，对着空气说：“有时候你就是得把所有人拉进同一封邮件。”然后她看了你一眼。")
    s.end("end_owned", "Before she found out", "Dana doesn't mention it again. But the next week, she starts cc'ing you on everything. You're not sure if that's a reward.",
          zh="Dana 再也没提这件事。但第二周，她开始在所有邮件里抄送你。你不确定这算不算奖励。")
    s.end("end_round", "Round four", "The war continues, politely. Everyone is \"just circling back.\" Nobody is going anywhere.",
          zh="战争在继续，很有礼貌地。每个人都在“再跟进一下”。谁都没往前走一步。")
    return s.pack()


# ---------------------------------------------------------------- 8
def ep8():
    s = Story(**meta(8, "We should grab coffee", "Everyone in LA wants to grab coffee. Almost nobody grabs coffee.", "Thursday, 4:30 PM", ["gabe", "theo", "ruth", "kenji"]))
    s.chat("start", [
        ("gabe", L("hey, we should grab coffee sometime! like, outside of work. no pressure", "嘿，我们找时间喝杯咖啡吧！就是，工作之外。没压力"), TEXT),
    ], "t1")
    take(s, "t1", "we should grab coffee sometime! no pressure", "我们找时间喝杯咖啡吧！没压力", [
        (L("A friendly phrase. It doesn't really mean coffee.", "只是客套话。不是真的要喝咖啡。"), "c_polite", {"set": {"t1": "polite"}}),
        (L("He means it. He wants to talk about something.", "他是认真的。他有事想说。"), "c_real", {"set": {"t1": "real"}, "hit": True}),
    ], "Usually \"we should grab coffee sometime\" is a polite nothing. But Gabe texted it, unprompted, at 4:30 on a Thursday, with \"outside of work.\" That's specific. He had something to say.",
       "通常“找时间喝杯咖啡”只是客套。但 Gabe 是在周四下午4:30主动发消息说的，还特意加了“工作之外”。这很具体。他有话要说。")
    s.chat("c_polite", [("me", L("totally! sometime!", "一定！找时间！"), TEXT), ("gabe", L("cool cool", "好的好的"), TEXT)], "ruth")
    s.chat("c_real", [("me", L("I'd love that. Tomorrow before work? 8:30?", "好啊。明天上班前？8点半？"), TEXT), ("gabe", L("oh. ok. yes. I know a place", "哦。好。行。我知道一个地方"), TEXT)], "cafe")
    s.chat("ruth", [
        ("ruth", L("Is Gabe okay? He's been eating almonds one at a time again. That's his tell.", "Gabe 还好吗？他又开始一颗一颗地吃杏仁了。那是他的破绽。", ("his tell", "tell", "暴露真实情绪的小动作（来自扑克）。"))),
    ], "c2")
    s.choice("c2", [
        (L("\"He asked me to grab coffee. Maybe I should actually do it.\"", "“他约我喝咖啡。也许我真的该去。”"), "cafe", {"tone": "follow up", "set": {"late": True}}),
        (L("\"He's probably just tired.\"", "“他可能只是累了。”"), "nocafe", {"tone": "let it be"}),
    ], prompt="Ruth notices")
    s.scene("nocafe", [L("Two weeks later, Gabe gives notice. He's been offered a job on another show. Everyone is surprised. Ruth isn't. \"The almonds,\" she says.", "两周后，Gabe 提出了辞职。另一部剧给了他一份工作。所有人都很惊讶。Ruth 不惊讶。“杏仁，”她说。", ("gives notice", "give-notice", "提出辞职（提前通知）。"))], "endg")
    s.scene("cafe", [L("A café in Silver Lake where the coffee costs nine dollars and comes with a speech. Gabe orders a drink he can't pronounce and doesn't touch it.", "银湖区的一家咖啡馆，一杯咖啡九美元，还附带一段介绍。Gabe 点了一杯他自己都念不出名字的饮料，一口没喝。")], "g1")
    s.chat("g1", [
        ("gabe", L("So, okay. Don't freak out. I got an offer. From another show. More money, a bigger title. They need an answer Monday.", "那个，好。别慌。我拿到了一个offer。另一部剧的。钱更多，职位更高。他们要我周一答复。", ("Don't freak out", "freak-out", "别慌、别激动。"))),
        ("gabe", L("And I feel like a traitor? Dana gave me my first job. But honestly, I'm not sure she even notices me. I'm the page 22 guy.", "而且我觉得自己像个叛徒？Dana 给了我第一份工作。但说实话，我都不确定她有没有注意到我。我就是那个第22页的家伙。")),
    ], "t2")
    take(s, "t2", "I'm not sure she even notices me. I'm the page 22 guy.", "我都不确定她有没有注意到我。我就是那个第22页的家伙。", [
        (L("He's joking about page 22 again.", "他又在拿第22页开玩笑。"), "gt_joke", {"set": {"t2": "joke"}}),
        (L("He doesn't really want to leave. He wants to feel valued.", "他其实不想走。他想被重视。"), "gt_valued", {"set": {"t2": "valued"}, "hit": True}),
        (L("He's already decided to go.", "他已经决定要走了。"), "gt_gone", {"set": {"t2": "gone"}}),
    ], "People who have decided to leave don't ask whether their boss notices them. Gabe wasn't asking for permission to go — he was asking whether he matters here.",
       "已经决定要走的人，不会去问老板有没有注意到自己。Gabe 不是在征求离开的许可——他是在问自己在这里重不重要。")
    s.scene("gt_joke", [L("You laugh. He laughs too, a beat late.", "你笑了。他也笑了，慢了半拍。")], "c3")
    s.scene("gt_valued", [L("You notice he hasn't touched the drink. He's been waiting for someone to say he's good at this.", "你注意到他一口饮料都没喝。他一直在等有人告诉他，他很擅长这份工作。")], "c3")
    s.scene("gt_gone", [L("You start thinking about who'll replace him. Then you see his face and stop.", "你开始想谁会接替他。然后你看到他的表情，停住了。")], "c3")
    s.choice("c3", [
        (L("\"Taking a better job isn't betrayal. That's just a career. But before you decide — have you told Dana what you just told me?\"", "“接受更好的工作不是背叛。那只是职业发展。但在你决定之前——你有没有把你刚才跟我说的话告诉 Dana？”"), "g_tell", {"tone": "honest advice", "set": {"gabe": "tell"}}),
        (L("\"Take it. You deserve more.\"", "“接吧。你值得更好的。”"), "g_take", {"tone": "go", "set": {"gabe": "take"}}),
        (L("\"Stay. The show needs you.\"", "“留下。这部剧需要你。”"), "g_stay", {"tone": "stay", "set": {"gabe": "stay"}}),
    ], prompt="Gabe's offer")
    s.chat("g_tell", [("gabe", L("Tell Dana? Like, with words? To her face? …Oh my god. Okay. I'm going to do the scariest thing I've ever done.", "告诉 Dana？就是，用嘴说？当着她的面？……天哪。好吧。我要去做我这辈子最吓人的一件事了。"))], "dana")
    s.chat("g_take", [("gabe", L("Yeah. Yeah, you're right. Thank you. I'll tell her Monday. Will you… be there? Like, nearby?", "嗯。嗯，你说得对。谢谢你。我周一跟她说。你能……在场吗？就是，在附近？"))], "endg")
    s.chat("g_stay", [("gabe", L("You think? …Okay. Maybe. I'll think about it. Thanks for the nine-dollar coffee. I mean, I paid. But thanks.", "你觉得？……好吧。也许吧。我考虑考虑。谢谢这杯九美元的咖啡。我是说，是我付的钱。不过还是谢谢。"))], "endg")
    s.chat("dana", [("dana", L("(Friday, to Gabe, overheard through a door) …I didn't say anything because I assumed you knew. You're on this show because you're good, Gabe. I'm terrible at saying that. I'm saying it now.", "（周五，对 Gabe，隔着门听到的）……我什么都没说，是因为我以为你知道。你在这部剧里是因为你很优秀，Gabe。我很不擅长说这种话。我现在说了。"))], "endg")
    s.gate("endg", ["t1=real", "gabe=tell"], "end_promo", "endg2")
    s.gate("endg2", ["gabe=take"], "end_goodbye", "end_almonds")
    s.end("end_promo", "Story editor", "Monday morning, there's a new name on the whiteboard under STORY EDITOR: Gabe. He stayed. Dana gave him the promotion herself, and he cried in the parking garage, and only you know.", hidden=True,
          zh="周一早上，白板上“故事编辑”下面多了一个名字：Gabe。他留下了。Dana 亲自给了他这次升职，他在停车楼里哭了，只有你知道。")
    s.end("end_goodbye", "A good goodbye", "Gabe's last day has a cake that says GOOD LUCK (SORRY ABOUT PAGE 22). He leaves the room better than he found it, which is all anyone can do.",
          zh="Gabe 最后一天的蛋糕上写着“祝你好运（第22页的事抱歉了）”。他离开时，这间屋子比他来时更好——这已经是一个人能做到的全部了。")
    s.end("end_almonds", "The almonds", "Ruth puts a new bowl of almonds on the table. \"Watch the almonds,\" she tells you. \"The almonds always know.\"",
          zh="Ruth 在桌上放了一碗新的杏仁。“盯着杏仁，”她对你说，“杏仁什么都知道。”")
    return s.pack()


# ---------------------------------------------------------------- 9
def ep9():
    s = Story(**meta(9, "It's fine", "Ruth says she's fine. Ruth is never fine.", "Tuesday, 11:00 AM", ["ruth", "dana", "theo", "kenji", "meilin"]))
    s.chat("start", [
        ("kenji", L("FYI: the network is \"restructuring the room\" for season two. Nobody knows what that means. Everybody knows what that means.", "供参考：电视网要为第二季“重组编剧室”。没人知道那是什么意思。每个人都知道那是什么意思。", ("restructuring", "restructuring", "重组——常是裁员的委婉说法。")), SLACK),
    ], "r1")
    s.chat("r1", [
        ("ruth", L("Oh, I heard. It's fine. I've been restructured before. 1998, 2004, twice in 2011. It's fine.", "哦，我听说了。没事。我以前也被重组过。1998年，2004年，2011年两次。没事。")),
        ("ruth", L("Anyway! Who wants to hear about my cat's new medication? Nobody? Great.", "总之！谁想听听我的猫的新药？没人？很好。")),
    ], "t1")
    take(s, "t1", "It's fine. I've been restructured before. It's fine.", "没事。我以前也被重组过。没事。", [
        (L("She's experienced. She's really fine.", "她经验丰富。她真的没事。"), "rf_fine", {"set": {"t1": "fine"}}),
        (L("She's scared, and changing the subject with a joke.", "她害怕了，在用玩笑转移话题。"), "rf_scared", {"set": {"t1": "scared"}, "hit": True}),
    ], "Saying \"it's fine\" twice, listing every time it happened, then changing the subject — that's not fine. Ruth is 64 in an industry that quietly stops calling people her age.",
       "说了两遍“没事”，列出每一次被重组的年份，然后转移话题——这不是没事。Ruth 64岁了，而这个行业会悄悄地不再联系她这个年纪的人。")
    s.scene("rf_fine", [L("You laugh at the cat joke. Ruth laughs too, a second too late.", "你被猫的笑话逗笑了。Ruth 也笑了，晚了一秒钟。")], "lunch")
    s.scene("rf_scared", [L("You notice she's holding her coffee with both hands, the way people do when they're cold. It's 78 degrees.", "你注意到她用两只手捧着咖啡，就像人觉得冷的时候那样。现在是华氏78度。")], "lunch")
    s.chat("lunch", [
        ("meilin", L("(finding you at lunch) Ruth won't tell you, so I will. If they cut her, it's not about the jokes. It's about her age. They'll call it \"a fresh voice.\"", "（午饭时找到你）Ruth 不会跟你说，所以我来说。如果他们裁掉她，不是因为她的笑话。是因为她的年龄。他们会管这叫“新鲜的声音”。", ("a fresh voice", "fresh-voice", "“新鲜的声音”——有时是“我们要更年轻的人”的委婉说法。"))),
        ("meilin", L("She wrote Grandma's best scene, you know. The one everyone thinks Theo wrote. She gave it to him because he needed a win.", "你知道吗，奶奶最好的那场戏是她写的。大家都以为是 Theo 写的那场。她让给了他，因为他需要一场胜利。")),
    ], "c2")
    s.choice("c2", [
        (L("Tell Dana, privately, what Ruth has done for the show — with specifics.", "私下告诉 Dana，Ruth 为这部剧做了什么——要说具体的。"), "d_tell", {"tone": "advocate", "set": {"act": "dana"}}),
        (L("Talk to Ruth first. It's her story to tell.", "先跟 Ruth 谈。这是她的事，该由她来说。", ("her story to tell", "story-to-tell", "该由本人讲述的事——尊重边界。")), "d_ruth", {"tone": "ask Ruth", "set": {"act": "ruth"}}),
        (L("Stay out of it. It's above your pay grade.", "别插手。这超出了你的职责范围。", ("above your pay grade", "pay-grade", "超出你的级别和权限。")), "d_out", {"tone": "stay out", "set": {"act": "none"}}),
    ], prompt="What do you do?")
    s.chat("d_tell", [
        ("dana", L("…The Grandma scene was Ruth's? She never said. She never says.", "……奶奶那场戏是 Ruth 写的？她从没说过。她从来不说。")),
        ("dana", L("Thank you. I can't promise anything. But I can stop being surprised.", "谢谢你。我什么都不能保证。但我可以不再被蒙在鼓里了。")),
    ], "ruth2")
    s.chat("d_ruth", [
        ("ruth", L("Who told you? Mei-Lin. Of course. That woman has never kept a secret in her life.", "谁告诉你的？Mei-Lin。当然了。那个女人这辈子就没守住过一个秘密。")),
        ("ruth", L("…Okay. Yes. I'm scared. Happy? Don't tell anyone. Except Dana. Maybe tell Dana. Ugh.", "……好吧。是的。我害怕。满意了？别告诉任何人。除了 Dana。也许可以告诉 Dana。唉。")),
    ], "ruth2")
    s.nodes["d_ruth"]["set"] = {"act": "ruth", "ruth_ok": True}
    s.scene("d_out", [L("You stay out of it. It feels professional. It also feels like watching someone stand in the rain.", "你没有插手。这感觉很专业。也感觉像在看着一个人站在雨里。")], "ruth2")
    s.chat("ruth2", [
        ("ruth", L("(at the end of the day) You know what, kid? You're going to be very good at this. Don't let that go to your head.", "（下班时）知道吗，孩子？你会非常擅长这一行的。别因此得意忘形。", ("let that go to your head", "go-to-your-head", "因为被夸而骄傲自满。"))),
    ], "t2")
    take(s, "t2", "You're going to be very good at this. Don't let that go to your head.", "你会非常擅长这一行的。别因此得意忘形。", [
        (L("A compliment with a joke on the end, so it doesn't get emotional.", "一句夸奖，结尾加个玩笑，免得太煽情。"), "fin_warm", {"set": {"t2": "warm"}, "hit": True}),
        (L("A warning. She thinks you're getting arrogant.", "一个警告。她觉得你开始骄傲了。"), "fin_warn", {"set": {"t2": "warn"}}),
    ], "Americans often attach a small joke to a sincere compliment — \"don't let it go to your head\" — so neither person has to stay in the emotional moment too long.",
       "美国人常在真诚的夸奖后面加一个小玩笑——“别得意忘形”——这样谁都不用在煽情的时刻停留太久。")
    s.scene("fin_warm", [L("You say, \"Too late.\" She laughs — the real one, the one that's a little too loud for the room.", "你说：“晚了。”她笑了——是真的笑，那种对这间屋子来说有点太响的笑。")], "endg")
    s.scene("fin_warn", [L("You spend the evening wondering what you did wrong. Kenji texts: \"She's never said that to anyone. Ever.\"", "你整晚都在想自己做错了什么。Kenji 发来消息：“她从来没对任何人说过这句话。从来没有。”")], "endg")
    s.gate("endg", ["t1=scared", "act=dana|ruth", "t2=warm"], "end_voice", "endg2")
    s.gate("endg2", ["act=none"], "end_rain", "end_fine")
    s.end("end_voice", "A fresh voice", "The season two staff list comes out Friday. Ruth's name is on it, with a new title: Co-Executive Producer. Under it, in Dana's handwriting on the printed copy: \"Experienced voice.\" Ruth pretends she didn't see it. She takes the copy home.", hidden=True,
          zh="周五，第二季的编剧名单公布了。Ruth 的名字在上面，还有一个新职位：联合执行制片人。在打印出来的名单上，Dana 在下面手写了一句：“有经验的声音。”Ruth 假装没看到。她把那份名单带回了家。")
    s.end("end_rain", "Above your pay grade", "Ruth stays — this time. But you wonder, for a long time, what would have happened if somebody had said something.",
          zh="Ruth 留下了——这一次。但很长一段时间里，你都在想，如果当时有人开口说点什么，会发生什么。")
    s.end("end_fine", "It's fine", "\"It's fine,\" Ruth says on Friday, and this time, you think, she might mean it. Maybe forty percent.",
          zh="周五，Ruth 说“没事”，这一次，你觉得她也许是认真的。大概百分之四十。")
    return s.pack()


# ---------------------------------------------------------------- 10
def ep10():
    s = Story(**meta(10, "That's a wrap", "Taping night. A live audience. Everything you learned, all at once.", "Friday, 6:30 PM", ["dana", "theo", "ruth", "gabe", "kenji", "meilin", "brad"]))
    s.scene("start", [L("Stage 9, taping night. Two hundred people in the bleachers, a warm-up comedian throwing candy, and Mei-Lin backstage doing vocal exercises that sound like a kettle.", "9号摄影棚，录制之夜。看台上坐着两百个观众，一个暖场演员在往下扔糖果，Mei-Lin 在后台做着听起来像烧水壶的发声练习。")], "b1")
    s.chat("b1", [
        ("brad", L("Narak! Big night! Hey, quick thing — the network wants to cut the subtitle scene. Just for time. It's not personal. You get it.", "Narak！大日子！嘿，小事一件——电视网想剪掉字幕那场戏。只是为了时长。不是针对谁。你懂的。", ("It's not personal", "not-personal", "“不是针对你”——常在做出伤人的决定时说。"))),
    ], "t1")
    take(s, "t1", "Just for time. It's not personal. You get it.", "只是为了时长。不是针对谁。你懂的。", [
        (L("It's really just about time. He's being reasonable.", "真的只是因为时长。他很讲道理。"), "cut_time", {"set": {"t1": "time"}}),
        (L("It's not about time. Someone at the network doesn't like the scene.", "跟时长无关。电视网有人不喜欢这场戏。"), "cut_real", {"set": {"t1": "real"}, "hit": True}),
    ], "\"Just for time\" plus \"it's not personal\" plus \"you get it\" — three softeners in one breath. The episode was two minutes short, not long. Someone upstairs was nervous about subtitles.",
       "“只是为了时长”加上“不是针对谁”再加上“你懂的”——一口气用了三个软化词。而这一集其实短了两分钟，不是长了。是楼上有人对字幕感到紧张。")
    s.choice("cut_time", [
        (L("\"Okay. I understand.\"", "“好的。我理解。”"), "brad_ok", {"tone": "accept", "set": {"scene": "cut"}}),
        (L("\"Can we check the timing with Kenji first? I thought we were short.\"", "“能先跟 Kenji 核对一下时长吗？我以为我们是短了。”"), "kenji", {"tone": "check the facts", "set": {"scene": "check"}}),
    ], prompt="Reply to Brad")
    s.choice("cut_real", [
        (L("\"I get it. Before we cut it — could we let the audience decide? Tape it tonight, and if it doesn't land, it goes.\"", "“我理解。在剪之前——能不能让观众来决定？今晚先录，如果效果不好，就剪掉。”", ("land", "land", "（笑话）奏效、引起反响。")), "brad_deal", {"tone": "propose a test", "set": {"scene": "test"}}),
        (L("\"Can we check the timing with Kenji first? I thought we were short.\"", "“能先跟 Kenji 核对一下时长吗？我以为我们是短了。”"), "kenji", {"tone": "check the facts", "set": {"scene": "check"}}),
        (L("\"With respect, Brad, that's not a time problem.\"", "“恕我直言，Brad，这不是时长的问题。”", ("With respect", "with-respect", "“恕我直言”——后面通常是反对意见。")), "brad_direct", {"tone": "say it", "set": {"scene": "direct"}}),
    ], prompt="Reply to Brad")
    s.chat("brad_ok", [("brad", L("You're the best! Easy.", "你最棒了！简单。"))], "show")
    s.chat("kenji", [("kenji", L("We're two minutes and ten seconds short. If we cut that scene, we're four minutes short. I have a spreadsheet.", "我们短了两分十秒。如果剪掉那场戏，就短了四分钟。我有表格。", ("I have a spreadsheet", "spreadsheet", "“我有表格（为证）”——用数据说话。")))], "brad_deal")
    s.chat("brad_deal", [("brad", L("…Okay. Audience decides. If it dies, it's gone. Deal?", "……好吧。观众决定。如果冷场，就剪。成交？"))], "show")
    s.nodes["brad_deal"]["set"] = {"scene": "test"}
    s.chat("brad_direct", [("brad", L("Wow. Okay. Noted. Let's… see how it plays.", "哇。好吧。记下了。我们……看看效果吧。", ("Noted", "noted", "“记下了”——有时是冷淡的结束语。")))], "show")
    s.scene("show", [L("8:40 PM. The subtitle scene. Mei-Lin answers her grandson in perfect Mandarin; the subtitles on the monitors say something completely different from his face. Two hundred people laugh so hard the warm-up comedian sits down.", "晚上8:40。字幕那场戏。Mei-Lin 用标准的普通话回答孙子；监视器上的字幕和他脸上的表情完全对不上。两百个人笑得前仰后合，暖场演员都坐下了。")], "sg")
    s.gate("sg", ["scene=cut"], "show_cut", "show2")
    s.scene("show_cut", [L("— or they would have, if it hadn't been cut. Instead, the episode runs four minutes short, and the editors fill it with a long, silent shot of a wok.", "——如果没被剪掉的话，本该是这样的。结果，这一集短了四分钟，剪辑师用一个长长的、无声的炒锅镜头把它填满了。")], "after")
    s.scene("show2", [L("Brad, at the back, is laughing too. Then he's typing on his phone. Then he's laughing again.", "后排的 Brad 也在笑。然后他在手机上打字。然后他又笑了。")], "after")
    s.chat("after", [
        ("dana", L("(on the empty stage, after) So. Not bad for a rookie.", "（散场后，在空荡荡的舞台上）所以。对新人来说还不错。")),
        ("ruth", L("Hey. That's my line.", "嘿。那是我的台词。")),
    ], "t2")
    take(s, "t2", "So. Not bad for a rookie.", "所以。对新人来说还不错。", [
        (L("Dana is being lukewarm. It was just okay.", "Dana 态度平平。表现只是还行。"), "dn_meh", {"set": {"t2": "meh"}}),
        (L("Dana is borrowing Ruth's highest compliment — on purpose.", "Dana 故意借用了 Ruth 的最高赞美。"), "dn_high", {"set": {"t2": "high"}, "hit": True}),
    ], "Dana knew exactly whose line that was. Using Ruth's words in front of Ruth turned a small phrase into the biggest compliment in the room.",
       "Dana 很清楚那是谁的台词。当着 Ruth 的面用她的话，把一句小小的话变成了全场最大的夸奖。")
    s.scene("dn_meh", [L("You nod politely. Ruth rolls her eyes so hard it's audible: \"Oh, honey. That was a parade.\"", "你礼貌地点点头。Ruth 翻了一个白眼，用力到几乎能听见：“哦，亲爱的。那可是一场游行。”")], "after2")
    s.scene("dn_high", [L("You look at Ruth. Ruth looks at Dana. Dana looks at the ceiling, which is what Dana does instead of smiling.", "你看着 Ruth。Ruth 看着 Dana。Dana 看着天花板——那是 Dana 代替微笑的方式。")], "after2")
    s.chat("after2", [
        ("theo", L("Speech! Sorry. No. Speech, though?", "讲几句！抱歉。不用了。不过，讲几句？")),
    ], "c3")
    s.choice("c3", [
        (L("\"I came here to make Grandma sound real. You taught me that nobody here says what they mean, and somehow everybody understands each other anyway. Love that.\"", "“我来这儿是为了让奶奶听起来真实。你们教会了我：这里没人直说自己的意思，但不知怎么的，大家还是都懂彼此。Love that。”"), "sp_love", {"tone": "love that", "set": {"speech": "love"}}),
        (L("\"Well. That happened.\"", "“好吧。这事发生了。”"), "sp_happened", {"tone": "deadpan", "set": {"speech": "dry"}}),
        (L("\"Thank you. Really. No joke.\"", "“谢谢你们。真的。不开玩笑。”"), "sp_plain", {"tone": "plain & sincere", "set": {"speech": "plain"}}),
    ], prompt="Your speech")
    s.scene("sp_love", [L("Dana raises an eyebrow. \"Which kind of 'love that'?\" \"The real one,\" you say. She nods. She writes it on the whiteboard.", "Dana 挑了挑眉。“哪一种 love that？”“真的那种，”你说。她点了点头。她把它写到了白板上。")], "endg")
    s.scene("sp_happened", [L("Ruth laughs so hard she has to lean on the fake restaurant counter, which immediately falls over.", "Ruth 笑得不得不靠在假餐馆的柜台上，柜台立刻倒了。")], "endg")
    s.scene("sp_plain", [L("It's quiet for a second. In a room full of jokes, the plain sentence is the one that lands hardest.", "安静了一秒钟。在一屋子的笑话里，最朴素的那句话最有分量。")], "endg")
    s.gate("endg", ["scene=test|check", "end_lines-e3=end_wok|end_mother", "end_lines-e9=end_voice", "speech=love|plain"], "end_wrap", "endg2")
    s.gate("endg2", ["scene=cut"], "end_wok_shot", "end_taped")
    s.end("end_wrap", "That's a wrap", "Three weeks later, the episode airs. The subtitle scene goes viral. In the end credits, under CONSULTANT, there's your name — and under it, one line nobody approved, which Kenji swears he didn't add: 我妈妈以前常说. Somewhere in the building, Mei-Lin is laughing.", hidden=True,
          zh="三周后，这一集播出了。字幕那场戏火遍全网。片尾字幕里，“顾问”下面是你的名字——再下面还有一行谁都没批准过、Kenji 发誓不是他加的字：我妈妈以前常说。大楼里的某个地方，Mei-Lin 在笑。")
    s.end("end_wok_shot", "The wok shot", "The silent wok shot becomes, against all odds, the most talked-about moment of the episode. Nobody knows why. Ruth calls it \"accidental art.\" Brad takes credit.",
          zh="那个无声的炒锅镜头，出乎所有人意料，成了这一集最受热议的时刻。没人知道为什么。Ruth 称它为“意外的艺术”。Brad 把功劳揽到了自己头上。")
    s.end("end_taped", "Taped", "The scene stays. The audience laughed. Brad says, \"See? I always loved it.\" Everyone, at the same time, says: \"Love that.\"",
          zh="那场戏保留了下来。观众笑了。Brad 说：“看吧？我一直都很喜欢它。”所有人同时说：“Love that。”")
    return s.pack()


def packs():
    return [world(), ep1(), ep2(), ep3(), ep4(), ep5(), ep6(), ep7(), ep8(), ep9(), ep10()]
