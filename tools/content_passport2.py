"""Passport · trips 3–8. Every trip: three stops, budget & energy, random event cards, several endings.
Familiar faces return only if you met them before (world flags from earlier trips)."""
from story_kit import Story, L
from content_passport import card

TEXT = {"mail": {"subject": "", "via": "Text"}}
GENERIC = {
    "local": {"name": "Local", "bio": "", "color": "#6B7280", "rel": "stranger", "reg": ["neutral", "casual", "polite"]},
    "host": {"name": "Host", "bio": "", "color": "#6B7280", "rel": "service", "reg": ["neutral", "polite", "casual"]},
    "clerk": {"name": "Counter", "bio": "", "color": "#6B7280", "rel": "service", "reg": ["neutral", "polite", "work", "casual"]},
}
JAKE = {"name": "Jake", "bio": "From Columbus, Ohio. Talks a lot. Means well. Currently in love with someone he's never met.", "color": "#C9822B", "rel": "travel", "reg": ["casual", "playful", "neutral", "slang", "intimate"]}
PRIYA = {"name": "Priya", "bio": "Travel writer from Austin. Always on deadline, always in a café.", "color": "#7A5BA6", "rel": "travel", "reg": ["casual", "playful", "neutral", "work"]}
MAYA = {"name": "Maya", "bio": "Your best friend. Lives in Denver now. Has opinions about every gas station.", "color": "#E07A5F", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral", "intimate"]}


def trip(tid, order, title, tagline, when, stops, budget, cast, currency="€", energy=4):
    c = dict(GENERIC); c.update(cast)
    return Story(id=tid, type="episode", world="passport", version=1, rev=0, order=order, replayable=True,
                 title=title, tagline=tagline, when=when, cast=c, rel="travel", start="start", currency=currency,
                 resources={"budget": budget, "energy": energy}, stops=[{"id": k, "name": n} for k, n in stops])


def finish(s, hidden_id, hidden_cond, broke_at=60):
    """Shared ending order: the trip's own hidden ending first, then money, energy, smooth."""
    s.gate("final", hidden_cond, hidden_id, "final2")
    s.gate("final2", [f"budget<{broke_at}"], "end_broke", "final3")
    s.gate("final3", ["energy<=1"], "end_tired", "end_smooth")


# ================================================================ 3 · Night Trains North
def north():
    s = trip("passport-north", 3, "Night Trains North", "Berlin to Stockholm by rail, in the dark, with a man in love.", "January",
             [("berlin", "Berlin"), ("cph", "Copenhagen"), ("sthlm", "Stockholm")], 90,
             {"jake": JAKE,
              "henrik": {"name": "Henrik", "bio": "82. Retired ship's engineer. Shares your sleeper compartment and his chocolate.", "color": "#3D7EA6", "rel": "stranger", "reg": ["neutral", "polite", "casual", "playful"]},
              "astrid": {"name": "Astrid", "bio": "Stockholm. Plays online chess at 3 AM. Much quieter in person.", "color": "#7A9E7E", "rel": "stranger", "reg": ["neutral", "casual", "polite"]},
              "mormor": {"name": "Mormor", "bio": "Astrid's grandmother. Came along \"to see this American.\"", "color": "#A0522D", "rel": "stranger", "reg": ["neutral", "polite", "casual"]}})
    s.scene("start", [
        L("January, 3:40 PM. Berlin Hauptbahnhof. It's already getting dark, which in January counts as the afternoon.", "一月，下午3:40。柏林中央火车站。天已经快黑了——在一月，这还算下午。"),
    ], "jg", {"stop": "berlin"})
    s.gate("jg", ["jake=friend"], "j_old", "j_new")
    s.chat("j_old", [
        ("jake", L("NARAK. Kraków Narak! You came!", "NARAK！克拉科夫的 Narak！你来了！")),
        ("jake", L("Okay, I need to tell you something and you can't laugh. Okay, you can laugh a little.", "好，我要告诉你一件事，你不许笑。好吧，可以笑一点点。")),
    ], "j_news")
    s.chat("j_new", [
        ("jake", L("Hey — sorry, is this the train to Hamburg? I'm Jake. Ohio. I talk a lot. You'll see.", "嘿——抱歉，这是去汉堡的车吗？我是 Jake。俄亥俄来的。我话很多。你会知道的。")),
        ("jake", L("You're going north too? Okay, perfect, because I need to tell someone this and you look trustworthy.", "你也往北走？好，太好了，因为我得跟人说这件事，而你看起来很靠得住。",
                   ("trustworthy", "trustworthy", "值得信任的。"))),
    ], "j_news")
    s.chat("j_news", [
        ("jake", L("There's a girl in Stockholm. Astrid. We've been playing online chess for eight months. We text every day.", "斯德哥尔摩有个女生。Astrid。我们在网上下了八个月的国际象棋。每天都发消息。")),
        ("jake", L("I've never heard her voice. I'm meeting her Saturday. I'm totally calm. I haven't slept since Tuesday.", "我从没听过她的声音。我周六去见她。我完全不紧张。我从周二开始就没睡过觉。",
                   ("I'm totally calm", "totally", "反话：其实紧张得要命。"))),
    ], "c1")
    s.choice("c1", [
        (L("Jake. That's amazing. You're going to be fine.", "Jake。这太棒了。你会没事的。"), "j_a", {"tone": "supportive", "set": {"coach": 1}}),
        (L("Eight months? Okay, wingwoman reporting for duty.", "八个月？好，僚机前来报到。", ("wingwoman", "wingwoman", "帮朋友追人的“女僚机”。"), ("reporting for duty", "reporting-duty", "像军人一样“报到”，开玩笑。")),
         "j_b", {"tone": "all in", "set": {"coach": 2}}),
        (L("Have you two ever video-called? Like, even once?", "你们视频过吗？哪怕一次？"), "j_c", {"tone": "practical", "set": {"coach": 1, "asked_video": True}}),
    ], prompt="Jake's big news")
    s.chat("j_a", [("jake", L("Thank you. Say it again in Copenhagen. And Stockholm. And probably every hour.", "谢谢你。到了哥本哈根再说一遍。斯德哥尔摩也说一遍。大概每小时都要说一遍。"))], "berlin")
    s.chat("j_b", [("jake", L("YES. Okay. I have a spreadsheet of topics. Can I show you the spreadsheet?", "太好了。好。我有一张话题表格。我能给你看看那张表格吗？"))], "berlin")
    s.chat("j_c", [
        ("jake", L("…No. She's shy on camera. She said she likes words better.", "……没有。她在镜头前很害羞。她说她更喜欢文字。")),
        ("jake", L("Is that a red flag? Don't answer that. Answer that.", "这是危险信号吗？别回答。还是回答吧。", ("a red flag", "red-flag", "危险信号、警示。"))),
    ], "berlin")
    s.scene("berlin", [L("Berlin, evening. Your train north leaves at 10:51 PM. Five hours to kill in a city that doesn't really start until midnight.", "柏林，晚上。你们往北的火车晚上10:51开。还有五个小时要打发，而这座城市要到午夜才真正开始。",
                         ("to kill", "kill-time", "kill time = 打发时间。"))], "c2")
    s.choice("c2", [
        (L("Currywurst and a walk along the Wall. The cheap, classic Berlin night.", "咖喱香肠，再沿着柏林墙走走。便宜又经典的柏林之夜。"), "b_wall", {"tone": "classic", "fx": {"budget": -8, "energy": -1}, "note": "−€8 · −1 energy"}),
        (L("Find a Späti, buy two drinks, sit by the canal and let Jake rehearse.", "找家深夜小卖部，买两瓶饮料，坐在运河边，让 Jake 排练。", ("rehearse", "rehearse", "排练。")), "b_canal", {"tone": "friend time", "fx": {"budget": -6}, "set": {"coach_plus": True}, "note": "−€6"}),
        (L("Station café, a book, and a nap before the train.", "车站咖啡馆、一本书，上车前小睡一会儿。"), "b_rest", {"tone": "rest", "fx": {"budget": -5, "energy": 1}, "note": "−€5 · +1 energy"}),
    ], prompt="Five hours in Berlin")
    s.scene("b_wall", [L("A long stretch of the Wall is covered in murals. You stand in front of two old leaders kissing, eating sausage with a tiny plastic fork. History is strange.", "一长段柏林墙上画满了壁画。你站在两个老领导人接吻的画前，用小小的塑料叉子吃着香肠。历史真奇妙。")], "ev1")
    s.chat("b_canal", [
        ("jake", L("Okay, pretend you're Astrid. \"Hi! It's so nice to finally meet you!\"", "好，假装你是 Astrid。“嗨！终于见到你了，太好了！”")),
        ("me", L("Jake. You shouted that.", "Jake。你是吼出来的。")),
        ("jake", L("I'm a loud person! It's a whole thing! Okay. Again. Softer.", "我嗓门就是大！这是个老问题！好。再来。小声点。", ("It's a whole thing", "whole-thing", "“这事说来话长/这是个老问题”。"))),
    ], "ev1")
    s.scene("b_rest", [L("You read forty pages and sleep for twenty minutes. When you wake up, Jake has bought you a pretzel the size of a steering wheel.", "你读了四十页，睡了二十分钟。醒来时，Jake 给你买了一个方向盘那么大的椒盐卷饼。")], "ev1")
    s.event("ev1", "eu-events", "sleeper")
    s.scene("sleeper", [
        L("The night train. Your compartment has six bunks, one window and an old man already in his pajamas, peeling an orange with great care.", "夜车。你的包厢有六个铺位，一扇窗，还有一位已经换好睡衣的老人，正小心翼翼地剥着一个橙子。"),
    ], "h1", {"stop": "cph"})
    s.chat("h1", [
        ("henrik", L("Good evening. Henrik. I snore a little. I apologize in advance — it's tradition.", "晚上好。我是 Henrik。我会打一点呼噜。我先道个歉——这是惯例。",
                     ("I apologize in advance", "apologize-in-advance", "“我先道个歉”，提前打招呼的礼貌说法。"))),
        ("jake", L("Sir, quick question. How did you meet your wife?", "先生，问个问题。您是怎么认识您太太的？")),
        ("henrik", L("On a ferry. I was the engineer. She was seasick on my clean floor. I married her two years later. Fifty-one years.", "在一艘渡轮上。我是轮机员。她晕船吐在了我擦干净的地板上。两年后我娶了她。五十一年。")),
        ("henrik", L("Why do you ask? Ah. You are in love. It's all over your face.", "你为什么问这个？啊。你恋爱了。全写在你脸上了。", ("It's all over your face", "all-over-face", "“全写在脸上了”。"))),
    ], "c3")
    s.choice("c3", [
        (L("(let them talk; climb into your bunk and sleep)", "（让他们聊；爬上铺位睡觉）"), "h_sleep", {"tone": "sleep", "fx": {"energy": 1}, "note": "+1 energy"}),
        (L("He's meeting someone in Stockholm. Any advice?", "他要去斯德哥尔摩见一个人。您有什么建议吗？"), "h_adv", {"tone": "ask the expert", "set": {"henrik": True}}),
        (L("Fifty-one years? What's the secret?", "五十一年？秘诀是什么？"), "h_secret", {"tone": "curious", "set": {"henrik": True}}),
    ], prompt="Henrik")
    s.chat("h_adv", [("henrik", L("Don't be impressive. Be curious. Ask her questions and actually listen to the answers. Impressive is boring by the second date.", "别想着让人刮目相看。要好奇。问她问题，然后真的去听答案。到第二次约会，“了不起”就变得无聊了。"))], "cph")
    s.chat("h_secret", [("henrik", L("Every night, one of us says \"tell me something I don't know.\" After fifty-one years, it gets harder. That's the fun part.", "每天晚上，我们俩中的一个会说“告诉我一件我不知道的事”。五十一年后，这越来越难了。这正是有意思的地方。"))], "cph")
    s.scene("h_sleep", [L("You sleep to the sound of the rails, Henrik's gentle snoring and Jake whispering \"tell me something I don't know\" into his notes app.", "你伴着铁轨声、Henrik 轻柔的鼾声，还有 Jake 对着备忘录小声念“告诉我一件我不知道的事”入睡。")], "cph")
    s.scene("cph", [L("Copenhagen, a layover. Rain sideways. Ten thousand bicycles. Jake's phone buzzes, and his face does something complicated.", "哥本哈根，中转。雨是横着下的。一万辆自行车。Jake 的手机响了，他的表情变得很复杂。")], "a1")
    s.chat("a1", [
        ("astrid", L("can't wait for saturday 🙂 small thing: my mormor is coming too. she insists. sorry!!", "好期待周六 🙂 小事一件：我外婆也要来。她坚持要来。抱歉！！"), TEXT),
        ("jake", L("Her GRANDMOTHER is coming. To the first date. Is that bad? That's bad. Is it?", "她外婆要来。第一次约会。这不好吧？这很不好。是吧？")),
    ], "r1")
    s.read("r1", "Astrid's grandmother is coming. What does it probably mean?", [
        ("Astrid is nervous too, and Mormor is her safety net.", "likely", "Meeting a stranger from the internet is a big deal. Bringing someone you trust is smart — and \"sorry!!\" shows she knows it's unusual."),
        ("Mormor wants to check out the American.", "possible", "Grandmothers have their own agendas. This can be true at the same time."),
        ("Astrid isn't interested and wants a chaperone.", "unlikely", "She said she can't wait. People who aren't interested don't say that."),
    ], "c4", zh="和网上认识的人第一次见面，带上信任的人是明智的。她说“好期待”，又说“抱歉”，说明她知道这不寻常。")
    s.choice("c4", [
        (L("It's actually smart. Meeting someone from the internet? I'd bring backup too.", "这其实很聪明。见网上认识的人？换我也会带个帮手。", ("backup", "backup", "支援、帮手。")), "c_ok", {"tone": "reassure", "set": {"coach": 2}}),
        (L("Win the grandmother, win the girl. Let's prep.", "搞定外婆，就搞定了姑娘。我们来准备。"), "c_prep", {"tone": "strategy", "set": {"coach": 3, "mormor_prep": True}}),
        (L("Jake, breathe. You've got this. And I'll be there, nearby, eating something.", "Jake，深呼吸。你能行的。我会在附近，吃着东西。", ("You've got this", "got-this", "“你能行”，鼓励的高频说法。")), "c_near", {"tone": "backup", "set": {"coach": 2, "nearby": True}}),
    ], prompt="Jake is spiraling")
    s.chat("c_ok", [("jake", L("Okay. Backup. That's fair. That's actually really fair.", "好。帮手。有道理。真的很有道理。", ("That's fair", "p.fair", "他慢慢冷静下来。")))], "ev2")
    s.chat("c_prep", [("jake", L("Grandmothers love me. Old ladies at church fight over me. This is my moment.", "外婆们都喜欢我。教堂里的老太太们会抢着跟我说话。这是我的高光时刻。"))], "ev2")
    s.chat("c_near", [("jake", L("You'd do that? Okay. If I touch my ear, it means rescue me.", "你愿意这么做？好。如果我摸耳朵，就是让你来救我。"))], "ev2")
    s.event("ev2", "eu-events", "sthlm")
    s.scene("sthlm", [
        L("Stockholm. Saturday, 2:50 PM. The sun is already going down over the water, pink and gold, like it's in a hurry.", "斯德哥尔摩。周六下午2:50。太阳已经在水面上落下，粉色和金色，好像赶时间一样。"),
        L("A café in Gamla Stan. Cinnamon buns the size of fists. Astrid is small, red-cheeked and very quiet. Mormor is not.", "老城里的一家咖啡馆。拳头大的肉桂卷。Astrid 个子小小的，脸红红的，非常安静。外婆可不是。"),
    ], "m1", {"stop": "sthlm"})
    s.chat("m1", [
        ("mormor", L("So. You are the chess American. What do you do?", "那么。你就是那个下象棋的美国人。你做什么工作？")),
        ("jake", L("I— uh— I'm between things! I'm figuring it out!", "我——呃——我在过渡期！我在摸索！", ("between things", "between-things", "委婉地说“暂时没工作”。"))),
        ("astrid", L("…", "……")),
    ], "c5")
    s.choice("c5", [
        (L("(to Mormor) He crossed four countries by train to get here. In January.", "（对外婆）他坐火车穿过四个国家才到这儿。还是一月。"), "m_mormor", {"tone": "make his case", "set": {"helped": "mormor"}}),
        (L("(to Astrid) Jake told me you play chess at 3 AM. What's your favorite opening?", "（对 Astrid）Jake 说你凌晨三点下棋。你最喜欢的开局是什么？", ("opening", "opening", "棋的开局。")), "m_astrid", {"tone": "draw her out", "set": {"helped": "astrid"}}),
        (L("(touch your ear — wait, that's Jake's signal. Just eat your bun and let it play out.)", "（摸耳朵——等等，那是 Jake 的暗号。还是吃你的肉桂卷，让事情自然发展吧。）", ("let it play out", "play-out", "让事情自然发展。")), "m_wait", {"tone": "step back", "set": {"helped": "none"}}),
    ], prompt="Rescue the date")
    s.chat("m_astrid", [
        ("astrid", L("The Sicilian Defense. Because it looks defensive, but it attacks.", "西西里防御。因为它看起来是防守，其实在进攻。")),
        ("jake", L("That's— that's why I love— that's a great opening.", "这——这就是为什么我爱——这个开局很棒。")),
        ("astrid", L("(laughing) You almost said it.", "（笑）你差点说出来了。")),
    ], "m_end")
    s.chat("m_mormor", [
        ("mormor", L("Four countries. Hm. My husband crossed one ocean for me. Okay. Four countries is a start.", "四个国家。嗯。我丈夫为我跨过了一片海。好吧。四个国家算是个开始。")),
    ], "m_end")
    s.scene("m_wait", [L("For four excruciating minutes nobody speaks. Then Astrid knocks over her coffee, Jake catches the cup in midair, and everyone laughs at once.", "整整四分钟，没人说话，煎熬极了。然后 Astrid 碰翻了咖啡，Jake 在半空中接住了杯子，所有人同时笑了出来。",
                       ("excruciating", "excruciating", "极其难熬的。"))], "m_end")
    s.gate("m_end", ["henrik"], "m_hen", "final")
    s.chat("m_hen", [("jake", L("(whispering) Astrid. Tell me something I don't know.", "（小声）Astrid。告诉我一件我不知道的事。"))], "m_hen2")
    s.chat("m_hen2", [("astrid", L("I've had a crush on you since the third game. Your knight move was terrible. It was adorable.", "从第三局开始我就喜欢你了。你那步马走得糟透了。可爱死了。", ("had a crush on", "crush", "暗恋、对……有好感。")), {"set": {"secret": True}})], "final")
    finish(s, "end_fika", ["secret", "helped=astrid"])
    s.end("end_fika", "Fika for four", "Mormor orders a second round of cinnamon buns \"for the table,\" which is Swedish for \"I approve.\" Jake texts you from across the café: \"she laughed at my knight move. MARRY ME (not you).\"", hidden=True,
          zh="外婆“为整桌人”又点了一轮肉桂卷——在瑞典语里这意思是“我认可了”。Jake 在咖啡馆另一头给你发消息：“她笑我的马了。嫁给我（不是说你）。”")
    s.end("end_broke", "Scandinavian prices", "A coffee in Stockholm costs what a lunch costs in Iași. You found out the hard way, every day, for a week. Worth it.",
          zh="斯德哥尔摩一杯咖啡的价格，等于雅西的一顿午饭。你用整整一周、每天一次的方式学到了这一点。值了。")
    s.end("end_tired", "Night owl", "Three countries, two night trains, six hours of daylight total. You go home and sleep through an entire Sunday.",
          zh="三个国家，两趟夜车，加起来只有六个小时的白天。你回到家，睡掉了一整个星期天。")
    s.end("end_smooth", "North by rail", "Berlin, Copenhagen, Stockholm — on rails, in the dark, with a man in love. You'd recommend it to anyone. Especially in January. Especially with Jake.",
          zh="柏林、哥本哈根、斯德哥尔摩——沿着铁轨，在黑暗里，和一个恋爱中的男人同行。你会推荐给任何人。尤其是一月。尤其是和 Jake 一起。")
    return s.pack()


# ================================================================ 4 · Adriatic Coast
def adriatic():
    s = trip("passport-adriatic", 4, "Adriatic Coast", "Zagreb to Kotor with two retirees from Minnesota who have printed everything.", "September",
             [("zagreb", "Zagreb"), ("split", "Split"), ("kotor", "Kotor")], 120,
             {"barb": {"name": "Barb", "bio": "Retired school nurse from Duluth, Minnesota. Has a laminated itinerary. And a backup laminated itinerary.", "color": "#4F6D7A", "rel": "travel", "reg": ["neutral", "polite", "casual", "playful"]},
              "dale": {"name": "Dale", "bio": "Barb's husband. Retired mail carrier. Says \"oh, for cute\" about everything. Gets seasick looking at a lake.", "color": "#8E7DBE", "rel": "travel", "reg": ["neutral", "casual", "polite"]},
              "ana": {"name": "Ana", "bio": "Runs a guesthouse in Kotor. Her brother is getting married this weekend. Everyone is invited. Everyone.", "color": "#C0804A", "rel": "host", "reg": ["neutral", "casual", "polite"]}})
    s.scene("start", [L("September. A hostel in Zagreb. The couple at the next table are sharing one map, three highlighters and matching fleece vests.", "九月。萨格勒布的一家青旅。邻桌的一对夫妇共用一张地图、三支荧光笔，还穿着同款抓绒背心。")], "b1", {"stop": "zagreb"})
    s.chat("b1", [
        ("barb", L("Oh, hi there! Sorry to bother you — are you headed to Split by any chance? We're Barb and Dale. Minnesota.", "哦，你好！抱歉打扰——你是不是正好要去斯普利特？我们是 Barb 和 Dale。明尼苏达来的。",
                   ("Sorry to bother you", "sorry-to-bother", "“抱歉打扰一下”，搭话的礼貌开场。"), ("by any chance", "any-chance-q", "“是不是正好……”，让问题更客气。"))),
        ("dale", L("Oh, for cute, look at your little backpack. That's all you brought? Barb has four bags. One is just for snacks.", "哎呀，太可爱了，看你这个小背包。你就带了这些？Barb 带了四个包。其中一个只装零食。",
                   ("Oh, for cute", "for-cute", "明尼苏达方言：“哎呀真可爱”。"))),
    ], "c1")
    s.choice("c1", [
        (L("I am! Want to share the bus? I'll trade you travel tips for snacks.", "是的！要不要一起坐大巴？我用旅行攻略换你们的零食。"), "b_join", {"tone": "friendly", "set": {"mn": 2}}),
        (L("Split, yes. You two seem extremely prepared.", "去斯普利特，是的。你们俩看起来准备得非常充分。"), "b_tease", {"tone": "teasing", "set": {"mn": 1}}),
        (L("Maybe! I'm traveling solo, but nice to meet you.", "可能吧！我一个人旅行，不过很高兴认识你们。"), "b_solo", {"tone": "independent", "set": {"mn": 0}}),
    ], prompt="Barb and Dale")
    s.chat("b_join", [("barb", L("Oh, you betcha. I've got peanut butter crackers and an emergency granola situation.", "那当然啦。我有花生酱饼干，还有一套应急燕麦棒方案。",
                                 ("you betcha", "betcha", "明尼苏达式的“当然啦”。"), ("situation", "situation", "口语里 situation 常被幽默地用来指“一堆东西/一套安排”。")))], "split")
    s.chat("b_tease", [("dale", L("Prepared? Barb laminated the itinerary. Twice. There's a backup laminate.", "准备充分？Barb 把行程表塑封了。两次。还有一份备用塑封版。"))], "split")
    s.chat("b_solo", [("barb", L("Good for you, hon. Well — if you need anything, we're the ones in the vests.", "真好，亲爱的。那——需要什么的话，我们就是穿背心的那两个。",
                                 ("hon", "hon", "honey 的简称，美国中西部和南方阿姨的口头称呼。")))], "split")
    s.scene("split", [L("Split. A Roman palace that people just… live in. Laundry hangs between 1,700-year-old columns. Dale is personally offended by how pretty it is.", "斯普利特。一座人们就……住在里面的罗马宫殿。1700年历史的石柱之间晾着衣服。Dale 对这里漂亮成这样感到很不服气。")], "ev1", {"stop": "split"})
    s.event("ev1", "eu-events", "ferry")
    s.scene("ferry", [L("Next morning: the ferry south is canceled. A wind called the bura is screaming down the mountains. The harbor office has a handwritten sign and a man shrugging behind it.", "第二天早上：往南的渡轮取消了。一股叫“布拉风”的大风正从山上呼啸而下。港口办公室贴着一张手写告示，后面坐着一个耸肩的男人。")], "f1")
    s.chat("f1", [
        ("clerk", L("No ferry today. Maybe tomorrow. Maybe not. The wind decides.", "今天没渡轮。也许明天有。也许没有。风说了算。")),
        ("barb", L("Okay. Okay. Plan B. I have a Plan B. It's laminated.", "好。好。B计划。我有B计划。是塑封的。", ("Plan B", "plan-b", "备用方案。"))),
    ], "c2")
    s.choice("c2", [
        (L("The coastal bus. Five hours, cheap, and the views are supposed to be insane.", "沿海大巴。五个小时，便宜，听说风景美得离谱。"), "f_bus", {"tone": "budget", "fx": {"budget": -25, "energy": -1}, "set": {"route": "bus"}, "note": "−€25 · −1 energy"}),
        (L("Split a rental car with Barb and Dale. I'll navigate. Dale drives.", "和 Barb、Dale 合租一辆车。我导航，Dale 开车。"), "f_car", {"tone": "road trip", "fx": {"budget": -45}, "set": {"route": "car", "mn_plus": True}, "note": "−€45 (your share)"}),
        (L("Stay one more night. Swim. Let the wind win.", "再住一晚。去游泳。让风赢一次吧。"), "f_stay", {"tone": "go slow", "fx": {"budget": -30, "energy": 2}, "set": {"route": "stay"}, "note": "−€30 · +2 energy"}),
    ], prompt="No ferry")
    s.scene("f_bus", [L("The coastal road is a ribbon of turns above water so blue it looks edited. Dale, across the aisle, keeps his eyes shut the entire five hours. \"Tell me when it's over,\" he says. \"Not the trip. The road.\"", "沿海公路是一条悬在蓝色海水上的弯弯曲曲的丝带，海蓝得像修过图。过道对面的 Dale 五个小时一直闭着眼。“结束了告诉我，”他说，“不是旅行结束。是这条路结束。”")], "kotor")
    s.chat("f_car", [
        ("dale", L("Left here. No — your left. My left? Barb, whose left is it?", "这儿左转。不——你的左边。我的左边？Barb，是谁的左边？")),
        ("barb", L("Dale, she's been right every single time.", "Dale，她每次都说对了。")),
        ("dale", L("Well, she's going in the Christmas card. Narak, what's your address?", "那她要进我们的圣诞贺卡名单了。Narak，你的地址是什么？")),
    ], "kotor")
    s.scene("f_stay", [L("You swim in a cove so cold it resets your brain. In the evening, Barb texts: \"wind still bad. Dale made friends with a cat. we are fine.\"", "你在一个小海湾里游泳，水冷得让你大脑重启。晚上，Barb 发来消息：“风还是很大。Dale 跟一只猫交上了朋友。我们没事。”")], "kotor")
    s.scene("kotor", [L("Kotor. A walled town at the end of a fjord that isn't technically a fjord. Mountains so close they block half the sky. Your guesthouse is run by Ana, who greets you holding a tray of glasses.", "科托尔。一座位于峡湾尽头的城墙小镇——严格来说那不是峡湾。山近得挡住了半边天。你的民宿由 Ana 经营，她端着一托盘酒杯来迎接你。")], "k1", {"stop": "kotor"})
    s.chat("k1", [
        ("ana", L("Welcome, welcome! Bad timing, good timing — my brother gets married tonight. The whole town is coming. You come too.", "欢迎欢迎！时机不巧，也很巧——我哥哥今晚结婚。全镇的人都来。你也来。")),
        ("ana", L("And your friends in the vests. Everyone. This is how we do it.", "还有你那两个穿背心的朋友。所有人。我们这儿就是这样。")),
    ], "c3")
    s.choice("c3", [
        (L("Are you sure? We don't want to crash a wedding.", "你确定吗？我们可不想去蹭婚礼。", ("crash a wedding", "crash", "不请自来地去蹭婚礼/派对。")), "w_yes", {"tone": "polite", "set": {"wedding": True}}),
        (L("Say no more. What do we bring?", "不用说了。我们带什么去？", ("Say no more", "say-no-more", "“不用多说了”，爽快答应。")), "w_yes", {"tone": "all in", "set": {"wedding": True}, "fx": {"budget": -20}, "note": "−€20 (a gift)"}),
        (L("That's so kind — but I'm exhausted. I'll toast them from the balcony.", "你太好了——不过我累坏了。我在阳台上为他们举杯吧。"), "w_no", {"tone": "rest", "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="A wedding tonight")
    s.chat("w_yes", [("ana", L("Crash? No crashing. In Montenegro, a wedding without strangers is just a dinner.", "蹭？不算蹭。在黑山，没有陌生人的婚礼只能算一顿晚饭。"))], "wedding")
    s.scene("w_no", [L("From the balcony you watch the whole town dance in the square. At one point you're almost sure you see Dale doing the polka.", "你在阳台上看着全镇的人在广场上跳舞。有那么一会儿，你几乎确定自己看到了 Dale 在跳波尔卡。")], "final")
    s.scene("wedding", [
        L("The wedding: three hundred people, a brass band, an uncle who makes speeches every twenty minutes, and a circle dance called the kolo that you are absolutely not allowed to sit out.", "婚礼：三百个人，一支铜管乐队，一位每二十分钟就要致一次辞的叔叔，还有一种叫 kolo 的圆圈舞——你绝对不被允许坐着不跳。",
          ("sit out", "sit-out", "不参加（某项活动），坐在一边。")),
    ], "wd1", {"fx": {"energy": -1}})
    s.chat("wd1", [
        ("barb", L("Narak. Narak. Dale is dancing. Dale does not dance. In forty years, Dale has never danced.", "Narak。Narak。Dale 在跳舞。Dale 从来不跳舞。四十年来，Dale 从没跳过舞。")),
        ("barb", L("I'm going to cry. Is that weird? I'm crying at a stranger's wedding in Montenegro.", "我要哭了。这奇怪吗？我在黑山一个陌生人的婚礼上哭了。")),
    ], "c4")
    s.choice("c4", [
        (L("Here — I'll film it. Your kids need to see this.", "来——我帮你录下来。你孩子们得看看这个。"), "wd_b", {"tone": "document it", "set": {"filmed": True}}),
        (L("Not weird at all. Go dance with him.", "一点都不奇怪。去和他跳吧。", ("Not weird at all", "not-at-all", "完全不奇怪。")), "wd_a", {"tone": "nudge", "set": {"barb_dance": True}}),
    ], prompt="Barb is crying")
    s.scene("wd_a", [L("Barb joins the circle. For three minutes, two retirees from Duluth hold hands with strangers and spin under the walls of a medieval town. It's the best thing you've seen all year.", "Barb 加入了圆圈。整整三分钟，两个来自德卢斯的退休老人和陌生人手拉手，在中世纪小镇的城墙下旋转。这是你今年见过最美好的事。")], "final")
    s.scene("wd_b", [L("You film forty-five seconds of Dale, red-faced and grinning, stomping completely off the beat. Later, Barb watches it eleven times.", "你录了四十五秒：Dale 满脸通红、咧嘴笑着，跺脚完全不在拍子上。后来，Barb 看了十一遍。")], "final")
    finish(s, "end_mn", ["wedding", "mn>=1", "barb_dance"])
    s.end("end_mn", "Honorary Minnesotan", "In December, a Christmas card arrives in Iași. A photo of Barb and Dale in their vests, laminated. On the back: \"To our favorite navigator. Uff da, what a trip. Come to Duluth. We have a guest room and SO many snacks.\"", hidden=True,
          zh="十二月，一张圣诞贺卡寄到了雅西。照片上是穿着背心的 Barb 和 Dale，塑封过。背面写着：“给我们最喜欢的导航员。哎呀妈呀，多棒的旅行。来德卢斯吧。我们有客房，还有超——多零食。”")
    s.end("end_broke", "The wind decides", "The bura changed your route and your budget. You learned the most Croatian thing possible: you are not in charge. The wind is.",
          zh="布拉风改变了你的路线，也改变了你的预算。你学到了最克罗地亚的一课：做主的不是你。是风。")
    s.end("end_tired", "Kolo legs", "Your calves hurt for a week. Every time you climb stairs, you hear a brass band.",
          zh="你的小腿疼了一个星期。每次爬楼梯，耳边都会响起铜管乐。")
    s.end("end_smooth", "Adriatic blue", "Three countries, one canceled ferry, water so blue you stopped taking photos because they never looked real. Some trips are just beautiful. This was one.",
          zh="三个国家，一班取消的渡轮，海水蓝到你都不拍照了，因为照片看起来永远不真实。有些旅行就是单纯的美。这就是其中之一。")
    return s.pack()


# ================================================================ 5 · Atlantic Edge
def atlantic():
    s = trip("passport-atlantic", 5, "Atlantic Edge", "Lisbon, Sintra, Porto — hills, fog, and a word with no translation.", "March",
             [("lisbon", "Lisbon"), ("sintra", "Sintra"), ("porto", "Porto")], 105,
             {"priya": PRIYA,
              "rui": {"name": "Rui", "bio": "Runs a tiny bar in Alfama. Sings fado on Thursdays, badly, he says. Not badly.", "color": "#2E7D6B", "rel": "service", "reg": ["neutral", "casual", "polite"]},
              "edit": {"name": "Priya's editor", "bio": "", "color": "#6B7280", "rel": "work", "reg": ["work", "neutral"]}})
    s.scene("start", [L("March. Lisbon. You've been here for four hours and you've climbed more hills than in your entire life. The trams look like toys. The tiles look like someone painted the whole city by hand. Someone did.", "三月。里斯本。你才到四个小时，爬的坡比你这辈子加起来都多。有轨电车像玩具。瓷砖看起来像有人手绘了整座城市。确实有人画过。")], "pg", {"stop": "lisbon"})
    s.gate("pg", ["priya=friend"], "p_old", "p_new")
    s.chat("p_old", [
        ("priya", L("You're here! Okay, I'm on deadline, obviously, but I've saved you a pastel de nata and a hill.", "你来了！好，我在赶稿，这不用说，不过我给你留了一个葡式蛋挞和一座山坡。", ("on deadline", "on-deadline", "Priya 永远在赶稿。"))),
        ("priya", L("New assignment: \"Lisbon Beyond the Postcard.\" Translation: I need to find things that aren't on Instagram.", "新任务：《明信片之外的里斯本》。翻译一下：我得找到那些不在 Instagram 上的东西。")),
    ], "c1")
    s.chat("p_new", [
        ("priya", L("Sorry — is this seat taken? Every café in this city is full of people writing novels. I'm Priya. Travel writer. Permanently on deadline.", "抱歉——这里有人坐吗？这城里每家咖啡馆都坐满了写小说的人。我是 Priya。旅行作家。永远在赶稿。",
                    ("is this seat taken?", "is-this-seat-taken", "“这里有人坐吗？”在咖啡馆拼桌的标准问法。"))),
        ("priya", L("I need to find things in Lisbon that aren't on Instagram. You look like someone who gets lost on purpose. Want to help?", "我要在里斯本找到那些不在 Instagram 上的东西。你看起来像是会故意迷路的人。想帮忙吗？",
                    ("on purpose", "on-purpose", "故意地。"))),
    ], "c1")
    s.choice("c1", [
        (L("I'm in. Let's get lost in Alfama.", "我加入。我们去阿尔法玛迷路吧。", ("get lost in", "get-lost", "开心地迷路闲逛。")), "alfama", {"tone": "adventurous", "set": {"team": True}, "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("Only if the pastries are tax-deductible.", "前提是糕点能报销。", ("tax-deductible", "tax-deductible", "可以抵税的——开玩笑说“能报销吗”。")), "alfama", {"tone": "funny", "set": {"team": True}, "fx": {"budget": -4}, "note": "−€4"}),
        (L("Can I just sit here and eat this nata in silence first?", "我能先坐在这儿安静地吃完这个蛋挞吗？"), "nata", {"tone": "slow", "fx": {"budget": -2, "energy": 1}, "note": "−€2 · +1 energy"}),
    ], prompt="Priya's assignment")
    s.scene("nata", [L("Crisp, burnt in the right places, still warm. A tram groans past outside. Priya waits exactly four minutes, then says, \"Okay, you've had your moment. Alfama.\"", "酥脆，焦得恰到好处，还是温的。窗外一辆电车哼哧哼哧地开过。Priya 刚好等了四分钟，然后说：“好了，你享受完了。去阿尔法玛。”",
                     ("you've had your moment", "had-moment", "“你的高光时刻结束了”，玩笑地催促。"))], "alfama", {"set": {"team": True}})
    s.scene("alfama", [L("Alfama at night: stairs that become alleys that become someone's living room. Through an open door, a man with a guitar and a voice that sounds like it's been crying since 1974.", "夜晚的阿尔法玛：台阶变成小巷，小巷又变成别人家的客厅。透过一扇开着的门，有个男人抱着吉他，嗓音听起来像从1974年就一直在哭。")], "r1")
    s.chat("r1", [
        ("rui", L("Come in, come in. It's fado. You don't have to understand. You have to feel.", "进来，进来。这是法朵。你不需要听懂。你需要感受。")),
        ("rui", L("This song is about saudade. You know saudade? No English word. Is missing something — maybe something you never had.", "这首歌讲的是 saudade。你知道 saudade 吗？英语里没有这个词。是想念某样东西——也许是你从来没有拥有过的东西。")),
    ], "c2")
    s.choice("c2", [
        (L("I think Chinese has something close. 思念. Missing someone far away.", "我觉得中文里有个相近的词。思念。想念远方的人。"), "sd_a", {"tone": "share", "set": {"saudade": "chinese"}}),
        (L("Missing something you never had? That's… a lot. But I get it.", "想念从来没拥有过的东西？这……挺沉重的。不过我懂。", ("That's… a lot", "a-lot", "承认一种情绪的分量。")), "sd_b", {"tone": "honest", "set": {"saudade": "felt"}}),
        (L("So it's a sad song. Can we also have a happy one?", "所以这是首悲伤的歌。能再来一首开心的吗？"), "sd_c", {"tone": "light", "set": {"saudade": "light"}}),
    ], prompt="Saudade")
    s.chat("sd_a", [("rui", L("Sī… niàn. Say it again. — Okay. Next Thursday, I sing it in my song. Saudade, sīniàn. Same thing, different hills.", "思……念。再说一遍。——好。下周四，我把它唱进我的歌里。Saudade，思念。一样的东西，不一样的山坡。"))], "ev1")
    s.chat("sd_b", [("rui", L("You get it. Good. Then you're not a tourist tonight. Sit. One port, on the house.", "你懂了。好。那你今晚就不是游客了。坐吧。一杯波特酒，店里请。", ("on the house", "on-the-house", "店家请客、免费。")))], "ev1")
    s.chat("sd_c", [("rui", L("Happy fado? Ha! That's like a dry ocean. But okay. For you, a little happy.", "开心的法朵？哈！那就像一片干的海。不过好吧。为你，来点开心的。"))], "ev1")
    s.nodes["sd_b"]["fx"] = {"energy": 1}
    s.event("ev1", "eu-events", "sintra")
    s.scene("sintra", [L("Sintra. A palace painted yellow and red like it lost a bet. Fog rolls through the forest so fast you can watch it move. Priya's phone buzzes. Her face falls.", "辛特拉。一座漆成黄红两色的宫殿，像是赌输了。雾气在森林里飞快地翻滚，你能看着它移动。Priya 的手机响了。她的脸沉了下来。")], "e1", {"stop": "sintra"})
    s.chat("e1", [
        ("edit", L("Hey Priya — read the draft. It's fine, but it reads like every other Lisbon piece. Can you find a real angle by Friday? Otherwise we'll have to kill it.", "嗨 Priya——看了初稿。还行，但读起来跟其他写里斯本的文章一样。周五前能找到一个真正的切入点吗？不然我们只能撤稿了。",
                   ("a real angle", "angle", "文章的独特角度。"), ("kill it", "kill-story", "媒体行话：撤掉稿子。")), {"mail": {"subject": "Lisbon draft", "via": "Email"}}),
        ("priya", L("\"It's fine.\" I hate \"it's fine.\" \"It's fine\" means it's not fine.", "“还行。”我讨厌“还行”。“还行”就是不行。")),
    ], "c3")
    s.choice("c3", [
        (L("Then write the fado bar. Rui. Saudade. Nobody has that.", "那就写那家法朵小酒吧。Rui。Saudade。没人有这个。"), "pr_a", {"tone": "pitch an angle", "set": {"angle": "fado"}}),
        (L("Honestly? Your draft had zero you in it. Write what you actually felt.", "说实话？你的初稿里一点“你”都没有。写你真正的感受。", ("zero you in it", "zero-you", "用 zero 表示“完全没有”，这里 you 当名词：你的个人色彩。")), "pr_b", {"tone": "honest feedback", "set": {"angle": "you"}}),
        (L("Take an hour off. Walk in the fog with me. Ideas come when you stop chasing them.", "休息一个小时。跟我在雾里走走。不追的时候，灵感才会来。"), "pr_c", {"tone": "slow down", "set": {"angle": "walk"}, "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Priya's editor")
    s.chat("pr_a", [("priya", L("The fado guy. Oh my god. Okay. I need to go back to Lisbon tonight. You're coming. You're the source.", "那个唱法朵的。天哪。好。我今晚得回里斯本。你也来。你是消息来源。"))], "porto")
    s.chat("pr_b", [
        ("priya", L("…Ouch. Okay. Fair. That's why it's fine and not good.", "……扎心了。好吧。说得对。这就是为什么它只是“还行”而不是“好”。", ("Ouch", "ouch", "被说中时的反应。"))),
        ("priya", L("Nobody's said that to me in years. Thank you. I think.", "好几年没人这样跟我说了。谢谢你。大概吧。")),
    ], "porto")
    s.scene("pr_c", [L("You walk in the fog for an hour without talking. At the top of a hill, Priya stops, opens her laptop on a wall and types for twenty minutes straight.", "你们在雾里走了一个小时，一句话都没说。到了山顶，Priya 停下来，把笔记本电脑放在一堵墙上，连着打了二十分钟字。")], "porto")
    s.scene("porto", [L("Porto. Everything is downhill toward the river, which is wonderful until you have to come back up. Bridges made of iron lace. Port cellars that smell like Christmas.", "波尔图。一切都朝河边往下走，这很美好，直到你得爬回去。铁艺花边一样的桥。闻起来像圣诞节的波特酒窖。")], "ev2", {"stop": "porto"})
    s.event("ev2", "eu-events", "po1")
    s.chat("po1", [("local", L("Port tasting, three glasses, twelve euros. Or the twenty-year tawny, eighteen. Or both. I don't judge.", "波特酒品鉴，三杯，十二欧。或者二十年陈的茶色波特，十八欧。或者都要。我不评判。"))], "c4")
    s.choice("c4", [
        (L("The three-glass tasting, please.", "请给我三杯品鉴。"), "po_a", {"tone": "sensible", "fx": {"budget": -12}, "note": "−€12"}),
        (L("Both. I'm on vacation and you don't judge.", "都要。我在度假，而且你不评判。"), "po_b", {"tone": "treat yourself", "fx": {"budget": -30, "energy": -1}, "set": {"splurge": True}, "note": "−€30 · −1 energy"}),
        (L("Just water. And the view.", "就要水。还有风景。"), "po_c", {"tone": "frugal", "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Port cellar")
    s.scene("po_a", [L("Ruby, tawny, white. You can't tell the difference between the second and third. You nod wisely anyway.", "宝石红、茶色、白波特。你分不出第二杯和第三杯有什么区别。你还是装作很懂地点了点头。")], "pq")
    s.scene("po_b", [L("The twenty-year tawny tastes like caramel and old books. You understand, suddenly, why people get emotional about this.", "二十年的茶色波特尝起来像焦糖和旧书。你突然明白了为什么人们会为它动情。")], "pq")
    s.scene("po_c", [L("You sit on the river wall with a bottle of water and watch the light go gold on the bridge. Free, and maybe the best thing in Porto.", "你拿着一瓶水坐在河边的墙上，看着光在桥上变成金色。免费，也许是波尔图最好的东西。")], "pq")
    s.gate("pq", ["team"], "pq2", "final")
    s.chat("pq2", [
        ("priya", L("Okay. Read this. It's the opening of the new draft.", "好。读一下。这是新稿的开头。"), TEXT),
        ("priya", L("\"In Lisbon, I met a man who sings about missing things he never had, and a friend who told me my writing had no me in it. Both were right.\"", "“在里斯本，我遇到了一个唱着思念从未拥有之物的男人，还有一个朋友，她说我的文字里没有我。他们都是对的。”"), TEXT),
    ], "c5")
    s.choice("c5", [
        (L("That's it. That's the angle. Send it.", "就是这个。就是这个角度。发吧。"), "pq_yes", {"tone": "go", "set": {"published": True}}),
        (L("I love it — but maybe cut \"both were right.\" Let the reader decide.", "我很喜欢——不过也许删掉“他们都是对的”。让读者自己判断。", ("Let the reader decide", "reader-decide", "写作建议：给读者留空间。")), "pq_edit", {"tone": "editor", "set": {"published": True, "edited": True}}),
    ], prompt="Priya's new opening")
    s.chat("pq_yes", [("priya", L("Sending. If it gets killed, I'm blaming you. If it runs, I'm taking full credit.", "发了。如果被撤稿，我怪你。如果登出来，功劳全归我。"), TEXT)], "final")
    s.chat("pq_edit", [("priya", L("…You're right. Ugh. Cutting it. You'd be a terrifying editor.", "……你说得对。唉。删了。你当编辑会很吓人的。"), TEXT)], "final")
    finish(s, "end_saudade", ["edited", "saudade=chinese|felt"])
    s.end("end_saudade", "Saudade", "Three weeks later, Priya's piece runs: \"Sīniàn, Saudade.\" The last line is about a bar in Alfama where, on Thursdays, a man sings a Chinese word he learned from a stranger. You read it on the bus and have to look out the window for a while.", hidden=True,
          zh="三周后，Priya 的文章刊登了：《思念，Saudade》。最后一句写的是阿尔法玛的一家小酒吧，每周四，有个男人会唱一个从陌生人那里学来的中文词。你在公交车上读完，不得不望着窗外好一会儿。")
    s.end("end_broke", "Treat yourself", "Pastéis, port, trams, a twenty-year tawny. Your wallet is lighter. Your suitcase smells like caramel and old books.",
          zh="蛋挞、波特酒、电车、二十年的茶色波特。你的钱包轻了。你的行李箱闻起来像焦糖和旧书。")
    s.end("end_tired", "Every hill", "Lisbon has seven hills. Porto has more. Your legs counted every one of them, personally.",
          zh="里斯本有七座山。波尔图更多。你的腿亲自数过每一座。")
    s.end("end_smooth", "The edge of the map", "You stood where Europe ends and the Atlantic begins, ate the best custard tart of your life and didn't lose anything except your sense of direction. Twice.",
          zh="你站在欧洲的尽头、大西洋的起点，吃到了这辈子最好的蛋挞，什么都没丢，除了方向感。丢了两次。")
    return s.pack()


# ================================================================ US event cards
def us_deck():
    cards = []

    def tipping(s):
        s.chat("start", [("clerk", L("Okay, it's gonna flip around and ask you a quick question.", "好，它会转过来问你一个小问题。", ("flip around", "flip-around", "（平板）转过来朝向你。")))], "s2")
        s.scene("s2", [L("The iPad turns to face you. TIP: 18% · 22% · 25% · Custom. The cashier is watching. The person behind you is watching. You bought a bottle of water.", "平板转过来对着你。小费：18% · 22% · 25% · 自定义。收银员在看着。你身后的人在看着。你买的是一瓶水。")], "c")
        s.choice("c", [
            (L("(tap \"No tip\" with dignity)", "（有尊严地点“不给小费”）", ("with dignity", "dignity", "有尊严地，带点自嘲。")), "a", {"tone": "brave"}),
            (L("(panic and tap 25%)", "（慌了，点了25%）"), "b", {"tone": "panic", "fx": {"budget": -1}, "note": "−$1"}),
            (L("Sorry — is tipping expected for counter service?", "抱歉——在柜台点单也要给小费吗？", ("expected", "expected", "（按惯例）应该做的。")), "q", {"tone": "ask"}),
        ], prompt="The iPad flips around")
        s.chat("q", [("clerk", L("Honestly? Not really. It's just the default screen. Don't stress.", "说实话？不太需要。那只是默认界面。别有压力。", ("Don't stress", "dont-stress", "别紧张、别有压力。")))], "a")
        s.scene("a", [L("Nobody dies. The person behind you is on their phone anyway. Tipping in America: 18–20% at a sit-down restaurant, a dollar or two at a bar, the rest is a mystery even to Americans.", "没人会因此死掉。反正你身后的人在看手机。美国的小费：坐下吃饭的餐厅18–20%，酒吧一两美元，其余的连美国人自己都搞不清。",
                       ("sit-down restaurant", "sit-down", "有服务员点餐的堂食餐厅。"))], "end")
        s.scene("b", [L("Twenty-five cents for a water. You tell yourself it's a cultural fee.", "一瓶水给了二十五美分小费。你告诉自己这是文化体验费。")], "end")
        s.ret("end")
    cards.append(card("us-tip", "The iPad flips around", tipping))

    def showtime(s):
        s.chat("start", [("local", L("WHAT TIME IS IT? — SHOWTIME!", "现在几点？——表演时间！"))], "s2")
        s.scene("s2", [L("Four guys with a speaker. On a moving subway train. One of them is now upside down on the pole, inches from your face.", "四个人带着一个音箱。在一列行驶中的地铁上。其中一个人正倒挂在扶杆上，离你的脸只有几英寸。")], "c")
        s.choice("c", [
            (L("(hold very, very still)", "（一动不动，非常非常安静）"), "a", {"tone": "frozen"}),
            (L("(clap, and drop two dollars in the hat)", "（鼓掌，往帽子里放两美元）"), "b", {"tone": "fan", "fx": {"budget": -2, "energy": 1}, "note": "−$2 · +1 energy"}),
        ], prompt="Showtime")
        s.scene("a", [L("He flips over you, lands, bows. \"Thank you, ma'am, for not moving.\" The whole car laughs.", "他从你头上翻过去，落地，鞠躬。“谢谢这位女士没有乱动。”整节车厢都笑了。")], "end")
        s.scene("b", [L("\"Big tipper over here!\" he shouts. You are briefly famous on the Q train.", "“这儿有位大方的！”他喊道。你在Q线地铁上短暂地出名了。")], "end")
        s.ret("end")
    cards.append(card("us-showtime", "Showtime", showtime))

    def upsell(s):
        s.chat("start", [
            ("clerk", L("So for today, I can get you into something a little bigger. Full-size SUV, only forty more a day. You'll want it for the mountains.", "今天我可以给你升级成更大一点的车。全尺寸SUV，每天只多四十。上山你会需要的。")),
            ("clerk", L("And you'll want our full coverage. Trust me.", "还有你会需要我们的全险。相信我。", ("Trust me", "trust-me", "推销员最爱的一句话。"))),
        ], "c")
        s.choice("c", [
            (L("I'm good with what I booked, thanks.", "我订的就挺好，谢谢。", ("I'm good", "im-good", "“不用了”，美式委婉拒绝。")), "a", {"tone": "firm & friendly"}),
            (L("…Okay, sure. The SUV.", "……好吧，行。要SUV。"), "b", {"tone": "caved", "fx": {"budget": -40}, "note": "−$40"}),
        ], prompt="The upsell")
        s.chat("a", [("clerk", L("No problem! Had to ask. Keys are in it. Drive safe.", "没问题！我得问一下。钥匙在车上。开车注意安全。", ("Had to ask", "had-to-ask", "“我总得问一下嘛”。")))], "end")
        s.scene("b", [L("The SUV is the size of your apartment. You park it across two spaces, every time, forever.", "这辆SUV有你公寓那么大。你每次停车都占两个车位，永远如此。")], "end")
        s.ret("end")
    cards.append(card("us-upsell", "The upsell", upsell))

    def howsitgoing(s):
        s.chat("start", [("clerk", L("Hey, how's your day going?", "嘿，你今天过得怎么样？"))], "c")
        s.choice("c", [
            (L("Good, thanks! How about you?", "挺好的，谢谢！你呢？", ("How about you?", "how-about-you", "礼尚往来地反问。")), "a", {"tone": "the American way"}),
            (L("Honestly? Kind of a lot. My flight was eleven hours, and—", "说实话？有点累。我的航班飞了十一个小时，然后——"), "b", {"tone": "the honest way", "fx": {"energy": -1}, "note": "−1 energy"}),
        ], prompt="\"How's your day going?\"")
        s.chat("a", [("clerk", L("Living the dream! Okay, you're all set.", "过着梦想中的生活！好了，都办好了。", ("Living the dream", "living-dream", "常用反话：“好得很哪”（其实很普通/很累）。"), ("you're all set", "all-set", "“都办好了”。")))], "end")
        s.chat("b", [("clerk", L("Oh no! Okay, well — hang in there. You're all set.", "哎呀！好吧——撑住啊。都办好了。", ("hang in there", "hang-in-there", "“坚持住”。"), ("You're all set", "all-set", "“都办好了”。")))], "b2")
        s.scene("b2", [L("Lesson: \"How's your day going?\" is not a question. It's a hello with a question mark.", "教训：“你今天过得怎么样？”不是问题。它是一句带问号的“你好”。")], "end")
        s.ret("end")
    cards.append(card("us-howsit", "How's your day going?", howsitgoing))

    def gas(s):
        s.chat("start", [("local", L("Where you headed? — Moab? Oh, you're gonna love it. Make sure you got water. Like, a lot of water. More than that.", "你往哪儿去？——摩押？哦，你会爱死那里的。一定要带水。很多水。比那还多。"))], "c")
        s.choice("c", [
            (L("Good call. (buy a gallon of water and beef jerky)", "好主意。（买一加仑水和牛肉干）", ("Good call", "good-call", "“好主意/判断得对”。")), "a", {"tone": "listen", "fx": {"budget": -9, "energy": 1}, "set": {"water": True}, "note": "−$9 · +1 energy"}),
            (L("I've got a bottle. I'll be fine!", "我带了一瓶。我没事的！"), "b", {"tone": "optimistic"}),
        ], prompt="Gas station small talk")
        s.scene("a", [L("He nods like you passed a test. \"Have a good one.\"", "他点点头，好像你通过了某种考试。“祝你一切顺利。”", ("Have a good one", "have-good-one", "美式告别：“祝你今天/一切愉快”。"))], "end")
        s.chat("b", [("local", L("…Okay. God bless.", "……好吧。愿上帝保佑你。"))], "end")
        s.ret("end")
    cards.append(card("us-gas", "Gas station", gas))

    return {"id": "us-events", "type": "deck", "version": 1, "title": "USA · event cards", "world": "passport", "cards": cards}


# ================================================================ 6 · New York Minute
def newyork():
    s = trip("passport-nyc", 6, "New York Minute", "Five days, three boroughs, zero chill.", "October",
             [("manhattan", "Manhattan"), ("brooklyn", "Brooklyn"), ("queens", "Queens")], 175,
             {"dev": {"name": "Dev", "bio": "Your Airbnb host's roommate. Comedian. Also a barista. Also a dog walker. It's New York.", "color": "#D1495B", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral"]},
              "lin": {"name": "Mrs. Lin", "bio": "Runs a dumpling shop in Flushing. Has opinions about your Chinese. Has opinions about everything.", "color": "#B5651D", "rel": "service", "reg": ["neutral", "casual", "polite"]},
              "deli": {"name": "Deli guy", "bio": "Has been making sandwiches since 1991. Does not have time.", "color": "#6B7280", "rel": "service", "reg": ["casual", "neutral"]}}, currency="$")
    s.scene("start", [L("October. JFK, 7:20 AM. You've been awake for twenty-two hours. New York is loud, gray, gorgeous, and already annoyed with you.", "十月。肯尼迪机场，早上7:20。你已经二十二个小时没睡了。纽约吵闹、灰蒙蒙、美极了，而且已经对你不耐烦了。")], "deli", {"stop": "manhattan"})
    s.chat("deli", [
        ("deli", L("Next! What can I get you?", "下一位！要点什么？")),
        ("deli", L("C'mon, c'mon, I got a line here.", "快点快点，我这儿排着队呢。", ("I got a line here", "got-a-line", "“后面排着队”，纽约式催促。"))),
    ], "c1")
    s.choice("c1", [
        (L("Bacon, egg and cheese on a roll, please.", "请给我一个培根鸡蛋芝士面包卷。", ("Bacon, egg and cheese", "bec", "纽约早餐标配，简称 BEC。")), "d_a", {"tone": "local order", "fx": {"budget": -7}, "set": {"bec": True}, "note": "−$7"}),
        (L("Um, sorry — what's good here?", "嗯，抱歉——这儿什么好吃？", ("what's good here?", "whats-good", "让店员推荐的自然问法。")), "d_b", {"tone": "ask", "fx": {"budget": -9}, "note": "−$9"}),
        (L("Could I please possibly have a small coffee, if it's not too much trouble?", "请问我能不能要一小杯咖啡，如果不太麻烦的话？"), "d_c", {"tone": "very polite", "fx": {"budget": -3}, "note": "−$3"}),
    ], prompt="The deli line")
    s.chat("d_a", [("deli", L("Salt pepper ketchup? — There you go, sweetheart. Next!", "盐、胡椒、番茄酱？——给你，亲爱的。下一位！", ("Salt pepper ketchup?", "spk", "纽约熟食店连珠炮式的标准问题。")))], "d_end")
    s.chat("d_b", [("deli", L("Everything's good. I'm making you a BEC. Trust me. Next!", "什么都好吃。给你做个培根鸡蛋芝士。相信我。下一位！"))], "d_end")
    s.chat("d_c", [("deli", L("(already pouring) Too polite for this city. Here. On me. Next!", "（已经在倒了）你对这座城市来说太客气了。拿着。我请。下一位！", ("On me", "on-me", "我请客。")))], "d_end")
    s.nodes["d_c"]["fx"] = {"budget": 3}
    s.scene("d_end", [L("You eat it on a fire hydrant on Eighth Avenue. It's the best thing you've ever tasted. You are not sure if that's the sandwich or the jet lag.", "你坐在第八大道的消防栓上吃完了它。这是你吃过最好吃的东西。你不确定那是因为三明治还是因为时差。")], "ev1")
    s.event("ev1", "us-events", "dev1")
    s.chat("dev1", [
        ("dev", L("Yo, you're Narak? The Airbnb? Cool. Keys are under the plant. The plant is dead. Don't ask.", "哟，你是 Narak？住民宿的？好。钥匙在花盆下面。那盆花死了。别问。")),
        ("dev", L("Hey, random, but I have an open mic Thursday. In Brooklyn. Nobody comes. You should come.", "嘿，有点突然，不过我周四有个开放麦。在布鲁克林。没人来。你应该来。", ("random", "random", "“有点突然/随口一提”。"), ("open mic", "open-mic", "开放麦：任何人都可以上台表演。"))),
    ], "c2")
    s.choice("c2", [
        (L("I'm so there. Do I have to laugh even if it's bad?", "我一定去。就算不好笑我也得笑吗？", ("I'm so there", "so-there", "“我一定去”。")), "dv_a", {"tone": "in", "set": {"mic": True}}),
        (L("Maybe! What's your comedy about?", "也许吧！你讲什么样的喜剧？"), "dv_b", {"tone": "curious", "set": {"mic": True}}),
        (L("I'll see how jet-lagged I am. No promises.", "看我时差倒得怎么样吧。不保证。", ("No promises", "no-promises", "“不保证哦”。")), "dv_c", {"tone": "honest"}),
    ], prompt="Dev")
    s.chat("dv_a", [("dev", L("Yes. Especially if it's bad. That's the whole deal.", "要。尤其是不好笑的时候。这就是整个约定。"))], "manh")
    s.chat("dv_b", [("dev", L("My mom. Being Indian in Jersey. Being a barista with a philosophy degree. Mostly my mom.", "我妈。在新泽西当印度裔。拿着哲学学位当咖啡师。主要是我妈。"))], "manh")
    s.chat("dv_c", [("dev", L("Respect. Address is in your messages. If you come, sit in the front so I have a face.", "理解。地址发你了。如果来，坐前排，这样我能看到一张脸。"))], "manh")
    s.scene("manh", [L("Manhattan. You walk sixty blocks because the subway map looks like a bowl of spaghetti. Central Park in October is unfair. Times Square is a migraine with billboards.", "曼哈顿。你走了六十个街区，因为地铁图看起来像一碗意大利面。十月的中央公园美得不讲道理。时代广场是一场带广告牌的偏头痛。")], "c3", {"fx": {"energy": -1}})
    s.choice("c3", [
        (L("Broadway tonight. Rush tickets, if I'm lucky.", "今晚看百老汇。运气好能买到当日折扣票。", ("Rush tickets", "rush", "剧院开演当天的低价票。")), "bway", {"tone": "splurge", "fx": {"budget": -89, "energy": -1}, "set": {"broadway": True}, "note": "−$89 · −1 energy"}),
        (L("A dollar slice and the Staten Island Ferry at sunset. It's free.", "一美元披萨片，再坐日落时的史坦顿岛渡轮。免费的。"), "ferry", {"tone": "classic & cheap", "fx": {"budget": -2}, "note": "−$2"}),
        (L("Go back and sleep. New York will still be here.", "回去睡觉。纽约又跑不了。"), "sleep", {"tone": "rest", "fx": {"energy": 2}, "note": "+2 energy"}),
    ], prompt="First night")
    s.scene("bway", [L("Two seats left, far right, behind a pole. You cry anyway. The woman next to you hands you a tissue without looking. That's New York: rude, kind, at the same time.", "只剩两个座位，最右边，被柱子挡着。你还是哭了。旁边的女士看都没看就递给你一张纸巾。这就是纽约：粗鲁又善良，同时进行。")], "bk")
    s.scene("ferry", [L("The Statue of Liberty goes by, tiny and green. A man next to you is eating a whole rotisserie chicken out of the bag. Neither of you mentions it.", "自由女神像从旁边经过，小小的，绿色的。你旁边的男人从袋子里掏着一整只烤鸡在吃。你们谁都没提这件事。")], "bk")
    s.scene("sleep", [L("You sleep fourteen hours. Sirens, a dog, a man yelling \"I'M WALKING HERE\" — none of it wakes you.", "你睡了十四个小时。警笛、狗叫、有人大喊“我在这儿走路呢”——都没能吵醒你。")], "bk")
    s.scene("bk", [L("Brooklyn, Thursday. Brownstones, tote bags, a coffee that costs $7.50 and tastes like a forest. A bodega cat sleeps on the bread.", "布鲁克林，周四。褐石公寓、帆布袋、一杯7.5美元、尝起来像森林的咖啡。一只小卖部的猫睡在面包上。",
                    ("bodega cat", "bodega-cat", "纽约街角小店里养的猫，城市的非官方吉祥物。"))], "ev2", {"stop": "brooklyn"})
    s.event("ev2", "us-events", "mic_g")
    s.gate("mic_g", ["mic"], "mic", "mic_skip")
    s.scene("mic_skip", [L("Thursday night, Dev texts a photo of an empty room: \"full house lol.\" You send a heart. You kind of wish you'd gone.", "周四晚上，Dev 发来一张空房间的照片：“座无虚席哈哈。”你回了一颗心。你有点后悔没去。", ("full house", "full-house", "满座——这里是反话。"))], "qns")
    s.scene("mic", [L("The open mic: a basement bar, nine people, seven of them comedians waiting to go on. Dev is fourth. He's sweating through his shirt.", "开放麦：一个地下室酒吧，九个人，其中七个是等着上台的喜剧演员。Dev 第四个上。他的衬衫已经被汗湿透了。")], "mic2")
    s.chat("mic2", [
        ("dev", L("(on stage) So my mom calls me every day to ask if I've \"found a real job.\" Mom, I have four jobs. That's four fake jobs. That's one real job, in installments.", "（台上）我妈每天给我打电话问我“找到正经工作了吗”。妈，我有四份工作。那是四份假工作。那等于一份真工作，分期付款。",
                 ("in installments", "installments", "分期付款。"))),
        ("dev", L("(dying a little) …Is this thing on? Lady in the front, help me out. Where are you from?", "（快撑不住了）……这麦是开着的吗？前排那位女士，帮帮我。你从哪儿来？", ("help me out", "help-out", "帮我一把。"))),
    ], "c4")
    s.choice("c4", [
        (L("Romania. By way of China. Long story.", "罗马尼亚。中间还经过了中国。说来话长。", ("Long story", "p.long-story", "被问到复杂背景时的万能回答。")), "m_a", {"tone": "play along", "set": {"crowd": True}}),
        (L("Your mom's right. Get a real job.", "你妈说得对。找份正经工作吧。"), "m_b", {"tone": "heckle (lovingly)", "set": {"crowd": True, "heckle": True}}),
        (L("(just smile and give a tiny wave)", "（只是笑笑，轻轻挥了挥手）"), "m_c", {"tone": "shy"}),
    ], prompt="Crowd work")
    s.chat("m_a", [("dev", L("Romania by way of China! See, THAT'S a real job — immigration. My mom would love you.", "经中国到罗马尼亚！看，那才是正经工作——移民。我妈会爱死你的。"))], "m_end")
    s.chat("m_b", [("dev", L("WOW. She's working with my mom. Ladies and gentlemen, my mom planted someone in the audience!", "哇。她跟我妈是一伙的。女士们先生们，我妈在观众里安排了托儿！"))], "m_end")
    s.chat("m_c", [("dev", L("A wave! We have a wave! That's the most love this room has given anybody since 2019.", "挥手了！有人挥手了！这是2019年以来这个房间给过任何人的最多的爱。"))], "m_end")
    s.scene("m_end", [L("The room — all nine people — laughs. Dev finishes his set and almost falls off the tiny stage. Afterward, he hugs you like you saved his life.", "整个房间——全部九个人——笑了。Dev 讲完了他的段子，差点从小舞台上摔下来。之后他抱住你，好像你救了他一命。")], "qns", {"fx": {"energy": -1}})
    s.scene("qns", [L("Queens. The 7 train rattles above the street. In Flushing, you hear more Mandarin in ten minutes than you have in a year. A sign: 林家饺子. A line out the door.", "皇后区。7号线在街道上方哐当作响。在法拉盛，你十分钟里听到的普通话比你一年听到的还多。一块招牌：林家饺子。门口排着长队。")], "lin1", {"stop": "queens"})
    s.chat("lin1", [
        ("lin", L("Next! What you want? Fast, fast.", "下一位！要什么？快点快点。")),
    ], "c5")
    s.choice("c5", [
        (L("(in English) Twelve pork and chive, please. And a scallion pancake.", "（用英语）十二个猪肉韭菜饺子，谢谢。再来一个葱油饼。"), "l_en", {"tone": "English", "fx": {"budget": -11}, "note": "−$11"}),
        (L("(in Chinese) 阿姨，来十二个猪肉韭菜的，再来个葱油饼。", "（用中文）阿姨，来十二个猪肉韭菜的，再来个葱油饼。"), "l_zh", {"tone": "中文", "fx": {"budget": -11}, "set": {"ayi": True}, "note": "−$11"}),
    ], prompt="林家饺子")
    s.chat("l_en", [("lin", L("Twelve pork chive, one pancake. Eleven dollar. Cash better. Next!", "十二个猪肉韭菜，一个饼。十一块。最好现金。下一位！"))], "l_end")
    s.chat("l_zh", [
        ("lin", L("Oh! You speak Chinese? Where you from? — Romania? Teaching Chinese in Romania? Aiya, so far.", "哦！你会说中文？你哪儿的？——罗马尼亚？在罗马尼亚教中文？哎呀，那么远。")),
        ("lin", L("Sit, sit. I give you extra. You look skinny. New York makes everybody skinny and sad.", "坐，坐。我多给你几个。你看着太瘦了。纽约让每个人都又瘦又难过。")),
    ], "c6")
    s.choice("c6", [
        (L("Thank you, 阿姨. Can I ask — how long have you been here?", "谢谢阿姨。我能问一下——您在这儿多久了？"), "l_story", {"tone": "ask her story", "set": {"lin_story": True}}),
        (L("You're too kind. I'll take the extra and run before you change your mind.", "您太好了。我拿了多的就跑，趁您还没改主意。", ("change your mind", "change-mind", "改变主意。")), "l_end", {"tone": "funny"}),
    ], prompt="Mrs. Lin")
    s.chat("l_story", [
        ("lin", L("Thirty-one years. Came with nothing. One suitcase, one rolling pin. My daughter is a lawyer now. In Manhattan. She never eats.", "三十一年了。来的时候什么都没有。一个箱子，一根擀面杖。我女儿现在是律师了。在曼哈顿。她从来不吃饭。")),
        ("lin", L("You go home, you tell your students: New York is hard. But you can make a life. One dumpling at a time.", "你回去，告诉你的学生：纽约很难。但你可以过出一种生活。一个饺子一个饺子地来。", ("One dumpling at a time", "one-at-a-time", "改编自 one step at a time（一步一步来）。"))),
    ], "l_end")
    s.scene("l_end", [L("The dumplings are perfect: thin skin, too hot, worth the burned tongue. Outside, the 7 train goes by, full of people going home.", "饺子完美极了：皮薄，烫嘴，烫了舌头也值。外面，7号线开过，满载着回家的人。")], "final")
    finish(s, "end_borough", ["crowd", "lin_story"])
    s.end("end_borough", "Five boroughs, three friends", "On your last night, Dev brings his mom's leftovers, Mrs. Lin sends you off with a bag of frozen dumplings \"for the plane,\" and you realize you made two New Yorkers out of strangers in five days. The city that never sleeps, it turns out, also never forgets a face.", hidden=True,
          zh="最后一晚，Dev 带来了他妈妈做的剩菜，林阿姨塞给你一袋速冻饺子“路上吃”。你意识到，五天里你让两个陌生的纽约人变成了朋友。原来这座不夜城，也从不忘记一张脸。")
    s.end("end_broke", "$7.50 coffee", "New York took your money with a smile, a shrug and a 22% suggested tip. You'd let it do it again.",
          zh="纽约带着微笑、耸耸肩和22%的建议小费，拿走了你的钱。你还愿意让它再拿一次。")
    s.end("end_tired", "Thirty thousand steps", "Your phone says you walked 31,000 steps a day. Your feet say you walked to Ohio.",
          zh="手机说你每天走了31000步。你的脚说你走到了俄亥俄。")
    s.end("end_smooth", "Concrete jungle", "Three boroughs, a perfect sandwich, a subway acrobat and the best dumplings outside of China. New York didn't care about you at all. That was the best part.",
          zh="三个区，一个完美的三明治，一个地铁杂技演员，还有中国以外最好吃的饺子。纽约一点都不在乎你。这正是最棒的部分。")
    return s.pack()


# ================================================================ 7 · Road Trip West
def roadtrip():
    s = trip("passport-west", 7, "Road Trip West", "Denver to the Grand Canyon with your best friend and a rental car that smells like vanilla.", "May",
             [("denver", "Denver"), ("moab", "Moab"), ("canyon", "Grand Canyon")], 350,
             {"maya": MAYA,
              "ranger": {"name": "Ranger Ruiz", "bio": "National Park ranger. Has said \"please don't feed the squirrels\" an estimated 40,000 times.", "color": "#5B7F3A", "rel": "service", "reg": ["neutral", "polite", "casual"]},
              "waitress": {"name": "Darlene", "bio": "Diner waitress, Green River, Utah. Calls everyone \"hon.\" Refills your coffee before you ask.", "color": "#B56576", "rel": "service", "reg": ["casual", "neutral", "polite"]}}, currency="$")
    s.scene("start", [L("May. Denver. Maya picks you up at the airport in a rental car that smells aggressively of vanilla. There are snacks on your seat, arranged by color.", "五月。丹佛。Maya 开着一辆香草味浓得有攻击性的租来的车到机场接你。你的座位上摆着零食，按颜色排好的。")], "m1", {"stop": "denver"})
    s.chat("m1", [
        ("maya", L("GET IN, LOSER. We're going to the desert.", "上车，废柴。我们去沙漠。", ("GET IN, LOSER", "get-in-loser", "电影《贱女孩》里的名台词，好朋友之间开玩笑用。"))),
        ("maya", L("Okay, rules. I drive, you DJ. No sad songs before Utah. And if I say \"we're making good time,\" do NOT jinx it.", "好，规矩。我开车，你放歌。到犹他州之前不许放悲伤的歌。还有，如果我说“我们时间很充裕”，千万不要乌鸦嘴。",
                   ("jinx it", "jinx", "说破了反而招来坏运气，“乌鸦嘴”。"))),
    ], "c1")
    s.choice("c1", [
        (L("Deal. First song: something we'd scream in the car in college.", "成交。第一首歌：我们大学时会在车里大喊大唱的那种。"), "r_a", {"tone": "nostalgic", "set": {"bond": 1}}),
        (L("Can we do one sad song? Just one? A tiny one?", "能放一首悲伤的歌吗？就一首？一小首？"), "r_b", {"tone": "rebel", "set": {"bond": 1}}),
        (L("I'll DJ, but I'm also navigating. I don't trust your phone.", "我放歌，但我也要导航。我不信任你的手机。"), "r_c", {"tone": "control", "set": {"nav": True}}),
    ], prompt="Road rules")
    s.chat("r_a", [("maya", L("YES. Windows down. We're nineteen again. My back hurts but we're nineteen.", "好！车窗摇下来。我们又十九岁了。我的背疼，但我们十九岁。"))], "ev1")
    s.chat("r_b", [("maya", L("Fine. ONE. And I'm going to cry and you're going to have to drive.", "行。一首。然后我会哭，然后你得来开车。"))], "ev1")
    s.chat("r_c", [("maya", L("Rude. Accurate. My phone once took me to a cornfield in Nebraska. Fine.", "没礼貌。但说得对。我的手机曾经把我带到内布拉斯加的一片玉米地里。行吧。"))], "ev1")
    s.event("ev1", "us-events", "i70")
    s.scene("i70", [L("I-70 through the Rockies: snow on the peaks, a tunnel through a mountain, and then — suddenly — the land goes red and flat and empty, like someone turned the planet down.", "穿过落基山脉的70号州际公路：山顶有雪，一条穿山隧道，然后——突然间——大地变得又红又平又空旷，好像有人把这个星球调暗了。")], "diner")
    s.chat("diner", [
        ("waitress", L("Morning, hon. Coffee? Course you do. What'll it be?", "早啊，亲爱的。咖啡？当然要啦。吃点什么？", ("What'll it be?", "whatll-it-be", "老派餐馆服务员问“要点什么”。"))),
        ("maya", L("(whispering) This is the most American moment of your entire life. Order big.", "（小声）这是你这辈子最美国的时刻。点大份的。")),
    ], "c2")
    s.choice("c2", [
        (L("The Lumberjack. Pancakes, eggs, bacon, hash browns. All of it.", "伐木工套餐。煎饼、鸡蛋、培根、薯饼。全都要。", ("hash browns", "hash-browns", "美式早餐的炸薯饼/薯丝饼。")), "dn_a", {"tone": "go big", "fx": {"budget": -16, "energy": 1}, "note": "−$16 · +1 energy"}),
        (L("Just coffee and pie, please. What kind of pie do you have?", "就要咖啡和派，谢谢。你们有哪种派？"), "dn_b", {"tone": "classic", "fx": {"budget": -8}, "set": {"pie": True}, "note": "−$8"}),
    ], prompt="Darlene's diner")
    s.chat("dn_a", [("waitress", L("Atta girl. I'll bring extra syrup.", "好样的。我多给你拿点糖浆。", ("Atta girl", "atta-girl", "老派夸奖：“好样的”。")))], "moab")
    s.chat("dn_b", [("waitress", L("Cherry, apple, and banana cream. Get the cherry. My husband picked 'em.", "樱桃的、苹果的、香蕉奶油的。来樱桃的吧。我丈夫摘的樱桃。"))], "moab")
    s.scene("moab", [L("Moab, Utah. Arches National Park: stone arches the color of fire, balanced on nothing. It's 91 degrees. Maya says \"it's a dry heat\" every eleven minutes.", "犹他州摩押。拱门国家公园：火焰颜色的石拱，看起来什么都没撑着。气温91华氏度。Maya 每十一分钟就说一次“这是干热”。",
                      ("it's a dry heat", "dry-heat", "美国西南部人对高温的经典自我安慰。"))], "hike", {"stop": "moab"})
    s.choice("hike", [
        (L("Delicate Arch. Three miles round trip, straight up, no shade. Let's go.", "精致拱门。往返三英里，一路上坡，没有阴凉。走吧。"), "h_a", {"tone": "ambitious", "fx": {"energy": -2}, "set": {"arch": True}, "note": "−2 energy"}),
        (L("The short trails and the scenic drive. With the AC on.", "走几条短步道，再开车看风景。开着空调。"), "h_b", {"tone": "smart", "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("Jeep tour. Someone else drives over the scary rocks.", "吉普车之旅。让别人开车翻过那些吓人的石头。"), "h_c", {"tone": "splurge", "fx": {"budget": -95}, "note": "−$95"}),
    ], prompt="Arches")
    s.chat("h_a", [
        ("maya", L("(halfway up, wheezing) I have… a confession…", "（爬到一半，喘着粗气）我有……一件事……要坦白……")),
        ("maya", L("I didn't move to Denver for the job. I moved because I was scared that if I didn't leave Iași, I never would. And now I'm scared I made a mistake.", "我搬去丹佛不是为了那份工作。我搬走是因为我害怕，如果我不离开雅西，就永远离不开了。而现在我害怕自己犯了个错。")),
    ], "c3")
    s.scene("h_b", [L("From the car, the arches look like a painting. Maya is quiet for a long time. Then: \"Can I tell you something later? Not now. Later.\"", "从车里看，那些石拱像一幅画。Maya 安静了很久。然后说：“我晚点能跟你说件事吗？不是现在。晚点。”")], "ev2")
    s.scene("h_c", [L("Your driver, a retired rodeo clown named Hank, takes the Jeep up a rock wall at an angle you didn't know was legal. Maya screams the entire time. You've never laughed harder.", "你们的司机是个叫 Hank 的退休牛仔竞技小丑，他把吉普车开上了一面石壁，那个角度你都不知道是合法的。Maya 全程在尖叫。你从没笑得这么厉害过。")], "ev2")
    s.choice("c3", [
        (L("Maya. Leaving was brave. Being scared doesn't mean it was wrong.", "Maya。离开是勇敢的。害怕不代表错了。"), "cf_a", {"tone": "reassure", "set": {"bond": 2}}),
        (L("Do you want to come back? You can say it. I won't make it weird.", "你想回来吗？你可以说出来。我不会搞得很尴尬。", ("make it weird", "make-it-weird", "让气氛变尴尬。")), "cf_b", {"tone": "open door", "set": {"bond": 2, "door": True}}),
        (L("Okay, but can we finish this conversation at the top? I'm dying.", "好，但我们能到山顶再聊完吗？我快死了。"), "cf_c", {"tone": "humor", "set": {"bond": 1}}),
    ], prompt="Maya's confession")
    s.chat("cf_a", [("maya", L("…I really needed someone to say that out loud. Thank you.", "……我真的很需要有人把这句话说出来。谢谢你。", ("out loud", "out-loud", "大声说出来。")))], "arch_top")
    s.chat("cf_b", [("maya", L("I don't know. Maybe? Not yet. But knowing the door's open — that helps more than you know.", "我不知道。也许？还不是现在。但知道门还开着——这比你想象的更有帮助。", ("more than you know", "more-than-know", "“比你想象的还要……”。")))], "arch_top")
    s.chat("cf_c", [("maya", L("(laughing, then crying a little) Deal. You're the worst. Keep walking.", "（笑了，然后有点哭）成交。你最讨厌了。接着走。"))], "arch_top")
    s.scene("arch_top", [L("At the top, Delicate Arch stands alone at the edge of a stone bowl, impossible and glowing. Maya leans on your shoulder. Neither of you says anything for a while.", "到了山顶，精致拱门独自立在一个石碗的边缘，不可思议，闪闪发光。Maya 靠在你肩上。你们俩很久都没说话。")], "ev2")
    s.event("ev2", "us-events", "flat")
    s.scene("flat", [L("Highway 191, nowhere, Arizona. A loud bang. The car lurches. A flat tire, forty miles from the nearest town. No cell signal. The vanilla smell is somehow stronger.", "191号公路，亚利桑那州的荒郊野外。砰的一声。车猛地一晃。爆胎了，离最近的小镇四十英里。没有手机信号。那股香草味不知怎么更浓了。")], "c4")
    s.chat("c4.pre", [("maya", L("Okay. Okay. We're fine. I said we were making good time. I jinxed it. This is on me.", "好。好。我们没事。我说了我们时间很充裕。我乌鸦嘴了。这怪我。", ("This is on me", "thats-on-me", "“这怪我”。")))], "c4b")
    s.nodes["flat"]["next"] = "c4.pre"
    s.choice("c4b", [
        (L("I've changed a tire before. Kind of. On YouTube. Let's try.", "我换过轮胎。算是吧。在 YouTube 上看过。我们试试。"), "t_a", {"tone": "DIY", "fx": {"energy": -1}, "set": {"diy": True}, "note": "−1 energy"}),
        (L("Flag down the next car and ask for help.", "拦下一辆车求助。", ("Flag down", "flag-down", "招手拦车。")), "t_b", {"tone": "ask for help"}),
        (L("Call roadside assistance from the hill over there. There might be signal.", "去那边山坡上打道路救援电话。那里可能有信号。"), "t_c", {"tone": "by the book", "fx": {"budget": -60, "energy": 1}, "note": "−$60 · +1 energy"}),
    ], prompt="Flat tire")
    s.scene("t_a", [L("It takes fifty minutes, two broken nails and a lot of swearing in three languages. But the spare goes on. Maya films you holding the tire iron like a trophy.", "花了五十分钟，断了两片指甲，用三种语言骂了很多脏话。但备胎装上了。Maya 拍下你像举奖杯一样举着轮胎扳手的样子。")], "canyon")
    s.chat("t_b", [("local", L("Flat? Happens all the time out here. Pop the trunk, I got it. Y'all got water? Here, take some.", "爆胎了？这儿常有的事。打开后备箱，我来。你们有水吗？给，拿点去。", ("Pop the trunk", "pop-trunk", "打开后备箱。"), ("Y'all", "yall", "美国南方/西部口语：“你们”。")))], "canyon")
    s.scene("t_c", [L("One bar of signal. A tow truck arrives two hours later. You spend the wait lying on the warm hood, counting hawks.", "一格信号。两个小时后拖车来了。你们躺在温热的引擎盖上等待，数着老鹰。")], "canyon")
    s.scene("canyon", [L("The Grand Canyon. You've seen pictures your whole life. The pictures are lying. It's not a view, it's a feeling — like the ground opened and showed you how old everything is.", "大峡谷。你这辈子都在看它的照片。照片在撒谎。这不是一处风景，而是一种感觉——好像大地裂开，给你看万物有多古老。")], "rng", {"stop": "canyon"})
    s.chat("rng", [
        ("ranger", L("Evening, folks. Please stay behind the railing, and please don't feed the squirrels. They bite. They've bitten me.", "晚上好，各位。请待在栏杆后面，也请不要喂松鼠。它们会咬人。它们咬过我。")),
        ("ranger", L("Pro tip: tonight's a new moon. Ranger talk on the stars at nine. And if you're crazy enough, sunrise at Mather Point is 5:12.", "专业建议：今晚是新月。九点有护林员讲星空。如果你够疯狂，马瑟观景点的日出是5:12。", ("Pro tip", "pro-tip", "“内行小建议”。"))),
    ], "c5")
    s.choice("c5", [
        (L("Stars tonight. Then a real bed.", "今晚看星星。然后睡张真正的床。"), "st_stars", {"tone": "balance", "fx": {"budget": -40}, "set": {"stars": True}, "note": "−$40 (lodge)"}),
        (L("Stars tonight AND sunrise tomorrow. We'll sleep when we're dead.", "今晚看星星，明天也看日出。死了再睡。", ("We'll sleep when we're dead", "sleep-dead", "“死了再睡”，玩命享受的口头禅。")), "st_both", {"tone": "all of it", "fx": {"energy": -1}, "set": {"stars": True, "sunrise": True}, "note": "−1 energy"}),
        (L("Splurge on the canyon-view lodge room. Watch everything from a balcony.", "奢侈一把，订峡谷景观的木屋房间。在阳台上看一切。"), "st_lodge", {"tone": "splurge", "fx": {"budget": -180, "energy": 2}, "note": "−$180 · +2 energy"}),
    ], prompt="Last night")
    s.scene("st_both", [L("The Milky Way is so bright it casts shadows. At 4:40 AM, Maya drags you, wrapped in a motel blanket, to the rim.", "银河亮得能投下影子。凌晨4:40，Maya 把裹着汽车旅馆毯子的你拖到了峡谷边上。")], "final")
    s.scene("st_stars", [L("The ranger points out Scorpius rising over the canyon. A kid next to you whispers \"whoa\" for twenty straight minutes. Same, kid.", "护林员指着从峡谷上方升起的天蝎座。旁边一个小孩整整二十分钟都在小声说“哇”。我也是，孩子。")], "final")
    s.scene("st_lodge", [L("From the balcony, the canyon turns orange, then purple, then black. Room service brings two burgers. Maya says, \"This is the best money I've ever spent,\" and means it.", "从阳台上看，峡谷先变成橙色，然后紫色，然后漆黑。客房服务送来了两个汉堡。Maya 说：“这是我花得最值的一笔钱。”她是认真的。")], "final")
    finish(s, "end_sunrise", ["sunrise", "bond>=2"], broke_at=60)
    s.end("end_sunrise", "Sunrise at the rim", "5:12 AM. The first light hits the far wall of the canyon and runs down it like water. Maya says, \"I'm staying in Denver. For now. But I'm coming home for Christmas.\" You say, \"Get in, loser.\" She laughs so hard the people next to you shush her.", hidden=True,
          zh="早上5:12。第一缕光照到峡谷对面的岩壁上，像水一样流下来。Maya 说：“我会留在丹佛。暂时。但圣诞节我会回家。”你说：“上车，废柴。”她笑得太大声，旁边的人都嘘她。")
    s.end("end_broke", "Gas, snacks, gas", "Gas, jerky, gas, a Jeep tour, gas. The American road trip is expensive. The memories are free. The gas is not.",
          zh="油、牛肉干、油、吉普车之旅、油。美国公路旅行很贵。回忆是免费的。油不是。")
    s.end("end_tired", "Desert brain", "Heat, hikes and 900 miles of highway. You fall asleep in the passenger seat mid-sentence, and Maya lets you.",
          zh="酷热、徒步和900英里的公路。你在副驾驶座上话说到一半就睡着了，Maya 没叫醒你。")
    s.end("end_smooth", "Windows down", "Red rock, blue sky, one flat tire and a playlist you'll never be able to hear again without thinking of this week. The best road trips are mostly just talking.",
          zh="红岩、蓝天、一次爆胎，还有一张你以后每次听都会想起这一周的歌单。最好的公路旅行，大部分时间只是在聊天。")
    return s.pack()


# ================================================================ 8 · Home Turf
def hometurf():
    s = trip("passport-home", 8, "Home Turf", "Your friends come to Romania. You're the guide now. No pressure.", "June",
             [("iasi", "Iași"), ("brasov", "Brașov"), ("sighi", "Sighișoara")], 185,
             {"jake": JAKE, "priya": PRIYA,
              "elena": {"name": "Doamna Elena", "bio": "Runs a guesthouse in Sighișoara. Feeds you until you cannot move. Then feeds you again.", "color": "#9C6644", "rel": "host", "reg": ["neutral", "polite", "casual"]}}, currency="lei", energy=4)
    s.scene("start", [L("June. Iași. For once, you're not the one with the suitcase. Your phone has been buzzing since 6 AM.", "六月。雅西。这一次，拖着行李箱的不是你。你的手机从早上六点就开始响个不停。")], "a1", {"stop": "iasi"})
    s.chat("a1", [
        ("jake", L("LANDED. Is Romania real? It's real. There's a guy selling corn.", "落地了。罗马尼亚是真的吗？是真的。有个人在卖玉米。"), TEXT),
        ("priya", L("Jake has already made friends with the corn guy. Please come get us.", "Jake 已经和卖玉米的人交上朋友了。请来接我们。"), TEXT),
        ("jake", L("Also I told him you're my tour guide and he gave me a discount??", "还有我跟他说你是我的导游，他给我打折了？？"), TEXT),
    ], "a1g")
    s.gate("a1g", ["end_passport-north=end_fika"], "a_astrid", "c1")
    s.chat("a_astrid", [("jake", L("Astrid says hi! She's sending you a cinnamon bun by mail. I told her it'll be a brick by the time it gets here. She said \"then it's a Swedish brick.\"", "Astrid 跟你打招呼！她要给你寄一个肉桂卷。我跟她说寄到的时候就成砖头了。她说“那就是一块瑞典砖头”。"), TEXT)], "c1")
    s.choice("c1", [
        (L("Welcome to my city! Day one: the Palace of Culture, then covrigi, then my favorite terrace.", "欢迎来我的城市！第一天：文化宫，然后吃 covrigi，然后去我最喜欢的露台。"), "i_plan", {"tone": "planned", "set": {"guide": 1}, "fx": {"budget": -40}, "note": "−40 lei"}),
        (L("No plan. Just walk with me. That's how you actually see a city.", "没有计划。就跟着我走。这才是真正看一座城市的方式。"), "i_walk", {"tone": "local", "set": {"guide": 2}, "fx": {"energy": -1}, "note": "−1 energy"}),
    ], prompt="Day one in Iași")
    s.scene("i_plan", [L("The Palace of Culture looks like a castle that went to law school. Jake eats four covrigi. Priya writes \"covrigi = pretzel, but sincere\" in her notebook.", "文化宫看起来像一座读过法学院的城堡。Jake 吃了四个 covrigi。Priya 在笔记本上写：“covrigi = 椒盐卷饼，但很真诚”。")], "i2")
    s.scene("i_walk", [L("You walk them past your café, your bookstore, the bench where you cried in your first month. You don't tell them about the bench. Priya notices anyway and squeezes your arm.", "你带他们经过你常去的咖啡馆、你的书店，还有你来的第一个月里哭过的那张长椅。你没跟他们说长椅的事。Priya 还是察觉到了，捏了捏你的胳膊。")], "i2", {"set": {"bench": True}})
    s.chat("i2", [
        ("priya", L("Can I say something? You're different here. Like, taller. Not literally.", "我能说句话吗？你在这儿不一样。好像……更高了。不是字面意思。", ("Not literally", "literally-figuratively", "“不是字面意思”。"))),
        ("jake", L("Literally, she's the same height. I checked.", "字面上，她一样高。我量过了。")),
    ], "brasov")
    s.scene("brasov", [L("Brașov. A Gothic church painted black by a fire in 1689, a mountain with a Hollywood-style sign on it, and the Carpathians all around like a green wall.", "布拉索夫。一座在1689年被大火熏黑的哥特式教堂，一座山上立着好莱坞式的城名招牌，喀尔巴阡山像一堵绿墙环绕四周。")], "bran", {"stop": "brasov"})
    s.chat("bran", [
        ("jake", L("Okay, we HAVE to do Dracula's Castle. It's the whole reason my mom let me come.", "好，我们一定要去德古拉城堡。我妈让我来的全部理由就是这个。")),
        ("priya", L("It's a tourist trap. I wrote a piece on it. There are Dracula shot glasses.", "那是个旅游陷阱。我写过一篇文章。那儿有德古拉造型的小酒杯。", ("a tourist trap", "tourist-trap", "宰游客的地方，旅游陷阱。"))),
    ], "c2")
    s.choice("c2", [
        (L("Bran Castle in the morning, Râșnov fortress after. Jake gets his shot glass, Priya gets her real castle.", "上午去布朗城堡，之后去勒斯诺夫要塞。Jake 拿到他的小酒杯，Priya 看到她的真城堡。"), "b_both", {"tone": "diplomat", "fx": {"budget": -110, "energy": -1}, "set": {"diplomat": True}, "note": "−110 lei · −1 energy"}),
        (L("Skip it. Let's hike up Tâmpa instead and see the whole valley.", "不去了。我们去爬坦帕山，看整个山谷。"), "b_hike", {"tone": "outdoorsy", "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("Bran it is. Jake, you're buying the shot glasses.", "就去布朗城堡。Jake，小酒杯你买单。"), "b_bran", {"tone": "give the people what they want", "fx": {"budget": -70}, "note": "−70 lei"}),
    ], prompt="Dracula's Castle?")
    s.scene("b_both", [L("Bran: kitsch, crowded, secretly charming. Râșnov: wind, ruins, a view of three valleys and zero shot glasses. Everyone wins. You feel like a UN negotiator.", "布朗城堡：俗气、拥挤、暗地里很迷人。勒斯诺夫：风、废墟、三个山谷的景色，一个小酒杯都没有。所有人都赢了。你觉得自己像联合国谈判代表。")], "bear")
    s.scene("b_hike", [L("Halfway up Tâmpa, Jake stops complaining because the view shuts him up. Priya takes forty photos. Jake takes one, of you, laughing.", "爬到坦帕山半山腰，Jake 不抱怨了，因为风景让他闭上了嘴。Priya 拍了四十张照片。Jake 只拍了一张，是你在笑。")], "bear")
    s.scene("b_bran", [L("Jake buys three Dracula shot glasses, a Dracula magnet and a Dracula onesie \"for my nephew.\" He has no nephew.", "Jake 买了三个德古拉小酒杯、一个德古拉冰箱贴，还有一件德古拉连体衣“给我外甥”。他没有外甥。")], "bear")
    s.scene("bear", [L("Evening, on the edge of town, near the trash bins. Something large and brown is eating a watermelon. It looks up. It's a bear. An actual bear.", "傍晚，在镇子边上，靠近垃圾桶的地方。有个又大又棕的东西在吃西瓜。它抬起头。是一只熊。一只真熊。")], "bear2")
    s.chat("bear2", [
        ("jake", L("(whispering) Narak. Narak. Is this normal? Tell me this is normal.", "（小声）Narak。Narak。这正常吗？告诉我这很正常。")),
    ], "c3")
    s.choice("c3", [
        (L("Totally normal. Back away slowly. Don't run. Don't take a selfie, Jake.", "完全正常。慢慢后退。别跑。别自拍，Jake。"), "br_a", {"tone": "calm local", "set": {"guide": 3, "bear_cool": True}}),
        (L("(grab both of them and walk briskly to the car)", "（拉住他们俩，快步走向车）"), "br_b", {"tone": "get out", "fx": {"energy": -1}, "note": "−1 energy"}),
    ], prompt="A bear")
    s.scene("br_a", [L("The bear, uninterested, finishes the watermelon and ambles into the trees. Jake, shaking, says, \"That was the coolest thing that has ever happened to anyone.\"", "那只熊毫无兴趣，吃完西瓜，慢悠悠地走进了树林。Jake 发着抖说：“这是有史以来发生在任何人身上最酷的事。”")], "sighi")
    s.scene("br_b", [L("In the car, everyone breathes at once. Priya says, \"I'm putting that in the piece.\" Jake says, \"I'm putting that on my tombstone.\"", "在车里，所有人同时松了口气。Priya 说：“我要把这个写进文章。”Jake 说：“我要把这个刻在我的墓碑上。”")], "sighi")
    s.scene("sighi", [L("Sighișoara. A medieval citadel on a hill, still lived in. Houses painted yellow, pink and green, a clock tower with little wooden figures that change every day of the week. Doamna Elena meets you at the gate.", "锡吉什瓦拉。山上的一座中世纪城堡，至今有人居住。房子漆成黄色、粉色和绿色，钟楼里有每天轮换的小木偶。Elena 太太在门口迎接你们。")], "e1", {"stop": "sighi"})
    s.chat("e1", [
        ("elena", L("Welcome! You are hungry. Don't say no. In my house, \"no\" means \"a little more.\"", "欢迎！你们饿了。别说不。在我家，“不”的意思是“再来一点”。")),
        ("elena", L("Tonight: ciorbă, sarmale, mămăligă, and papanași. Then we see.", "今晚：酸汤、菜卷、玉米糊，还有炸奶酪甜甜圈。然后再说。")),
    ], "e2")
    s.chat("e2", [
        ("jake", L("(two hours later, horizontal) I can't move. I love her. I can't move.", "（两小时后，躺平了）我动不了了。我爱她。我动不了了。")),
        ("elena", L("Papanași! Last one. For you, the big one.", "炸奶酪甜甜圈！最后一个。给你，最大的那个。")),
    ], "c4")
    s.choice("c4", [
        (L("(in Romanian) Mulțumesc frumos, doamna Elena. A fost minunat.", "（用罗马尼亚语）非常感谢您，Elena 太太。太美味了。"), "el_ro", {"tone": "speak her language", "set": {"elena": True}}),
        (L("Doamna Elena, I physically cannot. But it was the best meal of the trip.", "Elena 太太，我生理上已经吃不下了。但这是这趟旅行最好的一顿饭。", ("I physically cannot", "physically-cannot", "“我真的不行了”，夸张说法。")), "el_en", {"tone": "honest"}),
    ], prompt="One more papanași")
    s.chat("el_ro", [("elena", L("Oh! She speaks! Then you are not a guest. You are family. Family takes papanași home in a box.", "哦！她会说！那你就不是客人了。你是家人。家人要用盒子把炸奶酪甜甜圈带回家。"))], "toast")
    s.chat("el_en", [("elena", L("Okay, okay. Box. For the train.", "好，好。装盒子。路上吃。"))], "toast")
    s.chat("toast", [
        ("jake", L("Okay, I want to make a toast. To Narak. Who we met as a stranger in a hostel, or a train, or wherever.", "好，我想敬一杯。敬 Narak。我们在青旅、火车或者哪里认识她的时候，她还是个陌生人。")),
        ("priya", L("To the person who showed us her home like it was the best place on earth. It kind of is.", "敬这个把自己的家乡展示得像世界上最好的地方的人。某种程度上，它确实是。")),
    ], "c5")
    s.choice("c5", [
        (L("Stop it. You're going to make me cry into my papanași.", "别说了。你们会让我哭进我的炸奶酪甜甜圈里的。"), "t_b", {"tone": "deflect"}),
        (L("To you two. For coming all this way. Noroc!", "敬你们俩。谢谢你们大老远跑来。干杯！"), "t_a", {"tone": "toast back", "set": {"toast": True}}),
    ], prompt="The toast")
    s.scene("t_a", [L("Three glasses of Doamna Elena's homemade plum brandy. Jake coughs for a full minute. Elena laughs so hard she has to sit down.", "三杯 Elena 太太自酿的李子白兰地。Jake 咳了整整一分钟。Elena 笑得不得不坐下。")], "final")
    s.scene("t_b", [L("You cry into your papanași a little anyway. Elena hands you a napkin and another papanași.", "你还是稍微哭进了炸奶酪甜甜圈里。Elena 递给你一张餐巾纸，又递给你一个炸奶酪甜甜圈。")], "final")
    finish(s, "end_host", ["guide>=2", "elena", "toast"], broke_at=40)
    s.end("end_host", "Host with the most", "At the train station, Jake hugs you so hard your feet leave the ground. Priya hands you an envelope: the first page of her next piece. Its title is \"The Best Guide in Romania Isn't a Guide.\" Doamna Elena's papanași are still warm in their box.", hidden=True,
          zh="在火车站，Jake 抱你抱得那么用力，你的脚都离地了。Priya 递给你一个信封：她下一篇文章的第一页。标题是《罗马尼亚最好的导游不是导游》。Elena 太太的炸奶酪甜甜圈在盒子里还是温的。")
    s.end("end_broke", "Generous host", "You paid for every coffee, every ticket and every covrig. Your friends tried to stop you. In Romania, that's not how hosting works.",
          zh="每一杯咖啡、每一张门票、每一个 covrig 都是你付的。你的朋友试图阻止你。在罗马尼亚，待客之道可不是这样的。")
    s.end("end_tired", "Tour guide burnout", "Three cities, one bear and a thousand questions from Jake. You love them. You will now sleep until Thursday.",
          zh="三座城市，一只熊，以及 Jake 的一千个问题。你爱他们。现在你要一直睡到星期四。")
    s.end("end_smooth", "Home turf", "For once, you weren't the one getting lost. You were the one who knew the way. It felt like proof of something you didn't know you needed to prove.",
          zh="这一次，迷路的不是你。你是那个认得路的人。这感觉像是证明了一件你都不知道自己需要证明的事。")
    return s.pack()


def _alt(pk, nid, *alts):
    pk["nodes"][nid]["alts"] = list(alts)


def _tag(pk, surface, cid, note):
    """Add a Tap to Understand chunk to the first line (or option) whose text contains surface."""
    for n in pk["nodes"].values():
        for o in [n, *(n.get("opts") or [])]:
            if surface in (o.get("text") or "") and "tr" in o:
                o.setdefault("gl", []).append([surface, cid, note])
                return
    raise KeyError(f"{pk['id']}: '{surface}' not found")


MORE = {
    "passport-home": [
        ("buzzing", "buzz", "手机震个不停。"), ("come get us", "come-get", "来接我们。"), ("gave me a discount", "discount", "给我打了折。"),
        ("the whole reason", "whole-reason", "全部的理由。"), ("Everyone wins", "everyone-wins", "皆大欢喜。"),
        ("shuts him up", "shut-up", "让他闭嘴——这里是风景美得让人说不出话。"), ("Back away slowly", "back-away", "慢慢后退。"),
        ("ambles", "amble", "慢悠悠地走。"), ("coming all this way", "all-this-way", "大老远跑来。"), ("Stop it", "stop-it", "“别说了”——被夸得不好意思时说。"),
        ("It kind of is", "kind-of", "某种程度上是的。"), ("Then we see", "we-see", "“然后再说”，罗马尼亚式英语。"),
    ],
    "passport-north": [("I'm a loud person", "loud-person", "我嗓门大，自我介绍式的自嘲。"), ("in a hurry", "in-a-hurry", "赶时间。"), ("is a start", "is-a-start", "“算是个开始”，勉强认可。")],
    "passport-adriatic": [("Good for you", "good-for-you", "“真好/替你高兴”，有时略带距离感。"), ("Bad timing, good timing", "bad-timing", "时机不巧，又很巧。")],
    "passport-atlantic": [("I hate \"it's fine.\"", "its-fine", "“还行”往往意味着不行。"), ("I'm blaming you", "blame", "怪你，开玩笑。"), ("full credit", "credit", "全部功劳。")],
    "passport-nyc": [("Don't ask", "dont-ask", "别问了，说来话长。"), ("Too polite for this city", "too-polite", "“对这座城市来说太客气了”，纽约人的自嘲。")],
    "passport-west": [("You're the worst", "the-worst", "朋友之间亲昵地说“你最讨厌了”。"), ("making good time", "good-time", "（赶路）进度很快。")],
}


def packs():
    pks = [north(), adriatic(), atlantic(), newyork(), roadtrip(), hometurf(), us_deck()]
    e = {p["id"]: p for p in pks}
    # Echo: other wordings of a few lines, chosen when a phrase you've met is due for review
    _alt(e["passport-north"], "j_news.2", L("I've never heard her voice. I'm meeting her Saturday. No pressure. Haven't slept since Tuesday.", "我从没听过她的声音。我周六去见她。没压力。从周二开始就没睡过觉。",
                                            ("No pressure", "p.no-pressure", "反话：压力大得要命。")))
    _alt(e["passport-north"], "c_ok", L("Okay. Backup. I hear you. That's actually really fair.", "好。帮手。我明白你的意思。这真的很有道理。",
                                        ("I hear you", "p.i-hear-you", "表示听进去了，正在冷静下来。")))
    _alt(e["passport-adriatic"], "w_yes", L("Crash? No way. In Montenegro, a wedding without strangers is just a dinner.", "蹭？才不是。在黑山，没有陌生人的婚礼只能算一顿晚饭。",
                                            ("No way", "p.no-way", "这里是“才不是呢”，否定对方的担心。")))
    _alt(e["passport-atlantic"], "p_old", L("You're here! Okay, I'm swamped, obviously, but I've saved you a pastel de nata and a hill.", "你来了！好，我忙得要死，这不用说，不过我给你留了一个葡式蛋挞和一座山坡。",
                                            ("I'm swamped", "p.swamped", "Priya 的常态。")))
    _alt(e["passport-atlantic"], "pr_b", L("…Ouch. Okay. That tracks. That's why it's fine and not good.", "……扎心了。好吧。说得通。这就是为什么它只是“还行”而不是“好”。",
                                           ("Ouch", "ouch", "被说中时的反应。"), ("That tracks", "p.that-tracks", "“这就说得通了”。")))
    _alt(e["passport-nyc"], "d_c", L("(already pouring) Too polite for this city. Here. My treat. Next!", "（已经在倒了）你对这座城市来说太客气了。拿着。我请。下一位！",
                                     ("My treat", "p.my-treat", "店员请客也可以这样说。")))
    _alt(e["passport-nyc"], "dv_c", L("No pressure. Address is in your messages. If you come, sit in the front so I have a face.", "不勉强。地址发你了。如果来，坐前排，这样我能看到一张脸。",
                                      ("No pressure", "p.no-pressure", "邀请时给对方留余地。")))
    _alt(e["passport-west"], "r_c", L("Rude. But that tracks. My phone once took me to a cornfield in Nebraska. Fine.", "没礼貌。但说得通。我的手机曾经把我带到内布拉斯加的一片玉米地里。行吧。",
                                      ("that tracks", "p.that-tracks", "承认对方说得有道理。")))
    _alt(e["passport-west"], "cf_b", L("I don't know. Maybe? We'll figure it out. But knowing the door's open — that helps more than you know.", "我不知道。也许？我们会想出办法的。但知道门还开着——这比你想象的更有帮助。",
                                       ("We'll figure it out", "p.figure-it-out", "朋友之间的安慰。"), ("more than you know", "more-than-know", "“比你想象的还要……”。")))
    _alt(e["passport-home"], "a1", L("LANDED. ngl, is Romania real? It's real. There's a guy selling corn.", "落地了。说实话，罗马尼亚是真的吗？是真的。有个人在卖玉米。",
                                     ("ngl", "p.ngl", "not gonna lie，Jake 的网络口头禅。")))
    _alt(e["passport-home"], "el_en", L("Okay, okay. No pressure. Box. For the train.", "好，好。不勉强。装盒子。路上吃。",
                                        ("No pressure", "p.no-pressure", "Elena 太太的“不勉强”，其实没得商量。")))
    for pid, tags in MORE.items():
        for t in tags:
            _tag(e[pid], *t)
    return pks
