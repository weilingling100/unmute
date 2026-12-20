"""Text Me · Season 2 "Before March" — episodes 4–5 (the end of the season).
Romance path = rel=yes|slow (Season 1); everyone else is on the friends path.
"""
from story_kit import Story, L
from content_textme_s2 import CAST, THREADS, meta as _meta

THREADS5 = dict(THREADS)
THREADS5["committee"] = {"title": "MARCH COMMITTEE 🔍", "group": True, "color": "#B5523B"}


def meta(n, title, tagline, when, threads=THREADS):
    m = _meta(n, title, tagline, when)
    m["threads"] = threads
    return m


# ---------------------------------------------------------------- episode 4
def ep4():
    s = Story(**meta(4, "Red and white", "A tiny chimney sweep on a string. A deadline on the 15th.", "Saturday, February 28, 10:12 AM"))
    s.chat("start", [
        ("ethan", L("ok. cultural emergency", "好。文化紧急情况")),
        ("ethan", L("my landlady just pinned a red and white string to my jacket. there's a tiny chimney sweep on it", "我房东太太刚在我外套上别了一根红白相间的绳子。上面有个小小的扫烟囱工人")),
        ("ethan", L("she said something in Romanian, patted my cheek and walked away", "她用罗马尼亚语说了句什么，拍了拍我的脸就走了")),
        ("ethan", L("am I engaged now? be honest", "我现在算订婚了吗？说实话", ("be honest", "be-honest", "“说实话”，其实是在开玩笑求解释。"))),
    ], "c1", th="ethan")
    s.choice("c1", [
        (L("it's a mărțișor! March 1st, the start of spring. you wear it until you see a tree in bloom, then you hang it on a branch", "那是 mărțișor！三月一日，春天的开始。你一直戴着，直到看见一棵开花的树，然后把它挂在树枝上",
           ("in bloom", "in-bloom", "（花）正在开。")), "c1a", {"tone": "teacher", "set": {"expl": "teacher"}}),
        (L("congratulations. Doamna Rusu is a lucky woman", "恭喜。Rusu 太太真是好福气"), "c1b", {"tone": "tease", "set": {"expl": "tease"}}),
        (L("it means she likes you. as a tenant. relax", "意思是她喜欢你。作为房客。放轻松"), "c1c", {"tone": "deadpan", "set": {"expl": "deadpan"}}),
    ], prompt="Explain the mărțișor", th="ethan")
    s.chat("c1a", [
        ("ethan", L("that is the most wholesome thing I've ever heard", "这是我听过最温暖人心的事了", ("wholesome", "wholesome", "纯真美好、温暖人心的。"))),
        ("ethan", L("I'm never taking it off. the trees will have to fight me", "我永远不摘了。那些树得跟我打一架")),
    ], "path", th="ethan")
    s.chat("c1b", [
        ("ethan", L("she's 74 and she yells at my recycling", "她74岁，还会冲着我的垃圾分类大喊")),
        ("ethan", L("ok seriously what is it", "好，说正经的，这到底是什么")),
        ("me", L("a mărțișor. spring good luck. you wear it till you see a tree in bloom", "是 mărțișor。春天的好运。一直戴到你看见一棵开花的树")),
    ], "path", th="ethan")
    s.chat("c1c", [
        ("ethan", L("that's honestly the nicest thing a landlord has ever done for me", "说实话，这是房东为我做过最好的事")),
        ("ethan", L("my last landlord in Portland stole my parking spot", "我在波特兰的上一个房东偷了我的停车位")),
    ], "path", th="ethan")
    s.gate("path", ["rel=yes|slow"], "r1", "f1")

    # romance path
    s.chat("r1", [
        ("ethan", L("follow-up question", "追问一个问题")),
        ("ethan", L("in Portland, if a guy gives a girl jewelry, it's a whole thing", "在波特兰，如果男生送女生首饰，那可是件大事", ("it's a whole thing", "whole-thing", "“那可不是小事”。"))),
        ("ethan", L("is a mărțișor a whole thing?", "送 mărțișor 算大事吗？")),
    ], "r_c1", th="ethan")
    s.choice("r_c1", [
        (L("depends who gives it. and how", "要看是谁送的。还有怎么送"), "r_hint", {"tone": "a hint", "set": {"mart_hint": True}}),
        (L("it's a tiny good-luck charm, not a ring. relax", "那就是个小小的幸运符，又不是戒指。放轻松", ("good-luck charm", "charm", "护身符、幸运符。")), "r_relax", {"tone": "reassure"}),
        (L("are you asking for a friend?", "你是替朋友问的吗？", ("asking for a friend", "for-a-friend", "经典玩笑：明明是替自己问。")), "r_friend", {"tone": "playful", "set": {"mart_hint": True}}),
    ], prompt="Is it a whole thing?", th="ethan")
    s.chat("r_hint", [("ethan", L("noted. taking notes. this is a lot of pressure for a piece of string", "记下了。在做笔记了。一根绳子带来的压力也太大了"))], "r_buy", th="ethan")
    s.chat("r_relax", [("ethan", L("ok good. because I may have already bought one", "好，那就好。因为我可能已经买了一个"))], "r_buy", th="ethan")
    s.chat("r_friend", [("ethan", L("I'm asking for me. obviously. I have no friends, only cheese", "我是替自己问的。显然。我没有朋友，只有奶酪"))], "r_buy", th="ethan")
    s.gate("r_buy", ["rel=slow"], "r_snail", "r_heart")
    s.chat("r_snail", [("ethan", L("I found one with a tiny snail. it's very slow. it felt on brand", "我找到一个带小蜗牛的。它很慢。感觉很符合我们的风格", ("on brand", "on-brand", "“很符合人设/风格”。")))], "news", th="ethan")
    s.chat("r_heart", [("ethan", L("I found one with a tiny heart. is that too much? don't answer. I already bought it", "我找到一个带小爱心的。会不会太过了？别回答。我已经买了"))], "news", th="ethan")
    s.chat("news", [
        ("ethan", L("ok. different topic. bigger topic", "好。换个话题。更大的话题")),
        ("ethan", L("my manager needs an answer by March 15. either I extend here till September, or I'm on a plane to Portland on the 20th", "我经理要我在3月15日前给答复。要么我在这儿延长到九月，要么20号飞回波特兰",
                    ("extend", "extend", "延长（合同、签证、停留时间）。"))),
        ("ethan", L("I keep writing the email and deleting it", "我一直在写那封邮件，然后又删掉")),
    ], "r_read", th="ethan")
    s.read("r_read", "What is Ethan really telling you?", [
        ("He wants to know what you want before he decides.", "likely", "He brought the deadline to you — and he's stuck on the email. That's an invitation to weigh in."),
        ("He's already decided and is softening the news.", "possible", "People sometimes warm up to bad news. But then he wouldn't keep deleting the email."),
        ("He just needs help writing the email.", "unlikely", "He's an engineer who writes emails all day. The problem isn't the wording."),
    ], "r_c2", th="ethan", zh="他把截止日期告诉你，又说自己一直写了删、删了写——这是在等你的态度。")
    s.choice("r_c2", [
        (L("ok. I'll say it once, plainly: I want you to stay. and the decision is still yours", "好。我就直说一次：我希望你留下来。但决定仍然是你的",
           ("plainly", "plainly", "直白地、不绕弯子。")), "r_say", {"tone": "say it", "set": {"e4_talk": "say"}}),
        (L("I'll be okay either way. please choose the thing that's right for you", "不管怎样我都会没事的。请你选对你来说正确的那个", ("either way", "either-way", "无论哪种结果。")), "r_space", {"tone": "give space", "set": {"e4_talk": "space"}}),
        (L("not by text. come to Copou tonight. we'll talk in person", "别在短信里说。今晚来 Copou 公园。我们当面谈", ("in person", "in-person", "当面。")), "r_ask", {"tone": "in person", "set": {"e4_talk": "ask"}}),
    ], prompt="March 15", th="ethan")
    s.chat("r_say", [
        ("ethan", L("…", "……")),
        ("ethan", L("ok. I needed someone to say a thing out loud and you said the exact thing", "好。我需要有人把一件事说出来，而你说的正好就是那件事", ("out loud", "out-loud", "说出来。"))),
    ], "maya", th="ethan")
    s.chat("r_space", [
        ("ethan", L("that's very generous. and very you", "你太大度了。也很像你")),
        ("ethan", L("it also doesn't help me at all. but I respect it", "也完全帮不到我。但我尊重")),
    ], "maya", th="ethan")
    s.chat("r_ask", [
        ("ethan", L("7pm. the bench by the big linden tree. I'll be the one with the string on his jacket", "晚上7点。大椴树旁边的长椅。我就是外套上别着绳子的那个")),
    ], "r_park", th="ethan")
    s.wait("r_park", "Copou Park · 7:40 PM", 0, "r_park2", th="ethan")
    s.chat("r_park2", [
        ("ethan", L("thank you for tonight. I said more in forty minutes than in three months of texts", "谢谢你今晚。我在四十分钟里说的话，比三个月短信加起来还多")),
        ("ethan", L("I know what I'm writing now", "我知道该写什么了")),
    ], "maya", th="ethan")

    # friends path
    s.chat("f1", [
        ("ethan", L("ok follow-up. Andreea", "好，追问。Andreea")),
        ("ethan", L("we've been on four dates. is that mărțișor territory?", "我们约会四次了。这算是可以送 mărțișor 的阶段了吗？", ("territory", "territory", "“……的范围/阶段”，口语化的比喻。"))),
    ], "f_c1", th="ethan")
    s.choice("f_c1", [
        (L("ask her what it means in her family. people do it differently", "问问她在她家这意味着什么。每家习惯不一样"), "f_ask", {"tone": "practical"}),
        (L("four dates? that's absolutely mărțișor territory", "四次了？那绝对可以送了"), "f_yes", {"tone": "hype"}),
        (L("give one to your landlady too. she started this", "也给你房东太太送一个。是她起的头"), "f_lady", {"tone": "joke", "set": {"landlady": True}}),
    ], prompt="Andreea", th="ethan")
    s.chat("f_ask", [("ethan", L("good call. asking. this is why you're my cultural consultant", "好主意。去问了。这就是为什么你是我的文化顾问", ("good call", "good-call", "好主意。")))], "f_news", th="ethan")
    s.chat("f_yes", [("ethan", L("ok. buying. one for her and one for my landlady, out of respect", "好。去买。一个给她，一个给房东太太，出于尊重"))], "f_news", th="ethan")
    s.chat("f_lady", [("ethan", L("she's going to think I proposed", "她会以为我求婚了"))], "f_news", th="ethan")
    s.chat("f_news", [
        ("ethan", L("also, bigger thing. my manager needs an answer by March 15: extend here till September, or fly back to Portland on the 20th", "另外，还有件更大的事。我经理要我在3月15日前答复：在这儿延长到九月，或者20号飞回波特兰",
                    ("extend", "extend", "延长停留。"))),
        ("ethan", L("and Andreea said she doesn't do long distance. which is fair. so now it's an Andreea decision too", "Andreea 说她不谈异地恋。这很合理。所以现在这也成了一个关于 Andreea 的决定",
                    ("long distance", "long-distance", "异地（恋）。"))),
    ], "f_c2", th="ethan")
    s.choice("f_c2", [
        (L("make it for you. not for her, not for me. what do you want your September to look like?", "为你自己做决定。不是为她，也不是为我。你希望你的九月是什么样子？"), "f_you", {"tone": "honest", "set": {"ff": "you"}}),
        (L("whatever you pick, I've got your back", "不管你选什么，我都支持你", ("I've got your back", "got-your-back", "我挺你。")), "f_back", {"tone": "support", "set": {"ff": "back"}}),
        (L("do you even like it here? like, Iași, not Andreea", "你到底喜不喜欢这儿？我是说雅西，不是 Andreea"), "f_like", {"tone": "blunt", "set": {"ff": "you"}}),
    ], prompt="Ethan's deadline", th="ethan")
    s.chat("f_you", [("ethan", L("…in September I want to still be buying cheese at the market on Saturdays. huh. that was fast", "……九月的时候，我希望周六还能在市场买奶酪。哈。这答案来得好快"))], "maya", th="ethan")
    s.chat("f_back", [("ethan", L("thank you. I know. that's kind of why I'm telling you first", "谢谢你。我知道。这也是我先告诉你的原因"))], "maya", th="ethan")
    s.chat("f_like", [("ethan", L("honestly? I love it. the tram that sounds like a dying cow. the market. you guys", "说实话？我爱这儿。那辆听起来像垂死奶牛的有轨电车。市场。还有你们"))], "maya", th="ethan")

    # Maya
    s.chat("maya", [
        ("maya", L("ok random but my coworker just asked if I'm \"settled in\"", "好，有点突然，不过我同事刚问我是不是“安顿好了”", ("settled in", "settled-in", "在新地方安顿下来。"))),
        ("maya", L("and I said yes. and I MEANT it?? who am I", "我说是。而且我是认真的？？我是谁")),
    ], "mg", th="maya")
    s.gate("mg", ["promise_visit"], "m_promise", "m_ask")
    s.chat("m_promise", [("maya", L("also. you promised April. I bought a real air mattress. for YOU. this is a big emotional purchase", "还有。你答应了四月来的。我买了一个正经的充气床垫。给你的。这是一笔很有情感分量的消费"))], "m_c", th="maya")
    s.chat("m_ask", [("maya", L("also, random thought: come visit me in April? I'll buy a real air mattress. a REAL one", "还有，突发奇想：四月来看我吧？我买个正经的充气床垫。正经的那种"))], "m_c", th="maya")
    s.choice("m_c", [
        (L("I'm looking at flights right now. like, actually right now", "我现在就在看机票。真的，就是现在"), "m_yes", {"tone": "yes", "set": {"visit": "yes"}}),
        (L("I want to. money's tight until the end of the semester though", "我想去。不过学期结束前手头有点紧", ("money's tight", "money-tight", "手头紧。")), "m_tight", {"tone": "honest", "set": {"visit": "later"}}),
        (L("ask me again after the 15th. March is… a lot right now", "15号以后再问我吧。三月现在……事情太多了"), "m_later", {"tone": "not yet", "set": {"visit": "later"}}),
    ], prompt="Denver in April?", th="maya")
    s.chat("m_yes", [("maya", L("SCREAMING. quietly. I'm at work", "在尖叫。小声地。我在上班"))], "m_mart", th="maya")
    s.chat("m_tight", [("maya", L("totally get it. the air mattress will wait. it's very patient", "完全理解。充气床垫会等你的。它很有耐心"))], "m_mart", th="maya")
    s.chat("m_later", [("maya", L("deal. also \"March is a lot\" sounds like an Ethan thing. I will be asking about this", "成交。另外“三月事情太多”听起来像是 Ethan 的事。我会追问的"))], "m_mart", th="maya")
    s.chat("m_mart", [
        ("maya", L("also mail me a mărțișor. I'll wear it to work and confuse everyone in Colorado", "另外给我寄一个 mărțișor。我要戴去上班，把科罗拉多的所有人都搞糊涂")),
    ], "cg", th="maya")
    s.gate("cg", ["claire_saved"], "cl", "march1")
    s.chat("cl", [
        ("claire", L("Not asking. Just saying: May 15th is still a date. And I have a seating chart.", "我不是在问。只是说一下：5月15日还是那个日子。而且我有座位表了。",
                     ("seating chart", "seating-chart", "婚宴座位安排表。"))),
    ], "cl_c", th="claire")
    s.choice("cl_c", [
        (L("He'll tell you himself. Soon. I promise I'm not his deadline", "他会亲自告诉你的。很快。我保证我不是他的截止日期"), "cl_a", {"tone": "boundary", "set": {"cl4": "boundary"}}),
        (L("Put me at the table near the dessert. Just in case", "把我排在靠近甜点的那桌。以防万一"), "cl_b", {"tone": "joke", "set": {"cl4": "joke"}}),
    ], prompt="Reply to Claire", th="claire")
    s.chat("cl_a", [("claire", L("Fair. I'll pretend I didn't text you. Which I didn't.", "有道理。我就假装没给你发过消息。我本来就没发。", ("Fair", "p.fair", "她又一次接受了你的边界。")))], "march1", th="claire")
    s.chat("cl_b", [("claire", L("Noted. Near the cake, far from our uncle Rick. You're welcome.", "记下了。离蛋糕近，离我们的 Rick 叔叔远。不用谢。", ("You're welcome", "youre-welcome", "抢先说“不用谢”，表示你欠我一个人情。")))], "march1", th="claire")

    s.wait("march1", "Sunday, March 1 · 9:05 AM", 0, "m1g", th="ethan")
    s.gate("m1g", ["rel=yes|slow"], "m1r", "m1f")
    s.chat("m1r", [
        ("ethan", L("are you at the café? I'm outside. I have something for you and I'm going to be extremely normal about it", "你在咖啡馆吗？我在外面。我有东西给你，而且我会表现得非常正常")),
    ], "endg", th="ethan")
    s.chat("m1f", [
        ("ethan", L("update: the landlady got hers and cried. Andreea got hers and laughed. I think both are good?", "最新进展：房东太太收到她的哭了。Andreea 收到她的笑了。我觉得两个都是好事？")),
        ("ethan", L("also I left one in your mailbox. it's a tiny cheese. they didn't have one, so I glued it", "另外我在你信箱里放了一个。是块小奶酪。店里没有，所以我自己粘的")),
    ], "end_cheese", th="ethan")
    s.gate("endg", ["mart_hint", "e4_talk=say|ask", "end_textme-s2-e2=end_admit|end_repair"], "end_bloom", "endg2")
    s.gate("endg2", ["e4_talk=space"], "end_either", "end_pinned")
    s.end("end_bloom", "Early bloom", "He pins it to your coat with shaking hands. On the walk home, the apricot tree on Strada Lăpușneanu has exactly one blossom — two weeks early. Neither of you says anything. You both stop to look.", hidden=True,
          zh="他双手发抖地把它别在你的外套上。回家的路上，拉普什内亚努街上那棵杏树刚好开了一朵花——早了两个星期。你们谁都没说话。你们都停下来看了很久。")
    s.end("end_pinned", "Pinned", "He pins it to your coat, crooked, and refuses to fix it. Fourteen days until the email. For now, spring is a piece of string.",
          zh="他把它歪歪地别在你的外套上，还坚决不肯弄正。离那封邮件还有十四天。此刻，春天就是一根绳子。")
    s.end("end_either", "Either way", "He gives it to you anyway. \"Either way,\" he says, \"you get a snail.\" You laugh. The fifteenth gets closer.",
          zh="他还是把它送给了你。“不管怎样，”他说，“你都能得到一只蜗牛。”你笑了。十五号越来越近。")
    s.end("end_cheese", "A tiny cheese", "It's terrible. It's glued crooked. You wear it every day until the trees bloom.",
          zh="做得糟透了。粘得歪歪扭扭。你天天戴着它，直到树开花。")
    # the heart is not a snail
    s.nodes["end_either"]["text"] = "He gives it to you anyway. \"Either way,\" he says, \"you keep this.\" You laugh. The fifteenth gets closer."
    s.nodes["end_either"]["zh"] = "他还是把它送给了你。“不管怎样，”他说，“这个归你。”你笑了。十五号越来越近。"
    return s.pack()


