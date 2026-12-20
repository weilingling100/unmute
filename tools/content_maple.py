"""Maple Street · a parallel life: Narak spends a school year as a visiting Mandarin teacher in Denver.
Independent world state. Everyone here is fictional. Season 1 "Fall on Maple" (1–5), Season 2 "Spring on Maple" (6–10).
"""
from story_kit import Story, L

TEXT = {"mail": {"subject": "", "via": "Text"}}
GROUP = {"mail": {"subject": "", "via": "Group text · Maple St Neighbors 🍁"}}

CAST = {
    "carol": {"name": "Carol", "bio": "Your landlady. 67, retired school nurse, says \"oh, for Pete's sake\" and means it lovingly.", "color": "#B56576", "rel": "neighbor", "reg": ["neutral", "casual", "polite"]},
    "jim": {"name": "Jim", "bio": "Carol's husband. Grills year-round. Speaks mostly in Broncos statistics.", "color": "#E07A5F", "rel": "neighbor", "reg": ["neutral", "casual"]},
    "deb": {"name": "Deb", "bio": "Across the street. Runs the neighborhood group text. Knows everything before it happens.", "color": "#6D597A", "rel": "neighbor", "reg": ["neutral", "casual", "polite", "playful"]},
    "jess": {"name": "Jess", "bio": "Teaches Spanish down the hall at Westridge High. Brutally honest, terrible at dating apps, your favorite person in Denver.", "color": "#3D7EA6", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral", "intimate"]},
    "marcus": {"name": "Marcus", "bio": "History teacher and basketball coach. Dad of twins. Deadpan to a fault.", "color": "#2A9D8F", "rel": "colleague", "reg": ["neutral", "casual", "work", "playful"]},
    "lupe": {"name": "Lupe", "bio": "Runs the taqueria on the corner. Never sits down. Remembers every order.", "color": "#E9A03B", "rel": "neighbor", "reg": ["neutral", "casual", "polite"]},
    "sofi": {"name": "Sofi", "bio": "Lupe's daughter. Ten. Wants to learn Chinese \"for reasons.\"", "color": "#F4845F", "rel": "student", "reg": ["casual", "neutral", "playful"]},
    "maya": {"name": "Maya", "bio": "Your best friend. Also lives in Denver now. Has a spreadsheet for everything.", "color": "#E07A5F", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral", "intimate"]},
    "gary": {"name": "Gary", "bio": "Deb's next-door neighbor. Leaf blower enthusiast.", "color": "#7D8491", "rel": "neighbor", "reg": ["neutral", "casual"]},
    "clerk": {"name": "Counter", "bio": "", "color": "#6B7280", "rel": "service", "reg": ["neutral", "polite", "casual", "work"]},
    "dwayne": {"name": "Dwayne", "bio": "Marcus's brother-in-law. Kansas City fan. Lives for this.", "color": "#C1121F", "rel": "acquaintance", "reg": ["casual", "slang", "playful"]},
    "kid": {"name": "Student", "bio": "", "color": "#8D99AE", "rel": "student", "reg": ["casual", "slang", "neutral"]},
}


def world():
    return {"id": "world-maple", "type": "world", "world": "maple", "version": 1, "title": "Maple Street",
            "tagline": "A year in Denver: neighbors, potlucks and small talk.",
            "blurb": "A parallel life: one school year as a visiting teacher in Denver. A basement apartment, a street full of opinions, and more small talk than you knew existed.",
            "colors": ["#C8553D", "#6B3E26"], "order": 2, "ui": "story"}


def meta(n, title, tagline, when, cast_ids):
    season, order = (1, n) if n <= 5 else (2, n - 5)
    return dict(id=f"maple-e{n}", type="episode", world="maple", ui="story", version=1, rev=0, season=season,
                seasonTitle="Fall on Maple" if season == 1 else "Spring on Maple", order=order,
                title=title, tagline=tagline, when=when, cast={k: CAST[k] for k in cast_ids}, rel="neighbor", start="start")


# ---------------------------------------------------------------- 1
def ep1():
    s = Story(**meta(1, "Welcome to the neighborhood", "A basement apartment, a zucchini bread and the question \"How are you?\"", "Saturday, August 16, 2:10 PM", ["carol", "jim", "deb", "jess"]))
    s.scene("start", [L("Denver, August. The sky is enormous and the air is so dry your lips crack on the way from the taxi to the door. 1427 Maple Street: a brick house, a porch swing and a sign that says \"BLESS THIS MESS.\"",
                        "丹佛，八月。天空大得出奇，空气干到你从出租车走到门口的路上嘴唇就裂了。枫树街1427号：一栋砖房、一架门廊秋千，还有一块写着“愿上帝保佑这一团乱”的牌子。")], "c1")
    s.chat("c1", [
        ("carol", L("You made it! Come in, come in. Oh, for Pete's sake, let Jim get that suitcase. Jim!", "你到了！快进来，快进来。哎哟，让 Jim 来拿箱子。Jim！", ("for Pete's sake", "petes-sake", "温和的感叹，老一辈美国人的口头禅。"))),
        ("carol", L("So, how was your flight? How are you doing? You must be wiped out.", "航班怎么样？你还好吗？你一定累坏了吧。", ("wiped out", "wiped-out", "累坏了、筋疲力尽。"))),
    ], "c1c")
    s.choice("c1c", [
        (L("Good, thanks! A little tired. How are you?", "挺好的，谢谢！有点累。您呢？"), "c1a", {"tone": "the American way", "set": {"smalltalk": "easy"}}),
        (L("Honestly? Wiped out. Eleven hours, two airports and one crying baby. But I'm so happy to be here.", "说实话？累坏了。十一个小时、两个机场、一个哭个不停的婴儿。不过来到这儿我真的很开心。"), "c1b", {"tone": "honest", "set": {"smalltalk": "honest"}}),
    ], prompt="\"How are you doing?\"")
    s.chat("c1a", [("carol", L("Oh, good. Well, I'm just tickled you're here. Let me show you the place.", "哦，那就好。我真高兴你来了。我带你看看房子。", ("tickled", "tickled", "老派说法：非常高兴。")))], "tour")
    s.chat("c1b", [("carol", L("Oh, honey. The baby always sits behind you, doesn't it? Come on. I put cookies downstairs.", "哦，亲爱的。那个婴儿总是坐在你后面，对吧？来吧。我在楼下放了饼干。"))], "tour")
    s.scene("tour", [L("The basement apartment has a tiny kitchen, a window at sidewalk level and a framed photo of a dog named Biscuit who, Carol explains, \"passed in 2019 but still lives here spiritually.\"",
                       "地下室公寓有一个小厨房、一扇和人行道齐平的窗户，还有一张镶框的狗狗照片，狗叫 Biscuit。Carol 解释说，它“2019年走了，但精神上还住在这儿”。")], "jim")
    s.chat("jim", [
        ("jim", L("Jim. Nice to meet you. Quick question, and it's important: are you a Broncos fan?", "我是 Jim。很高兴认识你。问个问题，很重要：你是野马队的球迷吗？")),
    ], "c2")
    s.choice("c2", [
        (L("I will be by Sunday. Teach me.", "到周日就是了。教我吧。"), "j_fan", {"tone": "game", "set": {"jim": "fan"}}),
        (L("I have to be honest — I don't know what a Bronco is.", "我得说实话——我不知道野马是什么。"), "j_honest", {"tone": "honest", "set": {"jim": "honest"}}),
        (L("Is that the basketball team?", "是那支篮球队吗？"), "j_wrong", {"tone": "oops", "set": {"jim": "honest"}}),
    ], prompt="Jim's question")
    s.chat("j_fan", [("jim", L("Good answer. Sundays, my porch, 2 PM. I'll explain everything. It'll take about four years.", "好回答。周日下午2点，我家门廊。我会把一切都解释给你听。大概要四年。"))], "deb")
    s.chat("j_honest", [("jim", L("A horse. An angry horse. That's football. We'll work on it.", "一匹马。一匹愤怒的马。那是橄榄球。我们慢慢来。"))], "deb")
    s.chat("j_wrong", [
        ("jim", L("…", "……")),
        ("carol", L("Jim, breathe. She's new.", "Jim，深呼吸。她刚来。")),
    ], "deb")
    s.scene("deb", [L("4:30 PM. A knock. A woman in a sun visor is holding a loaf of zucchini bread like an offering.", "下午4:30。有人敲门。一个戴着遮阳帽的女人捧着一条西葫芦面包，像捧着贡品。")], "deb2")
    s.chat("deb2", [
        ("deb", L("Hiii! I'm Deb, across the street, the yellow house with the flag. I run the neighborhood group text. Welcome to Maple!", "嗨——！我是 Deb，住对面，挂着旗子的那栋黄房子。我管着街坊的群聊。欢迎来到枫树街！")),
        ("deb", L("So what brings you to Denver? Carol said teacher? Where are you from originally? Are you here by yourself?", "那么，你为什么来丹佛呀？Carol 说你是老师？你老家是哪儿的？你一个人来的吗？", ("what brings you to", "what-brings", "“你为什么来……”——比 why are you here 礼貌得多。"), ("originally", "originally", "“原本是哪里人”。"))),
    ], "r1")
    s.read("r1", "Four questions in ten seconds. What's Deb doing?", [
        ("Being friendly — and gathering information for the group text.", "likely", "Both are true. She's welcoming you, and she'll also know your whole story by tonight."),
        ("Interrogating you.", "possible", "It feels like it. But she brought bread."),
        ("She's suspicious of you.", "unlikely", "Suspicious people don't bake."),
    ], "c3", zh="她在表示欢迎——同时也在为群聊收集信息。两样都是真的。")
    s.choice("c3", [
        (L("I'm teaching Chinese at Westridge for a year. I'm from China, I've been living in Romania, and yes — just me. Thank you for the bread!", "我在 Westridge 教一年中文。我是中国人，之前住在罗马尼亚，对——就我一个人。谢谢你的面包！"), "d_all", {"tone": "open book", "set": {"deb": "open"}}),
        (L("I'm a teacher at Westridge! Thank you so much for this. What's the best thing about living on Maple?", "我在 Westridge 当老师！太谢谢你了。住在枫树街最好的是什么？", ("What's the best thing about", "best-thing", "把话题转回对方——小聊的好技巧。")), "d_turn", {"tone": "turn it around", "set": {"deb": "turn"}}),
        (L("Long story! I'll tell you sometime. This smells amazing.", "说来话长！改天告诉你。这个闻起来太香了。", ("Long story", "p.long-story", "暂时不想细说时的万能回答。")), "d_vague", {"tone": "keep it light", "set": {"deb": "vague"}}),
    ], prompt="Reply to Deb")
    s.chat("d_all", [("deb", L("Romania! Oh my gosh. I'm putting that in the group text. Don't worry, only good things.", "罗马尼亚！我的天。我要把这个发到群里。别担心，只说好话。"))], "jess")
    s.chat("d_turn", [("deb", L("Oh, the people, hands down. And the block party. And knowing whose dog is whose. You'll see.", "哦，毫无疑问是人。还有街区派对。还有知道哪条狗是谁家的。你会明白的。", ("hands down", "hands-down", "毫无疑问。")))], "jess")
    s.chat("d_vague", [("deb", L("Ooh, a mystery. I love a mystery. I'll find out!", "哦，一个谜。我喜欢谜。我会查出来的！"))], "jess")
    s.chat("jess", [
        ("jess", L("hiii it's Jess from Westridge!! Principal Okafor gave me your number. I'm your hallway neighbor. Room 114. Spanish", "嗨——我是 Westridge 的 Jess！！Okafor 校长给了我你的号码。我是你走廊上的邻居。114教室。西班牙语"), TEXT),
        ("jess", L("tomorrow I'm taking you to get everything you need. you can't survive here on cookies and zucchini bread. trust me, I've tried", "明天我带你去买你需要的所有东西。在这儿光靠饼干和西葫芦面包可活不下去。相信我，我试过", ("trust me, I've tried", "ive-tried", "自嘲式幽默：我亲自试过（失败了）。")), TEXT),
    ], "c4")
    s.choice("c4", [
        (L("you're a lifesaver. what time?", "你真是救星。几点？", ("you're a lifesaver", "lifesaver", "强烈的感谢。")), "j_yes", {"tone": "yes", "set": {"jess": 1}}),
        (L("how did you know about the zucchini bread", "你怎么知道西葫芦面包的事", ), "j_how", {"tone": "suspicious", "set": {"jess": 1}}),
    ], prompt="Reply to Jess")
    s.chat("j_yes", [("jess", L("10am. wear comfortable shoes. it's going to be emotional", "上午10点。穿舒服的鞋。会很激动人心的"), TEXT)], "endg")
    s.chat("j_how", [("jess", L("Deb already posted it in the group text. with a photo. of you. holding the bread. welcome to Maple 😂", "Deb 已经发到群里了。配了张照片。是你。捧着面包。欢迎来到枫树街 😂"), TEXT)], "endg")
    s.gate("endg", ["deb=turn", "jim=fan"], "end_porch", "endg2")
    s.gate("endg2", ["deb=open"], "end_famous", "end_quiet")
    s.end("end_porch", "Porch season", "By 8 PM you're on the porch swing with Carol, Jim is explaining a fourth down with salt shakers, and Deb is waving from across the street. You've been here six hours. It feels like longer, in the good way.", hidden=True,
          zh="晚上8点，你和 Carol 坐在门廊秋千上，Jim 正在用盐瓶解释第四档进攻，Deb 在街对面挥手。你才来了六个小时，却感觉待了更久——是好的那种感觉。")
    s.end("end_famous", "Locally famous", "By morning, the Maple Street group text knows your name, your job, your flight and that you liked the bread. You have never been this famous.",
          zh="到第二天早上，枫树街的群聊已经知道你的名字、工作、航班，还有你喜欢那条面包。你从没这么出名过。")
    s.end("end_quiet", "First night", "The window is at sidewalk level, so all night you see feet: dog walkers, joggers, a kid on a scooter. It's oddly comforting. Somebody's always out there.",
          zh="窗户和人行道齐平，所以整晚你都能看到一双双脚：遛狗的、跑步的、一个骑滑板车的孩子。这莫名让人安心。外面总有人在。")
    return s.pack()


# ---------------------------------------------------------------- 2
def ep2():
    s = Story(**meta(2, "Paper or plastic", "A supermarket, a warehouse store and a cashier who wants to know about your weekend.", "Sunday, August 17, 10:05 AM", ["jess", "clerk"]))
    s.scene("start", [L("King Soopers, 10:05 AM. The cereal aisle is longer than your street in Iași. There are forty-one kinds of peanut butter. Jess is filming your face.", "King Soopers 超市，上午10:05。麦片货架比你在雅西住的那条街还长。有四十一种花生酱。Jess 在拍你的表情。")], "j1")
    s.chat("j1", [
        ("jess", L("Okay, rules of American grocery shopping. One: everything is on sale, nothing is cheap. Two: never shop hungry. Three: the cashier is going to talk to you.", "好，美国超市购物规则。第一：什么都在打折，没有东西便宜。第二：千万别饿着肚子来。第三：收银员会跟你聊天。")),
        ("jess", L("Like, actually talk. About your day. Just roll with it.", "我是说，真的聊。聊你的一天。顺着聊就行。", ("roll with it", "roll-with", "顺其自然、跟着节奏走。"))),
    ], "check")
    s.chat("check", [
        ("clerk", L("Hi there! Did you find everything okay?", "你好！东西都找到了吗？", ("Did you find everything okay?", "find-everything", "收银员的标准开场——不是真要你汇报。"))),
    ], "c1")
    s.choice("c1", [
        (L("I did, thanks!", "找到了，谢谢！"), "k_a", {"tone": "short & sweet", "set": {"cashier": "short"}}),
        (L("Mostly! I couldn't find soy sauce. Or, I found eleven, and I couldn't choose.", "基本上找到了！我没找到酱油。或者说，我找到了十一种，选不出来。"), "k_b", {"tone": "chatty", "set": {"cashier": "chatty"}}),
    ], prompt="Small talk at the register")
    s.chat("k_a", [("clerk", L("Awesome. Any fun plans today?", "太好了。今天有什么好玩的安排吗？"))], "c2")
    s.chat("k_b", [("clerk", L("Ha! Aisle nine is a lot. Get the one with the red cap. My mom swears by it. Any fun plans today?", "哈！九号货架确实挺多的。买红盖子那种。我妈说那种最好。今天有什么好玩的安排吗？", ("swears by it", "swear-by", "非常信赖、强烈推荐。")))], "c2")
    s.choice("c2", [
        (L("Just getting settled in. I just moved here!", "就是安顿下来。我刚搬来！"), "k_moved", {"tone": "share"}),
        (L("This is the fun plan, honestly.", "说实话，这就是我好玩的安排。"), "k_fun", {"tone": "joke"}),
    ], prompt="\"Any fun plans today?\"")
    s.chat("k_moved", [("clerk", L("No way, welcome! Paper or plastic? — Also, do you have a King Soopers card? You'll save like six bucks.", "不会吧，欢迎！要纸袋还是塑料袋？——另外，你有 King Soopers 会员卡吗？能省大概六块钱。", ("bucks", "bucks", "美元的口语说法。")))], "c3")
    s.chat("k_fun", [("clerk", L("Honestly, same. Paper or plastic? Do you have our card? You'll save like six bucks.", "说实话，我也是。要纸袋还是塑料袋？有我们的会员卡吗？能省大概六块钱。"))], "c3")
    s.choice("c3", [
        (L("Paper, please. And I'd love the card.", "纸袋，谢谢。我想办张卡。"), "k_card", {"tone": "yes"}),
        (L("I brought my own bag, actually.", "其实我自带了购物袋。"), "k_bag", {"tone": "eco", "set": {"bag": True}}),
    ], prompt="Paper or plastic?")
    s.scene("k_card", [L("The card takes four minutes and your phone number. The receipt is the length of your arm and says YOU SAVED $6.12 in capital letters, like a compliment.", "办卡花了四分钟，还要了你的电话号码。小票有你手臂那么长，上面用大写字母写着“您节省了6.12美元”，像是在夸你。")], "costco")
    s.scene("k_bag", [L("The cashier looks at your canvas bag with something like respect. \"Look at you,\" she says. Jess whispers, \"That's a compliment. I think.\"", "收银员带着某种敬意看着你的帆布袋。“瞧你，”她说。Jess 小声说：“这是夸你。我觉得是。”", ("Look at you", "look-at-you", "“瞧你（多厉害）”——夸奖，带点调侃。"))], "costco")
    s.scene("costco", [L("Then Costco. The ceilings are three stories high. The ketchup comes in a size meant for a restaurant, or a small war. There are free samples on every corner.", "然后是 Costco。天花板有三层楼高。番茄酱的分量是给餐馆用的，或者给一场小型战争。每个角落都有免费试吃。")], "j2")
    s.chat("j2", [
        ("jess", L("Okay, I need a favor. I have a date tonight. App date. His name is Brandon and his profile says \"looking for my partner in crime.\"", "好，我需要你帮个忙。我今晚有个约会。App 上认识的。他叫 Brandon，他的简介写着“寻找我的犯罪搭档”。", ("partner in crime", "partner-crime", "“犯罪搭档”——指一起玩的好伙伴，交友软件上的老套说法。"))),
        ("jess", L("Can you text me at 8:15? If I say \"ugh, my cat\" it means come rescue me. If I say \"all good!\" it means all good.", "你能在8点15分给我发消息吗？如果我回“唉，我的猫”，就是来救我。如果我说“一切都好！”就是一切都好。")),
    ], "c4")
    s.choice("c4", [
        (L("Deal. Do you even have a cat?", "成交。你真的有猫吗？"), "jd_a", {"tone": "deal", "set": {"jess": 2}}),
        (L("I'm in. I'll send a very convincing emergency.", "我加入。我会发一个非常逼真的紧急情况。"), "jd_b", {"tone": "all in", "set": {"jess": 2}}),
        (L("Or… just tell him if you're not feeling it?", "或者……如果你没感觉，就直接告诉他？", ("not feeling it", "not-feeling", "没感觉、不来电。")), "jd_c", {"tone": "honest", "set": {"jess": 1, "direct": True}}),
    ], prompt="The rescue text")
    s.chat("jd_a", [("jess", L("No. That's what makes it a perfect code.", "没有。所以这才是完美的暗号。"))], "wait")
    s.chat("jd_b", [("jess", L("Not too convincing. Last time my friend said my apartment flooded and he offered to come help. It was a whole thing.", "别太逼真。上次我朋友说我家淹水了，他还说要来帮忙。闹得一发不可收拾。", ("It was a whole thing", "whole-thing", "“那可闹大了”。")))], "wait")
    s.chat("jd_c", [("jess", L("Wow. Okay. Healthy. Disgusting. …You're right, but I'm still doing the code.", "哇。好吧。健康。恶心。……你说得对，但我还是要用暗号。"))], "wait")
    s.wait("wait", "8:15 PM", 0, "date")
    s.chat("date", [
        ("me", L("hey!! how's it going?", "嘿！！怎么样？"), TEXT),
        ("jess", L("ugh, my cat", "唉，我的猫"), TEXT),
        ("jess", L("wait no. all good! actually all good?? he's funny. he brought up his mom only once", "等等，不对。一切都好！真的一切都好？？他挺有意思的。他只提了一次他妈妈"), TEXT),
    ], "c5")
    s.choice("c5", [
        (L("look at you!! have fun. text me when you get home", "瞧你！！玩得开心。到家给我发个消息", ("text me when you get home", "p.text-me-when", "朋友之间的关心。")), "e_a", {"tone": "support", "set": {"jess": 3}}),
        (L("\"only once\" is a high bar. proud of you", "“只提了一次”，标准真高啊。为你骄傲", ("a high bar", "high-bar", "很高的标准——这里是反话。")), "e_b", {"tone": "tease", "set": {"jess": 3}}),
    ], prompt="Reply to Jess")
    s.chat("e_a", [("jess", L("I will, mom 🙄❤️", "知道了，妈 🙄❤️"), TEXT)], "endg")
    s.chat("e_b", [("jess", L("the bar is on the floor and I am thriving", "标准低到地板了，而我活得很好", ("the bar is on the floor", "bar-floor", "“标准低到地上”——自嘲。")), TEXT)], "endg")
    s.gate("endg", ["bag", "direct"], "end_respect", "endg2")
    s.gate("endg2", ["cashier=chatty"], "end_redcap", "end_bulk")
    s.end("end_respect", "Look at you", "Two compliments in one day: the cashier liked your bag and Jess said you're \"annoyingly healthy.\" You decide both count.", hidden=True,
          zh="一天两次被夸：收银员喜欢你的袋子，Jess 说你“健康得让人讨厌”。你决定两个都算数。")
    s.end("end_redcap", "The red cap", "The soy sauce with the red cap is, in fact, the best one. The cashier's mom was right. You now trust a stranger's mom more than the internet.",
          zh="红盖子的酱油确实是最好的。收银员的妈妈说得对。你现在信任一个陌生人的妈妈，胜过信任网络。")
    s.end("end_bulk", "Bulk", "You own forty-eight rolls of toilet paper and a ketchup the size of a toddler. You live alone. America has happened to you.",
          zh="你拥有了四十八卷卫生纸和一瓶有幼儿那么大的番茄酱。你一个人住。你被美国“改造”了。")
    return s.pack()


# ---------------------------------------------------------------- 3
def ep3():
    s = Story(**meta(3, "Block party", "A potluck, forty names and \"we should totally hang out sometime.\"", "Saturday, September 20, 4:00 PM", ["deb", "lupe", "sofi", "gary", "carol", "jim"]))
    s.chat("start", [
        ("deb", L("REMINDER: Maple Street Block Party is TODAY at 4!! 🎉 Potluck style, so bring a dish to share. Gary, please no leaf blower until 6. You know why.", "提醒：枫树街街区派对今天4点开始！！🎉 百家宴形式，请带一道菜来分享。Gary，6点前请不要用吹叶机。你知道为什么。",
                  ("Potluck style", "potluck", "每人带一道菜的聚餐。"), ("a dish to share", "dish-share", "一道分享的菜。")), GROUP),
        ("gary", L("👍", "👍"), GROUP),
    ], "c1")
    s.choice("c1", [
        (L("Make dumplings. Sixty of them. You're a professional.", "包饺子。六十个。你是专业的。"), "dish_dump", {"tone": "go big", "set": {"dish": "dumplings"}}),
        (L("Bring a store-bought fruit tray, like a true American.", "带一盘超市买的水果拼盘，像个真正的美国人一样。"), "dish_fruit", {"tone": "easy", "set": {"dish": "fruit"}}),
    ], prompt="What do you bring?")
    s.scene("dish_dump", [L("The dumplings are gone in eleven minutes. A man you've never met asks if you do catering. Deb takes a photo for the group text.", "饺子十一分钟就被抢光了。一个你从没见过的男人问你接不接外卖订单。Deb 拍了张照片发到群里。")], "party")
    s.scene("dish_fruit", [L("Your fruit tray sits between three other fruit trays. Nobody touches the honeydew. Nobody ever touches the honeydew. It's a national tradition.", "你的水果拼盘夹在另外三盘水果拼盘中间。没人碰哈密瓜。从来没人碰哈密瓜。这是全国性传统。")], "party")
    s.scene("party", [L("The street is closed with orange cones. Kids on bikes, a bounce house, Jim at the grill wearing an apron that says KISS THE COOK (DON'T). You've been introduced to roughly forty people.", "街道用橙色锥桶封了起来。骑自行车的孩子、一个充气城堡，Jim 在烤架前，围裙上写着“亲吻厨师（别）”。你大概被介绍给了四十个人。")], "names")
    s.chat("names", [
        ("deb", L("Narak, you remember Tom and Patti, right? From the blue house?", "Narak，你记得 Tom 和 Patti 吧？蓝房子的那家？")),
    ], "c2")
    s.choice("c2", [
        (L("\"Of course! Remind me — which one of you does the Halloween decorations?\"", "“当然！提醒我一下——你们俩谁负责万圣节装饰？”", ("Remind me", "remind-me", "不记得细节时的体面说法。")), "n_save", {"tone": "smooth save", "set": {"names": "save"}}),
        (L("\"I'm so sorry — I've met forty people today. Tell me your names one more time?\"", "“真抱歉——我今天见了四十个人。能再告诉我一次你们的名字吗？”"), "n_honest", {"tone": "honest", "set": {"names": "honest"}}),
        (L("\"Tom! Patti! Great to see you again!\" (You have no idea.)", "“Tom！Patti！又见到你们太好了！”（你完全没印象。）"), "n_fake", {"tone": "fake it", "set": {"names": "fake"}}),
    ], prompt="You don't remember them")
    s.chat("n_save", [("deb", L("Patti! Two hundred inflatables. You can see it from space.", "Patti！两百个充气装饰。从太空都能看到。"))], "lupe")
    s.chat("n_honest", [("deb", L("Oh, totally fair. Nobody remembers anybody's name the first time. That's what name tags are for, which I forgot. Again.", "哦，完全可以理解。没人第一次就记得别人的名字。所以才要有名牌，而我又忘了带。又一次。"))], "lupe")
    s.chat("n_fake", [("deb", L("…Those are the Hendersons, hon. Tom and Patti are over there. It's okay. Happens to everybody.", "……亲爱的，这两位是 Henderson 夫妇。Tom 和 Patti 在那边。没关系。谁都会这样。"))], "lupe")
    s.chat("lupe", [
        ("lupe", L("You're the Chinese teacher, right? I'm Lupe, I have the taqueria on the corner. This is Sofi. Sofi, say hi.", "你是那个中文老师吧？我是 Lupe，街角那家墨西哥卷饼店是我的。这是 Sofi。Sofi，打个招呼。")),
        ("sofi", L("Hi. Can you teach me Chinese? For reasons.", "嗨。你能教我中文吗？出于某些原因。")),
        ("lupe", L("She won't tell me the reasons. It's a whole secret.", "她不肯告诉我是什么原因。神神秘秘的。")),
    ], "c3")
    s.choice("c3", [
        (L("\"What if we try one lesson? Saturday mornings at the taqueria, if your mom says it's okay.\"", "“我们先试一节课怎么样？周六上午在卷饼店，前提是你妈妈同意。”"), "s_yes", {"tone": "yes, one lesson", "set": {"sofi": "yes"}}),
        (L("\"I'd love to. Can I ask what the reasons are? A secret agent thing?\"", "“我很乐意。我能问问是什么原因吗？特工任务之类的？”"), "s_ask", {"tone": "curious", "set": {"sofi": "ask"}}),
        (L("\"Let me get settled first and we'll figure something out.\"", "“等我安顿下来，我们再想办法。”", ("we'll figure something out", "p.figure-it-out", "暂时不承诺，但留了门。")), "s_later", {"tone": "later", "set": {"sofi": "later"}}),
    ], prompt="Sofi wants to learn Chinese")
    s.chat("s_yes", [
        ("sofi", L("YES. Okay. Saturday. I'll bring a notebook. And snacks. Mom's snacks.", "耶。好。周六。我会带笔记本。还有零食。我妈做的零食。")),
        ("lupe", L("Then the tacos are on the house. Every Saturday. Don't argue with me.", "那卷饼店里请。每个周六。别跟我争。", ("on the house", "on-the-house", "店家请客。"))),
    ], "invite")
    s.chat("s_ask", [
        ("sofi", L("(whispering) There's a new girl in my class. She's from Chengdu. She doesn't talk to anybody. I want to say hi in her language.", "（小声）我们班来了个新同学。她是成都来的。她不跟任何人说话。我想用她的语言跟她打招呼。")),
        ("lupe", L("…Mija. You didn't tell me that.", "……宝贝。你没告诉过我这个。")),
    ], "s_ask2")
    s.choice("s_ask2", [
        (L("\"That's the best reason I've ever heard. Saturday. First lesson: 你好.\"", "“这是我听过最好的理由。周六。第一课：你好。”"), "invite", {"tone": "yes", "set": {"sofi": "yes", "chengdu": True}}),
        (L("\"Let's start right now. Repeat after me: nǐ hǎo.\"", "“我们现在就开始。跟我念：nǐ hǎo。”"), "invite", {"tone": "right now", "set": {"sofi": "yes", "chengdu": True}}),
    ], prompt="Sofi's reason")
    s.chat("s_later", [("sofi", L("Okay. But \"later\" means later, not \"never,\" right? My mom says later and it means never.", "好吧。但是“以后”是真的以后，不是“永远不”，对吧？我妈说以后，意思就是永远不。"))], "invite")
    s.chat("invite", [
        ("deb", L("Okay, it was SO great meeting you guys! We should totally get together sometime!", "好啦，认识你们真是太好了！我们一定找时间聚聚！")),
    ], "r1")
    s.read("r1", "\"We should totally get together sometime!\" Does Deb mean it?", [
        ("It's a friendly goodbye, not a real plan — unless someone names a day.", "likely", "In American English, \"we should hang out sometime\" is often just a warm way to end a conversation. A real plan has a date."),
        ("She's inviting you to a specific event.", "unlikely", "No day, no time, no place."),
        ("She means it and will text you tomorrow.", "possible", "This is Deb. She might."),
    ], "c4", zh="“我们找时间聚聚吧”常常只是热情的告别语。真正的邀请会有具体的时间。")
    s.choice("c4", [
        (L("\"I'd love that! How about coffee next Saturday after my lesson with Sofi?\"", "“好啊！下周六我给 Sofi 上完课以后一起喝咖啡怎么样？”", ("How about", "how-about", "提出具体建议。")), "i_real", {"tone": "make it real", "set": {"deb_plan": True}}),
        (L("\"Totally! Thanks for organizing all this.\"", "“一定！谢谢你组织这一切。”"), "i_polite", {"tone": "polite"}),
    ], prompt="Reply to Deb")
    s.chat("i_real", [("deb", L("Oh! A real plan! Nobody ever makes it a real plan. Yes! Saturday!", "哦！一个真的计划！从来没人把它变成真的计划。好！周六！"))], "gary")
    s.chat("i_polite", [("deb", L("Of course, hon! It's my favorite day of the year. Don't tell Christmas.", "当然啦，亲爱的！这是我一年里最喜欢的一天。别告诉圣诞节。"))], "gary")
    s.scene("gary", [L("6:00 PM exactly. Somewhere, a leaf blower starts. Everyone laughs. Deb puts her face in her hands.", "下午6点整。某个地方，一台吹叶机响了起来。所有人都笑了。Deb 捂住了脸。")], "endg")
    s.gate("endg", ["deb_plan", "sofi=yes", "chengdu"], "end_nihao", "endg2")
    s.gate("endg2", ["dish=dumplings"], "end_dumpling", "end_honeydew")
    s.end("end_nihao", "你好", "On Monday, Sofi sends Lupe's phone a video: two girls at a school lunch table, one saying \"nǐ hǎo\" very badly, the other laughing so hard she drops her milk. Lupe forwards it to you with nine crying emojis.", hidden=True,
          zh="周一，Sofi 用 Lupe 的手机发来一段视频：学校午餐桌旁的两个女孩，一个很蹩脚地说着“你好”，另一个笑得把牛奶都打翻了。Lupe 转发给你，配了九个哭泣的表情。")
    s.end("end_dumpling", "Catering inquiries", "You now have three dumpling orders for Thanksgiving, which, you learn, is not a holiday that traditionally includes dumplings. It does now.",
          zh="你现在接到了三份感恩节的饺子订单。你后来才知道，感恩节传统上并不吃饺子。现在吃了。")
    s.end("end_honeydew", "Honeydew", "You take your fruit tray home. The honeydew is untouched. It will outlive you.",
          zh="你把水果拼盘带回了家。哈密瓜一块都没被动过。它会比你活得还久。")
    return s.pack()


# ---------------------------------------------------------------- 4
def ep4():
    s = Story(**meta(4, "Friendsgiving", "A turkey, a guest list and one person who wants to talk about politics.", "Saturday, November 22, 5:30 PM", ["jess", "maya", "marcus"]))
    s.chat("start", [
        ("jess", L("FRIENDSGIVING. my place. 5:30. it's like Thanksgiving but with friends instead of family, so nobody fights about the election", "朋友感恩节。我家。5点半。就像感恩节，但是跟朋友而不是跟家人，所以没人会为选举吵架", ("FRIENDSGIVING", "friendsgiving", "朋友之间过的感恩节聚餐。")), TEXT),
        ("jess", L("bring someone if you want! the more the merrier", "想带人就带！人越多越热闹", ("the more the merrier", "more-merrier", "人越多越热闹。")), TEXT),
    ], "c1")
    s.choice("c1", [
        (L("can I bring my friend Maya? she just moved here too", "我能带我朋友 Maya 吗？她也刚搬过来"), "b_maya", {"tone": "bring Maya", "set": {"maya": True}}),
        (L("just me! what should I bring?", "就我一个！我该带什么？", ("what should I bring?", "what-bring", "受邀时的礼貌问题。")), "b_solo", {"tone": "solo"}),
    ], prompt="Reply to Jess")
    s.chat("b_maya", [("jess", L("YES. a fellow transplant. bring wine and an appetite", "好啊。又一个外来户。带酒和好胃口来", ("transplant", "transplant", "从外地搬来的人（美国口语）。")), TEXT)], "door")
    s.chat("b_solo", [("jess", L("yourself and an appetite. ok and maybe rolls. store-bought is fine. store-bought is GREAT", "你自己和好胃口。好吧，也许再带点面包卷。买现成的就行。现成的最好了", ("store-bought", "store-bought", "店里买的、现成的。")), TEXT)], "door")
    s.scene("door", [L("Jess's apartment: eleven people, three folding chairs, one turkey that took nine hours and a dog wearing a pilgrim hat against his will.", "Jess 的公寓：十一个人，三把折叠椅，一只烤了九个小时的火鸡，还有一条被迫戴着清教徒帽子的狗。")], "dg")
    s.gate("dg", ["maya"], "m1", "marcus")
    s.chat("m1", [
        ("maya", L("(whispering) ok I've been here four minutes and I already love her. she gave me an apron. I didn't ask for an apron", "（小声）好，我到这儿才四分钟，我已经爱上她了。她给了我一条围裙。我没要围裙")),
    ], "marcus")
    s.chat("marcus", [
        ("marcus", L("Hey, Narak. Jess put me on gravy duty. I've never made gravy. I'm just stirring with confidence.", "嘿，Narak。Jess 安排我负责肉汁。我从没做过肉汁。我只是自信地搅着。", ("with confidence", "with-confidence", "自信地（其实不知道在做什么）。"))),
    ], "uncle")
    s.scene("uncle", [L("Dinner. Halfway through the stuffing, Jess's friend Kyle leans back and says, \"So, what does everyone think about the election?\" Eleven forks freeze.", "晚饭。馅料吃到一半，Jess 的朋友 Kyle 往后一靠，说：“那么，大家怎么看这次选举？”十一把叉子同时停住了。")], "c2")
    s.choice("c2", [
        (L("\"Kyle, I've been in America three months. Can someone first explain what stuffing is? Is it bread? Why is it wet?\"", "“Kyle，我才来美国三个月。能不能先有人给我解释一下馅料是什么？是面包吗？为什么是湿的？”"), "p_redirect", {"tone": "redirect with a joke", "set": {"redirect": True}}),
        (L("\"Let's keep tonight about the food. Who made this mac and cheese? I need the recipe.\"", "“今晚我们就聊吃的吧。这个芝士通心粉是谁做的？我需要食谱。”", ("keep tonight about", "keep-about", "礼貌地把话题框定在某个范围。")), "p_steer", {"tone": "steer", "set": {"redirect": True}}),
        (L("(say nothing and eat a very large bite of turkey)", "（什么都不说，吃一大口火鸡）"), "p_eat", {"tone": "stay out of it"}),
    ], prompt="The election question")
    s.chat("p_redirect", [
        ("marcus", L("It's bread that's been through something. Like all of us.", "那是经历过一些事的面包。就像我们所有人一样。")),
        ("jess", L("(mouthing) thank you", "（用口型）谢谢你")),
    ], "grat")
    s.chat("p_steer", [
        ("jess", L("Me! It's my grandma's. Kyle, you're on dishes.", "我做的！是我奶奶的配方。Kyle，你负责洗碗。")),
    ], "grat")
    s.scene("p_eat", [L("Marcus says, \"Pie?\" so loudly the dog barks. Everyone says \"pie!\" at once. The crisis passes.", "Marcus 大声说“派？”，声音大到狗都叫了。所有人同时说“派！”危机过去了。")], "grat")
    s.chat("grat", [
        ("jess", L("Okay, tradition time. We go around the table and everyone says one thing they're thankful for. No skipping. Narak, you're last. No pressure.", "好，传统时间到了。我们绕着桌子轮流说一件自己感恩的事。不许跳过。Narak，你最后一个。没压力。", ("No pressure", "p.no-pressure", "其实很有压力。"))),
    ], "c3")
    s.choice("c3", [
        (L("\"I'm thankful for a street full of strangers who keep feeding me. And for Jess, who explained stuffing. Badly.\"", "“我感谢一整条街不停喂我吃东西的陌生人。还有 Jess，她给我解释了馅料。解释得很烂。”"), "g_funny", {"tone": "funny & warm", "set": {"thanks": "funny"}}),
        (L("\"I'm thankful that I'm not lonely here. I was sure I would be.\"", "“我感恩自己在这里不孤单。我本来很确定我会孤单的。”"), "g_true", {"tone": "honest", "set": {"thanks": "true"}}),
        (L("\"I'm thankful for gravy that was made with confidence.\"", "“我感恩那份被自信地做出来的肉汁。”"), "g_marcus", {"tone": "a joke for Marcus", "set": {"thanks": "marcus"}}),
    ], prompt="What are you thankful for?")
    s.scene("g_funny", [L("Everyone laughs. Jess throws a roll at you. It's a store-bought roll. It's great.", "所有人都笑了。Jess 朝你扔了一个面包卷。是店里买的面包卷。很好吃。")], "endg")
    s.scene("g_true", [L("It goes quiet for a second — the good kind of quiet. Then Jess says, \"Okay, who's cutting onions,\" and everyone pretends their eyes are fine.", "安静了一秒钟——好的那种安静。然后 Jess 说：“好了，谁在切洋葱”，所有人都假装眼睛没事。", ("who's cutting onions", "cutting-onions", "“谁在切洋葱”——被感动时的玩笑。"))], "endg")
    s.chat("g_marcus", [("marcus", L("Finally. Recognition.", "终于。有人认可我了。"))], "endg")
    s.gate("endg", ["maya", "thanks=true", "redirect"], "end_table", "endg2")
    s.gate("endg2", ["redirect"], "end_pie", "end_dishes")
    s.end("end_table", "A bigger table", "At 11 PM, Maya and Jess are on the floor making a group chat called \"FRIENDSGIVING FOREVER 🦃\". Marcus is asleep in a chair with the dog. You count: eleven people who know your name. In November. In a city you didn't know in July.", hidden=True,
          zh="晚上11点，Maya 和 Jess 坐在地板上建了个群，叫“永远的朋友感恩节 🦃”。Marcus 和狗一起在椅子上睡着了。你数了数：十一个人知道你的名字。在十一月。在一座七月时你还完全不认识的城市里。")
    s.end("end_pie", "Saved by pie", "Nobody talks about the election. Everybody talks about pie. Jess says you have \"elite redirect energy.\" You'll take it.",
          zh="没人聊选举。所有人都在聊派。Jess 说你有“顶级转移话题的能力”。你收下了这个夸奖。")
    s.end("end_dishes", "Kyle's on dishes", "Kyle washes every dish in silence. Later, he asks you, very sincerely, what stuffing is called in Chinese. You make something up.",
          zh="Kyle 默默洗完了所有的碗。后来他非常认真地问你，馅料用中文怎么说。你随便编了一个。")
    return s.pack()


# ---------------------------------------------------------------- 5
def ep5():
    s = Story(**meta(5, "Snow day", "Eighteen inches overnight. No school. Everyone on the street needs something.", "Wednesday, December 10, 5:48 AM", ["deb", "carol", "jim", "lupe", "sofi", "marcus", "gary"]))
    s.chat("start", [
        ("marcus", L("SNOW DAY. District just called it. Go back to sleep. I'm not. The twins are already outside in pajamas.", "下雪停课。学区刚宣布。回去睡吧。我是没法睡了。双胞胎已经穿着睡衣跑出去了。", ("called it", "call-it", "宣布（停课、比赛结束等）。")), TEXT),
    ], "deb")
    s.chat("deb", [
        ("deb", L("Good morning Maple! ❄️ 18 inches!! Please check on your neighbors, esp. anyone elderly. Lupe's block lost power. I have a generator and a LOT of chili.", "早上好枫树街！❄️ 18英寸！！请大家关照一下邻居，尤其是老人。Lupe 那片停电了。我有发电机，还有很多很多辣肉酱。",
                  ("check on", "check-on", "去看看某人是否安好。"), ("esp.", "esp", "especially 的缩写。")), GROUP),
        ("gary", L("Can someone help me get my car out? It's a snowbank now. Asking for me.", "有人能帮我把车弄出来吗？它现在是个雪堆了。替我自己问的。"), GROUP),
    ], "c1")
    s.choice("c1", [
        (L("Shovel Carol and Jim's driveway before Jim tries to do it himself.", "在 Jim 想自己动手之前，先把 Carol 和 Jim 家的车道铲了。"), "sh_jim", {"tone": "landlords first", "set": {"helped": "jim"}}),
        (L("Walk to the taqueria and check on Lupe and Sofi.", "走到卷饼店去看看 Lupe 和 Sofi。"), "sh_lupe", {"tone": "check on Lupe", "set": {"helped": "lupe"}}),
        (L("Help Gary dig out his car. Somebody has to.", "帮 Gary 把车挖出来。总得有人帮。"), "sh_gary", {"tone": "help Gary", "set": {"helped": "gary"}}),
    ], prompt="Eighteen inches")
    s.scene("sh_jim", [L("You're halfway down the driveway when Jim appears in a bathrobe and boots, holding a second shovel. \"Carol said I'm not allowed,\" he says. \"I'm supervising.\" He shovels anyway.", "你铲到车道一半时，Jim 穿着浴袍和靴子出现了，手里还拿着第二把铲子。“Carol 说我不许铲，”他说，“我是来监督的。”结果他还是铲了。")], "sh_jim2")
    s.chat("sh_jim2", [
        ("carol", L("JAMES. Inside. Now. — Narak, honey, thank you. Come in for coffee before you freeze solid.", "JAMES。进屋。马上。——Narak，亲爱的，谢谢你。快进来喝杯咖啡，别冻成冰棍了。", ("freeze solid", "freeze-solid", "冻僵、冻透。"))),
    ], "mid")
    s.scene("sh_lupe", [L("The taqueria is dark and cold. Lupe is wrapping tamales in foil by candlelight, because, she says, \"the food doesn't know there's no power.\" Sofi is wearing three hats.", "卷饼店里又黑又冷。Lupe 在烛光下用锡纸包着玉米粽，她说，因为“食物不知道停电了”。Sofi 戴着三顶帽子。")], "sh_lupe2")
    s.chat("sh_lupe2", [
        ("sofi", L("Teacher! Teach me how to say \"snow day.\" It's an emergency.", "老师！教我“雪天停课”怎么说。紧急情况。")),
        ("lupe", L("Can you take these tamales to Deb's? Her generator, my tamales. That's how this street works.", "你能把这些玉米粽送到 Deb 家吗？她出发电机，我出玉米粽。这条街就是这么运转的。")),
    ], "mid")
    s.scene("sh_gary", [L("Gary's car takes forty-five minutes. He talks the whole time about leaf blowers, then, without warning, about his late wife, who used to make him hot cider on snow days.", "Gary 的车挖了四十五分钟。他一直在聊吹叶机，然后突然之间，聊起了他已故的妻子——她以前每到雪天都给他做热苹果酒。")], "sh_gary2")
    s.chat("sh_gary2", [
        ("gary", L("Sorry. Didn't mean to dump that on you. Thanks for the help. Seriously.", "抱歉。不是有意跟你倒这些苦水的。谢谢你帮忙。真的。", ("dump that on you", "dump-on", "向别人倾倒情绪、苦水。"))),
    ], "c2")
    s.choice("c2", [
        (L("\"Don't apologize. I'd love to hear about her sometime.\"", "“别道歉。我很想改天听你多讲讲她。”"), "g_warm", {"tone": "warm", "set": {"gary": True}}),
        (L("\"Anytime. Want to come to Deb's for chili? Half the street is there.\"", "“随时。要不要去 Deb 家吃辣肉酱？半条街的人都在那儿。”"), "g_invite", {"tone": "invite", "set": {"gary": True, "gary_deb": True}}),
    ], prompt="Gary")
    s.chat("g_warm", [("gary", L("…Yeah. Maybe. She'd have liked you. She liked anybody who worked hard and complained a lot.", "……嗯。也许吧。她会喜欢你的。她喜欢所有干活卖力、抱怨也多的人。"))], "mid")
    s.chat("g_invite", [("gary", L("Deb's? We haven't spoken since the leaf blower incident of 2022. …Okay. For the chili.", "Deb 家？自从2022年吹叶机事件以后我们就没说过话。……好吧。为了辣肉酱。"))], "mid")
    s.scene("mid", [L("Noon. Deb's living room has become the headquarters of Maple Street: a generator humming in the garage, a pot of chili the size of a bathtub, twelve neighbors, four dogs and a board game nobody understands.", "中午。Deb 家的客厅成了枫树街的指挥部：车库里发电机嗡嗡作响，一锅有浴缸那么大的辣肉酱，十二个邻居，四条狗，还有一款没人看得懂的桌游。")], "dg")
    s.gate("dg", ["gary_deb"], "truce", "c3")
    s.chat("truce", [
        ("deb", L("Gary.", "Gary。")),
        ("gary", L("Deb.", "Deb。")),
        ("deb", L("…There's chili.", "……有辣肉酱。")),
        ("gary", L("I brought cider. It's her recipe.", "我带了苹果酒。是她的配方。")),
    ], "c3")
    s.chat("c3", [
        ("deb", L("Narak! You've been here, what, four months? What do you think of your first real Colorado winter?", "Narak！你来这儿，多久了，四个月？你觉得你的第一个真正的科罗拉多冬天怎么样？")),
    ], "c3c")
    s.choice("c3c", [
        (L("\"Honestly? I thought America would be lonely. Then eighteen inches of snow fell and everybody showed up.\"", "“说实话？我以为美国会很孤单。然后下了十八英寸的雪，所有人都出现了。”"), "w_true", {"tone": "honest", "set": {"winter": "true"}}),
        (L("\"It's beautiful! I can't feel my toes, but it's beautiful.\"", "“很美！我感觉不到我的脚趾了，但是很美。”"), "w_fun", {"tone": "funny", "set": {"winter": "fun"}}),
    ], prompt="Your first Colorado winter")
    s.scene("w_true", [L("Deb puts a hand on her heart. Carol says \"oh, honey.\" Jim, from the corner, says \"that's Maple.\" It's the longest sentence he's said all day.", "Deb 把手放在胸口。Carol 说：“哦，亲爱的。”Jim 在角落里说：“这就是枫树街。”这是他今天说过最长的一句话。")], "endg")
    s.scene("w_fun", [L("\"That's how you know it's working,\" says Deb, and hands you a bowl of chili and a pair of wool socks she apparently keeps for emergencies.", "“这就说明冬天起作用了，”Deb 说着，递给你一碗辣肉酱和一双羊毛袜——显然是她专门留着应急的。")], "endg")
    s.gate("endg", ["gary_deb", "winter=true"], "end_cider", "endg2")
    s.gate("endg2", ["helped=lupe"], "end_tamales", "end_snowday")
    s.end("end_cider", "Cider", "By 4 PM, Deb and Gary are arguing about the board game rules like old friends, which, it turns out, they used to be. The group text that night is just one photo: two mugs of cider on a windowsill, and the caption \"truce ❄️.\"", hidden=True,
          zh="到下午4点，Deb 和 Gary 像老朋友一样争论着桌游规则——原来他们以前就是老朋友。那天晚上群里只有一张照片：窗台上的两杯苹果酒，配文“休战 ❄️”。")
    s.end("end_tamales", "Generator, tamales", "Deb's generator, Lupe's tamales, Sofi's three hats. By evening the power is back, and nobody wants to go home.",
          zh="Deb 的发电机、Lupe 的玉米粽、Sofi 的三顶帽子。到傍晚电来了，可谁都不想回家。")
    s.end("end_snowday", "Snow day", "School's back tomorrow. Tonight, the whole street is quiet and blue and glittering, and every porch light on Maple is on.",
          zh="明天就复课了。今晚，整条街安静、泛蓝、闪闪发光，枫树街每一盏门廊灯都亮着。")
    return s.pack()


# ---------------------------------------------------------------- 6
def ep6():
    s = Story(**meta(6, "Super Bowl Sunday", "Wings, trash talk and a sport you still don't fully understand.", "Sunday, February 7, 3:30 PM", ["marcus", "jim", "jess", "carol", "dwayne"]))
    s.chat("start", [
        ("marcus", L("Super Bowl at my place. Kickoff 4:30. Bring a snack and an opinion. The opinion can be wrong. Mine won't be.", "超级碗在我家看。4点半开球。带一份零食和一个观点。观点可以是错的。我的不会。", ("Kickoff", "kickoff", "开球。")), TEXT),
        ("jim", L("Who you got?", "你押谁？", ("Who you got?", "who-you-got", "“你支持哪队？”——体育口语。")), TEXT),
    ], "c1")
    s.choice("c1", [
        (L("The team with the better halftime snacks.", "中场零食更好的那支队。"), "t_joke", {"tone": "joke"}),
        (L("Whoever's playing against Kansas City. That's what Jim taught me.", "谁跟堪萨斯城打我就支持谁。这是 Jim 教我的。"), "t_jim", {"tone": "loyal", "set": {"jim_proud": True}}),
        (L("I honestly have no idea who's playing.", "说实话我都不知道谁在比赛。"), "t_honest", {"tone": "honest"}),
    ], prompt="\"Who you got?\"")
    s.chat("t_joke", [("jim", L("That's not how it works. But I respect it.", "不是这么算的。但我尊重。"), TEXT)], "party")
    s.chat("t_jim", [("jim", L("…Carol, she's ready.", "……Carol，她准备好了。"), TEXT)], "party")
    s.chat("t_honest", [("jim", L("Doesn't matter. Nobody watches for the game. We watch for the commercials and to yell.", "无所谓。没人是为了比赛看的。我们是为了广告和大喊大叫。"), TEXT)], "party")
    s.scene("party", [L("Marcus's living room: a TV the size of a wall, forty wings, a seven-layer dip, two twins in jerseys and Jess explaining the rules wrong with great confidence.", "Marcus 家的客厅：一台有一面墙那么大的电视、四十个鸡翅、一份七层蘸酱、两个穿着球衣的双胞胎，还有 Jess 非常自信地讲错着比赛规则。")], "m1")
    s.chat("m1", [
        ("marcus", L("Okay, football in thirty seconds. They have four tries to go ten yards. If they make it, they get four more. If not, the other team gets the ball. Everything else is yelling.", "好，三十秒讲完橄榄球。他们有四次机会推进十码。成功了就再给四次。不成功，球就归对方。其他的都是大喊大叫。", ("in thirty seconds", "in-seconds", "“三十秒讲完”——快速解释。"))),
        ("jess", L("And a touchdown is six points. And then a kick is one more. And then sometimes they do two. Nobody knows why.", "触地得分是六分。然后踢球再加一分。然后有时候他们改成两分。没人知道为什么。")),
    ], "c2")
    s.choice("c2", [
        (L("So it's like chess, but everyone is the size of a refrigerator.", "所以就像下象棋，只不过每个人都有冰箱那么大。"), "f_chess", {"tone": "joke"}),
        (L("Why do they stop every eight seconds?", "他们为什么每八秒就停一次？"), "f_why", {"tone": "curious"}),
    ], prompt="Football in thirty seconds")
    s.chat("f_chess", [("marcus", L("That's… actually the best explanation I've ever heard. I'm stealing it for class.", "这……其实是我听过最好的解释。我要偷去上课用。", ("I'm stealing it", "stealing-it", "“我要借用这个说法”——夸奖。")))], "trash")
    s.chat("f_why", [("marcus", L("Commercials. It's a three-hour show with some football in it.", "广告。这是一个三小时的节目，中间夹了点橄榄球。"))], "trash")
    s.scene("trash", [L("Second quarter. Marcus's brother-in-law, Dwayne, is a Kansas City fan. Every time his team scores, he looks directly at you.", "第二节。Marcus 的姐夫 Dwayne 是堪萨斯城队的球迷。每次他的球队得分，他都直勾勾地看着你。")], "dw")
    s.chat("dw", [
        ("dwayne", L("Hey, teacher! Your team's getting cooked. You want a tissue?", "嘿，老师！你的球队被打惨了。要纸巾吗？", ("getting cooked", "get-cooked", "俚语：被打得很惨。"))),
    ], "c3")
    s.choice("c3", [
        (L("\"It's halftime, Dwayne. Talk to me in the fourth quarter.\"", "“现在才中场，Dwayne。第四节再来跟我说。”"), "tt_cool", {"tone": "confident trash talk", "set": {"trash": "cool"}}),
        (L("\"I'll take the tissue. And your wings.\"", "“纸巾我要了。还有你的鸡翅。”"), "tt_funny", {"tone": "funny", "set": {"trash": "funny"}}),
        (L("\"I don't even know what's happening, so I'm not sad.\"", "“我根本不知道发生了什么，所以我不难过。”"), "tt_honest", {"tone": "honest", "set": {"trash": "honest"}}),
    ], prompt="Trash talk")
    s.chat("tt_cool", [("marcus", L("OHHH. She's got jokes. Dwayne, she's got jokes.", "哦——她会怼人。Dwayne，她会怼人。", ("She's got jokes", "got-jokes", "“她挺会说笑的嘛”——夸人反击得好。")))], "half")
    s.chat("tt_funny", [("jess", L("Dwayne, she just took your wings. You let her take your wings.", "Dwayne，她刚抢了你的鸡翅。你就让她抢了你的鸡翅。"))], "half")
    s.chat("tt_honest", [("dwayne", L("…That's the most peaceful thing anyone's ever said at a Super Bowl party.", "……这是超级碗派对上有人说过最平和的一句话。"))], "half")
    s.scene("half", [L("The halftime show is fireworks, a pop star suspended from wires and a dance routine so precise that Jess cries a little. Carol texts: \"Jim says your team is going to come back. He's never wrong. He's often wrong.\"", "中场秀有烟花、一位吊在钢丝上的流行歌星，还有一段精准到让 Jess 稍微哭了一下的舞蹈。Carol 发来消息：“Jim 说你的球队会反超。他从来没错过。他经常出错。”")], "fourth")
    s.scene("fourth", [L("Fourth quarter, eleven seconds left, down by four. The room is standing. Marcus is holding a wing like a prayer.", "第四节，还剩十一秒，落后四分。全屋的人都站起来了。Marcus 像祈祷一样举着一个鸡翅。")], "c4")
    s.choice("c4", [
        (L("Yell \"LET'S GO!\" with everyone, even though you're not sure where they're going.", "跟着大家一起喊“冲啊！”——虽然你也不确定他们要冲到哪儿去。"), "w_yell", {"tone": "all in", "set": {"yelled": True}}),
        (L("Cover your eyes. You can't watch.", "捂住眼睛。你不敢看。"), "w_cover", {"tone": "nervous"}),
    ], prompt="Eleven seconds left")
    s.scene("w_yell", [L("Touchdown. The room explodes. One of the twins hugs you. Dwayne lies down on the floor. You understand nothing and everything.", "触地得分。屋子炸了。双胞胎中的一个抱住了你。Dwayne 躺倒在地板上。你什么都不懂，又什么都懂了。")], "endg")
    s.scene("w_cover", [L("You hear the touchdown before you see it: a sound like forty people falling down stairs in joy. Marcus is crying. \"I'm not crying,\" he says. \"It's the wings.\"", "你先听到了触地得分，才看到：一种像四十个人高兴地滚下楼梯的声音。Marcus 哭了。“我没哭，”他说，“是鸡翅太辣了。”")], "endg")
    s.gate("endg", ["jim_proud", "trash=cool", "yelled"], "end_jim", "endg2")
    s.gate("endg2", ["trash=funny"], "end_wings", "end_commercials")
    s.end("end_jim", "Jim was right", "Back on Maple, Jim is waiting on the porch in the cold, grinning. \"Told you,\" he says, and hands you a Broncos hat that, Carol explains later, he bought in August \"just in case.\"", hidden=True,
          zh="回到枫树街，Jim 在寒风里的门廊上等着，咧着嘴笑。“我早说了吧，”他说，然后递给你一顶野马队的帽子。Carol 后来解释说，那是他八月就买好的，“以防万一”。")
    s.end("end_wings", "Dwayne's wings", "Dwayne gives you his last wing at the end, which, Marcus says, is the highest honor in his family.",
          zh="最后 Dwayne 把他的最后一个鸡翅给了你。Marcus 说，这是他们家最高的荣誉。")
    s.end("end_commercials", "Mostly commercials", "Your favorite part was the commercial with the dog and the horse. Jess says that's the correct answer.",
          zh="你最喜欢的部分是那支有狗和马的广告。Jess 说这就是正确答案。")
    return s.pack()


# ---------------------------------------------------------------- 7
def ep7():
    s = Story(**meta(7, "Take a number", "A government office, a return without a receipt and a lot of being put on hold.", "Tuesday, March 9, 7:55 AM", ["clerk", "jess", "carol"]))
    s.scene("start", [L("The DMV, 7:55 AM. You need a state ID. There are already thirty people in line, and the office opens at 8:00. A machine gives you a ticket: B147. The screen says NOW SERVING: B089.", "车管局，早上7:55。你需要办一张州身份证。队伍里已经有三十个人了，而办公室8点才开门。一台机器给了你一张号：B147。屏幕上显示：正在办理：B089。")], "j1")
    s.chat("j1", [
        ("jess", L("pro tip: bring snacks, a book and your will to live. also every document you own. they WILL ask for the one you left at home", "专业建议：带零食、一本书和你活下去的意志。还有你所有的证件。他们一定会要你落在家里的那一份", ("pro tip", "pro-tip", "内行小建议。"), ("will to live", "will-to-live", "夸张：活下去的意志。")), TEXT),
    ], "wait1")
    s.wait("wait1", "Two hours and forty minutes later", 0, "dmv")
    s.chat("dmv", [
        ("clerk", L("B147? Hi. Okay. I need proof of address — two documents. A lease and a utility bill, or a bank statement.", "B147？你好。好的。我需要地址证明——两份文件。租约和一份水电费账单，或者银行对账单。", ("proof of address", "proof-address", "地址证明。"))),
        ("clerk", L("This lease is in Carol Novak's name. Do you have anything in yours?", "这份租约是 Carol Novak 的名字。你有你自己名字的文件吗？")),
    ], "c1")
    s.choice("c1", [
        (L("\"I'm renting a room from her. Is there another document that would work? I have a letter from my school and a bank statement.\"", "“我是向她租的房间。有没有其他可以用的文件？我有学校开的信和一份银行对账单。”", ("would work", "would-work", "“可以用吗”——委婉地问是否可行。")), "d_alt", {"tone": "calm & prepared", "set": {"dmv": "alt"}}),
        (L("\"I waited two hours and forty minutes. Please. Is there any way?\"", "“我等了两小时四十分钟。拜托。有没有什么办法？”", ("Is there any way", "p.is-there-any-way", "恳求时的礼貌说法。")), "d_plead", {"tone": "plead", "set": {"dmv": "plead"}}),
        (L("\"Can I speak to a supervisor?\"", "“我能找你们主管谈谈吗？”", ("speak to a supervisor", "supervisor", "要求找主管——在美国常显得很强硬。")), "d_super", {"tone": "escalate", "set": {"dmv": "super"}}),
    ], prompt="The wrong document")
    s.chat("d_alt", [("clerk", L("A school letter on letterhead? …That works, actually. You came prepared. You'd be shocked how rare that is.", "有抬头的学校信函？……其实可以。你准备得很充分。你肯定想不到这有多少见。", ("came prepared", "came-prepared", "有备而来。")))], "photo")
    s.chat("d_plead", [("clerk", L("I hear you. I really do. If you have anything with your name and this address, even mail, I can try.", "我理解。真的理解。只要你有任何写着你名字和这个地址的东西，哪怕是信件，我都可以试试。", ("I hear you", "p.i-hear-you", "表示同情，但规则不变。")))], "d_plead2")
    s.scene("d_plead2", [L("You find, in your bag, a crumpled letter from your bank. With your name. And this address. The clerk smooths it out like a treasure map.", "你在包里找到一封皱巴巴的银行来信。上面有你的名字。还有这个地址。工作人员把它抚平，像在展开一张藏宝图。")], "photo")
    s.chat("d_super", [("clerk", L("Sure. She'll tell you the same thing I did, but sure. It's about a forty-minute wait.", "可以。她会跟你说一样的话，但可以。大概要等四十分钟。"))], "d_super2")
    s.choice("d_super2", [
        (L("\"Actually — sorry. That was frustration talking. Could we try a bank statement instead?\"", "“其实——抱歉。刚才是我急了。能不能试试银行对账单？”", ("That was frustration talking", "talking", "“刚才是情绪在说话”——体面地收回冲动的话。")), "photo", {"tone": "walk it back", "set": {"dmv": "alt"}}),
        (L("Wait forty minutes for the supervisor.", "等四十分钟见主管。"), "photo", {"tone": "wait", "set": {"dmv": "super"}}),
    ], prompt="Forty more minutes?")
    s.scene("photo", [L("The ID photo is taken by a camera that has, statistically, never made anyone look good. You look like you've seen a ghost. The clerk says, \"That's a great one,\" with a straight face.", "证件照是用一台从统计学上讲从未把任何人拍好看过的相机拍的。你看起来像见了鬼。工作人员面无表情地说：“这张很棒。”", ("with a straight face", "straight-face", "一本正经地、忍住不笑地。"))], "ret")
    s.scene("ret", [L("Afternoon. Target. The space heater you bought in December makes a sound like a dying robot. You don't have the receipt.", "下午。Target 超市。你十二月买的那台取暖器发出的声音像一个垂死的机器人。你没有小票。")], "ret2")
    s.chat("ret2", [("clerk", L("Hi! What are we returning today?", "你好！今天要退什么呀？"))], "c2")
    s.choice("c2", [
        (L("\"This heater stopped working. I don't have the receipt, but I paid with this card — could you look it up?\"", "“这台取暖器坏了。我没有小票，不过我是用这张卡付的——你能查一下吗？”", ("look it up", "look-up", "查一下。")), "r_card", {"tone": "helpful", "set": {"ret": "card"}}),
        (L("\"It's broken. I don't have the receipt. I'm so sorry.\"", "“它坏了。我没有小票。真的很抱歉。”"), "r_sorry", {"tone": "over-apologize", "set": {"ret": "sorry"}}),
    ], prompt="A return without a receipt")
    s.chat("r_card", [("clerk", L("Oh, easy. Found it. Refund or exchange? Honestly, get the newer one. This model is, um, a known situation.", "哦，简单。找到了。退款还是换货？说实话，换个新款吧。这个型号嘛，嗯，是个众所周知的问题。", ("a known situation", "known-situation", "委婉说法：大家都知道它有问题。")))], "carol")
    s.chat("r_sorry", [("clerk", L("You don't need to apologize! It broke. That's on the heater. Let me see if I can find it with your card.", "你不用道歉！是它坏了。那是取暖器的问题。我看看能不能用你的卡查到。", ("That's on the heater", "on-x", "“那是取暖器的错”——that's on someone = 某人负责。")))], "carol")
    s.chat("carol", [
        ("carol", L("Well? Did they give you a hard time at the DMV? Jim got his license renewed in 1998 and still talks about it.", "怎么样？车管局为难你了吗？Jim 1998年去续驾照，到现在还在说那件事。", ("give you a hard time", "hard-time", "为难你、刁难你。")), TEXT),
    ], "c3")
    s.choice("c3", [
        (L("Not really! I came prepared. The photo is a crime, though", "还好！我有备而来。不过那张照片简直是犯罪"), "c_ok", {"tone": "funny"}),
        (L("Three hours, two documents, one terrible photo. I'm a Coloradan now", "三个小时、两份文件、一张糟糕的照片。我现在是科罗拉多人了"), "c_local", {"tone": "proud", "set": {"local": True}}),
    ], prompt="Reply to Carol")
    s.chat("c_ok", [("carol", L("Every DMV photo is a crime. It's the law. Come up for supper, I made pot roast.", "每张车管局照片都是犯罪。这是法律规定的。上来吃晚饭吧，我做了炖牛肉。"), TEXT)], "endg")
    s.chat("c_local", [("carol", L("Oh, for Pete's sake, you are. Jim says welcome to the club. Supper's at 6.", "哎哟，你还真是。Jim 说欢迎加入俱乐部。晚饭6点。"), TEXT)], "endg")
    s.gate("endg", ["dmv=alt", "ret=card", "local"], "end_coloradan", "endg2")
    s.gate("endg2", ["dmv=super"], "end_supervisor", "end_photo")
    s.end("end_coloradan", "Coloradan", "That night, Carol puts your ID photo on the fridge next to Biscuit. \"Family wall,\" she says. You don't argue. You can't — your mouth is full of pot roast.", hidden=True,
          zh="那天晚上，Carol 把你的证件照贴在冰箱上，Biscuit 的照片旁边。“家庭墙，”她说。你没有反驳。你也没法反驳——你嘴里塞满了炖牛肉。")
    s.end("end_supervisor", "The supervisor", "The supervisor tells you exactly what the clerk said, very kindly, forty minutes later. You get the ID. You also learn something about being right versus being done.",
          zh="四十分钟后，主管非常和气地跟你说了和那位工作人员一模一样的话。你拿到了身份证。你也明白了“有理”和“办成”之间的区别。")
    s.end("end_photo", "The photo", "Your new ID will be valid for five years. So will the photo. Jess asks to see it, screams and makes it her phone wallpaper.",
          zh="你的新身份证有效期五年。照片也是。Jess 要看，看完尖叫，然后把它设成了自己的手机壁纸。")
    return s.pack()


# ---------------------------------------------------------------- 8
def ep8():
    s = Story(**meta(8, "Garage sale", "Everything must go — including some feelings.", "Saturday, April 24, 7:00 AM", ["carol", "jim", "deb", "lupe", "sofi"]))
    s.chat("start", [
        ("deb", L("MAPLE STREET GARAGE SALE TODAY 7am-1pm!! Early birds: please do not knock on doors at 5am. Again. You know who you are.", "枫树街车库大甩卖今天早7点到下午1点！！早起的人：请不要早上5点敲门。又一次。你自己知道是谁。", ("Early birds", "early-birds", "早起的人；（甩卖时）抢先来的人。")), GROUP),
    ], "carol")
    s.scene("carol", [L("Carol's garage is a museum of four decades: a rowing machine, a box of VHS tapes, three crockpots and a tiny box labeled DANNY — DON'T SELL.", "Carol 的车库是一座四十年的博物馆：一台划船机、一箱录像带、三个慢炖锅，还有一个写着“DANNY——别卖”的小盒子。")], "c0")
    s.chat("c0", [
        ("carol", L("Our son. He's in Seattle. Doctor. Very busy. Calls on Sundays. Most Sundays.", "我们的儿子。在西雅图。当医生。很忙。周日会打电话来。大多数周日。")),
        ("carol", L("Anyway! You're on pricing. Everything's a dollar unless it's two.", "总之！你负责定价。所有东西都是一美元，除非是两美元。")),
    ], "buyer")
    s.chat("buyer", [("clerk", L("(a man in a fishing hat) How much for the rowing machine?", "（一个戴渔夫帽的男人）这台划船机多少钱？"))], "c1")
    s.choice("c1", [
        (L("\"Twenty-five. It works great — Jim used it twice.\"", "“二十五。很好用——Jim 用过两次。”"), "h_firm", {"tone": "price it", "set": {"haggle": "firm"}}),
        (L("\"Make me an offer.\"", "“你出个价吧。”", ("Make me an offer", "make-offer", "让对方先出价——讨价还价的经典开场。")), "h_offer", {"tone": "let him offer", "set": {"haggle": "offer"}}),
        (L("\"Take it. Please. It's free. Carol wants it gone.\"", "“拿走吧。拜托了。免费。Carol 想让它消失。”"), "h_free", {"tone": "free", "set": {"haggle": "free"}}),
    ], prompt="Haggling")
    s.chat("h_firm", [("clerk", L("Would you do fifteen?", "十五卖吗？", ("Would you do", "would-you-do", "讨价还价：“……卖不卖？”")))], "h_firm2")
    s.choice("h_firm2", [
        (L("\"Meet me in the middle — twenty, and I'll throw in a crockpot.\"", "“各让一步——二十，我再送你一个慢炖锅。”", ("Meet me in the middle", "meet-middle", "各让一步、折中。"), ("throw in", "throw-in", "额外附送。")), "h_deal", {"tone": "meet in the middle", "set": {"haggle": "deal"}}),
        (L("\"Sure, fifteen.\"", "“行，十五。”"), "h_deal", {"tone": "fine"}),
    ], prompt="Fifteen?")
    s.chat("h_offer", [("clerk", L("Five bucks.", "五块钱。"))], "h_offer2")
    s.choice("h_offer2", [
        (L("\"Ha. Twenty, and I'll throw in a crockpot.\"", "“哈。二十，再送你一个慢炖锅。”"), "h_deal", {"tone": "counter", "set": {"haggle": "deal"}}),
        (L("\"…Okay, five.\"", "“……好吧，五块。”"), "h_deal", {"tone": "fold"}),
    ], prompt="Five bucks")
    s.chat("h_free", [("clerk", L("Free? …What's wrong with it?", "免费？……它有什么毛病？"))], "h_deal")
    s.chat("h_deal", [("jim", L("(from the lawn chair) Good riddance. That thing judged me.", "（坐在草坪椅上）总算送走了。那玩意儿一直在审判我。", ("Good riddance", "good-riddance", "“走了正好”。")))], "sofi")
    s.gate("sofi", ["end_maple-e3=end_nihao"], "lem_friend", "lem")
    s.chat("lem_friend", [("sofi", L("Teacher! Me and Mei-Mei have a lemonade stand. It's bilingual. 柠檬水 one dollar!", "老师！我和美美摆了个柠檬水摊。是双语的。柠檬水一美元！"))], "lem2")
    s.chat("lem", [("sofi", L("Teacher! I have a lemonade stand. It's fifty cents. It's also a business.", "老师！我有个柠檬水摊。五十美分一杯。这也是一门生意。"))], "lem2")
    s.choice("lem2", [
        (L("Buy two and tip a dollar. Support small business.", "买两杯，再给一美元小费。支持小生意。"), "lm_buy", {"tone": "generous"}),
        (L("\"Can I get a business tip instead? What's your secret?\"", "“能不能用一条生意经代替？你的秘诀是什么？”"), "lm_tip", {"tone": "curious"}),
    ], prompt="The lemonade stand")
    s.chat("lm_buy", [("sofi", L("Thank you for your business! Mom says say that.", "谢谢惠顾！我妈说要这么说。", ("Thank you for your business", "your-business", "“谢谢惠顾”——生意人的标准客套话。")))], "danny")
    s.chat("lm_tip", [("sofi", L("Location, location, location. And I put a sign that says \"Deb approved.\" Deb didn't approve it.", "地段、地段、还是地段。还有，我放了块牌子写着“Deb 认证”。其实 Deb 没认证过。", ("Location, location, location", "location", "房地产名言：最重要的是位置。")))], "danny")
    s.scene("danny", [L("Noon. The sale is almost over. Carol is sitting on the step holding the DANNY box. Inside: a Little League trophy, a clay dog and a Mother's Day card in crayon. She isn't crying. She's very much not crying.", "中午。甩卖快结束了。Carol 坐在台阶上，抱着那个写着 DANNY 的盒子。里面有一座少年棒球联赛奖杯、一只陶土小狗，还有一张用蜡笔画的母亲节贺卡。她没有哭。她非常努力地没有哭。")], "c2")
    s.choice("c2", [
        (L("Sit next to her and don't say anything for a while.", "坐在她旁边，一时什么都不说。"), "d_sit", {"tone": "just be there", "set": {"carol": "sit"}}),
        (L("\"Do you want to call him? I'll handle the last customers.\"", "“您想给他打个电话吗？剩下的客人我来招呼。”"), "d_call", {"tone": "nudge", "set": {"carol": "call"}}),
        (L("\"That clay dog is clearly Biscuit. He was a sculptor.\"", "“那只陶土小狗显然是 Biscuit。他是个雕塑家。”"), "d_joke", {"tone": "gentle joke", "set": {"carol": "joke"}}),
    ], prompt="Carol and the box")
    s.chat("d_sit", [("carol", L("(after a while) Thank you, honey. You know when to talk and when not to. That's rare.", "（过了一会儿）谢谢你，亲爱的。你知道什么时候该说话，什么时候不该说。这很难得。"))], "endg")
    s.chat("d_call", [
        ("carol", L("It's Saturday. He's probably at work. …Oh, what the heck.", "今天周六。他可能在上班。……哎，管他呢。", ("what the heck", "what-heck", "“管他呢”——豁出去了。"))),
        ("carol", L("(on the phone) Danny? It's Mom. No, nothing's wrong. I just found your clay dog.", "（打电话）Danny？是妈妈。不，没出什么事。我只是找到了你做的陶土小狗。")),
    ], "endg")
    s.chat("d_joke", [("carol", L("(laughing) It was supposed to be a horse. He was seven. Oh, for Pete's sake. Okay. I'm fine.", "（笑了）那本来应该是一匹马。他那时七岁。哎哟。好了。我没事了。"))], "endg")
    s.gate("endg", ["carol=call", "haggle=deal"], "end_danny", "endg2")
    s.gate("endg2", ["haggle=free"], "end_free", "end_sold")
    s.end("end_danny", "Most Sundays", "The next Sunday, Danny calls. And the one after that. Carol starts saying \"every Sunday\" instead of \"most Sundays.\" She doesn't mention why. You don't ask.", hidden=True,
          zh="下一个周日，Danny 打来了电话。再下一个周日也是。Carol 开始说“每个周日”，而不是“大多数周日”。她没说为什么。你也没问。")
    s.end("end_free", "Free to a good home", "The rowing machine is gone. So is your reputation as a negotiator. Jim says it was worth it.",
          zh="划船机送走了。你作为谈判高手的名声也跟着没了。Jim 说这很值。")
    s.end("end_sold", "Everything must go", "You made $87 for Carol, $3 for Sofi and a new rule for yourself: everything is a dollar unless it's two.",
          zh="你给 Carol 赚了87美元，给 Sofi 赚了3美元，还给自己定了一条新规矩：所有东西都是一美元，除非是两美元。")
    return s.pack()


# ---------------------------------------------------------------- 9
def ep9():
    s = Story(**meta(9, "Chaperone", "Prom night. You understand maybe a third of what the students say.", "Saturday, May 15, 7:30 PM", ["marcus", "jess", "kid"]))
    s.chat("start", [
        ("jess", L("you're chaperoning prom with me and Marcus. I signed you up. you're welcome. dress code is \"nice but can run\"", "你和我、Marcus 一起去当舞会监护人。我帮你报名了。不用谢。着装要求是“好看但能跑”", ("chaperoning", "chaperone", "（舞会等活动的）成人监护人、陪同。")), TEXT),
    ], "door")
    s.scene("door", [L("The gym has been transformed: fairy lights, a fog machine and a balloon arch that says ENCHANTED EVENING. It smells like body spray and anxiety.", "体育馆被改造了：串串小灯、一台烟雾机，还有一个写着“魔法之夜”的气球拱门。空气里是香体喷雾和焦虑的味道。")], "k1")
    s.chat("k1", [
        ("kid", L("(Tyreek, your student) Ms. Narak! You look fire. No cap.", "（Tyreek，你的学生）Narak 老师！你今天太好看了。不骗你。", ("You look fire", "fire", "俚语：太好看了、太棒了。"), ("No cap", "no-cap", "俚语：不骗你、说真的。"))),
    ], "r1")
    s.read("r1", "\"You look fire. No cap.\" What did Tyreek say?", [
        ("You look great — honestly.", "likely", "\"Fire\" = amazing. \"No cap\" = no lie, I mean it."),
        ("Something's on fire.", "unlikely", "Nothing is on fire. Yet."),
        ("You're not wearing a hat.", "unlikely", "A \"cap\" here is a lie, not a hat."),
    ], "c1", zh="fire = 超棒；no cap = 不骗你、说真的。")
    s.choice("c1", [
        (L("\"Thank you! I understood about half of that.\"", "“谢谢！我听懂了大概一半。”"), "s_honest", {"tone": "honest", "set": {"slang": "honest"}}),
        (L("\"Thank you, Tyreek. You also look… fire. No cap.\"", "“谢谢你，Tyreek。你看起来也……很 fire。不骗你。”"), "s_try", {"tone": "try the slang", "set": {"slang": "try"}}),
    ], prompt="Reply to Tyreek")
    s.chat("s_try", [("kid", L("(Tyreek) NAH. Ms. Narak said no cap. That's crazy. I'm telling everyone.", "（Tyreek）不是吧。Narak 老师说了 no cap。太离谱了。我要告诉所有人。", ("That's crazy", "thats-crazy", "年轻人的万能感叹：太离谱、太厉害了。")))], "m1")
    s.chat("s_honest", [("kid", L("(Tyreek) It means you look good, Ms. N. It's a compliment. You're welcome.", "（Tyreek）意思是你很好看，N 老师。是夸你。不用谢。"))], "m1")
    s.chat("m1", [
        ("marcus", L("Chaperone rules. One: no one leaves and comes back. Two: if you smell something, you didn't smell it, you tell me. Three: don't dance. They'll never recover.", "监护人守则。第一：任何人不许出去了又回来。第二：如果你闻到什么，你没闻到，告诉我就行。第三：别跳舞。他们会一辈子留下阴影的。")),
        ("jess", L("Rule four: Marcus is going to dance. He does every year. It's devastating.", "第四条：Marcus 会跳舞。他每年都跳。惨不忍睹。", ("devastating", "devastating", "毁灭性的——这里夸张地说“尴尬到极点”。"))),
    ], "hall")
    s.scene("hall", [L("9:40 PM. In the hallway outside the gym, a girl in a green dress is sitting on the floor with her phone, mascara running. It's Ava, from your third period.", "晚上9:40。体育馆外的走廊里，一个穿绿裙子的女孩坐在地上看着手机，睫毛膏都哭花了。是 Ava，你第三节课的学生。")], "k2")
    s.chat("k2", [("kid", L("(Ava) I'm fine. Seriously, Ms. Narak. I'm totally fine.", "（Ava）我没事。真的，Narak 老师。我完全没事。", ("I'm fine", "p.im-fine", "说“没事”的时候往往有事。")))], "c2")
    s.choice("c2", [
        (L("Sit down on the floor next to her. \"Okay. I'll just sit here and be fine too.\"", "在她旁边的地上坐下。“好。那我也坐在这儿一起没事。”"), "a_sit", {"tone": "sit with her", "set": {"ava": "sit"}}),
        (L("\"Do you want me to get Ms. Alvarez? Or someone you trust?\"", "“要不要我去叫 Alvarez 老师？或者你信任的人？”"), "a_jess", {"tone": "get help", "set": {"ava": "jess"}}),
        (L("\"Okay. I'll be right inside if you need anything.\"", "“好。你需要什么我就在里面。”"), "a_space", {"tone": "give space", "set": {"ava": "space"}}),
    ], prompt="Ava")
    s.chat("a_sit", [
        ("kid", L("(Ava) …My date left with his friends. It's whatever. It's not even a big deal.", "（Ava）……我的舞伴跟他朋友走了。无所谓。根本不算什么大事。", ("It's whatever", "p.its-whatever", "嘴上说无所谓。"), ("not even a big deal", "p.not-a-big-deal", "其实是大事。"))),
        ("kid", L("(Ava) Can I tell you something embarrassing? I practiced dancing in my room for two weeks.", "（Ava）我能告诉你一件丢人的事吗？我在房间里练了两个星期的舞。")),
    ], "c3")
    s.choice("c3", [
        (L("\"Two weeks of practice is not embarrassing. It's a waste if you don't use it. Come on.\"", "“练了两个星期一点都不丢人。不用才是浪费。走吧。”"), "a_dance", {"tone": "get her back in", "set": {"ava_back": True}}),
        (L("\"That's not embarrassing. Leaving your date at prom is. That's on him.\"", "“这不丢人。在舞会上把舞伴丢下才丢人。那是他的问题。”", ("That's on him", "on-x", "那是他的错。")), "a_onhim", {"tone": "validate", "set": {"ava_back": True}}),
    ], prompt="Two weeks of practice")
    s.chat("a_jess", [("jess", L("I've got her. Go keep an eye on the punch. Somebody's been looking at it funny.", "我来照顾她。你去盯着潘趣酒。有人一直用奇怪的眼神看着它。", ("keep an eye on", "keep-eye", "盯着、照看。")))], "dance")
    s.scene("a_space", [L("You go back inside. Ten minutes later, Ava is still in the hallway. Jess goes out. When she comes back, she gives you a small nod: handled.", "你回到里面。十分钟后，Ava 还在走廊里。Jess 出去了。她回来的时候，朝你轻轻点了一下头：搞定了。")], "dance")
    s.scene("a_dance", [L("Ava fixes her mascara in her phone camera, stands up, and walks back into the gym like it's a red carpet.", "Ava 对着手机摄像头补好了睫毛膏，站起来，像走红毯一样走回了体育馆。")], "dance")
    s.scene("a_onhim", [L("Ava laughs — a real one — and says, \"Okay. Okay. One song.\" It turns into eleven.", "Ava 笑了——是真的笑——然后说：“好。好吧。就一首歌。”结果跳了十一首。")], "dance")
    s.scene("dance", [L("11:00 PM. The DJ plays a slow song, then a song from 2009 that makes every adult in the room scream. Marcus is dancing. Jess was right: it's devastating. He looks at you and holds out a hand.", "晚上11点。DJ 放了一首慢歌，接着放了一首2009年的歌，让全场所有大人都尖叫起来。Marcus 在跳舞。Jess 说得对：惨不忍睹。他看着你，伸出了手。")], "c4")
    s.choice("c4", [
        (L("Break Marcus's rule three. Dance.", "打破 Marcus 的第三条守则。跳。"), "d_yes", {"tone": "dance", "set": {"danced": True}}),
        (L("\"Absolutely not. Rule three.\"", "“绝对不跳。第三条守则。”"), "d_no", {"tone": "rules are rules"}),
    ], prompt="Marcus wants to dance")
    s.scene("d_yes", [L("The students form a circle. Phones come out. Tyreek yells, \"MS. NARAK, NO CAP!\" You will never live this down. You don't want to.", "学生们围成一圈。手机都举起来了。Tyreek 大喊：“NARAK 老师，NO CAP！”这件事你这辈子都别想摆脱了。你也不想摆脱。", ("live this down", "live-down", "（让人）忘掉丢脸的事——多用否定：never live it down。"))], "endg")
    s.scene("d_no", [L("Marcus shrugs and dances alone, magnificently badly. Jess films everything for \"future blackmail purposes.\"", "Marcus 耸耸肩，一个人跳了起来，跳得烂得壮观。Jess 把一切都拍了下来，说是“为了将来勒索用”。")], "endg")
    s.gate("endg", ["ava_back", "danced", "slang=try"], "end_nocap", "endg2")
    s.gate("endg2", ["ava=jess|space"], "end_team", "end_gym")
    s.end("end_nocap", "No cap", "Monday, third period. On your desk: a card from Ava. \"Thank you for sitting on the floor. You were fire. No cap.\" Someone has drawn a tiny Marcus dancing in the corner.", hidden=True,
          zh="周一，第三节课。你的桌上放着一张 Ava 写的卡片：“谢谢你陪我坐在地上。你超棒。不骗你。”角落里有人画了一个跳舞的小 Marcus。")
    s.end("end_team", "Tag team", "You, Jess and Marcus split a pizza in the empty gym at midnight. \"Good team,\" says Marcus. \"Great team,\" says Jess. Nobody mentions the dancing.",
          zh="午夜，你、Jess 和 Marcus 在空荡荡的体育馆里分着吃一个披萨。“好团队，”Marcus 说。“超棒的团队，”Jess 说。没人提跳舞的事。")
    s.end("end_gym", "Enchanted evening", "The balloon arch collapses at 11:58. Two minutes early. Nobody gets hurt. It's the most enchanted part of the evening.",
          zh="气球拱门在11:58倒了。提前了两分钟。没人受伤。这是整晚最有魔法的时刻。")
    return s.pack()


# ---------------------------------------------------------------- 10
def ep10():
    s = Story(**meta(10, "Fourth of July", "Fireworks, a farewell and a street that knows your name.", "Saturday, July 4, 5:00 PM", ["deb", "carol", "jim", "jess", "marcus", "lupe", "sofi", "gary", "maya"]))
    s.chat("start", [
        ("deb", L("HAPPY 4TH MAPLE!! 🇺🇸🎆 BBQ at my place at 5, fireworks at dusk. ALSO it's Narak's last weekend on Maple before she flies home. Bring tissues. I'm not kidding.", "国庆节快乐枫树街！！🇺🇸🎆 5点我家烧烤，天黑放烟花。另外，这是 Narak 回国前在枫树街的最后一个周末。带上纸巾。我没开玩笑。",
                  ("at dusk", "dusk", "黄昏、天刚黑时。"), ("I'm not kidding", "not-kidding", "我是认真的。")), GROUP),
    ], "bbq")
    s.scene("bbq", [L("Deb's backyard: Jim's grill, Lupe's elote, Gary's cider, three kinds of potato salad and a banner that says WE'LL MISS YOU NARAK spelled correctly, which, Jess points out, is a first for Deb.", "Deb 家的后院：Jim 的烤架、Lupe 的烤玉米、Gary 的苹果酒、三种土豆沙拉，还有一条写着“我们会想你的 NARAK”的横幅——名字拼对了。Jess 指出，这对 Deb 来说还是头一回。")], "dg")
    s.gate("dg", ["sofi=yes"], "sofi", "jess")
    s.gate("sofi", ["end_maple-e3=end_nihao"], "sofi_mm", "sofi_solo")
    s.chat("sofi_mm", [("sofi", L("老师，谢谢你！— Mei-Mei taught me that one. She says my tones are \"chaotic but brave.\"", "老师，谢谢你！——这句是美美教我的。她说我的声调“乱七八糟但很勇敢”。", ("chaotic but brave", "chaotic", "“乱但勇敢”——可爱的评价。")))], "jess")
    s.chat("sofi_solo", [("sofi", L("老师，谢谢你！ I practiced that for a week. My mom cried. She cries a lot. It's fine.", "老师，谢谢你！我练了一个星期。我妈哭了。她经常哭。没关系。"))], "jess")
    s.chat("jess", [
        ("jess", L("Okay. I'm not doing a speech. I refuse. I'm just going to say this: you came here not knowing a single person, and now Deb has a banner. That's it. That's the speech.", "好。我不讲话。我拒绝。我就说一句：你来的时候一个人都不认识，现在 Deb 给你做了横幅。就这样。这就是我的讲话。")),
    ], "gg")
    s.gate("gg", ["gary"], "gary", "jim")
    s.chat("gary", [("gary", L("I, uh. I made you something. It's a birdhouse. My wife always said I should make birdhouses instead of yelling at leaves.", "我，呃。我给你做了个东西。是个鸟屋。我妻子以前总说，与其冲着树叶大喊大叫，不如做鸟屋。"))], "jim")
    s.chat("jim", [
        ("jim", L("Say something. You have to. It's tradition. I just made it a tradition.", "说几句。你必须说。这是传统。我刚定的传统。")),
    ], "c1")
    s.choice("c1", [
        (L("\"When I got here, I thought small talk was fake. Then this street taught me it's how people say: I see you. So — I see you. All of you. Thank you.\"", "“我刚来的时候，以为闲聊是虚伪的。后来这条街教会我，那是人们在说：我看见你了。所以——我看见你们了。你们所有人。谢谢你们。”", ("I see you", "i-see-you", "“我看见你了”——我注意到你、在乎你。")), "sp_true", {"tone": "from the heart", "set": {"speech": "true"}}),
        (L("\"I came for one year. I learned football, potlucks, garage sales, and that nobody eats the honeydew. I'll miss every single one of you. Except the honeydew.\"", "“我来了一年。我学会了橄榄球、百家宴、车库甩卖，还有没人吃哈密瓜。我会想念你们每一个人。哈密瓜除外。”"), "sp_funny", {"tone": "funny", "set": {"speech": "funny"}}),
        (L("\"I'm not good at goodbyes. So instead: see you soon.\"", "“我不擅长告别。所以换一句：回头见。”"), "sp_short", {"tone": "short", "set": {"speech": "short"}}),
    ], prompt="Your speech")
    s.scene("sp_true", [L("For a moment the backyard is completely quiet. Then Carol starts clapping, then everyone, then Jim, who never claps, claps.", "后院安静了片刻。然后 Carol 开始鼓掌，接着是所有人，然后是从不鼓掌的 Jim，也鼓起了掌。")], "maya")
    s.scene("sp_funny", [L("Everyone laughs. Deb, sobbing, eats a piece of honeydew out of solidarity.", "所有人都笑了。Deb 一边抽泣一边吃了一块哈密瓜，以示团结。", ("out of solidarity", "solidarity", "出于团结、为了表示支持。"))], "maya")
    s.scene("sp_short", [L("\"See you soon\" is the best thing you could have said, Carol tells you later. \"Goodbye is for people you won't see again.\"", "Carol 后来告诉你，“回头见”是你能说的最好的话。“再见是对那些你不会再见到的人说的。”")], "maya")
    s.chat("maya", [
        ("maya", L("I'm here!! I brought sparklers and an emotional support spreadsheet. column A: people who will cry. it's everyone", "我来了！！我带了烟花棒，还有一张情绪支持表格。A 列：会哭的人。是所有人", ("emotional support", "emotional-support", "“情绪支持”——常被拿来开玩笑，如 emotional support snack。"))),
    ], "dusk")
    s.scene("dusk", [L("Dusk. The fireworks start: from the park, from the backyards, from Gary's driveway, illegally. Somebody hands you a sparkler. Sofi writes 你好 in the air with hers.", "黄昏。烟花开始了：从公园、从各家后院、从 Gary 家的车道——不太合法地。有人递给你一根烟花棒。Sofi 用她的那根在空中写了“你好”。")], "c2")
    s.choice("c2", [
        (L("Write \"Maple\" in the air.", "在空中写“Maple”。"), "f_maple", {"tone": "Maple", "set": {"spark": "maple"}}),
        (L("Write 谢谢 in the air.", "在空中写“谢谢”。"), "f_xie", {"tone": "谢谢", "set": {"spark": "xie"}}),
    ], prompt="A sparkler")
    s.scene("f_maple", [L("You make it to the second A before the sparkler goes out. Close enough.", "写到第二个字母时烟花棒灭了。差不多了。")], "endg")
    s.scene("f_xie", [L("Sofi reads it out loud, perfectly. Lupe cries. She cries a lot. It's fine.", "Sofi 大声读了出来，读得很标准。Lupe 哭了。她经常哭。没关系。")], "endg")
    s.gate("endg", ["end_maple-e1=end_porch|end_famous", "sofi=yes", "gary", "speech=true", "end_maple-e4=end_table|end_pie"], "end_maple", "endg2")
    s.gate("endg2", ["speech=funny"], "end_honeydew2", "end_soon")
    s.end("end_maple", "1427 Maple Street", "At the airport, your phone buzzes nonstop: the group text. Deb has renamed it \"Maple Street Neighbors (+ Narak, forever) 🍁\". The last message is a photo of the basement window, and in it, a little sign Carol has put up: RESERVED.", hidden=True,
          zh="在机场，你的手机响个不停：是街坊群聊。Deb 把群名改成了“枫树街邻居（+ Narak，永远）🍁”。最后一条消息是一张地下室窗户的照片，窗里立着 Carol 放的一块小牌子：已预留。")
    s.end("end_honeydew2", "Except the honeydew", "In your suitcase, you find a Tupperware of honeydew with a note from Deb: \"For the plane. Somebody has to.\"",
          zh="你在行李箱里发现了一盒哈密瓜，附着 Deb 的字条：“飞机上吃。总得有人吃。”")
    s.end("end_soon", "See you soon", "One year on Maple Street. A basement window full of feet, a porch swing, a street that learned your name. Not goodbye. See you soon.",
          zh="枫树街的一年。一扇满是脚步的地下室窗户、一架门廊秋千、一条学会了你名字的街。不是再见。是回头见。")
    return s.pack()


def packs():
    return [world(), ep1(), ep2(), ep3(), ep4(), ep5(), ep6(), ep7(), ep8(), ep9(), ep10()]
