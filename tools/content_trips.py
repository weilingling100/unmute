"""Passport trips 3–8. Each trip is one replayable episode with stops, budget/energy and its own event deck.
A thread runs through the trips (world flags carry it). Lines are written with their Chinese: L("English", "中文", (surface, id, note)).
"""
from story_kit import Story, L
from content_passport import card

TEXT = {"mail": {"subject": "", "via": "Text"}}
MAYA = {"name": "Maya", "bio": "Your best friend, texting from Denver.", "color": "#E07A5F", "rel": "friend", "reg": ["casual", "playful", "slang", "neutral", "intimate"]}
LOCAL = {"name": "Local", "bio": "", "color": "#6B7280", "rel": "stranger", "reg": ["neutral", "casual", "polite"]}


def _deck(did, title, cast, cards):
    return {"id": did, "type": "deck", "version": 1, "rev": 0, "title": title, "cast": cast, "cards": cards}


# =====================================================================================  LISBON
LIS_CAST = {
    "ines": {"name": "Inês", "bio": "Runs a tiny café in Alfama. Taught English for twenty years. Now makes coffee — \"less paperwork.\"", "color": "#2F6F8F", "rel": "host", "reg": ["neutral", "casual", "playful", "polite"]},
    "wes": {"name": "Wes", "bio": "From Austin. Remote worker. Has lived in Lisbon for three months and considers himself basically a local.", "color": "#C9822B", "rel": "travel", "reg": ["casual", "playful", "slang", "neutral"]},
    "clerk": {"name": "Lost & found", "bio": "", "color": "#6B7280", "rel": "service", "reg": ["neutral", "polite"]},
    "graca": {"name": "Dona Graça", "bio": "Runs the newspaper kiosk at the tram stop. Knows everyone.", "color": "#8E5BA6", "rel": "stranger", "reg": ["neutral", "casual", "polite"]},
    "maya": MAYA, "local": LOCAL,
}


