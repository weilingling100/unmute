"""Passport special · "Sicily in Winter" — Palermo → Cefalù → Catania, December 22–27.
A standalone expansion: one trip episode + three regional event decks + its own phrase pack.
Locals speak clear international English (a little Italian, glossed). Americans speak American English.
Every line is written with its Chinese: L("English", "中文", ("surface", "chunk id", "这里的意思")).
"""
from story_kit import Story, L
from content_passport import card

CAST = {
    "theo": {"name": "Theo", "bio": "33, from Providence, Rhode Island. Runs a sandwich shop. In Sicily to figure out his grandfather's arancini recipe.", "color": "#2E7D6B", "rel": "travel",
             "reg": ["casual", "playful", "neutral", "intimate", "polite"]},
    "salvo": {"name": "Salvo", "bio": "Palermo taxi driver. Has a cousin in Brooklyn and an opinion about everything.", "color": "#B8860B", "rel": "service", "reg": ["casual", "neutral", "polite"]},
    "rosa": {"name": "Rosa", "bio": "Hotel front desk, Palermo. Apologizes with style.", "color": "#B5523B", "rel": "service", "reg": ["neutral", "polite", "casual"]},
    "pina": {"name": "Zia Pina", "bio": "Rosa's aunt. Owns a pastry shop. Says very little, gives you a lot.", "color": "#C77D8A", "rel": "host", "reg": ["neutral", "polite", "casual"]},
    "enzo": {"name": "Enzo", "bio": "Arancine stand, Ballarò market. Sings his prices.", "color": "#D2691E", "rel": "service", "reg": ["casual", "neutral"]},
    "concetta": {"name": "Concetta", "bio": "Runs a B&B in Cefalù. Learned English from American TV. Will feed you.", "color": "#8E5BA6", "rel": "host", "reg": ["casual", "neutral", "polite", "playful"]},
    "nico": {"name": "Nico", "bio": "Concetta's grandson, 17. Perfect English from video games. Professionally unimpressed.", "color": "#3D7EA6", "rel": "host", "reg": ["casual", "playful", "slang", "neutral"]},
    "rosaria": {"name": "Zia Rosaria", "bio": "Concetta's sister. Asks the questions everyone else is too polite to ask.", "color": "#A0522D", "rel": "host", "reg": ["casual", "neutral"]},
    "margaret": {"name": "Margaret", "bio": "71, from Minneapolis. Travels alone every Christmas.", "color": "#5E8C61", "rel": "stranger", "reg": ["neutral", "polite", "casual", "playful"]},
    "priya": {"name": "Priya", "bio": "Travel writer from Austin. Always on deadline, always in a café.", "color": "#7A5BA6", "rel": "travel", "reg": ["casual", "playful", "neutral"]},
    "maya": {"name": "Maya", "bio": "Your best friend, texting from Denver.", "color": "#E07A5F", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral", "intimate"]},
    "local": {"name": "Local", "bio": "", "color": "#6B7280", "rel": "stranger", "reg": ["neutral", "casual", "polite"]},
    "clerk": {"name": "Gate agent", "bio": "", "color": "#6B7280", "rel": "service", "reg": ["neutral", "polite", "work"]},
}
TEXT = {"mail": {"subject": "", "via": "Text"}}


def trip():
    s = Story(id="passport-sicily", type="episode", world="passport", version=1, rev=0, order=2, replayable=True,
              title="Sicily in Winter", tagline="Five days, three cities, one very important cannoli.", when="December 22",
              special="Passport special", cast=CAST, rel="travel", start="start",
              resources={"budget": 280, "energy": 4},
              stops=[{"id": "palermo", "name": "Palermo"}, {"id": "cefalu", "name": "Cefalù"}, {"id": "catania", "name": "Catania"}])

    # ------------------------------------------------------------ Day 1 · Palermo · Finally made it
    s.scene("start", [
        L("December 22, 6:40 PM. Palermo airport.", "12月22日，晚上6:40。巴勒莫机场。"),
        L("Your bag made it. Your patience barely did. Outside, the air smells like rain, jet fuel and — somehow — fried dough.",
          "你的行李到了。你的耐心勉强撑住了。外面的空气里有雨水、航空燃油的味道——不知怎么的，还有炸面团的香味。",
          ("barely did", "barely", "勉强做到；差一点就没撑住。")),
        L("A handwritten sign is taped to the bus stop: SCIOPERO OGGI — STRIKE TODAY. Someone has added a sad face.",
          "公交站贴着一张手写告示：SCIOPERO OGGI——今日罢工。有人在下面补画了一个哭脸。",
          ("STRIKE TODAY", "strike", "罢工。在意大利，交通罢工并不少见。")),
    ], "meet", {"stop": "palermo"})
    s.chat("meet", [
        ("theo", L("Please tell me that sign doesn't mean what I think it means.", "拜托告诉我，那张告示不是我想的那个意思。",
                   ("Please tell me", "please-tell-me", "带着绝望的幽默：千万别是……"))),
        ("theo", L("Hi. Theo. I've been in Sicily for forty minutes and I already lost a fight with a vending machine.", "嗨，我是 Theo。我到西西里才四十分钟，已经跟一台自动售货机打输了。",
                   ("lost a fight with", "lost-a-fight", "自嘲：被一样东西打败了。"))),
    ], "one_taxi")
    s.scene("one_taxi", [L("There is exactly one taxi left at the stand. You both look at it. Then at each other.", "出租车站只剩一辆车。你们俩看着它，然后看向对方。")], "c1")
    s.choice("c1", [
        (L("Want to split it? I'm going to the old town.", "要不要拼车？我去老城。", ("split it", "p.split", "分摊车费——这次是跟陌生人。")),
         "share", {"tone": "practical", "fx": {"budget": -20}, "set": {"theo": "met"}, "note": "−€20 (half the fare)"}),
        (L("It's all yours. I'll figure something out.", "让给你吧。我自己想办法。", ("It's all yours", "all-yours", "大方地让出。"), ("figure something out", "p.figure-it-out", "自己想办法解决。")),
         "giveup", {"tone": "generous", "set": {"theo": "kind"}}),
        (L("Rock, paper, scissors for it?", "石头剪刀布决定？", ("Rock, paper, scissors", "rps", "用猜拳决定——陌生人之间开玩笑的方式。")),
         "rps", {"tone": "playful", "set": {"theo": "playful"}}),
    ], prompt="One taxi, two strangers")
    s.chat("share", [
        ("salvo", L("Two people, one taxi, same direction. Is a Christmas miracle!", "两个人，一辆车，同一个方向。这是圣诞奇迹！",
                    ("Is a Christmas miracle", "christmas-miracle", "司机的国际英语省掉了 it——听得懂就好，不必纠正。"))),
        ("theo", L("Forty to the center, he says. Twenty each? Deal?", "他说到市中心四十。一人二十？成交吗？", ("Deal?", "deal", "成交吗？"))),
    ], "ride")
    s.chat("giveup", [
        ("theo", L("Seriously? You're a lifesaver.", "真的吗？你真是救星。", ("You're a lifesaver", "lifesaver", "Office Hours 里 Linda 也这么说过——这次是陌生人。"),
                   alts=[L("Seriously? I owe you one.", "真的吗？我欠你个人情。", ("I owe you one", "owe-you-one", "陌生人之间也会这样道谢。"))])),
    ], "giveup2")
    s.scene("giveup2", [L("The taxi pulls away. Then stops. Then reverses, very fast, the way only Palermo taxis reverse.", "出租车开走了。然后停下。然后飞快地倒了回来——只有巴勒莫的出租车会这样倒车。")], "giveup3")
    s.chat("giveup3", [
        ("salvo", L("Signorina! He says you come too. Same price. I'm not a monster.", "小姐！他说你也一起来。价钱一样。我又不是坏人。",
                    ("I'm not a monster", "not-a-monster", "玩笑话：我又不是没良心。"))),
        ("theo", L("I can't let you stand in the rain. I'm from Rhode Island. We have rules.", "我不能让你站在雨里。我是罗德岛来的。我们有规矩的。")),
    ], "ride", )
    s.nodes["giveup3.2"]["fx"] = {"budget": -20}
    s.scene("rps", [L("You throw rock. He throws scissors. He looks personally betrayed.", "你出石头。他出剪刀。他一脸被背叛的表情。",
                      ("personally betrayed", "personally", "夸张地说“好像是冲我来的”。"))], "rps2")
    s.chat("rps2", [
        ("theo", L("Best two out of three? …No? Okay. Can I at least share it with you?", "三局两胜？……不行？好吧。那我至少能跟你拼个车吧？",
                   ("Best two out of three", "best-of-three", "输了想再来——三局两胜。"))),
    ], "ride")
    s.nodes["rps2"]["fx"] = {"budget": -20}

    s.chat("ride", [
        ("salvo", L("First time in Palermo? Okay. Rule number one: in Palermo, red light is a suggestion.", "第一次来巴勒莫？好。第一条规矩：在巴勒莫，红灯只是个建议。",
                    ("is a suggestion", "a-suggestion", "玩笑：规则只是“建议”，大家不太遵守。"))),
        ("salvo", L("My cousin lives in Brooklyn thirty years. He says New York is like Palermo, but with more rules.", "我表哥在布鲁克林住了三十年。他说纽约跟巴勒莫一样，就是规矩多一点。")),
        ("theo", L("What's the first thing I should eat here?", "我在这儿第一个该吃什么？")),
        ("salvo", L("Arancina. With an A. If somebody says arancino with an O, they are from Catania and you cannot trust them.",
                    "Arancina（炸饭团）。结尾是 A。要是有人说 arancino，结尾是 O，那他是卡塔尼亚人，你可不能相信他。")),
        ("salvo", L("And you, signorina? What brings you to Sicily at Christmas?", "你呢，小姐？圣诞节怎么来西西里了？",
                    ("What brings you to", "what-brings-you", "问来意的礼貌说法，比 why are you here 友好得多。"))),
    ], "c2")
    s.choice("c2", [
        (L("Honestly? I needed a break, and I've never seen Christmas by the sea.", "说实话？我需要休息一下，而且我从没在海边过过圣诞。",
           ("Honestly?", "honestly", "先铺垫，再说真心话。"), ("I needed a break", "needed-a-break", "需要歇一歇、换个环境。")), "why_a", {"tone": "honest", "set": {"why": "break"}}),
        (L("Food. Mostly food. Not gonna lie.", "吃。主要是为了吃。不骗你。", ("Not gonna lie", "p.ngl", "ngl 的完整说法。")), "why_b", {"tone": "funny", "set": {"why": "food"}}),
        (L("I wanted to be somewhere nobody knows me for a week.", "我想去一个没人认识我的地方待一周。"), "why_c", {"tone": "open", "set": {"why": "away"}}),
    ], prompt="Salvo wants to know")
    s.chat("why_a", [("salvo", L("By the sea at Christmas! Bellissimo. Bring a jacket. The sea doesn't care that it's Christmas.", "海边过圣诞！太美了。带件外套。大海可不管今天是不是圣诞节。"))], "theo_why")
    s.chat("why_b", [("salvo", L("Ah, an honest person! Finally. In Sicily, food is not a hobby. Is a religion.", "啊，一个诚实的人！终于来了一个。在西西里，吃不是爱好，是信仰。",
                              alts=[L("Ah, an honest person! For real. In Sicily, food is not a hobby. Is a religion.", "啊，一个诚实的人！真的。在西西里，吃不是爱好，是信仰。", ("For real", "for-real", "司机也会说——表示“真的”。"))]))], "theo_why")
    s.chat("why_c", [
        ("salvo", L("Ha! In Palermo, after one day everybody knows you. After two days, they know your mother.", "哈！在巴勒莫，一天后大家就都认识你了。两天后，他们连你妈妈都认识了。")),
        ("theo", L("That's… actually really relatable.", "这个……其实挺能理解的。", ("relatable", "relatable", "让人有共鸣的。"))),
    ], "theo_why")
    s.chat("theo_why", [
        ("theo", L("I'm here to figure out my grandfather's arancini recipe. He never wrote it down, and my sandwich shop kind of depends on it.",
                   "我是来弄清楚我爷爷的炸饭团配方的。他从来没写下来，而我的三明治店有点全靠它了。",
                   ("figure out", "p.figure-it-out", "弄明白、想出办法。"), ("kind of", "kind-of", "轻描淡写——其实压力挺大。"))),
        ("theo", L("So, no pressure.", "所以，没什么压力。", ("no pressure", "p.no-pressure", "反话：压力很大。"),
                   alts=[L("So, you know. Low stakes.", "所以你懂的。风险不大。", ("Low stakes", "low-stakes", "反话：其实事关重大。"))])),
    ], "drop")
    s.chat("drop", [
        ("salvo", L("Here. Old town. Merry Christmas. And don't buy anything next to the cathedral — is double price.", "到了。老城。圣诞快乐。还有，别在大教堂旁边买东西——价格翻倍。",
                    ("double price", "double-price", "游客区的“双倍价”。"))),
        ("theo", L("Hey — if you end up at Ballarò market tomorrow, look for the guy failing at arancini. That'll be me.", "嘿——如果你明天去了 Ballarò 市场，找那个在炸饭团上屡战屡败的人。那就是我。",
                   ("end up at", "end-up", "最后（不一定是计划好的）去了某处。"))),
    ], "c3")
    s.choice("c3", [
        (L("I might. Save me one.", "说不定。给我留一个。", ("Save me one", "save-me-one", "给我留一个——轻松友好，也带点期待。")), "hotel", {"tone": "warm", "set": {"theo_warm": 1}}),
        (L("Good luck with the recipe. Really.", "祝你配方顺利。真心的。"), "hotel", {"tone": "polite", "set": {"theo_warm": 0}}),
        (L("Only if you're buying.", "前提是你请客。", ("Only if you're buying", "only-if", "开玩笑地提条件——有点调情的味道。")), "hotel", {"tone": "teasing", "set": {"theo_warm": 2}}),
    ], prompt="Goodbye for now?")

    # ------------------------------------------------------------ That's not the room I booked
    s.scene("hotel", [
        L("Hotel Ballarò Suites. The photos online showed a balcony and a lemon tree.", "Ballarò 套房酒店。网上的照片里有阳台，还有一棵柠檬树。"),
        L("The woman at the desk is already apologizing before you reach her.", "你还没走到前台，前台的女士就已经在道歉了。"),
    ], "rosa1")
    s.chat("rosa1", [
        ("rosa", L("Buonasera! You are Narak? Okay. So. There is a small problem with your room.", "晚上好！你是 Narak？好。那个。你的房间有个小问题。")),
        ("rosa", L("A pipe decided to explode this afternoon. Very dramatic. The room is now, how do you say… a swimming pool.", "今天下午一根水管决定爆炸。非常戏剧化。那间房现在成了，怎么说来着……一个游泳池。")),
        ("rosa", L("I have another room for you. In the back. Very quiet. Also very small. And no window.", "我给你另一间房。在后面。很安静。也很小。而且没有窗户。")),
    ], "c4")
    s.choice("c4", [
        (L("I understand things happen. But I booked a balcony — is there any way you could give me a discount?", "我理解意外难免。但我订的是带阳台的房间——有没有可能给我打个折？",
           ("things happen", "things-happen", "表示理解，不发脾气。"), ("is there any way you could", "p.is-there-any-way", "Passport 第一趟旅行里你也这样问过售票员。")),
         "rosa_disc", {"tone": "polite & firm", "fx": {"budget": 30}, "note": "+€30 back"}),
        (L("No window? I'm sorry, that's not going to work for me. What else do you have?", "没窗户？抱歉，这样我不太能接受。还有别的吗？",
           ("that's not going to work for me", "not-going-to-work", "礼貌但坚定地拒绝，不带火气。")), "rosa_more", {"tone": "firm"}),
        (L("Honestly, after today, I'd sleep in a closet. It's fine.", "说实话，折腾了一天，让我睡壁橱都行。没关系。"), "rosa_fine", {"tone": "easygoing", "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Not the room you booked")
    s.chat("rosa_disc", [
        ("rosa", L("Of course. Thirty euros back, and breakfast is on us.", "当然。退你三十欧，早餐我们请。", ("is on us", "on-us", "我们请客。"))),
        ("rosa", L("And… wait. There is one more option. But it's a little strange.", "还有……等等。还有一个选择。不过有点奇怪。")),
    ], "pina_offer")
    s.chat("rosa_more", [("rosa", L("You're right. Okay. There is one more option. But it's a little strange.", "你说得对。好。还有一个选择。不过有点奇怪。",
                                 alts=[L("That's fair. Okay. There is one more option. But it's a little strange.", "这很合理。好。还有一个选择。不过有点奇怪。", ("That's fair", "p.fair", "前台也会用这句承认你说得有道理。"))]))], "pina_offer")
    s.scene("rosa_fine", [L("The room is the size of an elevator. You fall asleep before you finish deciding whether that bothers you.", "房间只有电梯那么大。你还没想好介不介意，就已经睡着了。")], "ev1")
    s.chat("pina_offer", [
        ("rosa", L("My aunt Pina has a room above her pastry shop, two streets from here. Old. Beautiful. At six in the morning it smells like sugar.",
                   "我姑姑 Pina 在她的糕点店楼上有个房间，离这儿两条街。老房子。很美。早上六点满屋子都是糖的香味。",
                   ("two streets from here", "two-streets-over", "第一趟旅行里也有人这样给你指路。"))),
        ("rosa", L("Same price. She doesn't speak much English. She doesn't speak much at all, actually.", "价格一样。她英语说得不多。其实她什么都说得不多。")),
    ], "c4b")
    s.choice("c4b", [
        (L("A room that smells like sugar? Say no more.", "一个满是糖香味的房间？不用再说了。", ("Say no more", "say-no-more", "“不用说了，我同意”，热情地答应。")), "pina", {"tone": "yes", "set": {"pina": True}}),
        (L("Thanks, but I'll stay here. I just want to sleep.", "谢谢，不过我就住这儿吧。我只想睡觉。"), "rosa_fine", {"tone": "tired", "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Zia Pina's room?")
    s.scene("pina", [
        L("Zia Pina is small, silver-haired and covered in powdered sugar. She looks at your suitcase, then at you, then hands you a key and a cannolo.", "Pina 姑姑个子小小的，一头银发，满身糖粉。她看看你的行李箱，又看看你，然后递给你一把钥匙和一个奶油卷。"),
    ], "pina2")
    s.chat("pina2", [
        ("pina", L("Eat. Then sleep.", "吃。然后睡。")),
        ("me", L("Thank you so much. Grazie.", "非常感谢。谢谢。")),
        ("pina", L("Mm.", "嗯。")),
    ], "ev1")
    s.event("ev1", "sicily-palermo", "day2")

    # ------------------------------------------------------------ Day 2 · I'll have what she's having
    s.scene("day2", [
        L("December 23. Ballarò market. Vendors don't say their prices — they sing them.", "12月23日。Ballarò 市场。摊贩们不是在报价——是在唱价钱。"),
        L("Lemons the size of your fist. Fried chickpea fritters in paper cones. A man frying something in a pot older than both of you.", "拳头那么大的柠檬。纸筒里装着炸鹰嘴豆饼。一个男人在一口比你们俩年纪加起来还老的锅里炸着什么。"),
        L("At the arancine stand, someone familiar is arguing with a vendor and losing.", "炸饭团摊前，一个眼熟的人正在跟摊主争论，而且正在输。"),
    ], "market")
    s.chat("market", [
        ("theo", L("Taxi friend! Okay. Okay. I've eaten six. For research. I can't feel my legs.", "拼车朋友！好。好。我已经吃了六个了。为了研究。我腿都没知觉了。")),
        ("enzo", L("You want ham and cheese, or meat ragù? Or both. Is Christmas.", "你要火腿奶酪的，还是肉酱的？还是两个都要。圣诞节嘛。")),
    ], "c5")
    s.choice("c5", [
        (L("I'll have what she's having.", "她吃什么，我就要什么。", ("I'll have what she's having", "have-what", "点别人正在吃的东西——还是一句有名的电影台词。")),
         "spleen", {"tone": "adventurous", "fx": {"budget": -4, "energy": 1}, "set": {"brave": True}, "note": "−€4 · +1 energy"}),
        (L("One arancina with ragù, please. With an A.", "一个肉酱炸饭团，谢谢。结尾是 A 的那种。"), "arancina", {"tone": "local", "fx": {"budget": -3}, "set": {"with_a": True}, "note": "−€3"}),
        (L("Can I try a little of everything? I'm on a budget, but I'm very hungry.", "我能每样都尝一点吗？我预算有限，但我真的很饿。",
           ("on a budget", "on-a-budget", "预算有限。")), "tasting", {"tone": "honest", "fx": {"budget": -8, "energy": 1}, "note": "−€8 · +1 energy"}),
    ], prompt="Lunch at Ballarò")
    s.chat("spleen", [
        ("enzo", L("Pani câ meusa! Spleen sandwich. Very Palermo. Very brave.", "脾脏包！猪脾三明治。很巴勒莫。很勇敢。")),
        ("theo", L("Wait. Did he just say spleen?", "等等。他刚才说的是脾脏吗？")),
    ], "spleen2")
    s.scene("spleen2", [L("It is, honestly, delicious. You decide not to look up what a spleen does.", "说实话，真的很好吃。你决定不去查脾脏是干什么的。",
                          ("look up", "look-up", "查一下。"))], "theo_talk")
    s.chat("arancina", [
        ("enzo", L("She knows! She knows! Bravissima. This one is on me.", "她懂！她懂！太棒了。这个算我的。", ("on me", "thats-on-me", "我请客。"))),
    ], "theo_talk")
    s.nodes["arancina"]["fx"] = {"budget": 3}
    s.chat("tasting", [("enzo", L("A little of everything! Okay. Sit. Don't move. I bring.", "每样一点！好。坐。别动。我来端。"))], "theo_talk")
    s.chat("theo_talk", [
        ("theo", L("These are good. But my grandfather's were better. I just can't figure out why.", "这些不错。但我爷爷做的更好。我就是想不出为什么。")),
        ("theo", L("He'd make them every Christmas Eve. The whole building would show up.", "他每年平安夜都做。整栋楼的人都会来。")),
    ], "c6")
    s.choice("c6", [
        (L("Why don't you just ask Enzo? Worst case, he says no.", "你干嘛不直接问 Enzo？最坏也就是他拒绝你。", ("Worst case", "worst-case", "最坏的情况。")), "ask_enzo", {"tone": "practical", "set": {"clue_enzo": True}}),
        (L("Maybe it's not the recipe. Maybe it's that he made them.", "也许不是配方的问题。也许是因为那是他做的。"), "deep", {"tone": "thoughtful", "set": {"theo_deep": True}}),
        (L("You've eaten six. I think you need a nap, not a recipe.", "你已经吃了六个了。我觉得你需要的是午觉，不是配方。"), "nap", {"tone": "funny"}),
    ], prompt="Theo's recipe problem")
    s.chat("ask_enzo", [
        ("theo", L("…okay. Enzo? Quick question. What makes yours different?", "……好吧。Enzo？问个问题。你的为什么不一样？", ("Quick question", "quick-question", "Office Hours 里 Amara 也总这么开头。"))),
        ("enzo", L("Saffron, of course. And my mother put a little cinnamon in the ragù. Don't tell anybody. Is a secret.", "当然是藏红花。还有我妈妈会在肉酱里放一点肉桂。别告诉别人。这是秘密。")),
        ("theo", L("Cinnamon. CINNAMON. I owe you one.", "肉桂。肉桂！我欠你一个人情。", ("I owe you one", "owe-you-one", "Ethan 在 Text Me 里也这么说过。"))),
    ], "train_q")
    s.chat("deep", [
        ("theo", L("…okay, that one got to me.", "……好吧，这句话戳中我了。", ("got to me", "get-to-someone", "Maya 在宜家那集也用过这个说法。"))),
        ("theo", L("You're right. I'm not trying to make arancini. I'm trying to make Christmas at his place.", "你说得对。我不是想做炸饭团。我是想重新做出他家的圣诞节。")),
    ], "train_q")
    s.chat("nap", [("theo", L("That's the most reasonable thing anyone has said to me in Sicily.", "这是我在西西里听到最合理的一句话了。",
                           alts=[L("Okay, fair. That's the most reasonable thing anyone has said to me in Sicily.", "好吧，有道理。这是我在西西里听到最合理的一句话了。", ("fair", "p.fair", "他接受了你的玩笑。"))]))], "train_q")
    s.chat("train_q", [
        ("theo", L("I'm taking the train to Cefalù tomorrow morning. My grandfather's from a village up in the hills there. You?", "我明天早上坐火车去切法卢。我爷爷是那边山里一个村子的人。你呢？")),
    ], "c7")
    s.choice("c7", [
        (L("Me too. But I like trains alone. See you there, maybe?", "我也去。不过我喜欢一个人坐火车。到时候见，说不定？"), "eve2", {"tone": "independent", "set": {"theo_train": "maybe"}}),
        (L("Same, actually. Want some company on the train?", "其实我也去。火车上要不要做个伴？", ("Want some company", "want-company", "主动提出陪伴，自然又友好。")), "eve2", {"tone": "warm", "set": {"theo_train": "yes"}}),
        (L("Cefalù, yes. But I'm keeping my options open.", "是去切法卢。不过我还没定下来。", ("keeping my options open", "options-open", "不把话说死。")), "eve2", {"tone": "mysterious", "set": {"theo_train": "no"}}),
    ], prompt="Tomorrow")
    s.scene("eve2", [
        L("Evening. Via Maqueda is a river of people under Christmas lights. A band of bagpipers in sheepskin vests walks past, playing a song older than the street.",
          "傍晚。马奎达大街在圣诞灯下像一条人流的河。一支穿羊皮背心的风笛手乐队走过，吹着一首比这条街还古老的曲子。"),
    ], "ev2")
    s.event("ev2", "sicily-palermo", "maya_gate")
    s.gate("maya_gate", ["pina"], "pina_night", "maya")
    s.scene("pina_night", [L("Back at Zia Pina's, there's a plate on your bed: two cassatelle and a note in careful English. TOMORROW TRAIN. YOU TAKE.", "回到 Pina 姑姑家，你床上放着一个盘子：两个乳清奶酪小点心，还有一张用工整英文写的字条：明天火车。你带着。")], "maya", {"set": {"pina_box": True}})
    s.chat("maya", [
        ("maya", L("ok where are you. send proof", "好，你在哪。发证据", ("send proof", "send-proof", "朋友之间“发照片证明”。")), TEXT),
        ("maya", L("pics or it didn't happen", "没图没真相", ("pics or it didn't happen", "pics-or", "Maya 在灯笼之夜那集也这么说过。")), TEXT),
    ], "c_maya")
    s.choice("c_maya", [
        (L("(send a photo: bagpipers under Christmas lights)", "（发一张照片：圣诞灯下的风笛手）"), "maya_a", {"tone": "photo"}),
        (L("I ate a spleen sandwich. I regret nothing.", "我吃了个猪脾三明治。毫不后悔。", ("I regret nothing", "regret-nothing", "夸张地表示“我一点都不后悔”。")), "maya_b", {"tone": "funny"}),
        (L("I shared a taxi with a guy from Rhode Island. that's the update", "我跟一个罗德岛来的男生拼了车。最新进展就这些", ("that's the update", "update", "最新进展。")), "maya_c", {"tone": "spill", "set": {"told_maya_theo": True}}),
    ], prompt="Reply to Maya")
    s.chat("maya_a", [("maya", L("BAGPIPES?? in ITALY?? I need to see this with my own eyes", "风笛？？在意大利？？我得亲眼看看"), TEXT)], "day3")
    s.chat("maya_b", [("maya", L("I have so many questions and I want none of the answers", "我有一大堆问题，但一个答案都不想听",
                                 alts=[L("I need a debrief. later. full details. actually no details", "我要听完整汇报。晚点。所有细节。算了，别给细节", ("I need a debrief", "debrief", "Maya 想听八卦时的老词。"))]), TEXT)], "day3")
    s.chat("maya_c", [
        ("maya", L("excuse me?? that is NOT \"the update\". that is a whole new season", "你说什么？？这不叫“最新进展”。这是新的一季"), TEXT),
        ("maya", L("keep me posted or I riot", "有进展随时告诉我，不然我就闹", ("keep me posted", "keep-me-posted", "Maya 第一季就说过——她一点没变。")), TEXT),
    ], "day3")

    # ------------------------------------------------------------ Day 3 · Cefalù · train
    s.scene("day3", [
        L("December 24, 9:10 AM. The train to Cefalù hugs the coast so closely you could touch the sea if the window opened. It doesn't.",
          "12月24日，上午9:10。开往切法卢的火车紧贴着海岸线，要是窗户能打开，你伸手就能摸到海。可惜打不开。"),
    ], "tgate", {"stop": "cefalu"})
    s.gate("tgate", ["theo_train=yes"], "train_theo", "train_solo")
    s.gate("train_solo", ["pina_box"], "box", "ev3")
    s.scene("box", [L("You open Zia Pina's box somewhere around Termini Imerese. Ricotta, sugar, a hint of orange. The lady across from you nods, approvingly, like you passed a test.",
                      "火车开到泰尔米尼伊梅雷塞附近时，你打开了 Pina 姑姑的盒子。乳清奶酪、糖，还有一点橙子的香味。对面的老太太赞许地点点头，好像你通过了某种考试。",
                      ("passed a test", "passed-a-test", "通过了考验——别人认可了你。"))], "ev3", {"fx": {"energy": 1}})
    s.chat("train_theo", [
        ("theo", L("Okay. Train game. You ask me anything, I answer honestly. Then it's my turn.", "好。火车游戏。你随便问我，我老实回答。然后轮到我。")),
    ], "c8")
    s.choice("c8", [
        (L("What's the most embarrassing thing that's ever happened at your shop?", "你店里发生过最尴尬的事是什么？"), "tq_a", {"tone": "fun"}),
        (L("Why does this recipe matter so much to you?", "这个配方为什么对你这么重要？"), "tq_b", {"tone": "deep", "set": {"theo_deep": True}}),
        (L("Do you always share taxis with strangers?", "你总是跟陌生人拼车吗？"), "tq_c", {"tone": "flirty", "set": {"theo_flirt": True}}),
    ], prompt="Ask Theo anything")
    s.chat("tq_a", [
        ("theo", L("A food critic came in, and my cousin Danny told him our meatballs were \"mostly beef.\" Mostly.", "有个美食评论家来店里，我表弟 Danny 跟他说我们的肉丸“主要是牛肉”。主要。")),
        ("theo", L("The review was titled \"Mostly Beef.\" It's framed above the register.", "那篇评论的标题就叫《主要是牛肉》。现在裱起来挂在收银台上方。")),
    ], "tturn")
    s.chat("tq_b", [
        ("theo", L("He raised me after my parents split up. The shop was his before it was mine.", "我爸妈分开后是他把我带大的。那家店先是他的，后来才是我的。")),
        ("theo", L("Business is rough. If I can make his arancini right, maybe people come back. Maybe I feel less like I'm losing his place.", "生意不好做。如果我能把他的炸饭团做对，也许客人会回来。也许我就不会觉得自己在一点点失去他的地方。",
                   ("Business is rough", "rough", "生意很难。"))),
    ], "tturn")
    s.chat("tq_c", [
        ("theo", L("Honestly? Never. You're the first.", "说实话？从来没有。你是第一个。")),
        ("theo", L("For the record, I would've given you the taxi.", "郑重声明，我本来会把车让给你的。", ("For the record", "for-the-record", "Ethan 也爱用这句为自己辩护。"))),
    ], "tturn")
    s.chat("tturn", [("theo", L("My turn. What do you miss most when you're far from home?", "轮到我了。你离家很远的时候，最想念什么？"))], "c9")
    s.choice("c9", [
        (L("My mom's dumplings. Every New Year, the whole family folds them together.", "我妈包的饺子。每年过年，全家一起包。"), "ta_a", {"tone": "warm", "set": {"theo_close": True}}),
        (L("Honestly? Speaking my own language without thinking about it.", "说实话？不用想就能说自己的母语。"), "ta_b", {"tone": "honest", "set": {"theo_close": True}}),
        (L("Nothing. I'm a free spirit.", "什么都不想。我是自由的灵魂。", ("free spirit", "free-spirit", "无拘无束的人——这里是在开玩笑。")), "ta_c", {"tone": "joking"}),
    ], prompt="Theo's question")
    s.chat("ta_a", [("theo", L("Okay, now I want dumplings. And I'm full of arancini. That's how good you made that sound.", "好了，现在我想吃饺子了。我肚子里还全是炸饭团呢。你说得就是这么香。"))], "ev3")
    s.chat("ta_b", [("theo", L("I never thought about that. Every conversation, you're doing it on hard mode.", "我从没想过这个。每一次对话，你都是在用困难模式。", ("on hard mode", "hard-mode", "游戏用语：用高难度模式进行。")))], "ev3")
    s.chat("ta_c", [("theo", L("That was a lie. I could see it. Your left eyebrow did something.", "你在撒谎。我看出来了。你的左眉毛动了一下。"))], "ev3")
    s.event("ev3", "sicily-cefalu", "concetta")

    # ------------------------------------------------------------ Cefalù · Concetta
    s.scene("concetta", [L("B&B La Rocca sits under a cliff the size of a cathedral. The door opens before you knock.", "La Rocca 民宿坐落在一座教堂那么大的悬崖下面。你还没敲门，门就开了。")], "con1")
    s.chat("con1", [
        ("concetta", L("Narak! Welcome, welcome. You are hungry. Don't say no — I can see it.", "Narak！欢迎欢迎。你饿了。别说不饿——我看得出来。")),
        ("nico", L("She says that to everyone. She said it to the plumber.", "她对谁都这么说。她对水管工也这么说过。")),
        ("concetta", L("And the plumber ate! Tonight is la Vigilia, Christmas Eve. You have plans?", "水管工也吃了！今晚是平安夜。你有安排吗？")),
    ], "c10")
    s.choice("c10", [
        (L("No plans, honestly. I was going to find a restaurant.", "说实话没安排。我本来打算找家餐馆。"), "inv_yes", {"tone": "honest", "set": {"vigilia": True}}),
        (L("I don't want to impose — it's a family night.", "我不想打扰——这是家人团聚的夜晚。", ("I don't want to impose", "impose", "礼貌的推辞：不想给人添麻烦。")), "inv_impose", {"tone": "polite", "set": {"vigilia": True}}),
        (L("That's so kind, but I think I need a quiet night.", "你真好，不过我想今晚安静地过。"), "inv_no", {"tone": "self-care", "set": {"vigilia": False}}),
    ], prompt="Christmas Eve plans?")
    s.chat("inv_yes", [("concetta", L("Restaurant? On Christmas Eve? No, no, no. You eat here. Eight o'clock.", "餐馆？平安夜？不不不。你在这儿吃。八点。",
                                  alts=[L("Restaurant? On Christmas Eve? No, no, no. You come over to my table. Eight o'clock.", "餐馆？平安夜？不不不。你来我家桌上吃。八点。", ("come over", "come-over", "Ethan 的新年计划那集也用过——这次是房东邀请你。"))]))], "gift")
    s.chat("inv_impose", [
        ("concetta", L("Impose? In this house, a guest at Christmas is good luck. You come. Eight o'clock.", "打扰？在这个家里，圣诞节有客人是好运。你来。八点。")),
        ("nico", L("You can't win. Nobody wins. Just say yes.", "你赢不了的。没人赢得了。答应就行。",
                   alts=[L("You can't win. Nobody wins. Just say yes. No pressure.", "你赢不了的。没人赢得了。答应就行。没压力哦。", ("No pressure", "p.no-pressure", "反话——Nico 很会用。"))])),
    ], "gift")
    s.scene("gift", [L("You have four hours and a Christmas Eve invitation. In Sicily, nobody arrives with empty hands.", "你还有四个小时，和一个平安夜的邀请。在西西里，没人空着手上门。",
                       ("arrives with empty hands", "empty-handed", "空着手去别人家做客。"))], "c10b")
    s.choice("c10b", [
        (L("A whole cassata from the best pastry shop in town.", "从镇上最好的糕点店买一整个卡萨塔蛋糕。"), "theo_inv", {"tone": "go big", "fx": {"budget": -35}, "set": {"gift": "cassata"}, "note": "−€35"}),
        (L("Flowers. Simple, but nice.", "一束花。简单，但体面。"), "theo_inv", {"tone": "simple", "fx": {"budget": -12}, "set": {"gift": "flowers"}, "note": "−€12"}),
        (L("The tin of jasmine tea you brought from home.", "你从家里带来的那罐茉莉花茶。"), "theo_inv", {"tone": "personal", "set": {"gift": "tea"}, "note": "free"}),
    ], prompt="Something to bring")
    s.chat("inv_no", [("concetta", L("Okay. But I leave a plate outside your door. You don't have to eat it. You will eat it.", "好吧。但我会在你门外放一盘吃的。你不用非得吃。你会吃的。"))], "beach")
    s.gate("theo_inv", ["theo_train=yes|maybe"], "theo_inv2", "beach")
    s.chat("theo_inv2", [
        ("concetta", L("And your friend? The tall one from the train station. Nico saw you.", "还有你的朋友呢？火车站那个高个子。Nico 看见你们了。")),
        ("nico", L("I see everything. It's a small town.", "我什么都看得见。这是个小镇。")),
    ], "c11")
    s.choice("c11", [
        (L("He's just someone I met on a taxi. I don't want to make it weird.", "他只是我拼车认识的人。我不想搞得太奇怪。", ("make it weird", "make-it-weird", "让场面变尴尬。")), "beach", {"tone": "careful"}),
        (L("He's looking for his grandfather's village. I'll ask him.", "他在找他爷爷的村子。我去问问他。"), "beach", {"tone": "yes", "set": {"theo_vigilia": True}}),
    ], prompt="Invite Theo?")

    # ------------------------------------------------------------ A stranger by the sea
    s.scene("beach", [
        L("3:30 PM. Cefalù beach in winter: chairs stacked and chained, the cathedral glowing behind you, the sea the color of slate.", "下午3:30。冬天的切法卢海滩：沙滩椅叠起来用铁链锁着，身后的大教堂在发光，大海是石板一样的灰色。"),
        L("One other person is sitting on the sand, writing in a notebook.", "沙滩上还坐着另一个人，正在一个笔记本上写东西。"),
    ], "sgate")
    s.gate("sgate", ["priya=friend"], "priya_beach", "margaret")
    s.chat("priya_beach", [
        ("priya", L("Narak?? No way. The Vienna opera crew!", "Narak？？不会吧。维也纳歌剧小分队！", ("No way", "p.no-way", "惊喜的“不会吧”。"))),
        ("priya", L("Small continent. Smaller island.", "大陆真小。岛更小。", ("Small continent", "small-continent", "Ljubljana 那顿晚饭上她也这么说过。"))),
        ("priya", L("I'm writing \"Sicily in Winter on a Budget.\" I'm in Catania on the 26th. Be my taste tester? I pay in granita.", "我在写《冬天穷游西西里》。26号我在卡塔尼亚。来当我的试吃员吧？报酬是冰沙。")),
    ], "c12")
    s.choice("c12", [
        (L("I'm down. Granita in December sounds illegal, which is why I'm in.", "我去。十二月吃冰沙听起来像违法的，所以我更要去。", ("I'm down", "p.im-down", "爽快答应。")), "beach_end", {"tone": "yes", "set": {"priya_catania": True}}),
        (L("Let me see how I feel after tonight. Can I text you?", "看我今晚之后状态怎么样吧。我给你发消息？"), "beach_end", {"tone": "maybe"}),
    ], prompt="Priya's offer")
    s.chat("margaret", [
        ("margaret", L("Don't mind me. I'm writing a letter to my husband.", "别管我。我在给我丈夫写信。", ("Don't mind me", "dont-mind-me", "“别在意我”，礼貌地让对方放松。"))),
        ("margaret", L("He passed six years ago. He loved this beach. So every Christmas, I come and tell him what's new.", "他六年前走了。他很喜欢这片海滩。所以每年圣诞节，我都来告诉他最近发生的事。",
                       ("He passed", "passed", "passed (away) 是“去世”的委婉说法。"))),
        ("margaret", L("Margaret. Minneapolis. Seventy-one. Don't look so worried — I'm having a lovely time.", "Margaret。明尼阿波利斯。七十一岁。别这么担心的样子——我过得很开心。")),
    ], "c13")
    s.choice("c13", [
        (L("That's beautiful. Thank you for telling me.", "这很美。谢谢你告诉我。"), "mg_a", {"tone": "warm", "set": {"margaret": True}}),
        (L("I'm sorry. What was he like?", "节哀。他是个什么样的人？", ("What was he like?", "whats-he-like", "问性格，不是问外表。")), "mg_b", {"tone": "curious", "set": {"margaret": True}}),
        (L("Is it hard? Being alone at Christmas?", "难受吗？一个人过圣诞？"), "mg_c", {"tone": "direct", "set": {"margaret": True}}),
    ], prompt="Margaret")
    s.chat("mg_a", [("margaret", L("You're sweet. He'd have liked you. He liked anyone who listened to his stories, so the bar was low.", "你真贴心。他会喜欢你的。谁听他讲故事他就喜欢谁，所以标准挺低的。",
                                   ("the bar was low", "bar-low", "标准不高——带着爱意的玩笑。")))], "mg_adv")
    s.chat("mg_b", [
        ("margaret", L("Loud. Terrible at directions. Refused to ask anyone. We once spent three hours lost in Palermo looking for a restaurant that had closed in 1987.", "嗓门大。不认路。死活不肯问人。有一次我们在巴勒莫迷路了三个小时，找一家1987年就关门的餐馆。")),
        ("margaret", L("Best night of the trip.", "那是整趟旅行最开心的一晚。")),
    ], "mg_adv")
    s.chat("mg_c", [("margaret", L("Some years. Not this one. I'm talking to you.", "有些年会。今年不会。我正在跟你聊天呢。"))], "mg_adv")
    s.chat("mg_adv", [
        ("margaret", L("Can I give you some unsolicited advice? Say yes to things this week. Even if they're weird.", "我能给你一个不请自来的建议吗？这周多答应一些事。哪怕很奇怪。",
                       ("unsolicited advice", "unsolicited", "“没人问我，但我想说”——Ethan 的奶酪观点也是这样开头的。"), ("Even if they're weird", "even-if", "你曾经对 Maya 说过几乎一模一样的话。"))),
    ], "beach_end")
    s.scene("beach_end", [L("The sun drops behind the headland. Somewhere above you, a church bell starts, and then another, and then the whole town is ringing.", "太阳沉到海岬后面。你头顶的某处，一座教堂的钟响了，接着又一座，然后整个小镇都响起了钟声。")], "vgate")
    s.gate("vgate", ["vigilia"], "vigilia", "quiet")

    # ------------------------------------------------------------ An unexpected Christmas
    s.scene("vigilia", [
        L("8:00 PM. Fourteen people, one table, no meat. Fried cardoons, baccalà, sfincione, oranges with fennel, and a lasagna that Concetta insists \"doesn't count.\"",
          "晚上8点。十四个人，一张桌子，没有肉。炸刺菜蓟、腌鳕鱼、西西里厚披萨、茴香拌橙子，还有一盘 Concetta 坚持说“不算数”的千层面。"),
    ], "gift_r", {"fx": {"energy": -1}})
    s.gate("gift_r", ["gift=cassata"], "gr_cassata", "gift_r2")
    s.gate("gift_r2", ["gift=tea"], "gr_tea", "gr_flowers")
    s.chat("gr_cassata", [("rosaria", L("A whole cassata! From Serio's! Okay. Now I like you.", "一整个卡萨塔！还是 Serio 家的！好。现在我喜欢你了。"))], "vg_theo")
    s.chat("gr_tea", [("concetta", L("Tea from China! Jasmine. I make it tomorrow for breakfast, and I think of you.", "中国来的茶！茉莉花。我明天早餐就泡，然后想着你。"))], "vg_theo")
    s.chat("gr_flowers", [("concetta", L("Flowers! You didn't have to. Nico, a vase. The good one.", "花！你太客气了。Nico，拿花瓶来。要好的那个。",
                                         ("You didn't have to", "didnt-have-to", "收礼时的客气话：“你太客气了”。")))], "vg_theo")
    s.gate("vg_theo", ["theo_vigilia"], "vg_theo2", "rosaria")
    s.chat("vg_theo2", [
        ("concetta", L("Your friend Theo! He eats like a Sicilian. I approve.", "你的朋友 Theo！他吃起来像西西里人。我认可了。")),
        ("theo", L("I've been adopted. I think. Nobody's explained anything to me.", "我好像被收养了。应该是吧。没人跟我解释过任何事。")),
        ("concetta", L("Your grandfather's village — Gratteri? My husband's mother was from Gratteri. Everybody there fries the rice twice. First small, then again.", "你爷爷的村子——是 Gratteri 吗？我丈夫的妈妈就是 Gratteri 人。那里的人炸饭团都炸两次。先小火，再炸一次。")),
        ("theo", L("Twice. He fried them TWICE. I've been doing this for eleven years.", "两次。他是炸两次的。我做了十一年了。")),
    ], "rosaria")
    s.nodes["vg_theo2.4"]["set"] = {"clue_twice": True}
    s.chat("rosaria", [
        ("rosaria", L("So. You have a boyfriend? A husband? No? Why not? You are so beautiful!", "那么。你有男朋友吗？丈夫呢？没有？为什么？你这么漂亮！")),
        ("nico", L("And this is why we don't bring friends home.", "这就是为什么我们从不带朋友回家。")),
    ], "c14")
    s.choice("c14", [
        (L("Not right now. I'm too busy eating your amazing food.", "目前没有。我忙着吃你们这些好吃的呢。"), "ro_a", {"tone": "funny"}),
        (L("Ha — that's a very personal question! But no.", "哈——这个问题很私人哦！不过没有。", ("that's a very personal question", "personal-question", "笑着划清界限，不扫兴。")), "ro_b", {"tone": "boundary"}),
        (L("It's… complicated.", "这个……有点复杂。", ("complicated", "complicated", "不想细说时的万能回答——但会勾起好奇。")), "ro_c", {"tone": "mysterious"}),
    ], prompt="Zia Rosaria wants to know")
    s.chat("ro_a", [("rosaria", L("Good answer! Eat. We find you a husband after dessert.", "回答得好！吃吧。吃完甜点我们给你找丈夫。"))], "toast")
    s.chat("ro_b", [("rosaria", L("Personal! In Sicily, nothing is personal. But okay. Okay.", "私人！在西西里，没有什么是私人的。不过好吧。好吧。"))], "toast")
    s.chat("ro_c", [("nico", L("Oh no. Now she'll ask questions for an hour.", "完了。现在她要问一个小时了。"))], "toast")
    s.chat("toast", [
        ("concetta", L("In this house, the guest makes the toast. Allora — speak!", "在这个家里，客人要祝酒。那么——请说吧！", ("Allora", "allora", "意大利语口头禅：“那么、好吧”。"))),
    ], "c15")
    s.choice("c15", [
        (L("To Concetta, who adopted a total stranger in under ten minutes.", "敬 Concetta，她不到十分钟就收养了一个完全的陌生人。"), "toast_a", {"tone": "funny", "set": {"toast": "funny"}}),
        (L("To family — the one you're born into, and the one you find at Christmas.", "敬家人——你出生的那个家，还有你在圣诞节找到的那个家。"), "toast_b", {"tone": "warm", "set": {"toast": "warm"}}),
        (L("First in Chinese, then English: 圣诞快乐 — Merry Christmas, and thank you for letting me feel at home tonight.", "先说中文，再说英文：圣诞快乐——谢谢你们让我今晚有家的感觉。",
           ("feel at home", "feel-at-home", "感觉像在家里一样自在。")), "toast_c", {"tone": "personal", "set": {"toast": "chinese"}}),
    ], prompt="Your toast")
    s.chat("toast_a", [("concetta", L("Nine minutes! I counted.", "九分钟！我算过。"))], "tombola")
    s.chat("toast_b", [("rosaria", L("Ma che bella! Now I cry. Pass the cannoli.", "说得太好了！我要哭了。把奶油卷递过来。"))], "tombola")
    s.chat("toast_c", [
        ("nico", L("Shèng… dàn… kuài lè? Did I say it right?", "圣……诞……快乐？我说对了吗？")),
        ("me", L("Honestly? Not bad at all.", "说实话？一点都不差。", ("Not bad at all", "not-at-all", "真心的称赞。"))),
        ("nico", L("Adding Chinese to my list. Right after Japanese and \"talking to girls.\"", "把中文加进我的清单。排在日语和“跟女生说话”后面。")),
    ], "tombola")
    s.scene("tombola", [
        L("After dinner comes tombola, a Sicilian bingo where every number has a nickname. 90 is \"fear.\" 47 is \"the dead man who talks.\" Zia Rosaria wins three times and accuses everyone of cheating.",
          "晚饭后是 tombola，一种西西里宾果游戏，每个数字都有外号。90是“害怕”。47是“会说话的死人”。Rosaria 姑姑赢了三次，还指责所有人作弊。"),
        L("At midnight, the bells start again. Concetta kisses you on both cheeks and calls you figlia mia — my daughter. Nobody translates. Nobody needs to.",
          "午夜，钟声再次响起。Concetta 亲了亲你的两边脸颊，叫你 figlia mia——我的女儿。没人翻译。也不需要。"),
    ], "terrace_gate", {"set": {"family": True}})
    s.gate("terrace_gate", ["theo_vigilia", "theo_close"], "terrace", "catania")
    s.scene("terrace", [L("12:20 AM. The terrace. The sea is invisible but loud. Theo hands you a coffee nobody asked for.", "凌晨12:20。露台。看不见大海，却听得见它的声音。Theo 递给你一杯没人要的咖啡。")], "terrace1")
    s.chat("terrace1", [("theo", L("Can I say something without making it weird?", "我能说句话但不把气氛搞尴尬吗？", ("making it weird", "make-it-weird", "把气氛搞尴尬。")))], "c16")
    s.choice("c16", [
        (L("If it's about arancini, yes.", "如果是关于炸饭团的，可以。"), "ter_b", {"tone": "deflect"}),
        (L("You can try.", "你可以试试。"), "ter_a", {"tone": "open"}),
    ], prompt="Theo, on the terrace")
    s.chat("ter_a", [("theo", L("This is the best Christmas I've had in years. And I'm pretty sure it's because of you.", "这是我这么多年来过得最好的一个圣诞节。而且我很确定，是因为你。"))], "c17")
    s.chat("ter_b", [
        ("theo", L("It's… partly about arancini.", "这个……部分是关于炸饭团的。")),
        ("theo", L("Okay, it's not. I'm really glad that taxi was the last one.", "好吧，不是。我真的很庆幸那是最后一辆出租车。")),
    ], "c17")
    s.choice("c17", [
        (L("Theo… I'm only here for five days.", "Theo……我只在这儿待五天。"), "ter_slow", {"tone": "careful", "set": {"romance": "careful"}}),
        (L("That's the limoncello talking.", "那是柠檬酒在说话。", ("That's the limoncello talking", "talking", "“是酒在说话”——用玩笑化解，也留了余地。")), "ter_joke", {"tone": "playful", "set": {"romance": "joke"}}),
        (L("Me too. More than I expected.", "我也是。比我预想的还要庆幸。"), "ter_yes", {"tone": "honest", "set": {"romance": "yes"}}),
    ], prompt="What do you say?")
    s.chat("ter_yes", [("theo", L("Okay. Good. Great. I'm going to stop talking now before I ruin it.", "好。很好。太好了。我现在闭嘴，免得把气氛毁了。"))], "catania")
    s.chat("ter_slow", [
        ("theo", L("I know. Me too. I'm not asking for anything. I just didn't want to not say it.", "我知道。我也是。我不是要你答应什么。我只是不想憋着不说。",
                   alts=[L("I hear you. Me too. I'm not asking for anything. I just didn't want to not say it.", "我明白。我也是。我不是要你答应什么。我只是不想憋着不说。", ("I hear you", "p.i-hear-you", "先接住你的顾虑。"))])),
    ], "catania")
    s.chat("ter_joke", [("theo", L("Some of it. Not all of it.", "一部分是。不全是。"))], "catania")
    s.scene("quiet", [
        L("You walk the seawall alone. Every window in Cefalù is lit and loud. Yours is the quiet one, and that turns out to be fine.", "你一个人沿着防波堤散步。切法卢的每一扇窗都亮着、热闹着。你的那扇是安静的，而这样其实也挺好。"),
        L("Outside your door: a plate of fried cardoons, two oranges and a note that says MANGIA.", "你门外放着：一盘炸刺菜蓟、两个橙子，还有一张写着 MANGIA（吃吧）的字条。"),
    ], "quiet2", {"fx": {"energy": 2}})
    s.chat("quiet2", [
        ("maya", L("merry christmas from denver 🎄 jordan made me wear a sweater with a light-up reindeer", "来自丹佛的圣诞快乐 🎄 Jordan 逼我穿了一件会发光的驯鹿毛衣"), TEXT),
        ("maya", L("are you ok over there? like, really?", "你在那边还好吗？我是说，真的好吗？", ("like, really?", "like-really", "第一季你也这样问过她。")), TEXT),
    ], "c_q")
    s.choice("c_q", [
        (L("honestly? yes. quiet, but good", "说实话？好。很安静，但挺好"), "catania", {"tone": "honest"}),
        (L("a little lonely. but the sea is helping", "有点孤单。不过大海在陪我", ("a little lonely", "a-little-lonely", "坦白但不夸大自己的情绪。")), "q_b", {"tone": "open"}),
    ], prompt="Reply to Maya")
    s.chat("q_b", [("maya", L("both can be true. call me tomorrow. I mean it", "两样可以同时成立。明天给我打电话。我是认真的",
                                ("both can be true", "both-true", "灯笼之夜那集她也说过。"), ("I mean it", "i-mean-it", "她是认真的。")), TEXT)], "catania")

    # ------------------------------------------------------------ Day 5 · Catania
    s.scene("catania", [
        L("December 26. Catania. Black lava stone, baroque churches, and Mount Etna wearing snow like a hat.", "12月26日。卡塔尼亚。黑色的熔岩石、巴洛克教堂，还有戴着雪帽的埃特纳火山。"),
    ], "arancino", {"stop": "catania"})
    s.chat("arancino", [
        ("local", L("Arancino! Hot arancino! With an O!", "炸饭团！热乎的炸饭团！结尾是 O 的！")),
    ], "c18")
    s.choice("c18", [
        (L("In Palermo they told me it's arancina. With an A.", "在巴勒莫他们告诉我是 arancina。结尾是 A。"), "ar_a", {"tone": "trouble"}),
        (L("One arancino, please. With an O. I'm neutral.", "一个 arancino，谢谢。结尾是 O。我保持中立。"), "ar_b", {"tone": "diplomatic", "fx": {"budget": -3}, "note": "−€3"}),
    ], prompt="The great debate")
    s.chat("ar_a", [
        ("local", L("Palermo! Of course Palermo told you that. In Palermo they also think they invented the sun.", "巴勒莫！巴勒莫当然会这么说。巴勒莫人还以为太阳是他们发明的呢。")),
        ("local", L("Here. Try. Free. Then you tell me who is right.", "给。尝尝。免费。然后你告诉我谁对。")),
    ], "ev4")
    s.chat("ar_b", [("local", L("Neutral! Like Switzerland. Okay, Switzerland, enjoy.", "中立！像瑞士一样。好吧，瑞士，慢用。"))], "ev4")
    s.event("ev4", "sicily-catania", "day5")
    s.gate("day5", ["priya_catania"], "priya_cat", "plan")
    s.chat("priya_cat", [
        ("priya", L("Taste tester! Okay. Granita and brioche at 10 AM. In December. Thoughts?", "试吃员！好。上午十点吃冰沙配布里欧修面包。十二月。说说感想？")),
        ("priya", L("I need one honest sentence for the article. No pressure.", "我需要一句真心话放进文章里。没压力哦。", ("No pressure", "p.no-pressure", "Priya 也爱说这句——这次是真的不急。"),
                    alts=[L("I need one honest sentence for the article. Take your time.", "我需要一句真心话放进文章里。慢慢想。", ("Take your time", "take-your-time", "Ethan 第一季也对你说过这句。"))])),
    ], "c19")
    s.choice("c19", [
        (L("It's like eating a cold cloud with a warm pillow.", "就像拿一个温暖的枕头配着一朵冰凉的云吃。"), "pq", {"tone": "poetic", "set": {"quote": "cloud"}}),
        (L("Ten out of ten. Would get brain freeze again.", "满分。愿意再被冻一次脑袋。", ("brain freeze", "brain-freeze", "吃冰太快导致的头痛。")), "pq", {"tone": "funny", "set": {"quote": "freeze"}}),
        (L("It tastes like someone's grandmother was right about everything.", "吃起来就像谁家的奶奶说的每一句话都是对的。"), "pq", {"tone": "warm", "set": {"quote": "grandma"}}),
    ], prompt="Your quote")
    s.chat("pq", [("priya", L("Stealing that. You're getting credited. Narak, traveler, professional taste tester.", "这句我拿走了。会署你的名。Narak，旅行者，专业试吃员。",
                              ("Stealing that", "stealing-that", "Maya 也这么夸过你。")))], "plan")
    s.nodes["pq"]["set"] = {"quoted": True}
    s.chat("plan", [("local", L("Etna trip! Snow, lava, volcano. Sixty-five euros, lunch included. Last spots for today!", "埃特纳火山一日游！雪、熔岩、火山。六十五欧，含午餐。今天最后几个名额！"))], "c20")
    s.choice("c20", [
        (L("Sign me up. When am I ever going to stand on a volcano in the snow again?", "给我报名。我这辈子什么时候还能再站在雪里的火山上？", ("Sign me up", "sign-me-up", "爽快报名。")),
         "etna", {"tone": "adventure", "fx": {"budget": -65, "energy": -2}, "set": {"etna": True}, "note": "−€65 · −2 energy"}),
        (L("I'll pass. I'd rather spend the day at the fish market and a long lunch.", "我就不去了。我宁愿在鱼市逛一天，再慢慢吃个午饭。", ("I'll pass", "p.ill-pass", "礼貌地拒绝。")),
         "slow", {"tone": "slow travel", "fx": {"budget": -25, "energy": 1}, "note": "−€25 · +1 energy"}),
        (L("Honestly? I'm wiped. Nap, then a walk.", "说实话？我累瘫了。先睡个午觉，再散散步。", ("I'm wiped", "wiped", "Maya 搬家后也这么说。")), "rest", {"tone": "rest", "fx": {"energy": 2}, "note": "+2 energy"}),
    ], prompt="Last full day")
    s.scene("etna", [
        L("At 1,900 meters, the snow is black on top and white underneath. The guide makes you hold your hand above a crack in the ground. It's warm. The mountain is breathing.",
          "海拔1900米，雪的表面是黑的，下面是白的。导游让你把手放在地上一道裂缝上方。是温热的。这座山在呼吸。"),
        L("You stand on a volcano in the snow. You'll never be able to explain this properly to anyone.", "你站在雪中的火山上。你永远没法跟任何人好好解释这种感觉。"),
    ], "lastnight")
    s.scene("slow", [L("The fish market is chaos: swordfish heads, men shouting, a bucket of water thrown exactly where you were standing one second ago. Lunch lasts three hours. Nobody rushes you.", "鱼市一片混乱：剑鱼头、吆喝的男人们，一桶水正好泼在你一秒钟前站的地方。午饭吃了三个小时。没人催你。")], "lastnight")
    s.scene("rest", [L("You sleep until the light turns gold, then walk Via Etnea with no destination. It's the most relaxed you've felt all year.", "你一觉睡到阳光变成金色，然后漫无目的地走在埃特纳大街上。这是你一整年里最放松的时刻。")], "lastnight")
    s.scene("lastnight", [L("Your last evening. On Via Etnea, a ceramics shop is still open. Hand-painted plates, lemon-yellow tiles, and ceramic heads crowned with fruit, staring at you.", "最后一个晚上。埃特纳大街上，一家陶瓷店还开着。手绘盘子、柠檬黄的瓷砖，还有戴着水果王冠的陶瓷人头像，正盯着你看。")], "c20b")
    s.choice("c20b", [
        (L("The big ceramic head. It's ridiculous. I need it.", "那个大陶瓷头像。很离谱。我需要它。"), "shop_big", {"tone": "splurge", "fx": {"budget": -85}, "set": {"vase": True}, "note": "−€85"}),
        (L("One small painted tile. For my desk.", "一块小小的手绘瓷砖。放在我桌上。"), "shop_small", {"tone": "sensible", "fx": {"budget": -15}, "note": "−€15"}),
        (L("Just looking, thank you!", "我只是看看，谢谢！", ("Just looking", "just-looking", "逛店时礼貌地告诉店员“只看看”。")), "shop_none", {"tone": "window shopping"}),
    ], prompt="One last souvenir?")
    s.chat("shop_big", [("local", L("Good choice. I wrap it like a baby. It will survive the plane. Probably.", "好眼光。我把它包得像个婴儿一样。它能撑过飞机的。大概吧。"))], "tcgate")
    s.chat("shop_small", [("local", L("Lemons! Good luck, good life. Is what we say.", "柠檬！好运，好生活。我们这儿都这么说。"))], "tcgate")
    s.chat("shop_none", [("local", L("Of course. Looking is free. Looking is how it starts.", "当然。看看不要钱。看着看着就开始了。"))], "tcgate")
    s.gate("tcgate", ["romance=yes|careful|joke"], "theo_cat", "day6")
    s.chat("theo_cat", [
        ("theo", L("I'm flying out of Catania too. Tomorrow at 3. You?", "我也从卡塔尼亚飞。明天下午三点。你呢？"), TEXT),
        ("me", L("1:40.", "1点40。")),
        ("theo", L("So we're both at the airport tomorrow. Like we started. Full circle.", "那我们明天都在机场。就像开始时一样。绕了一圈。", ("Full circle", "full-circle", "回到起点，首尾呼应。")), TEXT),
    ], "day6")

    # ------------------------------------------------------------ Day 6 · One last cannoli
    s.scene("day6", [
        L("December 27, 10:30 AM. Your flight leaves at 1:40. You have one thing left on your list.", "12月27日，上午10:30。你的航班1:40起飞。你的清单上只剩最后一件事。"),
        L("The most famous pastry shop in Catania has a line of twenty-five people, all of whom look like they've done this before.", "卡塔尼亚最有名的糕点店门口排着二十五个人的队，每个人看起来都是老手。"),
    ], "c21")
    s.choice("c21", [
        (L("Get in line. Some things are worth it.", "排队。有些东西值得等。"), "line", {"tone": "committed", "fx": {"energy": -1}, "set": {"line": True}, "note": "−1 energy"}),
        (L("Ask the woman at the end of the line: is it worth the wait?", "问问队尾的女士：值得排吗？", ("worth the wait", "worth-wait", "值得等吗？")), "askline", {"tone": "social"}),
        (L("Skip it. Airport now. Be a responsible adult.", "算了。现在就去机场。做个靠谱的大人。"), "skip", {"tone": "responsible"}),
    ], prompt="One last cannoli")
    s.chat("askline", [
        ("local", L("Worth it? Signorina, I come every Saturday for forty years. My doctor says stop. I say, doctor, you have tasted this?", "值不值得？小姐，我四十年来每个星期六都来。医生让我别来了。我说，医生，你尝过这个吗？")),
        ("local", L("But today the line is slow. If you have a plane… the shop around the corner is almost as good. Don't tell anyone I said that.", "不过今天队排得慢。如果你要赶飞机……拐角那家几乎一样好。别告诉别人是我说的。")),
    ], "c22")
    s.choice("c22", [
        (L("Around the corner it is. Thank you!", "那就去拐角那家。谢谢你！", ("it is", "it-is", "那就这么定了。")), "corner", {"tone": "trust a local", "fx": {"budget": -6}, "note": "−€6"}),
        (L("I'll risk it. I came all this way.", "我赌一把。我大老远来的。"), "line", {"tone": "stubborn", "fx": {"energy": -1}, "set": {"line": True}, "note": "−1 energy"}),
    ], prompt="Take the tip?")
    s.scene("corner", [L("Around the corner: no line, one cranky man, and a cannolo so good you have to sit down on the curb for a minute.", "拐角那家：不用排队，一个脾气不太好的老头，还有一个好吃到你得在路边坐一会儿的奶油卷。")], "pgate")
    s.gate("pgate", ["pina"], "pina_call", "airport")
    s.scene("pina_call", [L("Your phone buzzes. A photo from Zia Pina: a tray of cannoli and two words. BUON VIAGGIO.", "手机响了。Pina 姑姑发来一张照片：一托盘奶油卷，配了两个词：BUON VIAGGIO（一路顺风）。")], "airport")
    s.scene("skip", [L("You walk past the line with the dignity of someone making a mature choice. It hurts a little.", "你带着一个成熟大人的尊严从队伍旁走过。心里有点痛。")], "airport")
    s.scene("line", [L("11:58. You finally reach the counter. Ricotta, chocolate chips, candied orange. It is, without exaggeration, worth it.", "11:58。你终于排到了柜台。乳清奶酪、巧克力碎、糖渍橙皮。毫不夸张地说，值了。")], "c23")
    s.choice("c23", [
        (L("Taxi to the airport, please. Fast.", "去机场，打车。快。"), "taxi_air", {"tone": "pay to be safe", "fx": {"budget": -25}, "note": "−€25"}),
        (L("Take the bus. It's cheaper and there's still time. Probably.", "坐公交。便宜，而且还来得及。大概吧。"), "bus_air", {"tone": "gamble", "fx": {"budget": -5}, "note": "−€5"}),
    ], prompt="12:00. Flight at 1:40.")
    s.scene("taxi_air", [L("The driver treats every roundabout as a personal challenge. You arrive at 12:31 with powdered sugar on your sleeve.", "司机把每个环岛都当成个人挑战。你12:31到了机场，袖子上还沾着糖粉。")], "airport")
    s.scene("bus_air", [
        L("The bus stops at every stop in Catania, and also some places that aren't stops. At 1:12 you run into the terminal.", "公交车在卡塔尼亚每一站都停，还在一些根本不是车站的地方停。1:12，你冲进航站楼。"),
    ], "missed")
    s.chat("missed", [
        ("clerk", L("I'm sorry. Boarding for that flight is closed.", "很抱歉。那趟航班已经停止登机了。")),
        ("clerk", L("I can put you on tomorrow's 9:20. There's a change fee of eighty euros.", "我可以帮你改到明天9:20的航班。改签费八十欧。", ("change fee", "change-fee", "改签费。"))),
    ], "c24")
    s.choice("c24", [
        (L("Okay. Okay. Breathe. Yes, please — put me on that flight.", "好。好。深呼吸。好的，请帮我改到那班。"), "end_onemore", {"tone": "calm", "fx": {"budget": -80}, "note": "−€80"}),
        (L("Is there any way you could waive the fee? It's my first time missing a flight… ever.", "有没有可能免掉改签费？这是我……人生第一次误机。",
           ("waive the fee", "waive", "免除费用。"), ("Is there any way you could", "p.is-there-any-way", "这句话这趟旅行你用得越来越熟了。")), "waive", {"tone": "ask nicely"}),
    ], prompt="Missed it")
    s.chat("waive", [("clerk", L("…It's Christmas. I'll make it forty. Don't tell my manager.", "……圣诞节嘛。给你算四十。别告诉我经理。"))], "end_onemore")
    s.nodes["waive"]["fx"] = {"budget": -40}

    s.gate("airport", ["romance=yes|careful|joke"], "gate_theo", "finale")
    s.chat("gate_theo", [
        ("theo", L("Gate 4. I brought you something. Twice-fried. Or once-fried. I've lost track.", "4号登机口。我给你带了点东西。炸两次的。或者炸一次的。我已经搞不清了。")),
    ], "c25")
    s.choice("c25", [
        (L("Text me when you land. I want to know how the arancini turn out.", "落地给我发消息。我想知道炸饭团最后做得怎么样。", ("turn out", "turn-out", "最后结果如何。")), "final_theo", {"tone": "warm", "set": {"next_year": False}}),
        (L("Same time next year?", "明年同一时间？", ("Same time next year", "same-time", "约定明年再见——轻松，但认真。")), "final_theo", {"tone": "hopeful", "set": {"next_year": True}}),
    ], prompt="Gate 4")
    s.gate("final_theo", ["romance=yes", "next_year"], "end_theo", "finale")
    s.gate("finale", ["family", "toast=warm|chinese"], "end_family", "finale2")
    s.gate("finale2", ["budget<60"], "end_broke", "finale3")
    s.gate("finale3", ["energy<=1"], "end_tired", "end_buon")

    s.end("end_onemore", "One more night", "You missed the flight and gained a night. You spend it eating the cannoli you nearly missed it for, at a window seat in Catania, completely unbothered. Some mistakes are an upgrade.",
          zh="你误了飞机，却多了一个晚上。你坐在卡塔尼亚一家店的窗边，吃着差点让你误机的那个奶油卷，一点都不在乎。有些错误其实是升级。")
    s.end("end_theo", "Same time next year", "Somewhere over the Mediterranean you open the paper bag. One arancina, still warm, and a napkin: \"Twice. Thank you. —T\" You both know it isn't only about the recipe.", hidden=True,
          zh="飞机飞过地中海上空时，你打开了那个纸袋。一个炸饭团，还是温的，还有一张餐巾纸：“炸两次。谢谢你。——T”你们都知道，这不只是关于配方。")
    s.end("end_family", "A seat at the table", "Two days later, a WhatsApp from Concetta: a photo of fourteen people around a table, and an empty chair with your name on a napkin. \"For next Christmas. Is reserved.\"", hidden=True,
          zh="两天后，Concetta 发来一条 WhatsApp：一张十四个人围着桌子的照片，有一把空椅子，餐巾上写着你的名字。“明年圣诞用的。已经预留了。”")
    s.end("end_broke", "Worth every euro", "Your bank app is concerned. You are not. You have a spleen sandwich story, a volcano, and a very strong opinion about arancina.",
          zh="你的银行软件很担心。你并不。你有一个猪脾三明治的故事、一座火山，还有对炸饭团该叫什么的坚定立场。")
    s.end("end_tired", "Sleep through January", "You did all of Sicily and none of the resting. The flight attendant has to wake you for the snack. You'd do it all again.",
          zh="你玩遍了西西里，一点也没休息。空姐不得不叫醒你发零食。你愿意再来一遍。")
    s.end("end_buon", "Buon viaggio", "Three cities, no missed flights, and powdered sugar in your suitcase that will never, ever come out. Sicily got you. Mostly beef, mostly sugar, mostly perfect.",
          zh="三座城市，没有误机，行李箱里的糖粉这辈子都清不干净了。西西里俘获了你。主要是牛肉，主要是糖，主要是完美。")
    return s.pack()


# ---------------------------------------------------------------- event decks (one per region)
def _deck(did, title, cards):
    return {"id": did, "type": "deck", "version": 1, "rev": 0, "title": title, "cast": CAST, "cards": cards}


def palermo_deck():
    cards = []

    def change(s):
        s.chat("start", [("local", L("Okay, two cannoli, a coffee… eight euros. Here's your change.", "好，两个奶油卷，一杯咖啡……八欧。这是找你的零钱。"))], "look")
        s.scene("look", [L("You count it. You gave him a twenty. He gave you two euros.", "你数了数。你给了他二十欧。他找了你两欧。")], "c")
        s.choice("c", [
            (L("Sorry — I think there might be a mistake. I gave you a twenty.", "不好意思——我想可能弄错了。我给你的是二十欧。",
               ("there might be a mistake", "p.mix-up", "委婉地指出错误，不说对方是故意的。")), "a", {"tone": "polite"}),
            (L("Hey, quick question — was that a twenty or a ten I gave you?", "嘿，问一下——我刚给你的是二十还是十欧？", ("quick question", "quick-question", "用提问代替指责。")), "a", {"tone": "gentle"}),
            (L("(let it go — it's Christmas)", "（算了——圣诞节嘛）"), "b", {"tone": "let it go", "fx": {"budget": -10}, "note": "−€10"}),
        ], prompt="Wrong change")
        s.chat("a", [("local", L("Oh! Madonna, you're right. Sorry, sorry. Too many people today. Here — and take a cookie.", "哦！天哪，你说得对。抱歉抱歉。今天人太多了。给——再拿块饼干。"))], "end")
        s.scene("b", [L("You let it go. The man sings at the next customer. It's a good song, at least.", "你没计较。那个人对着下一位顾客唱起了歌。至少歌挺好听。")], "end")
        s.ret("end")
    cards.append(card("sp-change", "Wrong change", change))

    def zampogna(s):
        s.scene("start", [L("Two bagpipers stop right in front of you and start playing a Christmas novena. A crowd forms. A little girl grabs your hand to dance.", "两个风笛手停在你面前，吹起一首圣诞九日祷的曲子。人群围了过来。一个小女孩拉住你的手要跳舞。")], "c")
        s.choice("c", [
            (L("Dance. You only live once.", "跳吧。人生只有一次。", ("You only live once", "yolo", "人生只有一次——说服自己大胆一点。")), "a", {"tone": "brave", "fx": {"energy": -1}, "set": {"danced": True}, "note": "−1 energy"}),
            (L("Clap along from a safe distance.", "在安全距离外跟着拍手。"), "b", {"tone": "shy"}),
        ], prompt="Bagpipes")
        s.scene("a", [L("You dance badly and joyfully. The girl's mother films the whole thing. You are now, possibly, famous in Palermo.", "你跳得又难看又开心。小女孩的妈妈全程录了下来。你现在可能在巴勒莫出名了。")], "end")
        s.scene("b", [L("The girl dances with her grandfather instead. He is excellent. You clap like your life depends on it.", "小女孩转而跟她爷爷跳了起来。爷爷跳得特别好。你拼命鼓掌。")], "end")
        s.ret("end")
    cards.append(card("sp-zampogna", "Bagpipes on Via Maqueda", zampogna))

    def bar(s):
        s.scene("start", [L("Rain. Real rain. You duck into the first bar you see. Everyone is drinking espresso standing up at the counter.", "下雨了。真正的大雨。你钻进看到的第一家酒吧。所有人都站在吧台前喝浓缩咖啡。")], "c0")
        s.chat("c0", [("local", L("At the bar, one euro twenty. At the table, three euros. Your choice.", "站在吧台喝，一欧二。坐桌子，三欧。你选。"))], "c")
        s.choice("c", [
            (L("At the bar, like a local.", "站吧台，像本地人一样。"), "a", {"tone": "local", "fx": {"budget": -1}, "note": "−€1"}),
            (L("Table, please. My feet need it.", "坐桌子吧。我的脚需要。"), "b", {"tone": "comfort", "fx": {"budget": -3, "energy": 1}, "note": "−€3 · +1 energy"}),
        ], prompt="Espresso")
        s.scene("a", [L("You drink it in three sips, like everyone else. The barista nods. You have been accepted.", "你像其他人一样三口喝完。咖啡师点了点头。你被接纳了。")], "end")
        s.scene("b", [L("You sit by the window and watch Palermo get soaked. It's the best three euros you'll spend all week.", "你坐在窗边，看着巴勒莫被雨淋透。这是你这周花得最值的三欧。")], "end")
        s.ret("end")
    cards.append(card("sp-bar", "Standing espresso", bar))

    def scooter(s):
        s.scene("start", [L("A scooter misses you by about four centimeters. The driver shouts something over his shoulder.", "一辆小摩托离你大概只有四厘米擦身而过。骑手扭头喊了句什么。")], "c0")
        s.chat("c0", [("local", L("Scusa! Sorry! Merry Christmas!", "抱歉！对不起！圣诞快乐！"))], "c")
        s.choice("c", [
            (L("Merry Christmas! Watch where you're going!", "圣诞快乐！看着点路！", ("Watch where you're going", "watch-where", "“看路啊”，带点火气但不粗鲁。")), "a", {"tone": "sassy"}),
            (L("(laugh, because what else can you do)", "（笑出来，不然还能怎样）"), "a", {"tone": "laugh"}),
        ], prompt="Near miss")
        s.scene("a", [L("He waves without looking back. An old man next to you shrugs: \"Palermo.\" That's the whole explanation.", "他头也不回地挥挥手。你旁边一个老人耸耸肩：“巴勒莫。”这就是全部的解释。")], "end")
        s.ret("end")
    cards.append(card("sp-scooter", "Near miss", scooter))
    return _deck("sicily-palermo", "Sicily · Palermo events", cards)


def cefalu_deck():
    cards = []

    def panettone(s):
        s.scene("start", [L("The bakery has one panettone left. You and an elderly man reach for it at the same time.", "面包店只剩最后一个圣诞面包。你和一位老先生同时伸手去拿。")], "c")
        s.choice("c", [
            (L("Please, go ahead. It's all yours.", "您请。归您了。", ("It's all yours", "all-yours", "第一天在机场你也这样让过出租车。")), "a", {"tone": "generous", "set": {"panettone": "gave"}}),
            (L("How about we split it? I only need half.", "要不我们分？我只要一半就够了。", ("split it", "p.split", "分着来。")), "b", {"tone": "creative", "fx": {"budget": -6}, "note": "−€6"}),
        ], prompt="The last panettone")
        s.chat("a", [("local", L("Grazie, signorina. For my wife. She says if I come home without it, don't come home.", "谢谢你，小姐。给我老婆的。她说我要是空手回家，就别回家了。"))], "a2")
        s.scene("a2", [L("Ten minutes later, he catches up with you on the street and presses a bag of almond cookies into your hands. \"From my wife.\"", "十分钟后，他在街上追上你，把一袋杏仁饼干塞到你手里。“我老婆给的。”")], "end", {"fx": {"energy": 1}})
        s.scene("b", [L("The baker cuts it in half with great ceremony. Half a panettone is still an enormous amount of panettone.", "面包师郑重其事地把它切成两半。半个圣诞面包依然是非常大的一块。")], "end")
        s.ret("end")
    cards.append(card("sc-panettone", "The last panettone", panettone))

    def dog(s):
        s.scene("start", [L("A scruffy brown dog decides you are its person and follows you for twenty minutes.", "一只毛乱糟糟的棕色小狗认定你是它的主人，跟了你二十分钟。")], "c0")
        s.chat("c0", [("local", L("Ah, that's Biscotto. He belongs to the whole street. He likes tourists. Especially ones with food.", "啊，那是 Biscotto。它是整条街的狗。它喜欢游客。尤其是带着吃的游客。"))], "c")
        s.choice("c", [
            (L("Busted. I have half a sandwich.", "被发现了。我有半个三明治。", ("Busted", "busted", "“被抓包了”。")), "a", {"tone": "honest", "fx": {"energy": 1}, "note": "+1 energy (dog therapy)"}),
            (L("Sorry, buddy. Nothing for you today.", "抱歉，伙计。今天没有你的份。"), "b", {"tone": "firm"}),
        ], prompt="Biscotto")
        s.scene("a", [L("Biscotto eats the sandwich, then sits on your feet until the sun goes behind the cliff. It's the best twenty minutes of the day.", "Biscotto 吃掉了三明治，然后坐在你脚上，直到太阳落到悬崖后面。这是今天最美好的二十分钟。")], "end")
        s.scene("b", [L("Biscotto looks at you like you've broken his heart, then trots off to find a better tourist.", "Biscotto 看着你，好像你伤透了它的心，然后小跑着去找更好的游客了。")], "end")
        s.ret("end")
    cards.append(card("sc-dog", "Biscotto", dog))

    def photo(s):
        s.chat("start", [("local", L("Excuse me — could you take our photo? With the cathedral, please. All of it.", "打扰一下——能帮我们拍张照吗？要拍到大教堂。整个都要。"))], "c")
        s.choice("c", [
            (L("Of course! Okay — everyone say \"cannoli\"!", "当然！好——大家说“奶油卷”！"), "a", {"tone": "fun"}),
            (L("Happy to! Want me to take a few, just in case?", "乐意！要我多拍几张以防万一吗？", ("Happy to", "happy-to", "Office Hours 里你也这样爽快答应过 Linda。"), ("just in case", "just-in-case", "以防万一。")), "a", {"tone": "helpful"}),
        ], prompt="A photo request")
        s.scene("a", [L("Eleven people, three generations, one cathedral, zero people looking at the camera at the same time. They love it anyway.", "十一个人，三代人，一座大教堂，没有一次所有人同时看镜头。他们还是很喜欢。")], "end")
        s.ret("end")
    cards.append(card("sc-photo", "Say cannoli", photo))
    return _deck("sicily-cefalu", "Sicily · Cefalù events", cards)


def catania_deck():
    cards = []

    def bag(s):
        s.chat("start", [("local", L("Signorina — your bag. It's open. Careful in the market, okay?", "小姐——你的包。开着呢。在市场里小心点，好吗？"))], "c")
        s.choice("c", [
            (L("Oh shoot — thank you so much!", "哎呀——太谢谢你了！", ("Oh shoot", "oh-shoot", "Tyler 在 Office Hours 里也这么说过。")), "a", {"tone": "grateful"}),
            (L("Good catch. I owe you one.", "多亏你看到了。我欠你个人情。", ("Good catch", "good-catch", "“发现得好”，感谢别人提醒。"), ("I owe you one", "owe-you-one", "欠一个人情。")), "a", {"tone": "grateful"}),
        ], prompt="Open bag")
        s.scene("a", [L("You zip it. Everything is still there, including the passport you had completely forgotten was in that pocket.", "你拉上拉链。东西都还在，包括那本你完全忘了放在这个口袋里的护照。")], "end")
        s.ret("end")
    cards.append(card("sk-bag", "Open bag", bag))

    def fish(s):
        s.scene("start", [L("La Pescheria. A fishmonger throws a bucket of water across the floor exactly where your shoes are.", "鱼市。一个鱼贩把一桶水泼到地上，正好泼在你的鞋上。")], "c0")
        s.chat("c0", [("local", L("Oh! Sorry, sorry. Is just water. Mostly.", "哦！抱歉抱歉。只是水。基本上是。"))], "c")
        s.choice("c", [
            (L("\"Mostly\" is doing a lot of work in that sentence.", "这句话里的“基本上”可承担了不少工作啊。", ("doing a lot of work", "heavy-lifting", "调侃某个词在句子里“分量太重”。")), "a", {"tone": "witty"}),
            (L("It's fine — no worries.", "没事——别在意。", ("no worries", "p.no-worries", "随和地化解。")), "a", {"tone": "easygoing"}),
        ], prompt="Wet shoes")
        s.chat("a", [("local", L("Ha! You're funny. Here — taste. Raw red prawn. Best in Sicily. Free, for your shoes.", "哈！你真逗。给——尝尝。生红虾。西西里最好的。免费，算赔你的鞋。"))], "end", )
        s.ret("end")
    cards.append(card("sk-fish", "Wet shoes", fish))

    def granita(s):
        s.chat("start", [("local", L("Granita? In December? You're American?", "冰沙？十二月吃？你是美国人？"))], "c")
        s.choice("c", [
            (L("No, but I'm traveling with their attitude.", "不是，不过我带着美国人的那股劲儿旅行。"), "a", {"tone": "funny", "fx": {"budget": -4}, "note": "−€4"}),
            (L("Is it a bad idea?", "这个主意很糟吗？"), "b", {"tone": "curious", "fx": {"budget": -4}, "note": "−€4"}),
        ], prompt="Granita in winter")
        s.chat("a", [("local", L("Ha! Okay. Almond, with brioche. Trust me.", "哈！好吧。杏仁味，配布里欧修。相信我。"))], "end")
        s.chat("b", [("local", L("Bad idea? No. Is a great idea that nobody else has in December. Almond, with brioche.", "糟？不。这是个好主意，只是十二月没人这么干。杏仁味，配布里欧修。"))], "end")
        s.ret("end")
    cards.append(card("sk-granita", "Granita in winter", granita))
    return _deck("sicily-catania", "Sicily · Catania events", cards)


def packs():
    return [trip(), palermo_deck(), cefalu_deck(), catania_deck()]
