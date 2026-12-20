"""Passport · trips 9–10, plus a Japan event deck."""
from story_kit import L
from content_passport import card
from content_passport2 import trip, finish, TEXT


# ================================================================ 9 · Layover
def layover():
    s = trip("passport-layover", 9, "Twenty-Six Hours", "A layover in Istanbul, a kid from Ohio and two continents before breakfast.", "November",
             [("sultan", "Sultanahmet"), ("ferry", "The Bosphorus"), ("kadikoy", "Kadıköy")], 175,
             {"leo": {"name": "Leo", "bio": "19, from Dayton, Ohio. Gap year. First passport. His mom texts him every forty minutes.", "color": "#4C956C", "rel": "travel", "reg": ["casual", "neutral", "slang", "polite"]},
              "murat": {"name": "Murat", "bio": "Sells carpets in the Grand Bazaar. Offers tea to everyone. Has an uncle in every country.", "color": "#B23A48", "rel": "service", "reg": ["neutral", "casual", "polite"]},
              "selin": {"name": "Selin", "bio": "Architect. Takes the ferry home every evening. Feeds the gulls even though the sign says not to.", "color": "#277DA1", "rel": "stranger", "reg": ["neutral", "casual", "polite"]}})
    s.scene("start", [L("November, Istanbul Airport, 5:50 AM. Your connection leaves in twenty-six hours. The departures board is the size of a building. A boy in a hoodie is staring at it like it owes him money.", "十一月，伊斯坦布尔机场，早上5:50。你的转机航班还有二十六个小时才起飞。出发信息屏有一栋楼那么大。一个穿连帽衫的男孩正盯着它，好像它欠了他钱。",
                         ("like it owes him money", "owes-money", "“好像它欠他钱一样”，形容瞪着看。"))], "l1", {"stop": "sultan"})
    s.chat("l1", [
        ("leo", L("Sorry — do you speak English? Is it… allowed to leave the airport? On a layover? My mom says absolutely not.", "抱歉——你会说英语吗？转机的时候……可以出机场吗？我妈说绝对不行。")),
        ("leo", L("I'm Leo. I have twenty-six hours, a dead phone charger and zero plan.", "我是 Leo。我有二十六个小时，一个坏掉的充电器，还有零计划。", ("zero plan", "zero-plan", "完全没有计划。"))),
    ], "c1")
    s.choice("c1", [
        (L("You can, with the right visa. Come with me — I'm going into the city. Rule one: we're back by 3 AM.", "办好签证就可以。跟我来吧——我要进城。第一条规矩：凌晨3点前回来。"), "l_join", {"tone": "take him along", "set": {"leo": "team"}}),
        (L("You can. Here's the metro, here's a map, here's my number in case you get stuck.", "可以的。这是地铁，这是地图，这是我的号码，万一你卡住了可以打。", ("in case you get stuck", "get-stuck", "万一遇到困难。")), "l_tips", {"tone": "help, then go", "set": {"leo": "tips"}}),
        (L("Your mom might have a point. The lounge has showers and a nap room.", "你妈说的也许有道理。休息室有淋浴和睡眠室。", ("might have a point", "have-a-point", "说得有一定道理。")), "l_lounge", {"tone": "cautious", "set": {"leo": "lounge"}}),
    ], prompt="Leo")
    s.chat("l_join", [("leo", L("Oh thank God. Okay. I'm texting my mom that I made a responsible adult friend.", "谢天谢地。好。我要给我妈发消息，说我交了一个负责任的成年人朋友。"))], "city")
    s.chat("l_tips", [("leo", L("You're like a travel fairy. Okay. Okay! I'm doing it.", "你就像个旅行仙女。好。好！我去了。"))], "city")
    s.chat("l_lounge", [("leo", L("Yeah. Yeah, okay. Showers. That's very… sensible. Have fun out there.", "嗯。嗯，好。淋浴。这很……明智。你出去玩得开心。"))], "city")
    s.choice("city", [
        (L("The metro. Slow, cheap, honest.", "坐地铁。慢、便宜、靠谱。"), "go_metro", {"tone": "budget", "fx": {"budget": -4, "energy": -1}, "note": "−€4 · −1 energy"}),
        (L("A taxi. It's 6 AM and you have principles, but not that many.", "打车。现在是早上6点，你有原则，但没那么多。"), "go_taxi", {"tone": "comfort", "fx": {"budget": -35}, "note": "−€35"}),
    ], prompt="Into the city")
    s.scene("go_metro", [L("An hour and two transfers later you come up into a square where a domed building turns pink in the sunrise. Gulls scream. A man sells sesame bread rings stacked on his head.", "一个小时、换乘两次之后，你走上地面，来到一个广场，一座圆顶建筑在朝阳里变成了粉色。海鸥在尖叫。一个男人头顶摞着一圈圈芝麻面包在叫卖。")], "ev1")
    s.scene("go_taxi", [L("The driver drives like he's late for his own wedding and narrates the whole history of the city in a mix of English, Turkish and pointing.", "司机开得像是要赶自己的婚礼，还用英语、土耳其语和手势混合着讲完了整座城市的历史。")], "ev1")
    s.event("ev1", "eu-events", "bazaar")
    s.scene("bazaar", [L("The Grand Bazaar: four thousand shops, sixty-one streets and no straight lines. You've been lost for twenty minutes. A man in a perfect sweater steps out of a carpet shop.", "大巴扎：四千家店铺，六十一条街，没有一条是直的。你已经迷路二十分钟了。一个穿着笔挺毛衣的男人从一家地毯店里走出来。")], "m1")
    s.chat("m1", [
        ("murat", L("Welcome, welcome! Where are you from? Romania! My uncle is in Romania. Come, sit. Just tea. No buying! Only tea.", "欢迎欢迎！你从哪儿来？罗马尼亚！我叔叔就在罗马尼亚。来，坐。只是喝茶。不用买！只喝茶。")),
    ], "r1")
    s.read("r1", "\"Just tea. No buying!\" What does it mean?", [
        ("It's genuine hospitality AND the start of a sales pitch. Both are true.", "likely", "Tea really is a tradition here — and it's also how carpets get sold. You can enjoy one and politely skip the other."),
        ("It's a trap. Run.", "unlikely", "Nobody's going to force you. It's tea."),
        ("He just wants to chat.", "possible", "Some days, maybe. He also has a lot of carpets."),
    ], "c2", zh="茶确实是这里的待客传统——也确实是卖地毯的开场。两者同时成立。你可以喝茶，再礼貌地不买。")
    s.choice("c2", [
        (L("\"I'd love a tea. Just so you know, I'm not buying a carpet today — my suitcase is tiny.\"", "“我很想喝杯茶。先说一下，我今天不买地毯——我的箱子很小。”", ("Just so you know", "just-so-you-know", "“先跟你说一声”——提前温和地划清界限。")), "m_tea", {"tone": "tea, with a boundary", "set": {"tea": True}}),
        (L("Sit, drink, and buy a small kilim. It's beautiful and you're weak.", "坐下，喝茶，买一块小基里姆毯。它很美，而你意志薄弱。"), "m_buy", {"tone": "buy one", "fx": {"budget": -60}, "set": {"tea": True, "kilim": True}, "note": "−€60"}),
        (L("\"Thank you, maybe later!\" and keep walking.", "“谢谢，也许待会儿吧！”然后继续往前走。", ("maybe later", "maybe-later", "礼貌推掉，通常意思是“不了”。")), "m_walk", {"tone": "walk on"}),
    ], prompt="Tea with Murat")
    s.chat("m_tea", [
        ("murat", L("Tiny suitcase! Ha! Okay, no carpet. Only tea and the truth: you are a good negotiator. My uncle would like you.", "小箱子！哈！好，不买地毯。只有茶和真心话：你很会谈判。我叔叔会喜欢你的。")),
        ("murat", L("If you have time, take the ferry at sunset. Not for tourists. For your heart.", "如果你有时间，日落时去坐渡轮。不是为了当游客。是为了你的心。")),
    ], "ferry")
    s.chat("m_buy", [("murat", L("You have excellent taste. And now my uncle in Romania has a cousin. Tea is free. Always.", "你品味很好。现在我在罗马尼亚的叔叔又多了个亲戚。茶永远免费。"))], "ferry")
    s.scene("m_walk", [L("Ten steps later, another man says \"Welcome! Just tea!\" The bazaar is very consistent.", "走了十步，又一个男人说：“欢迎！只是喝茶！”这个集市非常一致。")], "ferry")
    s.scene("ferry", [L("Sunset. The ferry to Kadıköy, across the water from Europe to Asia. A glass of tea costs less than a euro. People throw bread to the gulls, who catch it in midair like professionals.", "日落。去卡德柯伊的渡轮，从欧洲渡水到亚洲。一杯茶不到一欧元。人们把面包扔给海鸥，海鸥像专业选手一样在半空中接住。")], "fg", {"stop": "ferry", "fx": {"budget": -2}})
    s.gate("fg", ["leo=team|tips"], "f_leo", "f_selin")
    s.chat("f_leo", [
        ("leo", L("(appearing next to you) Okay, I found you! I took the metro by myself. I'm a different person now.", "（出现在你旁边）好，我找到你了！我自己坐了地铁。我现在是另一个人了。")),
        ("leo", L("Can I tell you something? I told everyone this gap year is about \"finding myself.\" Honestly I just wasn't ready for college and I panicked.", "我能跟你说件事吗？我跟所有人说这个间隔年是为了“找到自我”。说实话，我只是还没准备好上大学，然后慌了。",
                 ("finding myself", "find-myself", "“找到自我”——常被调侃的说法。"))),
    ], "c3")
    s.choice("c3", [
        (L("\"I moved to Romania to teach Chinese with one suitcase and a lot of panic. Panic is a fine place to start.\"", "“我带着一个箱子和一大堆慌张搬到罗马尼亚教中文。慌张是一个不错的起点。”"), "lv_story", {"tone": "your story", "set": {"brave": True}}),
        (L("\"Not being ready is a good reason. You don't have to dress it up.\"", "“没准备好就是个很好的理由。你不用把它包装得那么好听。”", ("dress it up", "dress-up", "把事情包装得好听。")), "lv_honest", {"tone": "honest", "set": {"brave": True}}),
        (L("\"Have you told your mom that version?\"", "“你跟你妈说的是这个版本吗？”"), "lv_mom", {"tone": "gentle push"}),
    ], prompt="Leo's confession")
    s.chat("lv_story", [("leo", L("…wait, you just moved? To a whole country? Okay. That makes me feel like twelve percent less insane.", "……等等，你就那样搬过去了？搬到一整个国家？好吧。这让我觉得自己没那么疯了，大概少疯了百分之十二。"))], "selin")
    s.chat("lv_honest", [("leo", L("Huh. Nobody's said that to me. Everyone wants it to be a TED talk.", "嗯。从来没人这么跟我说过。每个人都希望它是一场 TED 演讲。"))], "selin")
    s.chat("lv_mom", [("leo", L("…no. She thinks I'm on a \"cultural journey.\" I should probably call her. When my phone has battery. Which is never.", "……没有。她以为我在进行一次“文化之旅”。我大概应该给她打个电话。等我手机有电的时候。也就是永远不会。"))], "selin")
    s.chat("f_selin", [("selin", L("First time on the ferry? You're smiling at the gulls. Only first-timers and gull people do that.", "第一次坐渡轮？你在对着海鸥笑。只有第一次来的人和喜欢海鸥的人才这样。"))], "selin")
    s.chat("selin", [
        ("selin", L("I take this boat every day. Twenty minutes between two continents. It's the best part of my commute and the only part where nobody emails me.", "我每天坐这艘船。两大洲之间二十分钟。这是我通勤里最好的一段，也是唯一没人给我发邮件的一段。", ("commute", "commute", "通勤。"))),
        ("selin", L("If you're hungry in Kadıköy, skip the place with photos on the menu. Follow the smell of grilled fish.", "如果你在卡德柯伊饿了，别去菜单上有照片的那家。跟着烤鱼的香味走。")),
    ], "kad")
    s.scene("kad", [L("Kadıköy: the Asian side. Fish markets, cats on every step, a street where every bar plays a different song at the same time.", "卡德柯伊：亚洲岸。鱼市、每级台阶上都有猫、一条每家酒吧同时放着不同歌曲的街。")], "c4", {"stop": "kadikoy"})
    s.choice("c4", [
        (L("A fish sandwich by the water and a long walk.", "在水边吃个鱼肉三明治，再走很久。"), "k_fish", {"tone": "cheap & good", "fx": {"budget": -6, "energy": -1}, "note": "−€6 · −1 energy"}),
        (L("A proper meyhane dinner: mezes, music, the works.", "正经去小酒馆吃一顿：开胃小菜、音乐，全套。", ("the works", "the-works", "“全套”，什么都要。")), "k_mey", {"tone": "splurge", "fx": {"budget": -45}, "set": {"meyhane": True}, "note": "−€45"}),
        (L("Find a quiet café, charge your phone, sit very still.", "找家安静的咖啡馆，给手机充电，静静坐着。"), "k_rest", {"tone": "rest", "fx": {"budget": -5, "energy": 1}, "note": "−€5 · +1 energy"}),
    ], prompt="Evening on the Asian side")
    s.scene("k_fish", [L("The sandwich is grilled fish, onions, lemon and bread, handed to you from a boat that rocks with the waves. It costs less than your airport coffee. A cat supervises.", "三明治是烤鱼、洋葱、柠檬和面包，从一条随波摇晃的小船上递给你。比你在机场买的咖啡还便宜。一只猫在旁边监督。")], "ev2")
    s.scene("k_mey", [L("Twelve tiny plates. A man with a violin. At midnight the whole room sings a song you don't know, and somehow you know the chorus by the end.", "十二个小碟子。一个拉小提琴的男人。午夜时分，整个餐厅一起唱一首你不知道的歌，可唱到最后你居然会唱副歌了。")], "ev2", {"fx": {"energy": -1}})
    s.scene("k_rest", [L("Your phone charges. Your feet stop throbbing. Outside, a cat walks in, sits on the chair across from you and stays for an hour like a polite date.", "手机充上电了。脚也不再一跳一跳地疼了。外面，一只猫走进来，坐在你对面的椅子上，像一个礼貌的约会对象一样待了一个小时。")], "ev2")
    s.event("ev2", "eu-events", "back")
    s.gate("back", ["leo=team|tips"], "b_leo", "b_solo")
    s.chat("b_leo", [
        ("leo", L("Okay, so, slight problem. My phone is dead, my mom has called the embassy probably, and I don't know how to get back to the airport.", "好，那个，有点小问题。我手机没电了，我妈大概已经给大使馆打电话了，而且我不知道怎么回机场。")),
    ], "c5")
    s.choice("c5", [
        (L("\"Here, use my phone. Call your mom first. Then we'll go.\"", "“来，用我的手机。先给你妈打电话。然后我们走。”"), "b_call", {"tone": "call mom", "set": {"called": True}}),
        (L("\"You navigate. I'll just follow. You've got this.\"", "“你来导航。我就跟着。你能行的。”", ("You've got this", "got-this", "你能行。")), "b_nav", {"tone": "let him lead", "set": {"leo_led": True}, "fx": {"energy": -1}, "note": "−1 energy"}),
    ], prompt="Getting back")
    s.scene("b_nav", [L("He takes you the wrong way once, the right way twice, and gets you both to the airport at 2:51 AM. He looks taller.", "他带你走错了一次，走对了两次，凌晨2:51把你们俩都带到了机场。他看起来长高了。")], "final")
    s.chat("b_call", [("leo", L("(on the phone) Mom. Mom. I'm okay. I saw Asia. — No, the continent. — I'll explain. I love you. Okay. Bye.", "（打电话）妈。妈。我没事。我看到亚洲了。——不是，是那个大洲。——我回头解释。我爱你。好。拜拜。"))], "final")
    s.scene("b_solo", [L("The night metro back to the airport is almost empty. You doze against the window and dream about gulls catching bread.", "回机场的夜班地铁几乎是空的。你靠着车窗打盹，梦见海鸥在接面包。")], "final", {"fx": {"budget": -4}})
    finish(s, "end_cay", ["tea", "brave", "leo_led"])
    s.end("end_cay", "Two glasses of tea", "Gate B7, 4 AM. Leo buys you a tea from the vending machine — terrible — and says, \"I'm going to tell my mom the real version. And then I'm going to Georgia anyway.\" Three months later, a postcard from Tbilisi: \"Panic is a fine place to start. — L.\"", hidden=True,
          zh="B7登机口，凌晨4点。Leo 从自动售货机给你买了一杯茶——难喝——然后说：“我要跟我妈说真实的版本。然后我还是要去格鲁吉亚。”三个月后，一张来自第比利斯的明信片：“慌张是一个不错的起点。——L”")
    s.end("end_broke", "Just tea", "The carpet, the taxi, the twelve tiny plates. Twenty-six hours, one very light wallet. The tea, to be fair, was free.",
          zh="地毯、出租车、十二个小碟子。二十六个小时，一个很轻的钱包。公平地说，茶确实是免费的。")
    s.end("end_tired", "Layover legs", "You sleep through the safety demonstration, the meal service and the landing. Worth it.",
          zh="你睡过了安全演示、送餐和降落。值了。")
    s.end("end_smooth", "Two continents before breakfast", "You left an airport, crossed from Europe to Asia, drank tea with a carpet seller and made it back with an hour to spare. Some layovers are just waiting. This was a trip.",
          zh="你离开了机场，从欧洲渡到亚洲，和一个地毯商喝了茶，还提前一个小时回到了机场。有些转机只是等待。这一次是一场旅行。")
    return s.pack()


