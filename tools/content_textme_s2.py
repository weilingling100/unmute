"""Text Me · Season 2 "Before March" — episodes 1–3.
Starts from how Season 1 ended (world flags: rel, promise_visit, end_textme-s1-e5 …).
Every line is written with its Chinese: L("English", "中文", ("surface", "chunk id", "这里的意思")).
Chunk ids: "p.*" = core phrase, otherwise content_gloss.py (Season 1) or content_gloss_s2.py.
alts=[L(...)] are Echo wordings: same meaning, a different phrase you may need to meet again.
"""
from story_kit import Story, L

CAST = {
    "maya": {"name": "Maya", "bio": "Your best friend. Just moved from Chicago to Denver for a new job. Says she's fine.", "color": "#E07A5F", "rel": "friend",
             "reg": ["casual", "playful", "slang", "neutral", "intimate"]},
    "ethan": {"name": "Ethan", "bio": "From Portland, in Iași until March. Remote engineer, strong opinions about cheese, bad at saying things in person.", "color": "#3D7EA6", "rel": "romance",
              "reg": ["casual", "playful", "neutral", "intimate"]},
    "claire": {"name": "Claire", "bio": "Ethan's older sister. ER nurse in Seattle. Says exactly what she thinks, usually after a night shift.", "color": "#7A5CA8", "rel": "acquaintance",
               "reg": ["casual", "neutral", "playful"]},
}
THREADS = {
    "maya": {"title": "Maya"},
    "ethan": {"title": "Ethan"},
    "claire": {"title": "+1 (206) •••-••41", "after": {"flag": "claire_saved", "title": "Claire"}, "color": "#7A5CA8"},
}


def meta(n, title, tagline, when):
    return dict(id=f"textme-s2-e{n}", type="episode", world="textme", version=1, rev=0, season=2, seasonTitle="Before March",
                order=n, title=title, tagline=tagline, when=when, cast=CAST, threads=THREADS, start="start")