# ---------------------------------------------------------------- episode 5
def ep5():
    s = Story(**meta(5, "Gate 14", "March 15. One email. Two time zones. Everybody has an opinion.", "Monday, March 15, 7:40 AM", THREADS5))
    s.chat("start", [
        ("ethan", L("good morning. I'm sending the email at 10", "早上好。我十点发那封邮件")),
        ("ethan", L("I was going to call you first but I'm a coward, so you get a text", "我本来打算先给你打电话的，但我是个胆小鬼，所以你只能收到短信", ("I'm a coward", "coward", "自嘲：我很怂。"))),
    ], "path", th="ethan")
    s.gate("path", ["rel=yes|slow"], "rg", "fg")

    # romance: his answer depends on what you told him
    s.gate("rg", ["e4_talk=say|ask"], "r_stay", "r_go")
    s.chat("r_stay", [
        ("ethan", L("I'm extending. till September", "我要延长。到九月")),
        ("ethan", L("and I want to be clear: not because you asked. because when you said it, I felt relieved. that told me everything", "而且我要说清楚：不是因为你开口了。而是你说出来的时候，我松了一口气。这就说明了一切",
                    ("I want to be clear", "be-clear", "郑重说明，避免误会。"))),
    ], "r_c1", th="ethan")
    s.choice("r_c1", [
        (L("Ethan. I'm really happy. like, embarrassingly happy", "Ethan。我真的很开心。开心到有点丢人"), "r_happy", {"tone": "happy"}),
        (L("ok. then let's make one rule: no more deciding big things alone at midnight", "好。那我们定一条规矩：以后不许再半夜一个人做重大决定"), "r_rule", {"tone": "a rule", "set": {"rule": True}}),
        (L("September is soon too, you know", "你知道吗，九月也很快就到了"), "r_sept", {"tone": "honest"}),
    ], prompt="He's staying", th="ethan")
    s.chat("r_happy", [("ethan", L("good. embarrassing is my whole brand", "很好。丢人是我的招牌", ("my whole brand", "on-brand", "“我的整个人设”。")))], "maya", th="ethan")
    s.chat("r_rule", [("ethan", L("deal. new rule. midnight decisions are now a two-person job", "成交。新规矩。半夜的决定从此要两个人一起做"))], "maya", th="ethan")
    s.chat("r_sept", [("ethan", L("I know. we'll figure out September in, like, August", "我知道。九月的事我们，嗯，八月再想吧", ("we'll figure out", "p.figure-it-out", "“到时候再想办法”。")))], "maya", th="ethan")
    s.chat("r_go", [
        ("ethan", L("I'm going back on the 20th", "我20号回去")),
        ("ethan", L("not away from you. I need to find out if I want to live here, or if I just want to live near you. those are different questions, and I owe you the right answer", "不是要离开你。我需要弄清楚，我是想住在这儿，还是只是想住在你附近。这是两个不同的问题，我欠你一个正确的答案",
                    ("I owe you", "owe-you-one", "这里是“我应该给你一个……”。"))),
    ], "r_c2", th="ethan")
    s.choice("r_c2", [
        (L("then let's try it. long distance. video calls at terrible hours. I'm in", "那我们就试试。异地。在糟糕的时间视频。我加入", ("long distance", "long-distance", "异地恋。"), ("I'm in", "im-in", "我加入/我愿意。")), "r_try", {"tone": "try", "set": {"ldr": True}}),
        (L("let's not promise anything. just… don't disappear", "我们什么都别承诺。只是……别消失"), "r_open", {"tone": "open"}),
        (L("that's the most honest thing anyone's ever said to me. it still hurts a little", "这是别人对我说过最诚实的话。还是有点疼"), "r_hurt", {"tone": "honest", "set": {"ldr": True}}),
    ], prompt="He's leaving", th="ethan")
    s.chat("r_try", [("ethan", L("9 AM your time is midnight mine. I'll set an alarm. I'll set four", "你那边早上9点是我这边半夜。我会定闹钟。定四个"))], "maya", th="ethan")
    s.chat("r_open", [("ethan", L("I won't. I promise that one. just that one", "我不会的。这个我能保证。就这一个"))], "maya", th="ethan")
    s.chat("r_hurt", [("ethan", L("I know. it hurts on this side too. that's how I know it's real", "我知道。我这边也疼。所以我知道这是真的"))], "maya", th="ethan")

    # friends: what he decides depends on the question you asked him
    s.gate("fg", ["ff=you"], "f_stay", "f_go")
    s.chat("f_stay", [
        ("ethan", L("staying. till September. maybe longer, if the tram doesn't kill me", "留下来。到九月。如果电车没把我吓死，也许更久")),
        ("ethan", L("you asked what I want my September to look like and I couldn't stop thinking about the market", "你问我希望我的九月是什么样子，我满脑子都是那个市场")),
        ("ethan", L("Andreea and I are figuring it out. slowly. like a snail", "我和 Andreea 正在慢慢磨合。像蜗牛一样慢")),
    ], "f_c", th="ethan")
    s.chat("f_go", [
        ("ethan", L("going back. Portland's home. my dad's not getting younger and I miss rain that doesn't hurt", "回去。波特兰是家。我爸年纪越来越大，而且我想念不会打在脸上疼的雨")),
        ("ethan", L("Andreea and I said goodbye properly. it was sad and very adult", "我和 Andreea 好好告别了。很难过，也很成熟")),
        ("ethan", L("flight's Saturday at 6 AM. Gate 14. you don't have to come. obviously you have to come", "航班是周六早上6点。14号登机口。你不用来。当然你得来")),
    ], "f_c", th="ethan")
    s.choice("f_c", [
        (L("proud of you. seriously", "为你骄傲。说真的", ("proud of you", "proud-of-you", "为你骄傲。")), "f_proud", {"tone": "proud"}),
        (L("does this mean I lose my cheese consultant?", "这是不是说明我失去我的奶酪顾问了？"), "f_joke", {"tone": "joke"}),
    ], prompt="Ethan's decision", th="ethan")
    s.chat("f_proud", [("ethan", L("thank you. you made it easier. by asking the annoying question", "谢谢你。是你让这件事变容易了。靠问那个烦人的问题"))], "maya", th="ethan")
    s.chat("f_joke", [("ethan", L("never. cheese consulting is remote now. I'll invoice you", "永远不会。奶酪咨询现在改远程了。我会给你开发票", ("invoice", "invoice", "开发票、开账单。")))], "maya", th="ethan")

    # Maya
    s.chat("maya", [
        ("maya", L("ok it's 2am here and I can't sleep because it's The Day", "好，我这边凌晨两点，我睡不着，因为今天是“那个日子”")),
        ("maya", L("how are you. and I mean the real answer, not the \"it's whatever\" answer", "你怎么样。我要的是真实的回答，不是“无所谓”那种回答",
                   ("it's whatever", "p.its-whatever", "Maya 不接受这个回答。"))),
    ], "m_c", th="maya")
    s.choice("m_c", [
        (L("happy. scared. both. mostly happy", "开心。害怕。两样都有。主要是开心"), "m_a", {"tone": "honest"}),
        (L("I'm fine. really", "我没事。真的", ("I'm fine", "p.im-fine", "Maya 会信吗？")), "m_b", {"tone": "fine"}),
        (L("can we talk about anything else for ten minutes? how's the air mattress", "我们能聊十分钟别的吗？充气床垫怎么样了"), "m_c2", {"tone": "change the subject"}),
    ], prompt="The real answer", th="maya")
    s.chat("m_a", [("maya", L("ok that's a real answer. I accept it. I'm proud of you", "好，这是个真实的回答。我接受。我为你骄傲"))], "mg", th="maya")
    s.chat("m_b", [
        ("maya", L("you said \"really\". you only say \"really\" when it's not really", "你说了“真的”。你只有在不是真的时候才说“真的”")),
        ("maya", L("I'll allow it. for today", "我允许了。就今天")),
    ], "mg", th="maya")
    s.chat("m_c2", [("maya", L("the air mattress is thriving. it has a name. it's Gerald", "充气床垫过得很好。它有名字了。叫 Gerald", ("thriving", "thriving", "茁壮成长、过得很好（幽默）。")))], "mg", th="maya")
    s.gate("mg", ["visit=yes"], "m_trip", "m_tripq")
    s.chat("m_trip", [("maya", L("also. your flight to Denver is in 26 days. I have a countdown widget. it's a problem", "另外。你飞丹佛的航班还有26天。我装了个倒计时小组件。这是个问题"))], "cg", th="maya")
    s.chat("m_tripq", [("maya", L("also it's after the 15th now. so: April. Denver. yes?", "另外现在已经过了15号了。所以：四月。丹佛。去吗？"))], "m_tc", th="maya")
    s.choice("m_tc", [
        (L("yes. booking it tonight", "去。今晚就订"), "m_tyes", {"tone": "yes", "set": {"visit": "yes"}}),
        (L("June. after exams. promise", "六月。考完试以后。保证"), "m_tjune", {"tone": "later"}),
    ], prompt="Denver?", th="maya")
    s.chat("m_tyes", [("maya", L("GERALD. SHE'S COMING", "GERALD。她要来了"))], "cg", th="maya")
    s.chat("m_tjune", [("maya", L("June. I'm writing it in pen", "六月。我用钢笔写下来了", ("writing it in pen", "in-pen", "用钢笔写——表示说定了，不能改。")))], "cg", th="maya")

    # Claire + Maya
    s.gate("cg", ["claire_saved"], "cq", "endg")
    s.chat("cq", [
        ("maya", L("ok one more thing. Ethan's sister. the scary nurse. can I meet her", "好，还有一件事。Ethan 的姐姐。那个吓人的护士。我能认识一下她吗")),
        ("maya", L("I'm thinking a group chat. for, like, emotional logistics", "我在想建个群。用来，嗯，处理情感后勤", ("logistics", "logistics", "后勤安排；这里是玩笑。"))),
    ], "q_c", th="maya")
    s.choice("q_c", [
        (L("absolutely not. you two would take over the world", "绝对不行。你们俩会统治世界的"), "q_no", {"tone": "no"}),
        (L("…fine. but I'm muting it during class", "……行吧。不过上课的时候我要静音"), "q_yes", {"tone": "yes", "set": {"committee": True}}),
    ], prompt="A group chat?", th="maya")
    s.chat("q_no", [("maya", L("respect. I'll just follow her on everything instead", "尊重。那我就去她所有账号上关注她"))], "endg", th="maya")
    s.chat("q_yes", [
        ("maya", L("MARCH COMMITTEE is in session", "三月委员会，开会了")),
        ("claire", L("Hi Maya. I've heard about the spreadsheet.", "你好 Maya。我听说过那张表格。")),
        ("maya", L("I've heard about the seating chart", "我听说过那张座位表")),
        ("claire", L("This is going to be a problem for everyone.", "这对所有人来说都会是个麻烦。")),
    ], "q_end", th="committee")
    s.chat("q_end", [
        ("maya", L("first order of business: is Narak okay", "第一项议程：Narak 还好吗", ("first order of business", "order-of-business", "会议用语：第一项议程。"))),
        ("claire", L("Second order of business: is Ethan okay. He sounds okay. He sounds like a person who made a decision.", "第二项议程：Ethan 还好吗。他听起来还好。他听起来像一个做了决定的人。")),
    ], "endg", th="committee")

    s.gate("endg", ["committee", "visit=yes", "claire=boundary|honest"], "end_committee", "endg2")
    s.gate("endg2", ["rel=yes|slow", "e4_talk=say|ask"], "end_september", "endg3")
    s.gate("endg3", ["rel=yes|slow", "ldr"], "end_ninezones", "endg4")
    s.gate("endg4", ["rel=yes|slow"], "end_open", "endg5")
    s.gate("endg5", ["ff=you"], "end_saturdays", "end_gate14")
    s.end("end_committee", "The Committee", "By Friday, the MARCH COMMITTEE has 412 messages, a shared calendar called \"Denver → Seattle?\" and a strict rule that nobody tells Ethan what's in it. Spring is officially here. So is everybody.", hidden=True,
          zh="到了周五，“三月委员会”已经有412条消息，一个叫“丹佛 → 西雅图？”的共享日历，还有一条严格规定：谁都不许告诉 Ethan 里面有什么。春天正式来了。所有人也都来了。")
    s.end("end_september", "September", "The email goes out at 10:02. At 10:03 he sends you a photo of the market's cheese stall with one word: \"neighbors.\"",
          zh="邮件在10:02发出。10:03，他给你发来一张市场奶酪摊的照片，只有一个词：“邻居。”")
    s.end("end_ninezones", "Nine time zones", "Saturday, 6 AM, Gate 14. He's wearing the mărțișor. \"I didn't see a tree in bloom yet,\" he says. \"So technically I can't take it off.\"",
          zh="周六早上6点，14号登机口。他戴着那个 mărțișor。“我还没看到开花的树，”他说，“所以严格来说我还不能摘下来。”")
    s.end("end_open", "Don't disappear", "He doesn't. Every morning there's a text from a time zone where it's still yesterday.",
          zh="他没有消失。每天早上，都有一条来自一个还停留在昨天的时区的消息。")
    s.end("end_saturdays", "Saturdays", "Saturday, 10 AM. The market. He's arguing with a cheese seller in very bad Romanian. He's staying. Nothing has changed, and that's the good news.",
          zh="周六上午10点。市场。他正在用很烂的罗马尼亚语跟一个奶酪摊主争论。他留下来了。什么都没变，这就是好消息。")
    s.end("end_gate14", "Gate 14", "Saturday, 6 AM. He hands you a paper bag: his good cheese knife and a note that says \"for emergencies.\" Some friends move away. The good ones just move time zones.",
          zh="周六早上6点。他递给你一个纸袋：里面是他那把好奶酪刀，还有一张字条：“紧急情况用。”有些朋友会搬走。好朋友只是换了个时区。")
    return s.pack()


def packs():
    return [ep4(), ep5()]