# ================================================================ Japan event cards
def jp_deck():
    cards = []

    def konbini(s):
        s.scene("start", [L("A 7-Eleven at 11 PM. The egg sandwich glows like a religious object. The clerk bows when you walk in.", "晚上11点的7-Eleven。鸡蛋三明治发着光，像一件圣物。你走进去时店员向你鞠躬。")], "c")
        s.choice("c", [
            (L("Egg sandwich, onigiri, a can of hot coffee from the shelf that's somehow hot", "鸡蛋三明治、饭团，还有货架上一罐不知为何是热的咖啡"), "a", {"tone": "konbini dinner", "fx": {"budget": -800, "energy": 1}, "note": "−¥800 · +1 energy"}),
            (L("Just look. It's a museum.", "只是看看。这是个博物馆。"), "b", {"tone": "browse"}),
        ], prompt="Konbini")
        s.scene("a", [L("The best eight hundred yen you've ever spent. The onigiri wrapper has numbered instructions. You follow them like a surgeon.", "你花得最值的八百日元。饭团包装上有编号的拆封说明。你像外科医生一样照着做。")], "end")
        s.scene("b", [L("You spend twenty minutes reading every flavor of Kit Kat. There are more than you thought. There are more than anyone thought.", "你花二十分钟看了每一种口味的奇巧巧克力。比你想的多。比所有人想的都多。")], "end")
        s.ret("end")
    cards.append(card("jp-konbini", "Konbini", konbini))

    def tip(s):
        s.scene("start", [L("You leave a ¥500 coin on the table after lunch. As you reach the corner, the waiter comes running after you, holding it out with both hands.", "午饭后你在桌上留了一枚500日元硬币。你走到街角时，服务员追了出来，双手捧着它递给你。")], "c")
        s.choice("c", [
            (L("\"Oh — thank you! Sorry, I didn't know.\"", "“哦——谢谢！抱歉，我不知道。”", ("I didn't know", "didnt-know", "承认不了解当地习惯。")), "a", {"tone": "accept it"}),
            (L("Try to insist. Bow. He bows deeper. You bow deeper.", "坚持要给。鞠躬。他鞠得更深。你也鞠得更深。"), "b", {"tone": "insist", "fx": {"energy": -1}, "note": "−1 energy"}),
        ], prompt="He's returning your tip")
        s.scene("a", [L("He smiles, bows, and jogs back. In Japan, good service is just the job. No tip needed — ever.", "他笑了，鞠了个躬，又小跑回去了。在日本，好服务就是本分。永远不需要小费。")], "end")
        s.scene("b", [L("The bowing contest lasts forty seconds. You lose. You take the coin. It was always going to end this way.", "鞠躬比赛持续了四十秒。你输了。你收下了硬币。结局从一开始就注定了。")], "end")
        s.ret("end")
    cards.append(card("jp-tip", "The returned tip", tip))

    def train(s):
        s.scene("start", [L("You are on a train. It is going very fast, very quietly, and very much in the wrong direction.", "你在一列火车上。它开得非常快、非常安静，而且方向完全错了。")], "c")
        s.choice("c", [
            (L("Get off at the next stop and ask the station staff", "下一站下车，问车站工作人员"), "a", {"tone": "ask", "fx": {"energy": -1}, "note": "−1 energy"}),
            (L("Stay on. You've always wanted to see… wherever this is", "不下车。你一直想看看……不管这是哪儿"), "b", {"tone": "adventure", "fx": {"budget": -1200}, "note": "−¥1,200"}),
        ], prompt="Wrong train")
        s.scene("a", [L("The staff member draws you a perfect map on a sticky note, walks you to the right platform and waves until your train leaves.", "工作人员在便利贴上给你画了一张完美的地图，把你送到正确的站台，一直挥手到你的车开走。")], "end")
        s.scene("b", [L("Wherever this is has a tiny shrine, a cat on a wall and a noodle shop with four seats. You have no regrets.", "不管这是哪儿，这里有一座小神社、一只趴在墙上的猫，和一家只有四个座位的面馆。你毫不后悔。")], "end")
        s.ret("end")
    cards.append(card("jp-train", "Wrong train", train))

    def onsen(s):
        s.scene("start", [L("The guesthouse has a hot spring bath. The sign has nine rules and a diagram. Rule one: you wash first. Thoroughly. While sitting on a small stool.", "民宿里有温泉浴池。告示牌上有九条规定和一张示意图。第一条：先洗澡。要洗干净。坐在一张小凳子上洗。")], "c")
        s.choice("c", [
            (L("Follow all nine rules and soak until you forget your name", "遵守全部九条规定，泡到忘记自己叫什么"), "a", {"tone": "soak", "fx": {"energy": 2}, "note": "+2 energy"}),
            (L("Too many rules. Shower in your room.", "规矩太多了。在房间里冲个澡。"), "b", {"tone": "skip"}),
        ], prompt="Onsen")
        s.scene("a", [L("The water is 42 degrees. An old woman next to you nods once, approving. You have never been this relaxed in your life.", "水温42度。旁边一位老奶奶点了一下头，表示认可。你这辈子从没这么放松过。")], "end")
        s.scene("b", [L("The shower is fine. Later, you hear someone in the hallway say \"best bath of my life.\" You think about it all night.", "淋浴还行。后来你听到走廊里有人说“这辈子最好的一次泡澡”。你想了一整晚。")], "end")
        s.ret("end")
    cards.append(card("jp-onsen", "Onsen rules", onsen))
    return {"id": "jp-events", "type": "deck", "version": 1, "title": "Japan · event cards", "world": "passport", "cards": cards}