# ---------------------------------------------------------------- episode 1
def ep1():
    s = Story(**meta(1, "New year, new zip code", "Maya made it to Denver. She says she likes the quiet.", "Saturday, 8:04 AM"))
    s.chat("start", [
        ("maya", L("happy new year from DENVER 🏔️", "来自丹佛的新年快乐 🏔️")),
        ("maya", L("it's 11pm here and I'm sitting on an air mattress eating cereal out of a mug",
                   "这边晚上11点，我坐在充气床垫上，用马克杯吃麦片")),
        ("maya", L("the bowls are in a box. somewhere", "碗在某个箱子里。也不知道哪个")),
        ("maya", L("also my view is a parking garage. very inspiring. 10/10", "还有，我窗外是个停车楼。非常励志。满分",
                   ("very inspiring", "very-inspiring", "反话：一点都不励志，她在自嘲。"))),
    ], "c1", th="maya")
    s.choice("c1", [
        (L("MAYA. you did it. you actually moved 🎉", "MAYA！你做到了！你真的搬过去了 🎉",
           ("you did it", "you-did-it", "为她迈出这一步真心高兴。")), "move", {"tone": "hype", "set": {"s2_open": "hype"}}),
        (L("cereal out of a mug is a valid life choice", "用马克杯吃麦片也是一种正当的人生选择",
           ("a valid life choice", "valid-choice", "一本正经地支持她的狼狈，是朋友间的幽默。")), "move", {"tone": "deadpan", "set": {"s2_open": "deadpan"}}),
        (L("wait. 11pm, alone, on an air mattress? how are you really doing?", "等等。晚上11点，一个人，睡充气床垫？你到底过得怎么样？",
           ("how are you really doing?", "really-doing", "加了 really，表示你不想听客套话。"),
           alts=[L("just checking in — 11pm, alone, on an air mattress? how are you really doing?", "就想问问——晚上11点，一个人，睡充气床垫？你到底过得怎么样？",
                   ("just checking in", "p.check-in", "轻轻地表示关心，不显得紧张。"), ("how are you really doing?", "really-doing", "加了 really，表示你不想听客套话。"))]),
         "move", {"tone": "caring", "set": {"s2_open": "caring"}}),
    ], prompt="Reply to Maya", th="maya")
    s.chat("move", [
        ("maya", L("thank you. it's been a lot", "谢谢。这阵子事情有点多",
                   ("it's been a lot", "been-a-lot", "轻描淡写地承认：最近压力不小。"))),
        ("maya", L("the movers were 4 hours late and one of them called my couch \"a choice\"", "搬家工人晚到了4个小时，其中一个人说我的沙发“挺有个性”",
                   ("\"a choice\"", "a-choice", "委婉的嘲讽：不说难看，说“是一种选择”。"))),
        ("maya", L("I start Monday. new job, new city, new zip code. very main character of me", "我周一入职。新工作、新城市、新邮编。我真是很有主角感",
                   ("very main character of me", "main-character", "自嘲：觉得自己像电影主角一样在开启新篇章。"))),
        ("maya", L("honestly I'm good though. I like the quiet", "说真的，我挺好的。我喜欢安静",
                   ("honestly", "honestly", "她想让这句话听起来很真诚。"), ("though", "though", "句末的“不过”，暗示前面说的事其实不轻松。"),
                   alts=[L("ngl I'm good though. I like the quiet", "说实话，我挺好的。我喜欢安静",
                           ("ngl", "p.ngl", "“说实话”——她想显得坦诚。"), ("though", "though", "句末的“不过”，暗示前面说的事其实不轻松。"))])),
    ], "r1", th="maya")
    s.read("r1", "Maya says she likes the quiet. What do you hear?", [
        ("She really enjoys some peace after a stressful move.", "possible", "Moving is exhausting. Wanting quiet is normal, and she may mean it."),
        ("She's lonely and isn't ready to say it.", "likely", "11 PM, air mattress, cereal in a mug — and she's texting you. \"I like the quiet\" sounds like a brave face."),
        ("She's annoyed you haven't visited yet.", "unlikely", "Nothing she wrote points at you."),
    ], "visitgate", th="maya", zh="“我喜欢安静”可能是真心话，也可能在掩饰孤单。看看她是在什么时间、什么状态下说的。")
    s.gate("visitgate", ["promise_visit"], "visit", "jordan")
    s.chat("visit", [
        ("maya", L("also the spreadsheet for your spring visit has 3 tabs now. one is just restaurants", "对了，你春天来玩的那张表格现在有3个分页了。其中一页全是餐厅")),
    ], "jordan", th="maya")
    s.chat("jordan", [
        ("maya", L("my roommate jordan keeps inviting me to stuff", "我室友 Jordan 一直约我出去玩",
                   ("keeps inviting me", "keeps-asking", "反复邀请，带一点无奈。"))),
        ("maya", L("she's really nice. like, aggressively nice. midwest nice", "她人特别好。好到有点吓人。典型的中西部式热情",
                   ("aggressively nice", "aggressively-nice", "好得过头，让人有点招架不住。"), ("midwest nice", "midwest-nice", "美国中西部人出了名的客气热情。"))),
        ("maya", L("today she asked if I wanted to grab a bite with her coworkers and I said I was wiped from the move",
                   "今天她问我要不要跟她同事一起随便吃点东西，我说搬家累瘫了",
                   ("grab a bite", "grab-a-bite", "随便吃点东西，很口语。"), ("wiped", "wiped", "累坏了，没力气了。")),
         ),
        ("maya", L("which. I was. kind of", "确实。我是累了。算是吧",
                   ("kind of", "kind-of", "她自己也承认这只是一半的理由。"))),
    ], "c2", th="maya")
    s.nodes["jordan.3"]["alts"] = [L("today she asked if I wanted to grab a bite with her coworkers and I was like \"can I take a rain check? I'm wiped\"",
                                     "今天她问我要不要跟她同事一起随便吃点东西，我说“改天行吗？我累瘫了”",
                                     ("grab a bite", "grab-a-bite", "随便吃点东西，很口语。"),
                                     ("can I take a rain check?", "p.rain-check", "礼貌地改天——但 Maya 可能并不打算真的改天。"),
                                     ("wiped", "wiped", "累坏了，没力气了。"))]
    s.choice("c2", [
        (L("you're allowed to be tired. you literally just moved across the country", "你累是正常的。你可是刚搬到了半个美国之外",
           ("you're allowed to", "allowed-to", "给她“可以这样”的许可，减轻她的压力。"), ("literally", "literally", "加强语气。")),
         "rest", {"tone": "validating", "set": {"nudge": "rest"}}),
        (L("ok but say yes to the next one. even if it's weird", "好吧，但下一次你得答应。哪怕很奇怪",
           ("even if it's weird", "even-if", "提前堵住她的借口。")), "push", {"tone": "nudge", "set": {"nudge": "push"}}),
        (L("want to video call? it's 8am here, I have coffee and zero plans", "要不要视频？我这边早上8点，有咖啡，完全没安排",
           ("zero plans", "zero-plan", "用 zero 代替 no，更口语，表示“我有的是时间”。")), "call", {"tone": "present", "set": {"nudge": "call"}}),
    ], prompt="What do you tell her?", th="maya")
    s.chat("rest", [
        ("maya", L("thank you. everyone keeps telling me to \"put myself out there\" like I'm a flyer", "谢谢你。大家都让我“多出去走走”，好像我是一张传单",
                   ("put myself out there", "put-yourself-out-there", "主动社交、认识新的人；她拿这个说法开玩笑。"))),
        ("maya", L("but also…", "不过……")),
    ], "ikea", th="maya")
    s.chat("push", [
        ("maya", L("ugh. you sound like my mom", "唉。你说话跟我妈一样",
                   ("you sound like my mom", "sound-like", "抱怨你太像家长——但其实知道你说得对。"))),
        ("maya", L("but correct. fine. next one. even if it's line dancing", "但你说得对。好吧。下一次。哪怕是跳排舞")),
        ("maya", L("also can I tell you something dumb", "还有，我能跟你说件蠢事吗")),
    ], "ikea", th="maya")
    s.chat("call", [
        ("maya", L("omg yes. give me 2 min, I need to find my charger. it's in a box", "天哪好啊。给我两分钟，我得找充电器。在某个箱子里")),
    ], "callw", th="maya")
    s.wait("callw", "📹 Video call · 41 minutes", 0, "call2", th="maya")
    s.chat("call2", [
        ("maya", L("ok that call fixed like 60% of me", "好，那通电话治好了我大概60%",
                   ("like 60%", "like", "like 放在数字前表示“大概”。"))),
        ("maya", L("I didn't tell you on the call but", "电话里我没说，但是")),
    ], "ikea", th="maya")
    s.chat("ikea", [
        ("maya", L("I cried in IKEA today", "我今天在宜家哭了")),
        ("maya", L("in the kitchen section. there was a fake family dinner set up. fake bread and everything", "在厨房区。那里摆了一桌假的全家晚餐。连面包都是假的",
                   ("and everything", "and-everything", "“连……都有”，强调细节齐全。"))),
        ("maya", L("and I just stood there like 🧍‍♀️", "我就在那儿站着，像这样 🧍‍♀️")),
        ("maya", L("anyway. it's whatever", "总之。无所谓啦",
                   ("anyway", "anyway", "她想把话题岔开。"), ("it's whatever", "p.its-whatever", "又是这句——她在装作不在意。"))),
    ], "c3", th="maya")
    s.choice("c3", [
        (L("the fake bread got to you. it gets to all of us", "假面包戳中你了。谁都扛不住",
           ("got to you", "get-to-someone", "某样东西“触动了你”，让你情绪上来。")), "ikea_funny", {"tone": "funny"}),
        (L("it's not whatever. it's a huge change and it's ok that it's hard", "这不是无所谓。这是很大的变化，觉得难是正常的",
           ("it's not whatever", "p.its-whatever", "你把她的话原样反驳回去，温柔但直接。")), "ikea_real", {"tone": "direct"}),
        (L("I cried in a supermarket once because they played a song from home. you're in good company", "我有一次在超市哭了，因为放了一首家乡的歌。你不孤单",
           ("you're in good company", "good-company", "“你不是一个人”，用自己的经历陪她。")), "ikea_share", {"tone": "sharing", "set": {"shared_home": True}}),
    ], prompt="Maya cried in IKEA", th="maya")
    s.chat("ikea_funny", [
        ("maya", L("😂 the bread was SO convincing", "😂 那面包太逼真了")),
        ("maya", L("ok. I feel slightly less insane", "好吧。我感觉自己稍微没那么疯了",
                   ("slightly less insane", "less-insane", "自嘲式地说心情好一点了。"))),
    ], "ethangate", th="maya")
    s.chat("ikea_real", [
        ("maya", L("…yeah", "……嗯")),
        ("maya", L("it's hard. I keep waiting for it to feel like home and it just feels like a hotel I pay rent for",
                   "很难。我一直在等它变得像家，可它只像一个我得交房租的酒店")),
        ("maya", L("ok. said it. thank you for not letting me \"whatever\" my way out of it", "好。说出来了。谢谢你没让我用一句“无所谓”糊弄过去")),
    ], "ethangate", th="maya")
    s.chat("ikea_share", [
        ("maya", L("wait you never told me that", "等等，你从来没跟我说过这个")),
        ("maya", L("ok that actually helps. weirdly", "好吧，这真的有用。说来奇怪",
                   ("weirdly", "weirdly", "放在句末：“说来也怪”。"))),
    ], "ethangate", th="maya")

    # Ethan, depending on how Season 1 ended
    s.gate("ethangate", ["rel=yes"], "e_yes", "ethangate2")
    s.gate("ethangate2", ["rel=slow"], "e_slow", "ethangate3")
    s.gate("ethangate3", ["end_textme-s1-e5=end_space"], "e_space", "e_friends")
    s.chat("e_yes", [
        ("ethan", L("good morning. I made my first ever New Year's resolution", "早上好。我定了人生第一个新年计划")),
        ("ethan", L("\"learn to make sarmale without setting off the smoke alarm\"", "“学会做罗马尼亚菜卷，而且不触发烟雾报警器”")),
        ("ethan", L("very ambitious. I'm aware", "非常有野心。我知道",
                    ("I'm aware", "im-aware", "自嘲地承认，带点冷幽默。"))),
    ], "ce_yes", th="ethan")
    s.choice("ce_yes", [
        (L("I believe in you. I'll keep the windows open", "我相信你。我会把窗户开着",
           ("I believe in you", "believe-in-you", "鼓励——这里带着玩笑。")), "ce_yes2", {"tone": "teasing"}),
        (L("or you could come over tonight and eat mine", "或者你今晚过来吃我做的",
           ("come over", "come-over", "到我家来。")), "ce_yes3", {"tone": "flirty", "set": {"sarmale": True}}),
    ], prompt="Reply to Ethan", th="ethan")
    s.chat("ce_yes2", [("ethan", L("the smoke alarm and I have an understanding now", "我和烟雾报警器现在已经达成了默契"))], "knock", th="ethan")
    s.chat("ce_yes3", [("ethan", L("that is a much better resolution. 7?", "这个计划好多了。7点？")),
                       ("ethan", L("I'll bring wine and zero cooking skills", "我带酒，以及零厨艺",
                                   ("zero cooking skills", "zero-plan", "用 zero 自嘲。")))], "knock", th="ethan")
    s.chat("e_slow", [
        ("ethan", L("happy new year 🙂 walk in Copou later? it's freezing but the sun is out", "新年快乐 🙂 晚点去 Copou 公园散步吗？冷死了，不过出太阳了")),
    ], "ce_slow", th="ethan")
    s.choice("ce_slow", [
        (L("I'm down. 3pm?", "好啊。下午3点？", ("I'm down", "p.im-down", "爽快地答应。")), "ce_slow2", {"tone": "yes", "set": {"walk": True}}),
        (L("can't today — Maya's having a moment. tomorrow?", "今天不行——Maya 心情不太好。明天？",
           ("having a moment", "having-a-moment", "委婉地说某人情绪不好。")), "ce_slow3", {"tone": "rain check"}),
    ], prompt="Reply to Ethan", th="ethan")
    s.chat("ce_slow2", [("ethan", L("3pm. I'll bring the good gloves", "3点。我带上好手套"))], "knock", th="ethan")
    s.chat("ce_slow3", [("ethan", L("of course. tell her the scarf guy says hi", "当然。替“围巾哥”跟她问好",
                                    alts=[L("no worries. tell her the scarf guy says hi", "没关系。替“围巾哥”跟她问好",
                                            ("no worries", "p.no-worries", "很自然地接受你改期。"))]))], "knock", th="ethan")
    s.chat("e_friends", [
        ("ethan", L("happy new year! unsolicited cheese opinion #47: gouda is underrated", "新年快乐！不请自来的奶酪观点第47条：高达奶酪被低估了",
                    ("unsolicited", "unsolicited", "“没人问我，但我还是要说”——延续你们的玩笑。"), ("underrated", "underrated", "被低估的。"))),
    ], "ce_fr", th="ethan")
    s.choice("ce_fr", [
        (L("noted. filed.", "记下了。存档了。", ("noted. filed.", "noted", "用 Maya 的说法回他，表示“收到”。")), "ce_fr2", {"tone": "dry"}),
        (L("Ethan. it's 8am", "Ethan。现在是早上8点"), "ce_fr3", {"tone": "groggy"}),
    ], prompt="Reply to Ethan", th="ethan")
    s.chat("ce_fr2", [("ethan", L("thank you for your service", "感谢你的付出",
                                  ("thank you for your service", "for-your-service", "原本是感谢军人的话，这里是夸张的玩笑。")))], "knock", th="ethan")
    s.chat("ce_fr3", [("ethan", L("cheese doesn't sleep", "奶酪从不睡觉"))], "knock", th="ethan")
    s.chat("e_space", [
        ("ethan", L("hey — happy new year. no need to reply. just wanted to say it 🙂", "嘿——新年快乐。不用回复。只是想说一声 🙂")),
    ], "ce_sp", th="ethan")
    s.choice("ce_sp", [
        (L("happy new year, Ethan. thanks for giving me space", "新年快乐，Ethan。谢谢你给我空间",
           ("giving me space", "p.i-need-space", "感谢他尊重了你之前说的“需要空间”。")), "ce_sp2", {"tone": "warm", "set": {"ethan_reconnect": True}}),
        (L("(leave it for now)", "（先不回）"), "knock", {"tone": "space"}),
    ], prompt="Reply to Ethan?", th="ethan", free=False)
    s.chat("ce_sp2", [("ethan", L("of course. talk whenever", "当然。随时聊",
                                  ("talk whenever", "talk-whenever", "不定时间，给你主动权。")))], "knock", th="ethan")

    s.chat("knock", [
        ("maya", L("WAIT jordan just knocked", "等等 Jordan 刚敲门了")),
        ("maya", L("she's going to trivia at a brewery with \"the crew\" and she asked if I want to come",
                   "她要跟“那帮人”去一家精酿酒吧玩知识竞赛，问我要不要去",
                   ("trivia", "trivia", "酒吧知识竞赛，美国很流行的社交活动。"))),
        ("maya", L("it starts in 20 min and I'm wearing pajama pants with tiny pizzas on them", "20分钟后开始，而我穿着印满小披萨的睡裤")),
    ], "pushgate", th="maya")
    s.gate("pushgate", ["nudge=push"], "pushrem", "c4")
    s.chat("pushrem", [("maya", L("and SOMEONE made me promise to say yes to the next one 🙄", "而且某人让我保证下次要答应 🙄"))], "c4", th="maya")
    s.choice("c4", [
        (L("go. pizza pants and all. text me the score", "去吧。穿着披萨睡裤也去。把比分发我",
           ("and all", "and-all", "“连同……一起”，就那样去也没关系。")), "end_trivia", {"tone": "go", "set": {"maya_denver": "out"}}),
        (L("you're allowed to stay in. there'll be a next time", "你可以待在家。还会有下次的",
           ("you're allowed to", "allowed-to", "再次给她许可。")), "end_stay", {"tone": "gentle", "set": {"maya_denver": "in"}}),
        (L("go, but have an exit plan. text me \"pineapple\" and I'll call with a fake emergency", "去吧，但准备好退路。给我发“菠萝”，我就打电话假装有急事",
           ("exit plan", "exit-plan", "随时可以脱身的办法。")), "end_exit", {"tone": "plan", "set": {"maya_denver": "plan"}}),
    ], prompt="What do you say?", th="maya")
    s.end("end_trivia", "Les Quizerables", "Maya's team came fourth out of nine. She knew every answer about 2000s pop and nothing else. Jordan has already added her to a group chat called \"Trivia Fam 🧠\".",
          zh="Maya 的队伍九支里排第四。2000年代流行音乐的题她全会，其他一题不会。Jordan 已经把她拉进了一个叫“知识竞赛一家人 🧠”的群。")
    s.end("end_stay", "Parallel movie night", "Maya stayed in. You both pressed play on the same movie at the same second, nine time zones apart. She fell asleep forty minutes in. It still counts.",
          zh="Maya 留在家里。你们隔着九个时区，在同一秒按下播放。她看了四十分钟就睡着了。这也算数。")
    s.end("end_exit", "Code word: pineapple", "She never used the code word. At 1:12 AM her time: \"jordan's friends are SO weird. I love them. going again tuesday.\"", hidden=True,
          zh="她一直没用暗号。她那边凌晨1:12：“Jordan 的朋友们都好怪。我太喜欢了。周二还去。”")
    return s.pack()