def lisbon():
    s = Story(id="passport-lisbon", type="episode", world="passport", version=1, rev=0, order=3, replayable=True,
              title="Lost in Lisbon", tagline="No phone, no map, seven hills.", when="March 28",
              cast=LIS_CAST, rel="travel", start="start", resources={"budget": 220, "energy": 4},
              stops=[{"id": "baixa", "name": "Baixa"}, {"id": "alfama", "name": "Alfama"}, {"id": "sintra", "name": "Day trip"}])
    s.scene("start", [
        L("March 28, 10:15 AM. Lisbon. Tram 28 is yellow, ancient and packed with people pretending they're not touching each other.", "3月28日，上午10:15。里斯本。28路电车是黄色的，古老，挤满了假装彼此没碰到的人。"),
        L("The tram takes a corner like a roller coaster. When you reach for your phone, your pocket is empty.", "电车像过山车一样拐了个弯。你伸手去摸手机，口袋是空的。"),
    ], "c1", {"stop": "baixa"})
    s.choice("c1", [
        (L("Excuse me — has anyone seen a phone? Black case, little dumpling sticker?", "打扰一下——有人看到一部手机吗？黑色手机壳，上面贴着一个小饺子贴纸？",
           ("has anyone seen", "anyone-seen", "向一群人求助的自然开口。")), "ask", {"tone": "ask for help"}),
        (L("Get off at the next stop and retrace your steps.", "下一站下车，原路找回去。", ("retrace your steps", "retrace", "沿原路往回找。")), "retrace", {"tone": "act fast", "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("(Breathe. It's just a phone.)", "（深呼吸。不过是一部手机。）"), "calm", {"tone": "calm", "set": {"calm": True}}),
    ], prompt="Your phone is gone")
    s.chat("ask", [("local", L("Sorry, querida. On this tram, phones disappear like magic. Try the lost and found at the tram depot.", "抱歉，亲爱的。在这趟电车上，手机消失得像变魔术一样。去电车总站的失物招领处问问吧。",
                                ("lost and found", "lost-and-found", "失物招领处。")))], "offline")
    s.scene("retrace", [L("You walk the route back uphill. You find a cat, a dropped glove and a view that would be beautiful if you could photograph it. No phone.", "你沿着路线往山上走回去。你找到了一只猫、一只掉落的手套，还有一片如果能拍下来会很美的风景。没有手机。")], "offline")
    s.scene("calm", [L("You decide that panic is optional. The woman next to you, who saw everything, nods with deep respect.", "你决定慌张是可选项。旁边看见一切的那位女士，非常敬佩地点了点头。")], "offline")
    s.scene("offline", [
        L("No phone means no map, no translator, no tickets and no Maya. You have €220, a paper ticket and your own two feet.", "没有手机，就没有地图、没有翻译、没有电子票，也没有 Maya。你有220欧、一张纸质车票，还有你自己的两条腿。",
          ("your own two feet", "two-feet", "靠自己的双脚——也有“靠自己”的意思。")),
        L("The nearest door with a light on is a café the size of a closet.", "离你最近、亮着灯的门，是一家壁橱大小的咖啡馆。"),
    ], "ines", {"stop": "alfama"})
    s.chat("ines", [("ines", L("You look like someone who lost something important.", "你看起来像是丢了什么重要的东西。"))], "c2")
    s.choice("c2", [
        (L("My phone. Is it that obvious?", "我的手机。有那么明显吗？", ("Is it that obvious?", "that-obvious", "自嘲地问“有那么明显吗？”")), "ines2", {"tone": "honest"}),
        (L("My phone, my map and possibly my mind.", "我的手机、我的地图，可能还有我的理智。"), "ines2", {"tone": "funny", "set": {"ines_laugh": True}}),
    ], prompt="Inês")
    s.chat("ines2", [
        ("ines", L("Sit. Coffee first, then problems. That's the Portuguese way.", "坐。先喝咖啡，再说问题。这是葡萄牙人的方式。")),
        ("ines", L("I taught English for twenty years. Now I make coffee. Much less paperwork.", "我教了二十年英语。现在我做咖啡。文书工作少多了。")),
        ("ines", L("Here. Use my phone. Can you see where yours is?", "给。用我的手机。你能看到你的手机在哪儿吗？")),
    ], "find")
    s.scene("find", [L("Your phone is offline. Last seen near the cathedral, eleven minutes ago.", "你的手机离线了。最后出现在大教堂附近，十一分钟前。")], "c3")
    s.choice("c3", [
        (L("I should go to the lost and found first.", "我应该先去失物招领处。"), "depot", {"tone": "practical", "fx": {"energy": -1}, "note": "−1 energy"}),
        (L("I should file a police report. For insurance.", "我应该去警察局报案。为了保险理赔。", ("file a police report", "police-report", "报案、做笔录。")), "police", {"tone": "by the book", "fx": {"energy": -1}, "set": {"report": True}, "note": "−1 energy"}),
        (L("Honestly? I'll deal with it later. I'm in Lisbon.", "说实话？晚点再处理吧。我可是在里斯本。", ("deal with it later", "deal-with", "晚点再处理。")), "alfama", {"tone": "carefree"}),
    ], prompt="First things first")
    s.chat("depot", [
        ("clerk", L("A phone? No. Today, no phones. We have umbrellas, a guitar, one shoe…", "手机？没有。今天没有手机。我们有雨伞、一把吉他、一只鞋……")),
        ("clerk", L("And this. A notebook. Found on the 28 last week. Nobody claims it.", "还有这个。一个笔记本。上周在28路上捡到的。没人来认领。")),
    ], "nb")
    s.scene("nb", [L("A red notebook, soft with age. Inside the cover, careful handwriting: \"Europe, summer 1974. If found, please return to L.\" There's no address. The first page is about Lisbon.",
                     "一个红色笔记本，因为年头久而变得很软。封面内侧有一行工整的字：“欧洲，1974年夏。如果捡到，请还给 L。”没有地址。第一页写的是里斯本。")], "c4")
    s.choice("c4", [
        (L("It's not mine — but can I take it? Maybe I can find who it belongs to.", "这不是我的——不过我能带走它吗？也许我能找到它的主人。",
           ("who it belongs to", "belongs-to", "它属于谁。")), "nb_take", {"tone": "curious", "set": {"notebook": True}}),
        (L("No, it's not mine. Thank you anyway.", "不是，这不是我的。还是谢谢你。", ("Thank you anyway", "thanks-anyway", "没帮上忙也要道谢。")), "alfama", {"tone": "let it be"}),
    ], prompt="The red notebook")
    s.chat("nb_take", [("clerk", L("Honestly? Please take it. We have too many things. Sign here.", "说实话？请拿走吧。我们东西太多了。在这里签字。"))], "alfama")
    s.chat("police", [
        ("local", L("Do you know the IMEI number?", "你知道手机的 IMEI 号码吗？")),
        ("me", L("The what?", "什么？")),
        ("local", L("Okay. Write \"black phone, dumpling sticker.\" Very specific. We will call you. On your phone.", "好吧。写“黑色手机，饺子贴纸”。非常具体。我们会给你打电话的。打你的手机。")),
    ], "alfama")

    # ---- Alfama · Wes
    s.chat("alfama", [
        ("wes", L("Hey — are you lost? You look lost. I'm Wes. Austin, Texas.", "嘿——你迷路了吗？你看起来像迷路了。我是 Wes。德州奥斯汀的。")),
        ("wes", L("I've been here three months, so I'm basically a local.", "我在这儿住了三个月了，所以基本上算是本地人。", ("basically a local", "basically-local", "自信满满——其实三个月并不算。"))),
    ], "c5")
    s.choice("c5", [
        (L("I am a little lost. Show me around?", "我确实有点迷路。带我转转？", ("Show me around", "show-around", "请别人带你参观。")), "wes_yes", {"tone": "open", "set": {"wes": "friend"}}),
        (L("Three months? So you know where the bathrooms are.", "三个月？那你肯定知道厕所在哪儿。"), "wes_tease", {"tone": "teasing", "set": {"wes": "friend"}}),
        (L("Thanks, but I'm good on my own.", "谢谢，不过我一个人就行。", ("I'm good", "im-good", "“我不需要”，礼貌的拒绝。")), "wes_no", {"tone": "independent", "set": {"wes": "no"}}),
    ], prompt="Basically a local")
    s.chat("wes_yes", [("wes", L("Yes! Okay. I know an authentic place. Very local. Very real.", "好！我知道一个正宗的地方。很本地。很地道。"))], "wes_tour")
    s.chat("wes_tease", [("wes", L("Ha! Fair. Two bathrooms. One of them is in a church. Come on, I'll show you the good stuff.", "哈！有道理。两个厕所。其中一个在教堂里。走吧，我带你看点好东西。",
                                   ("Fair", "p.fair", "他接受了你的调侃。")))], "wes_tour")
    s.scene("wes_no", [L("You climb Alfama alone, stair by stair, guessing your way through alleys that end in laundry and sudden views of the river.", "你一个人一级一级地爬上阿尔法玛，在小巷里摸索前进。巷子尽头要么是晾着的衣服，要么是突然出现的河景。")], "wallet")
    s.scene("wes_tour", [L("The \"authentic local place\" has a menu with photos in seven languages and a man outside saying \"Hello! Menu!\" Wes orders confidently in Spanish.", "这家“正宗本地店”的菜单上有七种语言的图片，门口还有个男人在喊“你好！菜单！”Wes 自信满满地用西班牙语点菜。")], "wes_real", {"fx": {"budget": -18}})
    s.chat("wes_real", [
        ("wes", L("Okay, this might be… slightly touristy.", "好吧，这里可能……稍微有点游客化。", ("touristy", "touristy", "专门做游客生意的。"))),
        ("wes", L("Honestly? I don't really know anyone here. Remote work sounds cool until it's 4 PM and you haven't said a word out loud.", "说实话？我在这儿其实谁都不认识。远程工作听起来很酷，直到下午四点你发现自己一句话都还没说出口。")),
    ], "c6")
    s.choice("c6", [
        (L("That sounds lonely. For what it's worth, I'm glad you said hi.", "听起来挺孤单的。不管怎么说，我很高兴你跟我打了招呼。",
           ("For what it's worth", "for-what-its-worth", "“不管有没有用，我想说……”，谦虚地表达心意。")), "wes_bond", {"tone": "warm", "set": {"wes_bond": True}}),
        (L("You should come to the fado tonight. A café owner invited me.", "你今晚应该来听法朵。一个咖啡馆老板邀请了我。"), "wes_bond", {"tone": "include", "set": {"wes_bond": True, "wes_fado": True}}),
        (L("Maybe stop telling people you're a local?", "也许别再跟人说你是本地人了？"), "wes_honest", {"tone": "honest"}),
    ], prompt="Wes")
    s.chat("wes_bond", [("wes", L("Thanks. Really. That's the most real thing that's happened to me here.", "谢谢。真的。这是我在这儿遇到过最真实的事。"))], "wallet")
    s.chat("wes_honest", [("wes", L("…Yeah. That's fair. I'll start saying \"basically a tourist with a lease.\"", "……是啊。有道理。我以后就说“基本上是个签了租约的游客”。"))], "wallet")

    # ---- the wallet
    s.scene("wallet", [L("At the Miradouro de Santa Luzia, on a bench under the bougainvillea, someone has left a wallet. Inside: €300 in cash and a student ID. Tiago Ferreira, 16. An address in Alfama.",
                         "在圣卢西亚观景台，九重葛下的长椅上，有人落了一个钱包。里面有300欧现金和一张学生证。Tiago Ferreira，16岁。地址在阿尔法玛。")], "wgate")
    s.gate("wgate", ["wes=friend"], "wallet_wes", "c7")
    s.chat("wallet_wes", [("wes", L("Dude. Three hundred euros. I mean… finders keepers?", "老兄。三百欧。我是说……谁捡到归谁？", ("finders keepers", "finders-keepers", "“谁捡到归谁”，小时候的说法——这里是一道道德题。")))], "c7")
    s.choice("c7", [
        (L("Let's find the address and give it back. It's on the way.", "我们找到地址还回去吧。顺路。", ("It's on the way", "on-the-way", "顺路。")), "return", {"tone": "return it", "fx": {"energy": -1}, "set": {"wallet": "returned"}, "note": "−1 energy"}),
        (L("We should hand it in to the police.", "我们应该交给警察。", ("hand it in", "hand-in", "上交。")), "w_police", {"tone": "by the book", "set": {"wallet": "police"}}),
        (L("(Take the cash. Leave the wallet on a café table.)", "（拿走现金。把钱包留在咖啡馆的桌上。）"), "w_keep", {"tone": "keep it", "fx": {"budget": 300}, "set": {"wallet": "kept"}, "note": "+€300"}),
    ], prompt="Someone's wallet")
    s.scene("return", [L("The address is a blue-tiled building with four doorbells and no names. You ring all four.", "地址是一栋贴着蓝色瓷砖的楼，有四个门铃，没有名字。你把四个都按了。")], "graca")
    s.chat("graca", [
        ("graca", L("Tiago's wallet! That boy would lose his head if it wasn't attached. Come in, come in.", "Tiago 的钱包！那孩子要不是脑袋长在脖子上，连脑袋都会丢。进来，进来。",
                    ("lose his head if it wasn't attached", "lose-head", "形容一个人特别丢三落四。"))),
        ("graca", L("The money is for his school trip. You don't know what you did. What can I do for you?", "这钱是他学校旅行用的。你不知道你做了什么好事。我能为你做点什么？")),
        ("me", L("Honestly, nothing. Well — I lost my phone on the 28 this morning. But that's my problem.", "说实话，什么都不用。嗯——我今天早上在28路上丢了手机。不过那是我自己的问题。")),
        ("graca", L("A phone on the 28? Leave it to me. I have the kiosk at the stop. I know everyone. Everyone.", "28路上的手机？交给我吧。我在车站开报亭。我认识所有人。所有人。",
                    ("Leave it to me", "leave-it-to-me", "“交给我吧”，自信地揽下任务。"))),
    ], "fado")
    s.nodes["graca"]["set"] = {"graca": True}
    s.scene("w_police", [L("The officer takes the wallet, writes three lines and says \"Obrigado.\" You never find out what happens next. That's how it usually goes.", "警察接过钱包，写了三行字，说了声“谢谢”。你永远不会知道后来怎么样了。通常都是这样。")], "fado")
    s.scene("w_keep", [L("Three hundred euros sit in your pocket. They weigh about as much as a brick.", "三百欧装在你的口袋里。感觉重得像一块砖。")], "fado")

    # ---- fado
    s.scene("fado", [
        L("10 PM. Inês's café has become a room of twelve chairs and one guitar. A woman in black sings like someone just broke her heart and she's grateful for it.", "晚上10点。Inês 的咖啡馆变成了一个只有十二把椅子和一把吉他的房间。一个穿黑衣的女人在唱歌，像是刚刚心碎，却又为此心怀感激。"),
    ], "fgate", {"fx": {"budget": -10}})
    s.gate("fgate", ["wes_fado"], "fado_wes", "fado2")
    s.chat("fado_wes", [("wes", L("I came. I didn't understand a single word and I'm crying. Is that normal?", "我来了。一个字都听不懂，但我哭了。这正常吗？"))], "fado2")
    s.chat("fado2", [
        ("ines", L("Fado is saudade. There's no English word. It's missing something — maybe something you never even had.", "法朵就是 saudade（思念）。英语里没有对应的词。它是想念某样东西——也许是你从来没拥有过的东西。")),
        ("ines", L("So. What do you miss?", "那么。你想念什么？")),
    ], "c8")
    s.choice("c8", [
        (L("My mom's kitchen at New Year. The noise. Everyone talking at once.", "过年时我妈妈的厨房。那种热闹。所有人同时说话。"), "f_a", {"tone": "honest"}),
        (L("Honestly? The version of me that wasn't always translating in her head.", "说实话？那个不需要总在脑子里翻译的自己。"), "f_b", {"tone": "deep", "set": {"saudade": True}}),
        (L("Right now? My phone.", "现在？我的手机。"), "f_c", {"tone": "funny"}),
    ], prompt="Saudade")
    s.chat("f_a", [("ines", L("Then you understand fado perfectly. Welcome.", "那你完全懂法朵。欢迎。"))], "ev1")
    s.chat("f_b", [("ines", L("Ah. That's a very good answer. And a very Lisbon one.", "啊。这是个很好的回答。也很里斯本。"))], "ev1")
    s.chat("f_c", [("ines", L("Ha! That's also saudade. A modern one.", "哈！那也是 saudade。现代版的。"))], "ev1")
    s.event("ev1", "lisbon-events", "day2")

    # ---- Day 2
    s.scene("day2", [L("March 29. Still no phone. Weirdly, you've stopped reaching for it every five minutes. Now it's every fifteen.", "3月29日。还是没有手机。奇怪的是，你已经不再每五分钟摸一次口袋了。现在是每十五分钟。",
                       ("Weirdly", "weirdly", "说来也怪。"))], "c9", {"stop": "sintra"})
    s.choice("c9", [
        (L("Day trip to Sintra. Palaces in the fog. Let's go.", "去辛特拉一日游。雾里的宫殿。走吧。"), "sintra", {"tone": "adventure", "fx": {"budget": -25, "energy": -2}, "note": "−€25 · −2 energy"}),
        (L("Belém: the tower, the river, and pastéis de nata still warm from the oven.", "去贝伦：塔、河，还有刚出炉的葡式蛋挞。"), "belem", {"tone": "classic", "fx": {"budget": -10, "energy": -1}, "note": "−€10 · −1 energy"}),
        (L("Sleep in, then read in the sun.", "睡个懒觉，然后在阳光下看书。"), "readsun", {"tone": "slow", "fx": {"energy": 2}, "note": "+2 energy"}),
    ], prompt="Last full day")
    s.scene("sintra", [L("Pena Palace looks like a cake designed by a committee of children. You love it immediately. The fog lifts for exactly four minutes, just for you.", "佩纳宫看起来像一群孩子开会设计出来的蛋糕。你一眼就爱上了它。雾刚好为你散开了四分钟。")], "final")
    s.scene("belem", [L("The pastel de nata burns the roof of your mouth. You eat a second one anyway. Some lessons you choose not to learn.", "葡式蛋挞烫到了你的上颚。你还是又吃了一个。有些教训，你选择不去学。")], "final")
    s.gate("readsun", ["notebook"], "read_nb", "read_plain")
    s.scene("read_nb", [L("In the sun, you finally read the red notebook. L. was twenty-two in 1974, traveling with $400 and a promise: to see every city on a list his mother wrote. Lisbon was first. There are seven more.",
                          "阳光下，你终于读了那个红色笔记本。1974年，L. 二十二岁，带着400美元和一个承诺上路：去看他母亲列在清单上的每一座城市。里斯本是第一站。后面还有七座。")], "final", {"set": {"nb_read": True}})
    s.scene("read_plain", [L("You read a paperback from Inês's café shelf. Nobody needs you. It's wonderful.", "你读着从 Inês 咖啡馆书架上拿的一本平装书。没有人需要你。太美好了。")], "final")
    s.gate("final", ["graca"], "phone_back", "final2")
    s.chat("phone_back", [
        ("graca", L("Querida! A boy found a phone under a seat on the 28. Black, with a little… what is this… a dumpling?", "亲爱的！一个男孩在28路的座位底下捡到一部手机。黑色的，上面有个小……这是什么……饺子？")),
        ("graca", L("I told you. I know everyone.", "我跟你说过。我认识所有人。")),
    ], "end_graca")
    s.gate("final2", ["wallet=kept"], "end_kept", "final3")
    s.gate("final3", ["wes_bond"], "end_wes", "final4")
    s.gate("final4", ["energy<=1"], "end_tired", "end_offline")
    s.end("end_graca", "Leave it to Graça", "Your phone comes back with a dumpling sticker, 214 notifications and an invitation to Sunday lunch in a blue-tiled building. You return a wallet; Lisbon returns the favor.", hidden=True,
          zh="你的手机回来了，带着饺子贴纸、214条通知，还有一份去蓝瓷砖楼吃周日午饭的邀请。你还了一个钱包；里斯本也还了你一个人情。")
    s.end("end_kept", "Heavy pockets", "You fly home three hundred euros richer. Somewhere in Alfama, a sixteen-year-old isn't going on his school trip. The money never quite feels like yours.",
          zh="你回家时多了三百欧。阿尔法玛的某个地方，一个十六岁的孩子去不了学校旅行了。那笔钱从来没真正让你觉得是自己的。")
    s.end("end_wes", "Basically a local", "Wes texts you a week later — on your new phone: \"went to fado again. talked to three humans. one of them was the singer.\"",
          zh="一周后，Wes 给你发来消息——发到你的新手机上：“又去听法朵了。跟三个人说了话。其中一个是歌手。”")
    s.end("end_tired", "Seven hills", "Lisbon is built on seven hills and you climbed every one of them, some twice. Your calves will remember this trip longer than your camera roll.",
          zh="里斯本建在七座山上，你每一座都爬过，有的还爬了两次。你的小腿会比你的相册更久地记住这趟旅行。")
    s.end("end_offline", "Offline and fine", "No phone, no map, no photos — and somehow the clearest memories of any trip you've taken. You could get used to this. You won't. But you could.",
          zh="没有手机、没有地图、没有照片——可不知为何，这是你所有旅行里记得最清楚的一次。你可以习惯这样。你不会的。但你可以。")
    return s.pack()


def lisbon_deck():
    cards = []

    def stairs(s):
        s.scene("start", [L("The street ends in stairs. Then more stairs. A grandmother with two shopping bags passes you without breathing hard.", "街道的尽头是台阶。然后还是台阶。一位提着两袋东西的老奶奶从你身边走过，大气都不喘。")], "c")
        s.choice("c", [
            (L("Keep climbing. You can do this.", "继续爬。你可以的。"), "a", {"tone": "stubborn", "fx": {"energy": -1}, "note": "−1 energy"}),
            (L("Take the old elevator up — 2 euros well spent.", "坐那部老电梯上去——这2欧花得值。"), "b", {"tone": "smart", "fx": {"budget": -2}, "note": "−€2"}),
        ], prompt="Another hill")
        s.scene("a", [L("At the top, you have to pretend you're stopping for the view. The view is worth it, which helps.", "到了坡顶，你只能假装停下来是为了看风景。好在风景确实值得。")], "end")
        s.scene("b", [L("The elevator is from 1902 and makes sounds like an old man waking up. It gets you there. Barely.", "电梯是1902年的，发出的声音像一个刚睡醒的老头。它把你送上去了。勉强。", ("Barely", "barely", "勉强。"))], "end")
        s.ret("end")
    cards.append(card("ls-stairs", "Seven hills", stairs))

    def sardines(s):
        s.chat("start", [("local", L("Sardines! Grilled now! You want? Is the season soon — today is practice.", "沙丁鱼！现烤的！要吗？季节快到了——今天是练习。"))], "c")
        s.choice("c", [
            (L("I'll take two. Practice makes perfect.", "来两条。熟能生巧嘛。", ("Practice makes perfect", "practice-perfect", "熟能生巧——这里是双关玩笑。")), "a", {"tone": "yes", "fx": {"budget": -6, "energy": 1}, "note": "−€6 · +1 energy"}),
            (L("Maybe later, thanks!", "等会儿吧，谢谢！"), "b", {"tone": "polite"}),
        ], prompt="Sardines")
        s.scene("a", [L("You eat them on bread, standing up, with salt on your fingers. Nobody here thinks that's strange.", "你把鱼放在面包上，站着吃，手指上都是盐。这里没人觉得奇怪。")], "end")
        s.scene("b", [L("\"Later\" never comes. The smell follows you for three streets, reminding you.", "“等会儿”一直没来。那股香味跟了你三条街，一直在提醒你。")], "end")
        s.ret("end")
    cards.append(card("ls-sardines", "Grilled sardines", sardines))

    def tuktuk(s):
        s.chat("start", [("local", L("Tuk-tuk? One hour, all the views, sixty euros. Special price for you.", "嘟嘟车？一小时，所有风景，六十欧。给你的特价。", ("Special price for you", "special-price", "游客区的经典推销话——“特价”往往不特别。")))], "c")
        s.choice("c", [
            (L("Thanks, I'm good. I like walking.", "谢谢，不用了。我喜欢走路。", ("I'm good", "im-good", "礼貌地说“不需要”。")), "a", {"tone": "no"}),
            (L("Sixty? How about thirty for half an hour?", "六十？半小时三十怎么样？", ("How about", "how-about", "讨价还价时的自然开口。")), "b", {"tone": "bargain", "fx": {"budget": -30, "energy": 1}, "note": "−€30 · +1 energy"}),
        ], prompt="Special price")
        s.scene("a", [L("He shrugs and turns to the next tourist. \"Tuk-tuk? Special price for you.\"", "他耸耸肩，转向下一个游客。“嘟嘟车？给你的特价。”")], "end")
        s.scene("b", [L("Thirty minutes, four viewpoints, one driver who sings along to American country music. Worth it.", "三十分钟，四个观景台，一个跟着美国乡村音乐唱歌的司机。值了。")], "end")
        s.ret("end")
    cards.append(card("ls-tuktuk", "Special price", tuktuk))
    return _deck("lisbon-events", "Lisbon events", LIS_CAST, cards)


# =====================================================================================  PARIS
PAR_CAST = {
    "dana": {"name": "Dana", "bio": "62, teaches ESL in Chicago. Has given 300 conference talks and enjoyed about four of them. Blunt. Kind underneath.", "color": "#4F6D7A", "rel": "colleague", "reg": ["neutral", "casual", "work", "playful"]},
    "adrien": {"name": "Adrien", "bio": "Runs a secondhand English bookshop on the Left Bank. Corrects your French. Recommends the wrong books on purpose.", "color": "#7A5BA6", "rel": "travel", "reg": ["neutral", "casual", "playful", "intimate"]},
    "lea": {"name": "Léa (host)", "bio": "Your apartment host. Communicates in voice notes and optimism.", "color": "#B5523B", "rel": "service", "reg": ["neutral", "casual"]},
    "maya": MAYA, "local": LOCAL,
}


def paris():
    s = Story(id="passport-paris", type="episode", world="passport", version=1, rev=0, order=4, replayable=True,
              title="A Weekend in Paris", tagline="Forty-eight hours, one conference talk, zero chill.", when="Friday, 9:10 PM",
              cast=PAR_CAST, rel="travel", start="start", resources={"budget": 260, "energy": 4},
              stops=[{"id": "marais", "name": "Le Marais"}, {"id": "leftbank", "name": "Left Bank"}, {"id": "forum", "name": "The talk"}])
    s.scene("start", [
        L("Friday, 9:10 PM. Paris. You're here for forty-eight hours to give a twenty-minute talk at a language teaching forum on Sunday at 10 AM.", "周五晚上9:10。巴黎。你在这里待四十八小时，周日上午10点要在一个语言教学论坛上做二十分钟的报告。"),
        L("Your apartment's door code does not work. You have tried it eleven times.", "公寓的门禁密码不管用。你已经试了十一次。"),
    ], "lea", {"stop": "marais"})
    s.chat("lea", [("lea", L("Hello!! Code is 4218, push VERY hard, the door is old but sweet. Bisous!", "你好！！密码是4218，用力推，门很旧但很可爱。亲亲！"), TEXT)], "neighbor")
    s.scene("neighbor", [L("You push very hard. The door is old but not sweet. An elderly man with a baguette under his arm stops and watches you with interest.", "你用力推。门很旧，但一点都不可爱。一位腋下夹着法棍的老先生停下来，饶有兴致地看着你。")], "c1")
    s.choice("c1", [
        (L("Excuse me — sorry, do you speak English? I think I'm locked out.", "打扰一下——不好意思，您会说英语吗？我好像被锁在外面了。", ("locked out", "locked-out", "被锁在门外。")), "nb_a", {"tone": "polite"}),
        (L("Bonsoir! Um… la porte… ne… marche pas?", "晚上好！嗯……门……不……工作？"), "nb_b", {"tone": "try French", "set": {"tried_french": True}}),
        (L("(Push even harder, with your shoulder.)", "（用肩膀再使劲推。）"), "nb_c", {"tone": "brute force", "fx": {"energy": -1}, "note": "−1 energy"}),
    ], prompt="Locked out")
    s.chat("nb_a", [("local", L("A little. This door? You must lift, then push. Like this. Voilà.", "会一点。这扇门？要先往上抬，再推。像这样。好了。"))], "in")
    s.chat("nb_b", [("local", L("Ah, you try French! Bravo. The door, she is moody. Lift, then push. Welcome to Paris.", "啊，你试着说法语！太棒了。这扇门啊，她脾气不好。先抬，再推。欢迎来到巴黎。"))], "in")
    s.chat("nb_c", [("local", L("Non, non, non. You will hurt the door. And yourself. Lift, then push.", "不不不。你会弄坏门的。也会伤到自己。先抬，再推。"))], "in")
    s.chat("in", [
        ("maya", L("did you make it?? send me the eiffel tower or it didn't happen", "到了吗？？发埃菲尔铁塔照片，不然不算数"), TEXT),
        ("me", L("I made it. I can't see the Eiffel Tower. I can see a man eating a baguette in his pajamas", "到了。我看不到埃菲尔铁塔。我能看到一个穿睡衣吃法棍的男人")),
        ("maya", L("honestly that's more French", "说实话这样更法国", ("honestly", "honestly", "Maya 的口头禅。")), TEXT),
    ], "pev1")
    s.event("pev1", "paris-events", "sat")

    # ---- Saturday · the forum, Dana
    s.scene("sat", [L("Saturday, 9 AM. The forum is in a building with gold ceilings and terrible coffee. Your name badge says NARAK — CHINA. Close enough.", "周六上午9点。论坛在一栋天花板镀金、咖啡难喝的楼里。你的胸牌上写着“NARAK——中国”。差不多吧。",
                    ("Close enough", "close-enough", "不完全对，但也差不多了。"))], "dana")
    s.chat("dana", [
        ("dana", L("You're the Chinese teacher? Sunday at ten? Brave. Sunday at ten is for hangovers.", "你是那位中文老师？周日十点？勇敢。周日十点是留给宿醉的。")),
        ("dana", L("Dana. Chicago. Thirty years of teaching English to people who didn't ask for it.", "我是 Dana。芝加哥的。三十年来一直在给没要求学英语的人教英语。")),
        ("dana", L("Want me to watch you rehearse tonight? I'm honest. Some people find that annoying.", "要不要我今晚看你排练？我说话很直。有些人觉得这很烦。")),
    ], "c2")
    s.choice("c2", [
        (L("Yes, please. Honest is exactly what I need.", "好的，拜托了。我需要的就是直话直说。"), "d_yes", {"tone": "open", "set": {"rehearse": True}}),
        (L("That's kind, but I think I've got it.", "你真好，不过我想我准备好了。", ("I've got it", "got-it", "“我能搞定”。")), "d_no", {"tone": "confident"}),
        (L("Can I let you know later? I might have plans.", "我晚点告诉你行吗？我可能有安排。"), "d_maybe", {"tone": "vague", "set": {"rehearse": "maybe"}}),
    ], prompt="Dana's offer")
    s.chat("d_yes", [("dana", L("Good. Six o'clock, the café across the street. Bring the slides and your nerves.", "好。六点，街对面的咖啡馆。带上幻灯片和你的紧张。"))], "books")
    s.chat("d_no", [("dana", L("Famous last words. Good luck, kid.", "著名遗言。祝你好运，孩子。", ("Famous last words", "famous-last-words", "“话别说太早”——带点调侃。")))], "books")
    s.chat("d_maybe", [("dana", L("Sure. The offer expires at six.", "行。这个邀请六点过期。"))], "books")

    # ---- Left Bank · Adrien
    s.scene("books", [L("2 PM. A secondhand English bookshop on the Left Bank, the kind with a sleeping cat and a sign that says DO NOT DISTURB THE CAT OR THE POETS.", "下午2点。左岸一家二手英文书店，那种有只猫在睡觉、门口挂着牌子写“请勿打扰猫和诗人”的书店。")], "adrien", {"stop": "leftbank"})
    s.chat("adrien", [
        ("adrien", L("You are looking for something. Everybody who stands like that is looking for something.", "你在找什么。站成这样的人都是在找东西。")),
    ], "c3")
    s.choice("c3", [
        (L("A book for my best friend. She's funny and a little chaotic.", "给我最好的朋友找本书。她很搞笑，有点乱七八糟的。"), "ad_a", {"tone": "friendly"}),
        (L("Proof that Parisians aren't rude.", "找证据证明巴黎人不粗鲁。"), "ad_b", {"tone": "teasing", "set": {"adrien_spark": True}}),
        (L("Just looking, thanks.", "只是看看，谢谢。", ("Just looking", "just-looking", "西西里的陶瓷店里你也这么说过。")), "ad_c", {"tone": "reserved"}),
    ], prompt="The bookseller")
    s.chat("ad_a", [("adrien", L("Funny and chaotic. Then not poetry. Here — a novel about a woman who moves across the country and adopts a goose.", "搞笑又乱七八糟。那就不是诗集。给——一本小说，讲一个女人搬到美国另一头，还收养了一只鹅。"))], "ad_talk")
    s.chat("ad_b", [
        ("adrien", L("Rude? No. We are… efficient with our smiles. We save them for when they mean something.", "粗鲁？不。我们只是……对微笑比较节省。我们把它留到有意义的时候。")),
        ("adrien", L("For example, now.", "比如说，现在。")),
    ], "ad_talk")
    s.chat("ad_c", [("adrien", L("Of course. Looking is the best part. Buying is just the paperwork.", "当然。看是最好的部分。买只是走个手续。"))], "ad_talk")
    s.chat("ad_talk", [("adrien", L("You are here for vacation?", "你是来度假的吗？")),
                       ("me", L("Work, sort of. I'm giving a talk tomorrow at ten.", "算是工作吧。我明天十点要做个报告。", ("sort of", "sort-of", "算是吧。"))),
                       ("adrien", L("A talk! Then tonight you should relax. There's a party on a rooftop near here. Booksellers, painters, one very sad poet. You should come.", "报告！那今晚你应该放松一下。这附近有个屋顶派对。书商、画家，还有一个特别忧郁的诗人。你应该来。",
                                    ("You should come", "you-should-come", "Ethan 也这样邀请过你去布拉索夫。")))], "nbgate")
    s.gate("nbgate", ["notebook"], "nb_photo", "c4")
    s.scene("nb_photo", [L("You almost forgot: the red notebook is in your bag. Tucked between its Paris pages is a black-and-white photo of a bookshop with an owl painted on the sign. The same owl is painted above Adrien's door.",
                           "你差点忘了：红色笔记本在你包里。巴黎那几页之间夹着一张黑白照片，是一家招牌上画着猫头鹰的书店。Adrien 店门上方画着同一只猫头鹰。")], "nb_photo2")
    s.chat("nb_photo2", [
        ("adrien", L("Where did you get this? That's our shop. That's my grandfather, behind the counter. 1974…", "你从哪儿弄到这个的？这是我们的店。柜台后面是我爷爷。1974年……")),
        ("adrien", L("And this young man with the backpack… he has your notebook in his hand. Look.", "还有这个背着背包的年轻人……他手里拿着的就是你的这个笔记本。你看。")),
    ], "c4", )
    s.nodes["nb_photo2"]["set"] = {"paris_page": True}
    s.choice("c4", [
        (L("I'd love to come. For an hour — I have a talk to give.", "我很想去。待一个小时——我还要做报告。", ("For an hour", "for-an-hour", "先说清楚时间，是有分寸的答应。")), "c4a", {"tone": "yes, with limits", "set": {"party": "hour"}}),
        (L("That sounds amazing. But tonight I'm rehearsing. Rain check?", "听起来很棒。不过今晚我要排练。改天吧？", ("Rain check?", "p.rain-check", "礼貌地改天——这次理由很正当。")), "c4b", {"tone": "priorities", "set": {"party": "no"}}),
        (L("A sad poet? I'm in.", "忧郁的诗人？我去。", ("I'm in", "im-in", "我加入。")), "c4c", {"tone": "spontaneous", "set": {"party": "all"}}),
    ], prompt="A rooftop party")
    s.chat("c4a", [("adrien", L("One hour. Very responsible. I respect it, and I will try to make it two.", "一小时。很负责。我尊重，然后我会努力让它变成两小时。"))], "rgate")
    s.chat("c4b", [("adrien", L("Then come by after your talk. The cat will be here. So will I.", "那报告结束后来店里吧。猫会在。我也会在。", ("come by", "come-by", "顺便过来坐坐。")))], "rgate")
    s.chat("c4c", [("adrien", L("Perfect. Nine o'clock. Don't bring wine — the poet always brings too much.", "完美。九点。别带酒——那位诗人总是带太多。"))], "rgate")

    # ---- rehearsal
    s.gate("rgate", ["rehearse"], "reh", "pev2")
    s.event("pev2", "paris-events", "evening")
    s.scene("reh", [L("6 PM. Dana watches all twenty minutes without blinking, which is somehow worse than blinking.", "晚上6点。Dana 一眨不眨地看完了二十分钟，不知怎么，这比眨眼还让人难受。")], "reh2")
    s.chat("reh2", [
        ("dana", L("Okay. Your slides are great. You're hiding behind them.", "好。你的幻灯片很棒。但你在躲在它们后面。")),
        ("dana", L("Every time it gets interesting, you look at the screen. Look at the people. They're the point.", "每到精彩的地方，你就去看屏幕。看人。他们才是重点。")),
    ], "c5")
    s.choice("c5", [
        (L("That's fair. Can I run the opening again?", "说得对。我能把开头再来一遍吗？", ("That's fair", "p.fair", "接受批评——同一句话，又换了个场合。"), ("run the opening", "run-through", "把开头过一遍。")), "reh_a", {"tone": "accept", "set": {"prepared": True}}),
        (L("I look at the screen because I'm nervous, honestly.", "说实话，我看屏幕是因为紧张。"), "reh_b", {"tone": "honest", "set": {"prepared": True}}),
        (L("I think the slides are kind of the point, though.", "不过我觉得幻灯片才是重点吧。"), "reh_c", {"tone": "push back"}),
    ], prompt="Dana's feedback")
    s.chat("reh_a", [("dana", L("Good. Again. And this time, find one face and tell it the story.", "好。再来。这次找一张脸，把故事讲给他听。"))], "pev2")
    s.chat("reh_b", [("dana", L("Of course you are. Everybody is. The trick is to be nervous at them, not at the wall.", "当然紧张。每个人都紧张。诀窍是对着人紧张，而不是对着墙紧张。"))], "pev2")
    s.chat("reh_c", [("dana", L("Agree to disagree. But tomorrow, try looking up once. Just once. For me.", "那我们保留各自意见。不过明天，试着抬头看一次。就一次。为了我。", ("Agree to disagree", "agree-to-disagree", "各自保留意见，不再争论。")))], "pev2")

    # ---- Saturday night
    s.gate("evening", ["party=hour|all"], "party", "quiet")
    s.scene("party", [L("9 PM. The rooftop has fairy lights, mismatched chairs and a view of zinc roofs going silver. The sad poet is, in fact, very sad, and also very funny.", "晚上9点。屋顶上挂着小彩灯，椅子各不相同，眼前是一片渐渐变成银色的锌皮屋顶。那位忧郁的诗人确实很忧郁，也非常好笑。")], "party2", {"fx": {"energy": -1, "budget": -15}})
    s.chat("party2", [("adrien", L("So. Tell me one true thing about you that is not in your talk.", "那么。告诉我一件关于你的、不在你报告里的真事。"))], "c6")
    s.choice("c6", [
        (L("I'm a teacher who's terrified of being a student again. That's why I travel.", "我是个害怕重新当学生的老师。所以我才旅行。"), "p_a", {"tone": "honest", "set": {"adrien_close": True}}),
        (L("I once ate a spleen sandwich in Palermo and liked it.", "我在巴勒莫吃过一个猪脾三明治，还觉得挺好吃。"), "p_b", {"tone": "funny"}),
        (L("Ask me again after my talk.", "报告结束后再问我。"), "p_c", {"tone": "playful", "set": {"adrien_close": True}}),
    ], prompt="One true thing")
    s.chat("p_a", [("adrien", L("That's the best reason I've heard. Most people say \"to find myself.\" Nobody is lost in Paris. They are just lost.", "这是我听过最好的理由。大多数人说“为了找到自己”。在巴黎没人是在找自己。他们只是迷路了。"))], "pgate")
    s.chat("p_b", [("adrien", L("Okay. Now I am a little afraid of you. In a good way.", "好吧。现在我有点怕你了。是好的那种怕。", ("In a good way", "in-a-good-way", "Maya 哭的时候也这么说过。")))], "pgate")
    s.chat("p_c", [("adrien", L("Then I will be at your talk. Back row. Very quiet. Like a cat.", "那我会去听你的报告。最后一排。很安静。像只猫。"))], "pgate", )
    s.nodes["p_c"]["set"] = {"adrien_talk": True}
    s.gate("pgate", ["party=all"], "late", "leave")
    s.scene("late", [L("You stay until 1 AM. You don't regret it. You will regret it a little at 7 AM.", "你待到了凌晨1点。你不后悔。早上7点你会有一点点后悔。")], "sun", {"fx": {"energy": -1}})
    s.scene("leave", [L("At ten you say goodnight. Adrien walks you to the corner and says nothing clever, which is how you know he means it.", "十点，你说了晚安。Adrien 把你送到街角，什么俏皮话都没说——你就知道他是认真的。")], "sun")
    s.scene("quiet", [L("You eat a crêpe on the steps by the Seine and run your opening out loud to a pigeon. The pigeon is unimpressed. You feel ready anyway.", "你坐在塞纳河边的台阶上吃了个可丽饼，对着一只鸽子大声念你的开场白。鸽子不为所动。你还是觉得准备好了。")], "sun", {"fx": {"energy": 1, "budget": -6}})

    # ---- Sunday · the talk
    s.scene("sun", [L("Sunday, 10 AM. Forty chairs, thirty-one people, one microphone that whistles when you breathe.", "周日上午10点。四十把椅子，三十一个人，一支你一呼吸就啸叫的麦克风。")], "tgate", {"stop": "forum"})
    s.gate("tgate", ["energy<=1"], "shaky", "talk")
    s.scene("shaky", [L("Your first sentence comes out in the wrong order. You hear yourself say \"Good morning, I am talk.\" Somebody in the front row smiles kindly.", "你的第一句话顺序说反了。你听见自己说“早上好，我是报告”。前排有人友善地笑了笑。")], "talk")
    s.scene("talk", [L("Twenty minutes later, a man in the second row raises his hand.", "二十分钟后，第二排一个男人举起了手。")], "q")
    s.chat("q", [("local", L("Yes, thank you. This is more of a comment than a question…", "是的，谢谢。这与其说是问题，不如说是一个评论……", ("more of a comment than a question", "comment-not-question", "会议问答环节的经典开场——通常意味着他要讲很久。")))], "q2")
    s.scene("q2", [L("It is a comment. It is a four-minute comment about his own research. Dana, in the back, mouths: \"Every. Single. Time.\"", "这确实是个评论。一个长达四分钟、关于他自己研究的评论。坐在后面的 Dana 用口型说：“每。一。次。”")], "c7")
    s.choice("c7", [
        (L("Thank you for that. In the interest of time — does anyone have a question?", "谢谢您的分享。考虑到时间——还有其他人有问题吗？", ("In the interest of time", "interest-of-time", "开会时礼貌地打断、推进议程的标准说法。")), "q_a", {"tone": "professional", "set": {"qa": "redirect"}}),
        (L("That's a really interesting point. Maybe we can talk more at the coffee break?", "这个观点很有意思。也许我们茶歇时可以多聊聊？", ("That's a really interesting point", "interesting-point", "礼貌又不接话的回应。")), "q_b", {"tone": "gracious", "set": {"qa": "gracious"}}),
        (L("So… if I understand correctly, your question is: do I agree? Yes, partly.", "所以……如果我理解得没错，您的问题是：我是否同意？是的，部分同意。", ("if I understand correctly", "if-i-understand", "把对方的长篇大论收拢成一个问题。")), "q_c", {"tone": "witty", "set": {"qa": "witty"}}),
    ], prompt="More of a comment")
    s.scene("q_a", [L("A young woman in the third row asks how you teach tones to people who can't hear them yet. It's the question your whole talk was waiting for.", "第三排一个年轻女人问，你怎么教那些还听不出声调的人。这正是你整个报告都在等的问题。")], "after")
    s.scene("q_b", [L("He beams. You've made a friend you didn't want. But the room relaxes, and the next question is a good one.", "他笑容满面。你交到了一个并不想交的朋友。不过全场放松了下来，下一个问题问得很好。")], "after")
    s.scene("q_c", [L("The room laughs — with you, not at him. He laughs too. Dana gives you a slow, single nod, which from Dana is a standing ovation.", "全场都笑了——是跟你一起笑，不是笑他。他也笑了。Dana 缓缓地点了一下头，这对 Dana 来说相当于起立鼓掌。")], "after")
    s.gate("after", ["adrien_talk"], "back_row", "after2")
    s.scene("back_row", [L("In the back row, very quiet, like a cat: Adrien. He holds up a book. On the cover, in pen: \"Ask me again.\"", "最后一排，很安静，像只猫：是 Adrien。他举起一本书。封面上用笔写着：“再问我一次。”")], "after2")
    s.gate("after2", ["prepared"], "dana_end", "final")
    s.chat("dana_end", [
        ("dana", L("You looked at the people. Twice. I counted.", "你看了观众。两次。我数了。")),
        ("dana", L("Next spring I'm running a workshop in Chicago. I need a co-presenter who isn't boring. Think about it.", "明年春天我在芝加哥办个工作坊。我需要一个不无聊的搭档。考虑一下。")),
    ], "c8")
    s.choice("c8", [
        (L("I don't need to think about it. Yes.", "不用考虑。我去。"), "final", {"tone": "yes", "set": {"chicago": True}}),
        (L("Can I get back to you? That's a big step.", "我能晚点答复你吗？这一步有点大。", ("get back to you", "get-back-to-you", "稍后答复。"), ("a big step", "big-step", "重要的一步。")), "final", {"tone": "careful", "set": {"chicago": "maybe"}}),
    ], prompt="Chicago?")
    s.gate("final", ["adrien_close", "party=hour|no"], "end_bookmark", "final2")
    s.gate("final2", ["chicago"], "end_mentor", "final3")
    s.gate("final3", ["energy<=0"], "end_tired", "end_merci")
    s.end("end_bookmark", "Bookmark", "Your train leaves at six. In your bag: a novel about a goose, a red-inked bookmark with a phone number on it, and the strong suspicion that you'll be back.", hidden=True,
          zh="你的火车六点开。包里有：一本关于鹅的小说，一张写着电话号码的红墨水书签，还有一种强烈的预感——你还会回来的。")
    s.end("end_mentor", "Chicago, maybe", "You came to give one talk. You're leaving with a mentor, a workshop in Chicago and Dana's rule: look at the people. They're the point.",
          zh="你来做一场报告。离开时，你有了一位导师、一个芝加哥的工作坊，还有 Dana 的规矩：看着人。他们才是重点。")
    s.end("end_tired", "Running on croissants", "You gave a good talk on four hours of sleep and three croissants. You sleep from Paris to the border and wake up with a seat-belt pattern on your cheek.",
          zh="你只睡了四个小时、吃了三个可颂，却做了一场不错的报告。你从巴黎一路睡到边境，醒来时脸上印着安全带的花纹。")
    s.end("end_merci", "Merci, Paris", "A door that needs lifting, a city that needs walking and twenty minutes that went better than you feared. Not bad for forty-eight hours.",
          zh="一扇得先抬再推的门，一座得用脚丈量的城市，还有比你担心的顺利得多的二十分钟。四十八小时，还不错。")
    return s.pack()


def paris_deck():
    cards = []

    def metro(s):
        s.chat("start", [("local", L("Pardon — this line is closed today. Travaux. Works.", "抱歉——这条线今天关闭。施工。"))], "c")
        s.choice("c", [
            (L("No problem — which line should I take instead?", "没问题——那我该换哪条线？", ("instead", "instead", "代替、换成。")), "a", {"tone": "calm"}),
            (L("Then I'll walk. It's Paris. Walking is the point.", "那我就走路。这可是巴黎。走路才是重点。"), "b", {"tone": "walk", "fx": {"energy": -1}, "note": "−1 energy"}),
        ], prompt="Line closed")
        s.scene("a", [L("Two changes and one wrong direction later, you arrive. Every Parisian on the train looked exactly as annoyed as you.", "换了两次车、坐反了一次方向之后，你到了。车上每个巴黎人看起来都跟你一样烦。")], "end")
        s.scene("b", [L("You walk along the river and find a market selling only mushrooms and a man selling only old keys.", "你沿着河走，发现一个只卖蘑菇的集市，还有一个只卖旧钥匙的男人。")], "end")
        s.ret("end")
    cards.append(card("pa-metro", "Travaux", metro))

    def cafe(s):
        s.chat("start", [("local", L("Inside or terrace? Terrace is cold. But everybody sits on the terrace.", "里面还是露台？露台冷。不过大家都坐露台。"))], "c")
        s.choice("c", [
            (L("Terrace. When in Paris.", "露台。入乡随俗嘛。", ("When in Paris", "when-in-rome", "改自 When in Rome——入乡随俗。")), "a", {"tone": "local", "fx": {"budget": -5}, "note": "−€5"}),
            (L("Inside, please. I'm not that brave.", "里面，谢谢。我没那么勇敢。"), "b", {"tone": "cozy", "fx": {"budget": -5, "energy": 1}, "note": "−€5 · +1 energy"}),
        ], prompt="Café")
        s.scene("a", [L("You sit facing the street like everyone else, as if the street were a theater. It is.", "你像其他人一样面朝街道坐着，好像街道是一座剧场。它确实是。")], "end")
        s.scene("b", [L("Inside, it smells like butter and old wood. The waiter almost smiles. Almost.", "里面有黄油和老木头的味道。服务员差点笑了。差点。")], "end")
        s.ret("end")
    cards.append(card("pa-cafe", "Terrace", cafe))

    def lost(s):
        s.chat("start", [("local", L("Excuse me, you are American? Can you take a picture of us? With the… you know… the tower.", "打扰一下，你是美国人吗？能帮我们拍张照吗？和那个……你知道的……塔。"))], "c")
        s.choice("c", [
            (L("Not American, but happy to!", "不是美国人，不过很乐意！", ("happy to", "happy-to", "乐意效劳。")), "a", {"tone": "helpful"}),
            (L("Sure — do you want vertical or horizontal?", "当然——要竖拍还是横拍？"), "a", {"tone": "pro"}),
        ], prompt="A photo")
        s.scene("a", [L("You take twenty photos. In nineteen of them, someone is blinking. They choose the nineteenth.", "你拍了二十张。其中十九张都有人眨眼。他们选了第十九张。")], "end")
        s.ret("end")
    cards.append(card("pa-photo", "The tower", lost))
    return _deck("paris-events", "Paris events", PAR_CAST, cards)