# ================================================================ 10 · Sakura Forecast
def sakura():
    s = trip("passport-sakura", 10, "Sakura Forecast", "Tokyo to Osaka, chasing cherry blossoms with a grumpy man from Sacramento and a photo from 1971.", "April",
             [("tokyo", "Tokyo"), ("kyoto", "Kyoto"), ("osaka", "Osaka")], 38000,
             {"george": {"name": "George", "bio": "78. Retired high school shop teacher from Sacramento. Hates crowds, loves trains, carries a photo in his wallet.", "color": "#7B6D8D", "rel": "travel", "reg": ["neutral", "casual", "polite"]},
              "hana": {"name": "Hana", "bio": "George's granddaughter in California. Texts you because her grandpa won't answer his phone.", "color": "#E56B6F", "rel": "stranger", "reg": ["casual", "neutral", "slang"]},
              "okami": {"name": "Mrs. Mori", "bio": "Runs a guesthouse in Kyoto. Speaks careful English and gives very firm directions.", "color": "#6C584C", "rel": "host", "reg": ["neutral", "polite"]}}, currency="¥")
    s.scene("start", [L("April. Tokyo, Shinjuku Station: the busiest train station on Earth, three and a half million people a day. You have been looking for the right exit for twenty-five minutes.", "四月。东京新宿站：地球上最繁忙的火车站，每天三百五十万人。你找正确的出口已经找了二十五分钟。")], "g1", {"stop": "tokyo"})
    s.chat("g1", [
        ("george", L("You look as lost as I am, and I've been lost since Tuesday. Do you know which exit is the park?", "你看起来跟我一样迷路，而我从周二就迷路了。你知道去公园走哪个出口吗？")),
        ("george", L("George. Sacramento. I'm here for the cherry blossoms. My wife wanted to see them for fifty years. She's not here, so I'm seeing them for her.", "我叫 George。萨克拉门托来的。我来看樱花。我太太想看樱花想了五十年。她不在了，所以我替她来看。")),
    ], "c1")
    s.choice("c1", [
        (L("\"I'm going to the park too. Want to get lost together?\"", "“我也去公园。要不要一起迷路？”"), "g_join", {"tone": "warm", "set": {"george": "team"}}),
        (L("\"I'm so sorry about your wife. What was her name?\"", "“您太太的事我很遗憾。她叫什么名字？”"), "g_name", {"tone": "gentle", "set": {"george": "team", "asked": True}}),
        (L("\"South exit, I think. Good luck!\"", "“我想是南口。祝您好运！”"), "g_solo", {"tone": "polite"}),
    ], prompt="George")
    s.chat("g_join", [("george", L("Deal. I warn you, I walk slow and I complain fast.", "成交。先警告你，我走得慢，抱怨得快。"))], "park")
    s.chat("g_name", [
        ("george", L("Keiko. Thank you for asking. Most people say \"sorry\" and change the subject.", "Keiko。谢谢你问。大多数人说句“遗憾”就换话题了。", ("change the subject", "change-subject", "转移话题。"))),
        ("george", L("She grew up in Kyoto. Moved to California in 1971. Never came back. Always said she would.", "她在京都长大。1971年搬到加州。再也没回来过。她总说会回来的。")),
    ], "park")
    s.scene("g_solo", [L("Twenty minutes later you find the park. So does George, by a different route, looking very pleased with himself.", "二十分钟后你找到了公园。George 也走另一条路找到了，看起来非常得意。")], "park", {"set": {"george": "team"}})
    s.scene("park", [L("Shinjuku Gyoen in full bloom: a thousand trees, a pink so soft it looks like a rumor, and fifteen thousand people having picnics on blue tarps.", "盛开的新宿御苑：一千棵树，粉色柔得像一个传闻，还有一万五千人在蓝色防水布上野餐。")], "hn")
    s.chat("hn", [
        ("hana", L("hi!! sorry this is random. I'm George's granddaughter. he gave me your number?? he never answers his phone", "嗨！！抱歉有点突然。我是 George 的孙女。他把你的号码给我了？？他从来不接电话"), TEXT),
        ("hana", L("is he ok? is he eating? is he being grumpy at people", "他还好吗？有好好吃饭吗？有没有对别人发脾气"), TEXT),
    ], "c2")
    s.choice("c2", [
        (L("He's okay. He's complaining about the crowds and smiling at every single tree.", "他挺好的。他在抱怨人多，但对每一棵树都在笑。"), "h_ok", {"tone": "reassure", "set": {"hana": True}}),
        (L("He's okay. Should I tell him you're worried, or is this between us?", "他挺好的。要我告诉他你在担心吗，还是这事就我们俩知道？"), "h_ask", {"tone": "check first", "set": {"hana": True}}),
    ], prompt="Reply to Hana")
    s.chat("h_ok", [("hana", L("omg that's so him. thank you. he hasn't really traveled since grandma. this means a lot", "天哪，太像他了。谢谢你。奶奶走了以后他就没真正旅行过。这对我意义很大", ("this means a lot", "means-a-lot", "这对我意义重大。")), TEXT)], "ev1")
    s.chat("h_ask", [("hana", L("between us lol. he'd hate that I'm checking. but tell him to eat something that isn't a convenience store sandwich", "就我们俩知道哈哈。他会讨厌我查岗的。不过告诉他吃点便利店三明治以外的东西", ("checking", "checking-up", "查岗、关心地确认。")), TEXT)], "ev1")
    s.event("ev1", "jp-events", "kyoto")
    s.scene("kyoto", [L("Kyoto. The bullet train took two hours and fifteen minutes and was so smooth that George's coffee didn't move. He was personally offended by how good it was.", "京都。新干线开了两小时十五分钟，平稳到 George 的咖啡都没晃。他对它好成这样感到很不服气。")], "mori", {"stop": "kyoto", "fx": {"budget": -14000}})
    s.chat("mori", [
        ("okami", L("Welcome. Shoes here. Slippers here. Different slippers for the bathroom. Please do not wear bathroom slippers in the room. Thank you.", "欢迎。鞋放这里。拖鞋在这里。洗手间用不同的拖鞋。请不要穿着洗手间拖鞋进房间。谢谢。")),
        ("george", L("(holding out a faded photo) Excuse me, ma'am. Do you know this café? It's from 1971. My wife is the one laughing.", "（递出一张褪色的照片）打扰一下，女士。您知道这家咖啡馆吗？这是1971年的。笑着的那个是我太太。")),
        ("okami", L("Hm. The street is near the Philosopher's Path. The café… I am not sure. Many things have changed.", "嗯。这条街在哲学之道附近。这家咖啡馆……我不确定。很多东西都变了。")),
    ], "c3")
    s.choice("c3", [
        (L("\"Let's walk the Philosopher's Path tomorrow at dawn and look. Before the crowds.\"", "“我们明天天一亮就去哲学之道找找。赶在人多之前。”"), "k_dawn", {"tone": "look for it", "set": {"search": True}, "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("\"Can I take a photo of the picture? I'll ask around.\"", "“我能拍一下这张照片吗？我去打听打听。”", ("ask around", "ask-around", "到处打听。")), "k_ask", {"tone": "ask around", "set": {"search": True}}),
        (L("\"George, are you sure you want to find it? Sometimes places are better as memories.\"", "“George，您确定想找到它吗？有些地方留在记忆里更好。”"), "k_doubt", {"tone": "careful"}),
    ], prompt="The photo")
    s.chat("k_doubt", [("george", L("Smart question. I've asked myself that for three thousand miles. Yes. I'm sure. Even if it's a parking lot now.", "好问题。这三千英里我一直在问自己。是的。我确定。就算它现在是个停车场。"))], "path")
    s.nodes["k_doubt"]["set"] = {"search": True}
    s.scene("k_dawn", [L("6 AM. The canal is covered in fallen petals, so still it looks like a pink road. George walks slowly, holding the photo up to every corner.", "早上6点。运河上铺满了落下的花瓣，静得像一条粉色的路。George 慢慢地走，在每个街角都举起那张照片对照。")], "path")
    s.scene("k_ask", [L("You show the photo to a flower seller, a monk, two students and a man walking a dog in a stroller. The man with the dog says: \"Ah. Ask the old woman at the tofu shop.\"", "你把照片给一个卖花的、一位僧人、两个学生，还有一个用婴儿车推着狗散步的男人看。推着狗的男人说：“啊。去问豆腐店的老太太。”")], "path", {"set": {"tofu": True}})
    s.scene("path", [L("Near the end of the path there is a narrow building with a new sign. The windows are the same as in the photo. Inside, it's a bookshop now. There is one small table by the window.", "哲学之道快到尽头的地方，有一栋窄窄的楼，挂着新招牌。窗户和照片里的一模一样。里面现在是一家书店。窗边有一张小桌子。")], "c4")
    s.choice("c4", [
        (L("Ask the owner if you can sit at the table for a minute.", "问店主能不能在那张桌子边坐一会儿。"), "b_sit", {"tone": "ask", "set": {"table": True}}),
        (L("Step outside and give George a moment alone.", "走到外面，给 George 一点独处的时间。", ("give George a moment", "a-moment", "给某人一点时间（独处、整理情绪）。")), "b_alone", {"tone": "give him space", "set": {"table": True}}),
        (L("Take a photo of him in the same spot, laughing or not.", "在同一个位置给他拍张照，不管他笑不笑。"), "b_photo", {"tone": "a new photo", "set": {"photo": True}}),
    ], prompt="The window table")
    s.chat("b_sit", [("george", L("(after a long time) She'd have bought too many books. She always did. Let's buy one. Just one. In Japanese. I can't read it. That's fine.", "（过了很久）她肯定会买太多书。她一向如此。我们买一本吧。就一本。日文的。我看不懂。没关系。"))], "osaka")
    s.nodes["b_sit"]["fx"] = {"budget": -2200}
    s.scene("b_alone", [L("Through the glass you see him sit down, put the photo on the table and talk quietly to nobody. After ten minutes he comes out and says, \"Okay. I'm hungry. That's a good sign.\"", "透过玻璃，你看见他坐下来，把照片放在桌上，轻声地对着空气说话。十分钟后他走出来，说：“好了。我饿了。这是个好兆头。”")], "osaka")
    s.chat("b_photo", [("george", L("I'm not laughing. — Okay, now I'm laughing, because you're making that face. Fine. Take it. Send it to Hana.", "我才不笑。——好吧，现在我笑了，因为你在做那个鬼脸。行。拍吧。发给 Hana。"))], "osaka")
    s.scene("osaka", [L("Osaka. Neon, rivers and a whole culture built around eating until you fall over. The locals have a word for it: kuidaore.", "大阪。霓虹灯、河流，还有一整套围绕“吃到倒下”建立起来的文化。当地人有个词：kuidaore（吃到破产）。")], "ev2", {"stop": "osaka"})
    s.event("ev2", "jp-events", "food")
    s.choice("food", [
        (L("Street food crawl: takoyaki, okonomiyaki, a skewer of something you can't identify", "街头小吃一条龙：章鱼烧、大阪烧，还有一串你认不出来的东西"), "o_crawl", {"tone": "kuidaore", "fx": {"budget": -4500, "energy": -1}, "note": "−¥4,500 · −1 energy"}),
        (L("A twelve-course kaiseki dinner. George insists on paying half.", "十二道菜的怀石料理。George 坚持要付一半。"), "o_kaiseki", {"tone": "splurge", "fx": {"budget": -16000}, "set": {"kaiseki": True}, "note": "−¥16,000 (your half)"}),
        (L("Convenience store picnic by the river. George's favorite.", "在河边吃便利店野餐。George 的最爱。"), "o_konbini", {"tone": "cheap & happy", "fx": {"budget": -1500, "energy": 1}, "note": "−¥1,500 · +1 energy"}),
    ], prompt="Last night")
    s.scene("o_crawl", [L("The takoyaki is molten. George burns his tongue, says a word his students weren't allowed to say, and orders another one.", "章鱼烧里面滚烫。George 烫到了舌头，说了一个他的学生们不许说的词，然后又点了一份。")], "fin")
    s.scene("o_kaiseki", [L("Twelve courses, each one smaller and more beautiful. George whispers, \"Keiko would have photographed every plate,\" and then photographs every plate.", "十二道菜，一道比一道小，一道比一道美。George 小声说：“Keiko 会给每一道菜拍照的。”然后他给每一道菜都拍了照。")], "fin")
    s.scene("o_konbini", [L("Egg sandwiches, two beers, the river reflecting the neon. George says it's the best restaurant in Japan. He's not entirely joking.", "鸡蛋三明治、两罐啤酒、河面倒映着霓虹。George 说这是日本最好的餐厅。他不完全是在开玩笑。")], "fin")
    s.chat("fin", [
        ("george", L("I want to say something and you're not allowed to make it weird.", "我想说点什么，你不许搞得很煽情。", ("make it weird", "make-it-weird", "让场面变尴尬/煽情。"))),
        ("george", L("I came here to say goodbye to her. I think I ended up saying hello to the rest of my life. Something like that. Okay. That's enough feelings.", "我来这儿是为了跟她告别。我觉得我最后是在跟余下的人生打招呼。差不多这个意思。好了。感情抒发够了。")),
    ], "c5")
    s.choice("c5", [
        (L("\"That's not weird. That's the best thing anyone's said to me all year.\"", "“这一点都不煽情。这是今年别人对我说过最好的话。”"), "e_a", {"tone": "sincere"}),
        (L("\"Text Hana that. Exactly that.\"", "“把这句话发给 Hana。一字不改。”"), "e_b", {"tone": "nudge", "set": {"told_hana": True}}),
    ], prompt="George")
    s.chat("e_a", [("george", L("Don't. I have a reputation. — Thank you.", "别说了。我是有名声要维护的。——谢谢你。"))], "final")
    s.chat("e_b", [
        ("george", L("…Fine. How do you make the little heart.", "……行吧。那个小爱心怎么打。")),
        ("hana", L("GRANDPA SENT ME A HEART. I'M CRYING AT WORK", "爷爷给我发了一颗心。我在上班的时候哭了"), TEXT),
    ], "final")
    finish(s, "end_keiko", ["asked", "table", "told_hana"], broke_at=6000)
    s.end("end_keiko", "For Keiko", "At Kansai Airport, George gives you the Japanese book from the window-table shop. On the first page, in shaky capitals: \"FOR NARAK, WHO ASKED HER NAME.\" In May, Hana sends a photo: George, at a cherry tree he planted in his backyard in Sacramento.", hidden=True,
          zh="在关西机场，George 把那本从窗边书店买的日文书送给你。扉页上，用颤抖的大写字母写着：“送给 NARAK，她问了她的名字。”五月，Hana 发来一张照片：George 站在一棵他种在萨克拉门托后院的樱花树旁。")
    s.end("end_broke", "Kuidaore", "Osaka kept its promise. You ate until your wallet fell over.",
          zh="大阪信守了承诺。你一直吃到钱包倒下。")
    s.end("end_tired", "Petal fatigue", "Ten thousand trees, three cities, twenty-two thousand steps a day. On the flight home you dream in pink.",
          zh="一万棵树，三座城市，每天两万两千步。回家的航班上，你做的梦都是粉色的。")
    s.end("end_smooth", "Full bloom", "You came for the blossoms and stayed for a grumpy man with a photo. The trees will bloom again next year. So, it turns out, will George.",
          zh="你为樱花而来，却为一个带着照片的倔老头留了下来。明年樱花还会再开。原来，George 也会。")
    return s.pack()


def packs():
    return [layover(), jp_deck(), sakura()]