# ---------------------------------------------------------------- episode 2
def ep2():
    s = Story(**meta(2, "You up?", "Lantern Night. Sixty lanterns, one ladder — and Ethan.", "Friday, 3:52 PM"))
    s.gate("start", ["rel=friends"], "f_start", "r_start")

    # ---- dating / taking it slow
    s.chat("r_start", [
        ("me", L("lanterns are here. sixty of them. you still coming at 4?", "灯笼到了。六十个。你4点还来吗？")),
        ("ethan", L("yes!! leaving in 10", "来！！10分钟后出发")),
    ], "r_w1", th="ethan")
    s.wait("r_w1", "4:40 PM", 0, "r_bail", th="ethan")
    s.chat("r_bail", [
        ("ethan", L("I'm so sorry. the launch is on fire 🔥", "真的对不起。产品上线出大问题了 🔥",
                    ("on fire", "on-fire", "这里不是真着火，是“乱成一团、急得要命”。"))),
        ("ethan", L("I literally can't leave my desk. my bad", "我真的离不开电脑。是我的错",
                    ("literally", "literally", "强调“真的”。"), ("my bad", "p.my-bad", "很轻的道歉——对放鸽子来说有点太轻了。")),
         ),
        ("ethan", L("I'll make it up to you. promise", "我会补偿你的。我保证",
                    ("make it up to you", "make-it-up", "答应以后弥补。"))),
    ], "r_c1", th="ethan")
    s.nodes["r_bail.2"]["alts"] = [L("I'm swamped and I literally can't leave my desk. so sorry", "我忙得要命，真的离不开电脑。对不起",
                                     ("I'm swamped", "p.swamped", "忙得喘不过气——这次是他的理由。"), ("literally", "literally", "强调“真的”。"))]
    s.choice("r_c1", [
        (L("it's fine! good luck with the launch 🙂", "没关系！上线顺利 🙂"), "mi", {"tone": "it's fine", "set": {"reaction": "fine"}}),
        (L("ok. honestly I'm disappointed. I was counting on you", "好吧。说实话我挺失望的。我本来指望你的",
           ("honestly", "honestly", "引出真话。"), ("counting on you", "counting-on", "指望、依靠某人。")), "mi", {"tone": "honest", "set": {"reaction": "honest"}}),
        (L("go save the launch. but you owe me sixty lanterns", "去救你的上线吧。不过你欠我六十个灯笼",
           ("you owe me", "you-owe-me", "开玩笑地“记账”，同时让他知道这事你记着。")), "mi", {"tone": "joke", "set": {"reaction": "joke"}}),
    ], prompt="Ethan bailed. What do you send?", th="ethan")
    # Maya, live from Denver, during Lantern Night (both paths)
    s.wait("mi", "Lantern Night · 7:30 PM", 0, "mi1", th="maya")
    s.chat("mi1", [
        ("maya", L("how's lantern night?? pics or it didn't happen", "灯笼之夜怎么样？？没图没真相",
                   ("pics or it didn't happen", "pics-or", "网络流行语：没有照片就不算数。"))),
    ], "mig", th="maya")
    s.gate("mig", ["maya_denver=out"], "mi_out", "mig2")
    s.gate("mig2", ["maya_denver=plan"], "mi_plan", "mi_in")
    s.chat("mi_out", [("maya", L("also trivia fam won last night. I answered ONE question. it was about cheese. ethan would be proud", "另外，知识竞赛一家人昨晚赢了。我只答对了一题。是关于奶酪的。Ethan 会为我骄傲的"))], "mic", th="maya")
    s.chat("mi_plan", [("maya", L("also I went to trivia again. no pineapple needed 🍍", "另外我又去知识竞赛了。完全用不上菠萝暗号 🍍"))], "mic", th="maya")
    s.chat("mi_in", [("maya", L("also I said yes to trivia this week. jordan literally cried", "另外我这周答应去知识竞赛了。Jordan 真的哭了",
                                 ("literally", "literally", "这里大概是夸张，也可能是真的。")))], "mic", th="maya")
    s.choice("mic", [
        (L("(send a photo: sixty red lanterns, one wobbly ladder)", "（发一张照片：六十个红灯笼，一架摇摇晃晃的梯子）"), "mi_a", {"tone": "photo"}),
        (L("it's chaos. a student just did a lion dance with a mop", "一片混乱。一个学生刚拿拖把跳了舞狮"), "mi_b", {"tone": "funny"}),
        (L("honestly I'm exhausted. but it's beautiful", "说实话我累坏了。不过很美", ("honestly", "honestly", "对 Maya 说真话。")), "mi_c", {"tone": "honest"}),
    ], prompt="Reply to Maya", th="maya")
    s.chat("mi_a", [("maya", L("STOP. it looks like a movie", "天哪。这看起来像电影一样"))], "mig3", th="maya")
    s.chat("mi_b", [("maya", L("I need that video for my mental health", "为了我的心理健康，我需要那个视频",
                                ("for my mental health", "mental-health", "夸张的玩笑：我太需要这个了。")))], "mig3", th="maya")
    s.chat("mi_c", [("maya", L("both can be true. go drink water. proud of you", "两样可以同时成立。去喝点水。为你骄傲",
                                ("both can be true", "both-true", "承认复杂的感受：累和美可以同时存在。")))], "mig3", th="maya")
    s.gate("mig3", ["rel=friends"], "f_w", "r_w2")
    s.wait("r_w2", "Lantern Night · 11:48 PM", 0, "r_up", th="ethan")
    s.chat("r_up", [("ethan", L("you up?", "睡了吗？", ("you up?", "you-up", "深夜经典开场白。今晚他是想道歉。")))], "r_read", th="ethan")
    s.read("r_read", "Ethan texts \"you up?\" at 11:48 PM. What's going on?", [
        ("He wants to apologize properly while it's still today.", "likely", "He bailed at 4:40 and the launch just ended. After a day like that, a late \"you up?\" is usually a door: he wants to talk."),
        ("He just wants to vent about work.", "possible", "Maybe — but he knows he owes you first."),
        ("It's a casual late-night hookup text.", "unlikely", "\"you up?\" can mean that. Tonight, with what happened at 4:40, it doesn't."),
    ], "r_g", th="ethan", zh="you up? 是深夜消息里出了名的暧昧句子，但要结合语境判断：他今天放了你鸽子。")
    s.gate("r_g", ["reaction=fine"], "r_fine", "r_g2")
    s.gate("r_g2", ["reaction=honest"], "r_honest", "r_joke")
    s.chat("r_fine", [
        ("ethan", L("how did it go?", "活动怎么样？")),
        ("ethan", L("you said it was fine but… was it fine?", "你说没关系，可是……真的没关系吗？",
                    ("was it fine?", "was-it-fine", "他听出了你那句“没关系”不太对。"))),
    ], "r_fc", th="ethan")
    s.choice("r_fc", [
        (L("honestly? no. I hung sixty lanterns with Sofia and a ladder that wobbled the whole time", "说实话？不好。我和 Sofia 挂了六十个灯笼，梯子一直在晃",
           ("honestly?", "honestly", "终于说出真话。"), ("the whole time", "the-whole-way", "从头到尾。")), "r_talk", {"tone": "honest now"}),
        (L("it was fine. really. go to sleep", "真的没事。去睡吧"), "end_cool", {"tone": "closed"}),
    ], prompt="Was it fine?", th="ethan")
    s.chat("r_honest", [
        ("ethan", L("you were right to be disappointed. I'm sorry. no excuses", "你失望是应该的。对不起。我不找借口",
                    ("no excuses", "no-excuses", "认错时说“我不找借口”，显得有担当。"))),
        ("ethan", L("can I explain anyway? short version", "不过我能解释一下吗？简短版")),
    ], "r_hc", th="ethan")
    s.choice("r_hc", [
        (L("go ahead", "说吧", ("go ahead", "go-ahead", "允许他说下去。")), "r_talk", {"tone": "open"}),
        (L("tomorrow. I'm tired", "明天吧。我累了"), "end_tomorrow", {"tone": "tired"}),
    ], prompt="Let him explain?", th="ethan")
    s.chat("r_joke", [
        ("ethan", L("sixty lanterns. I did the math. I'm in debt", "六十个灯笼。我算过了。我负债了")),
        ("ethan", L("but seriously. I hate that I bailed on you", "说正经的。我真讨厌自己放了你鸽子",
                    ("bailed on you", "p.bail", "他用了 bail on someone，正式承认自己“放鸽子”。"))),
    ], "r_talk", th="ethan")
    s.chat("r_talk", [
        ("ethan", L("real talk for a sec", "说点正经的", ("real talk for a sec", "real-talk", "从道歉转到更深的话题。"))),
        ("ethan", L("it wasn't just the launch", "不只是因为上线")),
        ("ethan", L("my manager asked me today if I'm extending in Europe or going back to Portland in March", "我经理今天问我，三月是继续留在欧洲，还是回波特兰")),
        ("ethan", L("and I froze. so I worked until midnight instead of thinking about it", "我当场愣住了。所以我一直工作到半夜，好不用去想这件事",
                    ("I froze", "froze", "愣住了，脑子一片空白。"), ("instead of", "instead-of", "用一件事逃避另一件事。"))),
        ("ethan", L("very healthy coping mechanism. I'm aware", "非常健康的应对方式。我知道",
                    ("coping mechanism", "coping", "应对压力的方式；他在自嘲。"), ("I'm aware", "im-aware", "自嘲地承认。"))),
    ], "r_c3", th="ethan")
    s.choice("r_c3", [
        (L("you don't have to answer tonight. but you don't get to bail on me to avoid it", "你今晚不用回答。但你不能为了逃避这件事放我鸽子",
           ("you don't get to", "dont-get-to", "温和但坚定的边界：你没有这个权利。"), ("bail on me", "p.bail", "点名这次的事。")),
         "r_bound", {"tone": "boundary", "set": {"s2_talk": "boundary"}}),
        (L("what do you want? not your manager. you", "你想要什么？不是你经理想要的。是你"), "r_direct", {"tone": "direct", "set": {"s2_talk": "direct"}}),
        (L("that's a lot. want to talk about something stupid for ten minutes?", "这事挺沉重的。要不要聊十分钟没营养的话题？",
           ("that's a lot", "a-lot", "承认这件事不轻松。")), "r_soft", {"tone": "gentle", "set": {"s2_talk": "gentle"}}),
    ], prompt="Ethan's March question", th="ethan")
    s.chat("r_bound", [
        ("ethan", L("…that's fair", "……这很公平", ("that's fair", "p.fair", "他接受了你的边界。"))),
        ("ethan", L("no more bailing. I mean it", "不会再放你鸽子了。我是认真的", ("I mean it", "i-mean-it", "强调这是承诺。"),
                    alts=[L("I hear you. no more bailing. I mean it", "我明白。不会再放你鸽子了。我是认真的", ("I hear you", "p.i-hear-you", "先接住你的话，再做承诺。"), ("I mean it", "i-mean-it", "强调这是承诺。"))])),
    ], "end_repair", th="ethan")
    s.chat("r_direct", [
        ("ethan", L("honestly? I don't know yet", "说实话？我还不知道")),
        ("ethan", L("and the part that scares me is that you're part of why I don't know", "让我害怕的是，你就是我拿不定主意的原因之一",
                    ("part of why", "part-of-why", "第一季他说过同样的结构——这次说得更重。"))),
    ], "end_admit", th="ethan")
    s.chat("r_soft", [
        ("ethan", L("yes please", "好啊，求之不得")),
        ("ethan", L("ok. most overrated holiday. go", "好。最被高估的节日。说",
                    ("overrated", "underrated", "“被高估的”，和 underrated 相反。"))),
    ], "end_soft", th="ethan")
    s.end("end_repair", "Make it up to me", "Saturday, 10 AM: Ethan is at your door with dumplings from the only Chinese restaurant in Iași and a ladder borrowed from his landlord. The event is over. He hangs a lantern in your kitchen anyway.",
          zh="周六上午10点：Ethan 站在你门口，拿着雅西唯一一家中餐馆的饺子，还有从房东那儿借来的梯子。活动已经结束了。他还是在你厨房挂了一个灯笼。")
    s.end("end_admit", "Part of why", "March isn't a date on a calendar anymore. It's a conversation — and you're in it.",
          zh="三月不再只是日历上的一个日子。它是一场对话——而你在其中。")
    s.end("end_soft", "Ten stupid minutes", "It turned into forty. Valentine's Day lost, narrowly, to New Year's Eve. Nobody said March again, and that was okay for one night.",
          zh="十分钟变成了四十分钟。情人节以微弱劣势输给了跨年夜。谁也没再提三月，至少今晚这样也好。")
    s.end("end_cool", "It was fine", "You both said goodnight. Neither of you said the real thing. It'll keep — for now.",
          zh="你们互道了晚安。谁都没说出真正想说的话。这事可以先放一放——暂时。")
    s.end("end_tomorrow", "Tomorrow", "He sent one more line: \"tomorrow. I'll be there in person, and on time.\" He was. Four minutes early, actually.",
          zh="他又发了一句：“明天。我会当面来，而且准时。”他做到了。其实还早到了四分钟。")

    # ---- friends
    s.chat("f_start", [
        ("me", L("lanterns are here. sixty of them. you still coming at 4?", "灯笼到了。六十个。你4点还来吗？")),
        ("ethan", L("on my way. I'm bringing a drill. I don't know why. it felt right", "在路上了。我带了个电钻。不知道为什么。感觉该带")),
    ], "mi", th="ethan")
    s.wait("f_w", "Lantern Night · 11:48 PM", 0, "f_up", th="ethan")
    s.chat("f_up", [
        ("ethan", L("you up?", "睡了吗？", ("you up?", "you-up", "深夜开场白。这次他是有事要问你。"))),
        ("ethan", L("tonight was amazing btw. your students did a lion dance with a mop", "顺便说，今晚太棒了。你的学生拿拖把跳了舞狮",
                    ("btw", "btw", "顺便。"))),
        ("ethan", L("ok, unrelated. I need a second opinion", "好，换个话题。我需要听听别人的意见",
                    ("a second opinion", "second-opinion", "原指再找一个医生看看，这里是“帮我判断一下”。"))),
        ("ethan", L("I asked Andreea from the climbing gym out. she said yes. then I sent her the place and time and she just said \"haha\"",
                    "我约了攀岩馆的 Andreea。她答应了。然后我发了地点和时间，她只回了个“哈哈”",
                    ("asked Andreea… out", "ask-out", "约会邀请。"))),
        ("ethan", L("is \"haha\" bad?? you're a language expert", "“哈哈”是不好的意思吗？？你可是语言专家")),
    ], "f_read", th="ethan")
    s.nodes["f_up.4"]["gl"] = [["asked Andreea from the climbing gym out", "ask-out", "ask someone out：约某人出去（约会）。"]]
    s.read("f_read", "What does Andreea's \"haha\" probably mean?", [
        ("She saw it, she's busy, and \"haha\" is a quick acknowledgment.", "likely", "She already said yes. \"haha\" after logistics usually just means \"got it.\""),
        ("Something he wrote was genuinely funny.", "possible", "Ethan does write funny texts."),
        ("She's changed her mind.", "unlikely", "People who change their mind usually say so — or say nothing."),
    ], "f_c", th="ethan", zh="只回“haha”通常只是随手回应，不代表冷淡。你在第一季经历过一模一样的事。")
    s.choice("f_c", [
        (L("she said yes. \"haha\" means she saw it. you're fine", "她答应了。“哈哈”就是说她看到了。你没事的"), "f_reassure", {"tone": "reassuring"}),
        (L("omg. this is my \"haha\" situation from October. karma", "天哪。这就是我十月那次的“哈哈”事件。报应",
           ("karma", "karma", "开玩笑地说“报应来了”。")), "f_karma", {"tone": "teasing"}),
        (L("honestly it's a little weird giving you dating advice. but she's lucky", "说实话，给你出约会主意有点怪。不过她很幸运",
           ("a little weird", "its-just-weird", "坦白自己的感受，但不责怪他。")), "f_honest", {"tone": "honest", "set": {"fr_weird": True}}),
    ], prompt="Help Ethan?", th="ethan")
    s.chat("f_reassure", [
        ("ethan", L("ok. breathing", "好。深呼吸")),
        ("ethan", L("thank you. I owe you a lantern", "谢谢你。我欠你一个灯笼")),
    ], "end_wing", th="ethan")
    s.chat("f_karma", [
        ("ethan", L("I KNEW you'd bring that up", "我就知道你会提这个")),
        ("ethan", L("for the record I was on a call with my sister", "郑重声明，我那时在跟我姐姐打电话",
                    ("for the record", "for-the-record", "第一季他用过同一句——这次是为自己辩护。"))),
        ("ethan", L("ok fine. lesson learned", "好吧。学到了", ("lesson learned", "lesson-learned", "吃一堑长一智。"))),
    ], "end_karma", th="ethan")
    s.chat("f_honest", [
        ("ethan", L("…yeah. it's a little weird for me too", "……嗯。我也觉得有点怪")),
        ("ethan", L("thank you for saying it instead of just going quiet", "谢谢你直接说出来，而不是一声不吭",
                    ("instead of just going quiet", "instead-of", "第一季你们都说过这句话。"))),
        ("ethan", L("we're good though?", "不过我们没事吧？", ("we're good", "were-good", "确认关系没受影响。"))),
    ], "f_c2", th="ethan")
    s.choice("f_c2", [
        (L("we're good. go get ready for your date", "我们没事。去准备你的约会吧", ("we're good", "were-good", "让他放心。")), "end_honest", {"tone": "warm"}),
        (L("we're good. give me a few days to get used to it", "我们没事。给我几天适应一下"), "end_honest", {"tone": "honest", "set": {"fr_space": True}}),
    ], prompt="Are you good?", th="ethan")
    s.end("end_wing", "Wingwoman", "Saturday, 9:30 PM: \"update: she laughed at my cheese opinions. on purpose this time.\"",
          zh="周六晚上9:30：“最新进展：她被我的奶酪观点逗笑了。这次是真心的。”")
    s.end("end_karma", "Karma", "The universe is fair after all. Ethan has now experienced \"haha\" from the other side.",
          zh="宇宙果然是公平的。Ethan 终于从另一边体验了一次“哈哈”。")
    s.end("end_honest", "A little weird", "You said the true thing, kindly. He said it back. That's what keeps a friendship from getting quiet.",
          zh="你温和地说了真话。他也说了。这样，友谊才不会慢慢变得沉默。")
    return s.pack()


# ---------------------------------------------------------------- episode 3
def ep3():
    s = Story(**meta(3, "Sister act", "An unknown Seattle number. \"So you're the teacher.\"", "Wednesday, 6:15 PM"))
    s.chat("start", [
        ("claire", L("Hi. This is Claire, Ethan's sister.", "你好。我是 Claire，Ethan 的姐姐。")),
        ("claire", L("He gave me your number. Or I took it from his phone. Unclear.", "他给了我你的号码。或者是我从他手机上拿的。不好说。")),
        ("claire", L("So you're the teacher.", "所以你就是那位老师。", ("So you're the teacher", "so-youre", "“所以你就是……”——带着打量的开场。"))),
    ], "c1", th="claire")
    s.choice("c1", [
        (L("Hi Claire! Yes, guilty. Nice to meet you — sort of", "你好 Claire！对，就是我。很高兴认识你——算是吧",
           ("guilty", "guilty", "“我承认，就是我”，幽默地认下。"), ("sort of", "sort-of", "算是吧——因为是在短信上“见面”。")), "c1a", {"tone": "warm", "set": {"claire_saved": True, "claire_open": "warm"}}),
        (L("That depends. What has he told you?", "那要看情况。他跟你说了什么？"), "c1b", {"tone": "guarded", "set": {"claire_saved": True, "claire_open": "guarded"}}),
        (L("So you're the sister.", "所以你就是那位姐姐。"), "c1c", {"tone": "mirror", "set": {"claire_saved": True, "claire_open": "mirror"}}),
    ], prompt="Reply to Claire", th="claire")
    s.chat("c1a", [("claire", L("He said you'd be nice. Annoying.", "他说你人很好。真烦人。"))], "setup", th="claire")
    s.chat("c1b", [("claire", L("Smart. He said you correct his Romanian and he likes it. Which is a first.", "聪明。他说你纠正他的罗马尼亚语，而且他还挺喜欢。这可是头一回。",
                                ("Which is a first", "a-first", "“这可是第一次”——暗示他以前不是这样。")))], "setup", th="claire")
    s.chat("c1c", [("claire", L("Ha. Okay. I like you already. Don't let it go to your head.", "哈。好吧。我已经开始喜欢你了。别得意。",
                                ("let it go to your head", "go-to-your-head", "别因为被夸就骄傲。")))], "setup", th="claire")
    s.chat("setup", [
        ("claire", L("I'll be quick. I just got off a twelve-hour shift and I've seen things.", "我长话短说。我刚下了十二个小时的班，见了不少事。",
                     ("I've seen things", "seen-things", "夸张的冷幽默：工作里见过太多离谱的事。"))),
        ("claire", L("I'm getting married. May 15th. Seattle.", "我要结婚了。5月15日。西雅图。")),
        ("claire", L("Ethan hasn't RSVP'd. Every time I ask, he says \"it depends on March.\"", "Ethan 还没回复出不出席。我每次问，他都说“要看三月的情况”。",
                     ("RSVP'd", "rsvp", "回复请柬，确认是否出席。"))),
        ("claire", L("So. What happens in March, teacher?", "所以。三月会发生什么，老师？")),
    ], "r1", th="claire")
    s.read("r1", "Why is Claire really texting you?", [
        ("She wants to know if Ethan is coming home — and whether you're part of the reason.", "likely", "She went around her brother to ask you. That means she thinks you matter to his decision."),
        ("She only wants a wedding headcount.", "possible", "Weddings need numbers. But she could have asked Ethan again."),
        ("She wants to scare you off.", "unlikely", "Blunt isn't the same as hostile. She opened with a joke."),
    ], "relg", th="claire", zh="她绕过弟弟直接来问你，说明她觉得你在他的决定里很重要。直接不等于有敌意。")
    s.gate("relg", ["rel=friends"], "fr_aside", "c2")
    s.chat("fr_aside", [
        ("claire", L("Wait. You two aren't…", "等等。你们俩不是……")),
        ("claire", L("Oh. I assumed. He talks about you a lot. Never mind.", "哦。是我想当然了。他老提起你。当我没说。",
                     ("Never mind", "never-mind", "发现说错话，赶紧收回。"))),
    ], "c2", th="claire")
    s.choice("c2", [
        (L("That's his news to share, not mine. But I'll tell him you asked", "这是他的事，该由他来说，不该由我说。不过我会告诉他你问过",
           ("his news to share", "news-to-share", "礼貌但坚定的边界：别人的消息由本人来说。")), "c2a", {"tone": "boundary", "set": {"claire": "boundary"}}),
        (L("Honestly? I don't know either. I don't think he does yet", "说实话？我也不知道。我觉得他自己也还没想好",
           ("Honestly?", "honestly", "坦白。")), "c2b", {"tone": "honest", "set": {"claire": "honest"}}),
        (L("Why do you think I'd know?", "你为什么觉得我会知道？"), "c2c", {"tone": "deflect", "set": {"claire": "deflect"}}),
    ], prompt="Claire wants to know about March", th="claire")
    s.chat("c2a", [
        ("claire", L("Fair. Annoyingly fair.", "有道理。有道理得让人生气。", ("Fair", "p.fair", "她接受了你的边界，虽然不太情愿。"))),
        ("claire", L("He's lucky. Don't tell him I said that.", "他运气不错。别告诉他是我说的。")),
    ], "ask", th="claire")
    s.chat("c2b", [
        ("claire", L("Great. So there are two of you.", "好极了。那就是你们俩都不知道。")),
        ("claire", L("Okay, different question. Is he happy there?", "好，换个问题。他在那边开心吗？")),
    ], "c3", th="claire")
    s.choice("c3", [
        (L("He's happy. And stressed. Both at once", "他很开心。也很有压力。两样同时都有"), "c3a", {"tone": "honest"}),
        (L("You should ask him that. He'd tell you", "这个你应该问他。他会告诉你的"), "c3b", {"tone": "boundary"}),
    ], prompt="Is Ethan happy there?", th="claire")
    s.chat("c3a", [("claire", L("That's the most Ethan answer I've ever heard.", "这是我听过最像 Ethan 的回答了。"))], "ask", th="claire")
    s.chat("c3b", [("claire", L("He would. Eventually. In three months. By text.", "他会的。最终会。三个月后。用短信。"))], "ask", th="claire")
    s.chat("c2c", [
        ("claire", L("Because he says your name like it's the weather report. Every day.", "因为他提起你，就像报天气预报一样。每天都提。")),
        ("claire", L("But okay. I'll back off.", "不过好吧。我不问了。", ("back off", "back-off", "不再追问、退一步。"),
                     alts=[L("But okay. No pressure. I'll back off.", "不过好吧。不给你压力。我不问了。", ("No pressure", "p.no-pressure", "Claire 也会说这句——只是听起来更像命令。"), ("back off", "back-off", "不再追问、退一步。"))])),
    ], "ask", th="claire")
    s.gate("ask", ["rel=yes|slow", "claire=boundary|honest"], "invite", "maya")
    s.chat("invite", [
        ("claire", L("One more thing.", "还有一件事。")),
        ("claire", L("If he comes in May, you should come too. Plus-one or not. I'm serious.", "如果他五月回来，你也应该来。不管是不是作为他的伴侣。我是认真的。",
                     ("Plus-one", "plus-one", "婚礼请柬上“可带一位同伴”。"))),
    ], "c4", th="claire")
    s.choice("c4", [
        (L("I'd love to. Let's see what March brings", "我很乐意。看三月会怎么样吧",
           ("Let's see what March brings", "see-what-brings", "不急着答应，把决定留给时间。")), "ethangate", {"tone": "open", "set": {"wedding": "maybe"}}),
        (L("That's really kind. It also feels like a big step. Can I think about it?", "你真好。不过这一步有点大。我能想想吗？",
           ("a big step", "big-step", "关系里重要的一步。")), "ethangate", {"tone": "careful", "set": {"wedding": "think"}}),
        (L("Ask me again in March", "三月再问我一次"), "maya", {"tone": "playful", "set": {"wedding": "march"}}),
    ], prompt="An invitation to Seattle", th="claire")
    s.chat("maya", [
        ("me", L("update: Ethan's SISTER just texted me", "最新进展：Ethan 的姐姐刚给我发消息了")),
        ("maya", L("WHAT", "什么")),
        ("maya", L("screenshot. now. this is non-negotiable", "截图。马上。没得商量",
                   ("non-negotiable", "non-negotiable", "第一季她要“审查” Ethan 时就是这么说的。"))),
    ], "cm", th="maya")
    s.choice("cm", [
        (L("no screenshots. but she's an ER nurse and she's terrifying", "不截图。不过她是急诊护士，特别吓人"), "cm_a", {"tone": "boundary"}),
        (L("she asked about March. I didn't tell her anything", "她问了三月的事。我什么都没说"), "cm_b", {"tone": "honest"}),
        (L("she might have invited me to her wedding??", "她好像邀请我参加她的婚礼了？？"), "cm_c", {"tone": "spill"}),
    ], prompt="Reply to Maya", th="maya")
    s.chat("cm_a", [
        ("maya", L("ok I respect the no screenshots policy", "好，我尊重“不截图”原则")),
        ("maya", L("but I'm a little jealous. I wanted to be the scary one", "不过我有点嫉妒。我本来想当那个吓人的",
                   ("a little jealous", "jealous", "开玩笑的嫉妒，其实是在表达在乎。"))),
    ], "ethangate", th="maya")
    s.chat("cm_b", [
        ("maya", L("good. you're a vault", "很好。你嘴真严", ("you're a vault", "a-vault", "夸你守得住秘密。"))),
        ("maya", L("I would have folded in like 4 seconds", "换我大概4秒就招了",
                   ("folded", "fold", "扛不住压力，让步了。"))),
    ], "ethangate", th="maya")
    s.chat("cm_c", [
        ("maya", L("excuse me??", "你说什么？？")),
        ("maya", L("she's known you for 20 minutes. I had to vet Ethan for WEEKS", "她才认识你20分钟。我审查 Ethan 可是花了好几个星期",
                   ("vet", "vet", "Maya 又用了她的老词。"))),
        ("maya", L("ok fine. I love her already", "好吧。我已经爱上她了")),
    ], "ethangate", th="maya")
    s.chat("ethangate", [
        ("ethan", L("did my sister just text you", "我姐刚才是不是给你发消息了")),
        ("ethan", L("I'm so sorry. she's like that. she's like that with everyone", "真抱歉。她就是那样。她对谁都那样")),
    ], "c5", th="ethan")
    s.choice("c5", [
        (L("she asked about March. I didn't answer for you", "她问了三月的事。我没替你回答",
           ("answer for you", "answer-for", "替别人做回答。")), "c5a", {"tone": "transparent", "set": {"told_ethan": True}}),
        (L("she's great. she just wanted to say hi 🙂", "她很好。她只是想打个招呼 🙂"), "c5b", {"tone": "cover"}),
        (L("she's terrifying. I love her", "她太吓人了。我很喜欢她"), "c5c", {"tone": "funny"}),
    ], prompt="Reply to Ethan", th="ethan")
    s.chat("c5a", [
        ("ethan", L("thank you. seriously", "谢谢你。真的", ("seriously", "seriously", "真心感谢。"))),
        ("ethan", L("I owe you one. and I owe her an RSVP", "我欠你一个人情。也欠她一个回复",
                    ("I owe you one", "owe-you-one", "我欠你个人情。"))),
    ], "endg2", th="ethan")
    s.chat("c5b", [
        ("ethan", L("Claire has never once in her life \"just wanted to say hi\"", "Claire 这辈子就从来没有“只是想打个招呼”过")),
        ("ethan", L("but ok. I'll pretend I believe you", "不过好吧。我就假装相信你")),
    ], "endg2", th="ethan")
    s.chat("c5c", [
        ("ethan", L("yeah. that's the general consensus", "是啊。大家都这么觉得", ("the general consensus", "consensus", "大家的普遍看法。"))),
    ], "endg2", th="ethan")
    s.gate("endg2", ["wedding"], "end_invite", "endg3")
    s.gate("endg3", ["claire=deflect"], "end_distance", "end_allies")
    s.end("end_invite", "Seattle in May", "You have a maybe-invitation to a wedding on another continent and a new number saved as \"Claire 🩺\". March just got more complicated.", hidden=True,
          zh="你收到了一个在另一个大洲举办的婚礼的“可能邀请”，手机里多了一个联系人“Claire 🩺”。三月变得更复杂了。")
    s.end("end_allies", "Allies", "Claire now texts you memes at 4 AM after night shifts. You didn't ask for this. You're not complaining.",
          zh="Claire 现在会在夜班结束后的凌晨4点给你发表情包。你没要求过。你也没抱怨。")
    s.end("end_distance", "Polite distance", "You kept your cards close. Claire respected it — and noted it. Somewhere in Seattle, there's a mental file with your name on it.",
          zh="你没有亮出底牌。Claire 尊重了这一点——也记住了。西雅图的某个人脑子里，有一个写着你名字的档案。")
    return s.pack()


def packs():
    return [ep1(), ep2(), ep3()]
