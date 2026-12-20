"""Office Hours · Season 2 "Spring Semester" — episodes 1–2.
The center starts a partnership with a (fictional) medical university. Everyone and everything here is invented.
"""
from story_kit import Story, L
from content_office import mail
from content_office2 import CAST as BASE, TEAM

CAST = dict(BASE)
CAST.update({
    "ilie": {"name": "Dr. Ilie", "bio": "Vice-Rector for International Relations, Stejar University of Medicine. Formal, warm, always five minutes from his next meeting.", "color": "#2F3E5C", "rel": "partner",
             "reg": ["neutral", "polite", "work"]},
    "irina": {"name": "Irina", "bio": "Runs Dr. Ilie's international office. Answers emails in four minutes. Expects the same.", "color": "#6D597A", "rel": "partner",
              "reg": ["neutral", "work", "polite", "casual"]},
    "vasilescu": {"name": "Mrs. Vasilescu", "bio": "Principal of a local high school. Loves your workshops. Has no budget, endless ideas.", "color": "#B56576", "rel": "partner",
                  "reg": ["neutral", "polite"]},
    "nate": {"name": "Nate", "bio": "New part-time program assistant from Ohio. Says yes to everything. Then it gets complicated.", "color": "#E09F3E", "rel": "colleague",
             "reg": ["casual", "neutral", "work", "slang"]},
    "andrei": {"name": "Andrei", "bio": "Third-year medical student and class rep. Lives on coffee and the anatomy exam schedule.", "color": "#3A7D44", "rel": "student",
               "reg": ["neutral", "casual", "polite"]},
    "parent": {"name": "A parent", "bio": "", "color": "#6B7280", "rel": "parent", "reg": ["neutral", "polite"]},
    "dobre": {"name": "Mr. Dobre", "bio": "Finance office. Kind, precise, has seen every trick with an invoice.", "color": "#5C6B73", "rel": "admin",
              "reg": ["neutral", "work", "polite"]},
})


def meta(n, title, tagline, when, cast_ids):
    cast = {k: CAST[k] for k in cast_ids}
    return dict(id=f"office-s2-e{n}", type="episode", world="office", ui="story", version=1, rev=0, season=2, seasonTitle="Spring Semester",
                order=n, title=title, tagline=tagline, when=when, cast=cast, rel="work", start="start")


# ---------------------------------------------------------------- Season 2 · episode 1
def ep1():
    s = Story(**meta(1, "Can you just…?", "A new partner, thirty-eight medical students and a very small word: \"just.\"", "Monday, January 11, 8:15 AM",
                     ["linda", "sofia", "greg", "andrei", "vasilescu", "ilie", "irina"]))
    s.scene("start", [
        L("First day back. Forty-seven unread emails, a radiator that clanks like a drum solo and, taped to your monitor, a sticky note in Greg's handwriting: \"Prioritize. — G.\"",
          "开学第一天。四十七封未读邮件，一台像在打鼓独奏一样哐哐响的暖气片，还有显示器上贴着的一张 Greg 手写的便利贴：“分清轻重缓急。——G”",
          ("Prioritize", "prioritize", "分清先后、排优先级。")),
    ], "l1")
    s.chat("l1", [
        ("linda", L("BIG news! 🎉 We're officially partnering with Stejar University of Medicine. Thirty-eight medical students signed up for Chinese over the break.", "大新闻！🎉 我们正式和 Stejar 医科大学合作了。寒假期间有三十八个医学生报名学中文。"), TEAM),
        ("linda", L("Dr. Ilie wants to meet Thursday at 11. You're the face of the program now!", "Ilie 博士想在周四11点见面。你现在就是这个项目的门面了！", ("the face of the program", "face-of", "项目的代表人物、门面。")), TEAM),
        ("linda", L("Quick ask — could you just put together a timetable for them by Wednesday? Thanks, you're the best!", "有个小请求——你能不能在周三前给他们排个课表？谢谢，你最棒了！",
                    ("could you just", "can-you-just", "“你能不能就……”——just 让请求听起来很小，其实不一定。")), TEAM),
    ], "andrei")
    s.chat("andrei", [
        ("andrei", L("Dear Professor, I'm the class rep for the third-year group. Our only free times are 7:00 AM or 8:00 PM, because of anatomy labs. Our anatomy exam is February 18th and nobody will come to anything that week. Sorry! Also, one student, Ioana, studied in Shanghai for a year and asks if she can skip the beginner level. Thank you, Andrei",
                     "教授您好，我是三年级的班代表。因为解剖实验课，我们只有早上7点或晚上8点有空。我们的解剖考试在2月18日，那一周谁都不会来上任何课。抱歉！另外，有个同学 Ioana 在上海学了一年，她问能不能跳过初级。谢谢，Andrei",
                     ("class rep", "class-rep", "班级代表。"), ("skip the beginner level", "skip-level", "跳过初级、直接上更高的级别。")),
         mail("Chinese classes — schedule + a question")),
    ], "c1")
    s.choice("c1", [
        (L("Two sections: 7 AM Tuesdays and 8 PM Thursdays. No class in exam week — we'll call it \"anatomy break.\"", "开两个班：周二早上7点和周四晚上8点。考试那周停课——就叫它“解剖假”。"), "t_split", {"tone": "two sections", "set": {"med": "split"}}),
        (L("One section, Wednesdays at 8 PM, with a two-week exam pause. One group is easier to build a class culture with.", "开一个班，每周三晚上8点，考试期间暂停两周。一个班更容易形成班级氛围。", ("class culture", "class-culture", "班级氛围、班级文化。")), "t_one", {"tone": "one section", "set": {"med": "evening"}}),
        (L("Ask them first: \"Which would you actually attend — honestly — after a twelve-hour day?\"", "先问他们：“说实话——上了十二个小时的课以后，你们真的会来上哪一个？”"), "t_ask", {"tone": "ask the students", "set": {"med": "ask"}}),
    ], prompt="The timetable")
    s.chat("t_split", [("andrei", L("Thank you! The 7 AM people say they'll be \"emotionally present.\" Physically, we'll see.", "谢谢您！早上7点那批人说他们会“精神上到场”。至于身体上，再说吧。"), mail("Re: Chinese classes"))], "ioana")
    s.chat("t_one", [("andrei", L("Perfect. Wednesday nights are when we're most awake anyway. Which says a lot about medical school.", "完美。反正周三晚上是我们最清醒的时候。这很能说明医学院是什么样子。", ("says a lot about", "says-a-lot", "很能说明……")), mail("Re: Chinese classes"))], "ioana")
    s.chat("t_ask", [
        ("andrei", L("I asked. 29 votes for 8 PM, 4 for 7 AM, and 5 people who replied \"coffee.\"", "我问了。29票选晚上8点，4票选早上7点，还有5个人回复“咖啡”。"), mail("Re: Chinese classes")),
    ], "ioana")
    s.nodes["t_ask"]["set"] = {"med": "evening"}
    s.choice("ioana", [
        (L("Reply to Ioana: \"Let's do a fifteen-minute chat and a short reading check this week. Then we'll find the right level together.\"", "回复 Ioana：“这周我们先聊十五分钟，再做个简短的阅读测试。然后一起找到适合你的级别。”"), "i_test", {"tone": "placement check", "set": {"ioana": "test"}}),
        (L("Reply to Ioana: \"This semester we only have Beginner. Would you like an independent reading plan, with check-ins every two weeks?\"", "回复 Ioana：“这学期我们只开初级班。你想不想要一个自主阅读计划，每两周和我碰一次面？”", ("check-ins", "check-in-n", "定期简短碰面、了解进度。")), "i_plan", {"tone": "alternative", "set": {"ioana": "plan"}}),
    ], prompt="Ioana wants to skip Beginner")
    s.chat("i_test", [("andrei", L("She says thank you and she's \"scared but excited.\" Same, honestly.", "她说谢谢，她“又害怕又兴奋”。说实话，我也是。"), mail("Re: Chinese classes"))], "vas")
    s.chat("i_plan", [("andrei", L("She's thrilled. She's already bought three notebooks. That's how you know.", "她太高兴了。已经买了三个笔记本。看这个就知道了。"), mail("Re: Chinese classes"))], "vas")

    s.chat("vas", [
        ("vasilescu", L("Dear Narak, my students are STILL talking about your December workshop! Could you come every Friday afternoon for a Chinese club? Just one hour. Unfortunately we have no budget this year, but the children are so motivated. Warmly, Elena Vasilescu",
                        "亲爱的 Narak，我的学生们到现在还在谈论你十二月的工作坊！你能每周五下午来做一个中文俱乐部吗？就一个小时。很遗憾今年我们没有预算，但孩子们真的很积极。致以温暖的问候，Elena Vasilescu",
                        ("Just one hour", "just-one", "“就一个小时”——每周一次，加上路程，其实不止。"), ("no budget", "no-budget", "没有经费。")),
         mail("A small request 🙂")),
    ], "r1")
    s.read("r1", "What is Mrs. Vasilescu really asking for?", [
        ("A weekly, unpaid commitment for the whole semester.", "likely", "\"Every Friday\" plus \"no budget\" is a semester of volunteer work — about 16 hours of teaching, plus travel and prep."),
        ("A one-time visit.", "unlikely", "She wrote \"every Friday.\""),
        ("A way to start a real partnership, if someone can find the money later.", "possible", "Schools often start with enthusiasm and look for funding once something works."),
    ], "c2", zh="“每周五”加上“没有预算”，就是一整个学期的义务工作。不过，热情的开头有时也能发展成真正的合作。")
    s.choice("c2", [
        (L("\"I'd love to! See you Friday.\"", "“我很乐意！周五见。”"), "v_yes", {"tone": "yes", "set": {"club": "yes"}}),
        (L("\"I'd love to make this work. Could we start with a six-week pilot, every other Friday? I'll ask my director about making it official.\"", "“我很想促成这件事。我们能不能先做一个为期六周的试点，隔周一次？我会问问我的主任，看能不能正式立项。”",
           ("make this work", "make-work", "想办法让事情成功。"), ("a six-week pilot", "pilot", "试点项目。"), ("every other Friday", "every-other", "隔一个周五。")), "v_pilot", {"tone": "pilot", "set": {"club": "pilot"}}),
        (L("\"Thank you for thinking of us! I can't commit to a weekly club this semester, but I can send materials and visit once in March for a culture day.\"", "“谢谢您想到我们！这学期我没法承诺每周的俱乐部，但我可以发一些教学材料，并在三月去做一次文化日。”",
           ("I can't commit to", "cant-commit", "礼貌地表明无法承诺。")), "v_no", {"tone": "kind no", "set": {"club": "no"}}),
    ], prompt="A small request")
    s.chat("v_yes", [("vasilescu", L("Wonderful!!! The children will make a banner. Also, could you bring the materials? We don't have a printer that works.", "太好了！！！孩子们会做一条横幅。另外，你能带上材料吗？我们没有能用的打印机。"), mail("Re: A small request 🙂"))], "talk")
    s.chat("v_pilot", [("vasilescu", L("A pilot! How professional. Yes, of course. I'll find a room with a working heater. Probably.", "试点！真专业。好的，当然。我会找一间暖气能用的教室。大概吧。"), mail("Re: A small request 🙂"))], "talk")
    s.chat("v_no", [("vasilescu", L("I understand completely. March it is! The children will make a banner anyway.", "我完全理解。那就三月！孩子们反正还是会做一条横幅的。"), mail("Re: A small request 🙂"))], "talk")

    s.chat("talk", [
        ("linda", L("Oh! And could you just do a ten-minute talk at International Week on Thursday? 10 AM. Right before Dr. Ilie. You'll be great!", "哦！还有，你能不能在周四的国际周上做个十分钟的发言？上午10点。就在见 Ilie 博士之前。你会讲得很好的！"), TEAM),
    ], "r2")
    s.read("r2", "Linda has now asked for three things with \"just.\" What's going on?", [
        ("She's excited, busy, and doesn't see how the small asks add up.", "likely", "Linda isn't testing you. From her desk, each request really does look small."),
        ("She's testing how much you can handle.", "unlikely", "Nothing she's said suggests a test."),
        ("She thinks you don't have enough to do.", "unlikely", "She knows about the 38 new students. She just isn't counting hours."),
    ], "c3", zh="Linda 不是在考验你。在她看来，每个请求都确实很小——只是她没把它们加在一起算。")
    s.choice("c3", [
        (L("\"Sure! Happy to.\"", "“当然！乐意之至。”"), "l_yes", {"tone": "yes", "set": {"lask": "yes"}}),
        (L("\"Happy to help with all of it — can we look at priorities together? I can do the timetable and Dr. Ilie really well this week. The talk would have to be short and rough.\"", "“这些我都乐意帮忙——我们能一起看看优先级吗？这周我能把课表和见 Ilie 博士这两件事做好。发言的话就只能简短粗糙一点。”",
           ("look at priorities together", "priorities", "一起排优先级——不说“不”，而是让对方一起做选择。")), "l_prio", {"tone": "priorities", "set": {"lask": "priority"}}),
        (L("\"Could Sofia give the talk? She knows the program, and it would look great on her CV.\"", "“能让 Sofia 来发言吗？她了解这个项目，而且这对她的简历很有帮助。”",
           ("look great on her CV", "on-cv", "对简历有好处。")), "l_sofia", {"tone": "delegate", "set": {"lask": "sofia"}}),
    ], prompt="Reply to Linda")
    s.chat("l_yes", [("linda", L("You're a rock star. 🌟", "你是超级明星。🌟", ("rock star", "rock-star", "夸人能干、靠谱。")), TEAM)], "greg")
    s.chat("l_prio", [
        ("linda", L("Oh gosh. You're right, I just keep adding things. Timetable and Ilie first. I'll do the talk myself — I love a microphone.", "天哪。你说得对，我一直在往上加事情。课表和 Ilie 优先。发言我自己来——我喜欢拿话筒。",
                    ("Oh gosh", "oh-gosh", "温和的惊叹，美国中西部风格。")), TEAM),
        ("linda", L("Thank you for telling me instead of just drowning. 🙏", "谢谢你直接告诉我，而不是自己默默被淹没。🙏", ("drowning", "drowning", "被工作淹没。")), TEAM),
    ], "greg")
    s.chat("l_sofia", [
        ("sofia", L("Me? On a stage? With a microphone? …Yes. Obviously yes.", "我？上台？拿着话筒？……好。当然好。"), TEAM),
        ("linda", L("Love it. Growth opportunity! 🌱", "太好了。成长机会！🌱", ("Growth opportunity", "growth-opp", "职场用语：成长机会。")), TEAM),
    ], "greg")

    s.scene("greg", [L("In the hallway, Greg is packing books into a box labeled JUNE. He doesn't look up.", "走廊里，Greg 正在把书装进一个写着“六月”的箱子。他没抬头。")], "g1")
    s.chat("g1", [
        ("greg", L("I saw the email chain. Advice from someone with fifteen years and a box: in this job, \"can you just\" is the most expensive phrase in English.", "我看到那串邮件了。给你一个干了十五年、正在装箱的人的建议：这份工作里，“你能不能就……”是英语里最贵的一句话。")),
        ("greg", L("Nobody will protect your calendar for you. Not even nice people. Especially not nice people.", "没有人会替你守护你的日程表。好人也不会。尤其是好人。", ("protect your calendar", "protect-calendar", "守住自己的时间安排。"))),
    ], "c4")
    s.choice("c4", [
        (L("Write that on a sticky note. I'll put it next to the other one.", "把这句写在便利贴上吧。我贴在另一张旁边。"), "g_note", {"tone": "warm"}),
        (L("What do you wish you'd said no to?", "你希望自己当初拒绝过什么？"), "g_ask", {"tone": "curious", "set": {"greg_tip": True}}),
    ], prompt="Greg's advice")
    s.chat("g_note", [("greg", L("I already did. It's on your chair.", "已经写了。在你椅子上。"))], "meet")
    s.chat("g_ask", [
        ("greg", L("Committees. Eleven of them. I was \"just\" on all of them. I can't name one thing any of them decided.", "各种委员会。十一个。我“只是”每个都参加一下。我说不出其中任何一个做过什么决定。")),
        ("greg", L("Say yes to things you'll still care about in five years. Say \"let me check\" to everything else.", "对五年后你还会在乎的事说“好”。对其他所有事说“我先确认一下”。", ("let me check", "let-me-check", "争取时间的万能回答。"))),
    ], "meet")

    s.scene("meet", [L("Thursday, 11:00. Dr. Ilie's office has three flags, a coffee machine nobody is allowed to touch, and Irina, who has already printed your timetable.", "周四11点。Ilie 博士的办公室里有三面旗子、一台谁都不许碰的咖啡机，还有 Irina——她已经把你的课表打印出来了。")], "m1")
    s.chat("m1", [
        ("ilie", L("Thank you for coming. We are very pleased. The rector would like the Chinese program to grow. Perhaps one hundred students next year.", "谢谢您来。我们非常满意。校长希望中文项目能扩大。也许明年一百个学生。")),
        ("ilie", L("And a summer camp in China for our students. That would be wonderful for our international profile.", "还有，为我们的学生办一个去中国的夏令营。这对我们的国际形象会非常好。", ("international profile", "profile", "国际知名度、形象。"))),
        ("irina", L("Applications would need to open in March. I'll send you the calendar.", "报名需要在三月开放。我会把日程表发给您。")),
    ], "c5")
    s.choice("c5", [
        (L("\"That's exciting. To grow it well, we'd need three things: a second teacher, a budget line for the camp, and someone to help with admin. Could we put that in writing?\"", "“这让人很振奋。要把它做好，我们需要三样东西：第二位老师、夏令营的专项预算，以及一个帮忙处理行政的人。我们能把这些写成书面材料吗？”",
           ("a budget line", "budget-line", "预算里的专项条目。"), ("put that in writing", "in-writing", "形成书面文件。")), "m_case", {"tone": "make the case", "set": {"ilie": "case"}}),
        (L("\"Wonderful. We'll make it happen.\"", "“太好了。我们一定做到。”", ("make it happen", "make-happen", "让它实现。")), "m_yes", {"tone": "enthusiastic yes", "set": {"ilie": "yes"}}),
        (L("\"Let's grow in steps: this semester, a strong first group. Next year, more sections. The camp in 2028, when we can do it properly.\"", "“我们一步一步来：这学期，先带好第一批学生。明年，再多开几个班。夏令营放到2028年，等我们能好好办的时候。”",
           ("in steps", "in-steps", "分阶段地。")), "m_phase", {"tone": "step by step", "set": {"ilie": "phased"}}),
    ], prompt="Dr. Ilie's plans")
    s.chat("m_case", [
        ("ilie", L("You are very… American. I mean this as a compliment. Irina, please make a note.", "您非常……美国范儿。我这是在夸您。Irina，请记下来。")),
        ("irina", L("Already noted. I'll draft a one-page proposal and send it to you by Monday for comments.", "已经记下了。我会起草一页的提案，周一前发给您征求意见。", ("for comments", "for-comments", "发给对方征求修改意见。"))),
    ], "end_g")
    s.chat("m_yes", [
        ("ilie", L("Excellent! Irina will send the camp guidelines. They are only forty pages.", "太好了！Irina 会把夏令营指南发给您。只有四十页。")),
    ], "end_g")
    s.chat("m_phase", [
        ("ilie", L("Hm. The rector likes things quickly. But I like things that work. Let us discuss steps.", "嗯。校长喜欢快。但我喜欢能做成的事。我们来讨论一下步骤。")),
        ("irina", L("I'll still open camp applications in March. Interest only, no promises.", "我还是会在三月开放夏令营的意向登记。只是了解意向，不做承诺。", ("no promises", "no-promises", "不做承诺。"))),
    ], "end_g")
    s.chat("end_g", [
        ("irina", L("One more thing: the Chinese New Year gala is February 5th. The rector will attend. We look forward to it.", "还有一件事：春节晚会在2月5日。校长会出席。我们很期待。"), mail("Following up — gala")),
    ], "eg1")
    s.gate("eg1", ["club=pilot", "lask=priority|sofia", "ilie=case"], "end_plan", "eg2")
    s.gate("eg2", ["club=yes", "lask=yes"], "end_yes", "eg3")
    s.gate("eg3", ["ilie=yes"], "end_forty", "end_clear")
    s.end("end_plan", "A plan on one page", "Monday, 9:04 AM: Irina's proposal arrives with your three points in bold. Linda forwards it to the director with one line: \"This is how we grow.\" Greg's new sticky note says: \"Good. — G.\"", hidden=True,
          zh="周一上午9:04：Irina 的提案到了，你的三点用粗体标了出来。Linda 把它转给主任，只附了一句话：“这就是我们发展的方式。”Greg 的新便利贴上写着：“很好。——G”")
    s.end("end_yes", "Yes, yes, yes", "7 AM Tuesdays. 8 PM Thursdays. Fridays at the high school. A talk on Thursday. You are the face of the program. The face is tired.",
          zh="周二早上7点。周四晚上8点。周五去高中。周四还有发言。你是这个项目的门面。这张脸很累。")
    s.end("end_forty", "Forty pages", "The camp guidelines arrive at 11:52. Forty-three pages, actually. Page 2 says the application must be submitted \"by March 1.\" You have a lot of reading to do.",
          zh="夏令营指南在11:52到了。其实是四十三页。第2页写着申请必须“在3月1日前”提交。你有很多东西要读。")
    s.end("end_clear", "Kind and clear", "You said yes where it mattered and \"let's check\" everywhere else. Nobody was upset. That's the part nobody tells you: clear is kind.",
          zh="重要的事你说了“好”，其他的事都说“我们确认一下”。没有人不高兴。这就是没人告诉你的部分：清楚就是一种善意。")
    return s.pack()


# ---------------------------------------------------------------- Season 2 · episode 2
def ep2():
    s = Story(**meta(2, "Year of the Goat", "Four days to the gala. Three quotes. Two volunteer schedules. One animal — but which one?", "Monday, February 1, 9:00 AM",
                     ["irina", "dobre", "nate", "linda", "sofia", "amara", "mei", "tyler", "ilie", "parent"]))
    s.chat("start", [
        ("irina", L("Good morning. Small update to the gala program: the rector will give a speech. Ten minutes. Also, the rector's office prefers that the event ends by 8:00.", "早上好。晚会节目单小小调整一下：校长会致辞。十分钟。另外，校长办公室希望活动在8点前结束。"), mail("Gala — program update")),
    ], "s1")
    s.scene("s1", [L("Your program is already ninety minutes long, starts at 6:30 and has eleven acts, including a dragon that requires nine students and one very tall one.", "你的节目单本来就有九十分钟，6点半开始，十一个节目，其中包括一条需要九个学生——外加一个特别高的学生——的龙。")], "c1")
    s.choice("c1", [
        (L("\"Of course — thank you for letting us know. To end by 8:00, could the rector's speech be five minutes, or could we start at 6:15?\"", "“当然——谢谢您告知。为了8点前结束，校长致辞能否控制在五分钟，或者我们6点15分开始？”", ("thank you for letting us know", "letting-know", "感谢告知——礼貌接受变化的开场。")),
         "p_neg", {"tone": "negotiate", "set": {"program": "negotiate"}}),
        (L("Cut one student act to make room.", "砍掉一个学生节目，腾出时间。"), "p_cut", {"tone": "cut", "set": {"program": "cut"}}),
        (L("Say yes and tell every act to be \"a little faster.\"", "答应下来，然后让每个节目都“快一点”。"), "p_squeeze", {"tone": "squeeze", "set": {"program": "squeeze"}}),
    ], prompt="Ten more minutes")
    s.chat("p_neg", [("irina", L("Starting at 6:15 is fine. I'll mention five minutes to the rector. No promises — he likes his speeches.", "6点15分开始可以。我会跟校长提五分钟的事。不保证——他喜欢讲话。"), mail("Re: Gala — program update"))], "fin")
    s.chat("p_cut", [("tyler", L("Wait, which act? Please don't say the magic trick. I've been practicing the magic trick since November.", "等等，砍哪个节目？千万别说是魔术。我从十一月就开始练这个魔术了。"), TEAM)], "fin")
    s.chat("p_squeeze", [("sofia", L("\"A little faster.\" Tell that to the dragon.", "“快一点。”你去跟那条龙说。"), TEAM)], "fin")

    s.chat("fin", [
        ("dobre", L("Dear Narak, thank you for the documents. Two small issues. For purchases over 1,000 lei, we need three quotes; the lantern invoice (1,400 lei) has only one. Also, the invoice is in your name, not the university's. We can't reimburse it like this. Kind regards, M. Dobre",
                    "亲爱的 Narak，谢谢你提交的文件。有两个小问题。1000列伊以上的采购需要三份报价；灯笼发票（1400列伊）只有一份。另外，发票开的是你个人的名字，而不是学校的。这样我们没法报销。此致，M. Dobre",
                    ("three quotes", "quotes", "三家报价——财务采购的常见规定。"), ("in your name", "in-name", "以你的名义（开发票）。")),
         mail("Lantern invoice — 2 small issues")),
    ], "c2")
    s.choice("c2", [
        (L("\"Is an exception possible, given the deadline? I'm happy to write a short justification.\"", "“鉴于时间紧，有没有可能破例？我很乐意写一份简短的说明。”", ("a short justification", "justification", "简短的理由说明。")), "f_exc", {"tone": "ask for an exception", "set": {"quotes": "exception"}}),
        (L("Get two more quotes today and ask the shop to reissue the invoice to the university.", "今天再拿两份报价，并请店家把发票重新开给学校。", ("reissue", "reissue", "重新开具（发票）。")), "f_get", {"tone": "do it properly", "set": {"quotes": "get"}}),
        (L("Ask the shop to split it into two invoices of 700 lei each.", "请店家拆成两张各700列伊的发票。"), "f_split", {"tone": "split it", "set": {"quotes": "split"}}),
    ], prompt="Reply to finance")
    s.chat("f_get", [
        ("dobre", L("Thank you. This is exactly right. I wish everyone did this. I'm not allowed to say that, but I wish it.", "谢谢。这样完全正确。我希望每个人都这样做。我不该这么说，但我真这么希望。"), mail("Re: Lantern invoice")),
    ], "vol")
    s.chat("f_exc", [
        ("dobre", L("Exceptions are possible with the director's signature. It takes about a week. The gala is Friday. I'm just saying.", "有主任签字可以破例。大概需要一个星期。晚会在周五。我只是说说。"), mail("Re: Lantern invoice")),
    ], "vol")
    s.chat("f_split", [
        ("linda", L("Hey — just saw your note to the shop. Please don't split invoices. I know it's tempting. Auditors call that \"splitting to avoid a threshold,\" and it's the one thing they always find.", "嘿——刚看到你给店家的留言。请不要拆发票。我知道这很诱人。审计把这叫作“为规避限额而拆单”，而且这是他们每次都能查出来的事。",
                    ("splitting to avoid a threshold", "threshold", "为规避金额限制而拆分采购——财务红线。")), TEAM),
        ("linda", L("Let's just get the quotes. I'll help. Not mad! Just saving future-you.", "我们还是去拿报价吧。我来帮忙。没生气！只是在拯救未来的你。", ("future-you", "future-you", "“未来的你”，提醒以后的后果。")), TEAM),
    ], "vol")
    s.nodes["f_split"]["set"] = {"quotes": "split"}

    s.chat("vol", [
        ("amara", L("Hi all, sorry, I'm confused — Nate told the twelve volunteers to come at 4, and Sofia told them 5? Also two people got different T-shirt sizes than they asked for. Sorry!!", "大家好，抱歉，我有点糊涂——Nate 让十二个志愿者4点来，Sofia 让他们5点来？还有两个人收到的T恤尺码和他们要的不一样。抱歉！！"), TEAM),
        ("nate", L("Honestly, volunteer stuff isn't really in my job description. I was just trying to help.", "说实话，志愿者的事其实不在我的工作职责里。我只是想帮忙。", ("isn't really in my job description", "job-description", "“这不在我的职责范围内”——在职场里听起来很刺耳。")), TEAM),
    ], "r1")
    s.read("r1", "What's really going on with Nate?", [
        ("Nobody told him clearly what he owns, so he said yes to everything and now feels blamed.", "likely", "New people often overpromise. \"I was just trying to help\" is defensive — he feels attacked in a group chat."),
        ("He doesn't care about the event.", "unlikely", "He messaged twelve volunteers on his own. That's not someone who doesn't care."),
        ("He's trying to get out of work.", "possible", "Some people use the job description as a shield. But he volunteered for this."),
    ], "c3", zh="新人常常什么都答应。“我只是想帮忙”是一种防御——他在群里觉得被指责了。")
    s.choice("c3", [
        (L("Message Nate privately: \"Thanks for jumping in. Let's split this cleanly so nobody gets double messages: you own T-shirts and the photo booth, Sofia owns volunteer times. Sound good?\"", "私下给 Nate 发消息：“谢谢你主动帮忙。我们把分工理清楚，免得大家收到重复消息：T恤和拍照区归你，志愿者时间归 Sofia。这样可以吗？”",
           ("Thanks for jumping in", "jump-in", "谢谢你主动帮忙。"), ("you own", "own-task", "职场里 own 当动词：负责到底。")), "n_dm", {"tone": "private & clear", "set": {"nate": "talk"}}),
        (L("Ask Linda to clarify everyone's roles in writing.", "请 Linda 把每个人的分工写成书面说明。"), "n_linda", {"tone": "escalate kindly", "set": {"nate": "linda"}}),
        (L("Fix it yourself tonight. Faster than a conversation.", "今晚自己把事情搞定。比沟通快。"), "n_fix", {"tone": "fix it alone", "set": {"nate": "fix"}}),
    ], prompt="Sort out the volunteers")
    s.chat("n_dm", [
        ("nate", L("Yeah. Sorry. I think I said yes to like six things my first week. T-shirts and photo booth — I've got it.", "嗯。抱歉。我觉得我第一周大概答应了六件事。T恤和拍照区——交给我。", ("I've got it", "ive-got-it", "“交给我吧”。"))),
        ("nate", L("Also, real talk, nobody told me what I own. This helps.", "另外，说实话，之前没人告诉我我负责什么。这很有帮助。", ("real talk", "real-talk", "说句实在话。"))),
    ], "goat")
    s.chat("n_linda", [
        ("linda", L("Great idea. I'll send a who-does-what doc today. I should have done this in January. My bad!", "好主意。我今天就发一份分工文档。一月就该做的。是我不对！", ("who-does-what", "who-does-what", "分工表。"), ("My bad", "p.my-bad", "Linda 轻松地承认疏忽。")), TEAM),
    ], "goat")
    s.scene("n_fix", [L("It takes you until 11:40 PM: twelve messages, two T-shirt swaps. Nate never finds out what happened, which means it'll happen again.", "你一直弄到晚上11:40：十二条消息，换了两件T恤。Nate 永远不知道发生了什么，这意味着这种事还会再发生。")], "goat")

    s.chat("goat", [
        ("mei", L("um. small problem. the poster says Year of the Sheep. Tyler's slides say Goat. my grandma says it's Ram. who's right", "嗯。有个小问题。海报上写的是“羊年”（绵羊）。Tyler 的幻灯片写的是山羊。我奶奶说是公羊。谁是对的"), TEAM),
        ("tyler", L("Goat. Obviously. Goats are cooler.", "山羊。显然。山羊更酷。"), TEAM),
    ], "c4")
    s.choice("c4", [
        (L("\"All three! The Chinese character 羊 covers goat, sheep and ram. Let's put 羊 big on everything and let people argue — it's a great conversation starter.\"", "“三个都对！汉字‘羊’包括山羊、绵羊和公羊。我们在所有东西上都把‘羊’写大，让大家去争——这是个很好的话题。”",
           ("a great conversation starter", "conversation-starter", "能引起聊天的话题。")), "g_all", {"tone": "teach it", "set": {"goat": "all"}}),
        (L("\"Let's just go with Goat for consistency.\"", "“为了统一，就用山羊吧。”", ("go with", "go-with", "选定、决定用……")), "g_one", {"tone": "pick one", "set": {"goat": "goat"}}),
    ], prompt="Goat, sheep or ram?")
    s.chat("g_all", [("mei", L("my grandma is going to be SO smug", "我奶奶会得意死的", ("smug", "smug", "得意洋洋、沾沾自喜。")), TEAM)], "night")
    s.chat("g_one", [("mei", L("ok. I'm not telling my grandma", "好。我不告诉我奶奶"), TEAM)], "night")

    s.scene("night", [
        L("Friday, 6:12 PM. The hall is full: students, parents, the rector in the front row, and a guzheng player who is stuck in traffic on the other side of the city.", "周五下午6:12。礼堂坐满了：学生、家长、坐在第一排的校长，还有一位被堵在城市另一头的古筝演奏者。",
          ("stuck in traffic", "stuck-traffic", "堵车了。")),
    ], "night2")
    s.gate("night2", ["program=negotiate"], "sp_short", "sp_long")
    s.scene("sp_short", [L("The rector speaks for six minutes. Irina gives you a tiny thumbs-up from the side of the stage.", "校长讲了六分钟。Irina 在舞台侧面给你比了一个小小的大拇指。")], "c5")
    s.scene("sp_long", [L("The rector speaks for seventeen minutes. Somewhere backstage, the dragon sits down.", "校长讲了十七分钟。后台某处，那条龙坐下了。")], "c5")
    s.choice("c5", [
        (L("Swap the order: dragon dance now, guzheng at the end.", "调换顺序：现在上舞龙，古筝放到最后。"), "o_swap", {"tone": "swap", "set": {"show": "swap"}}),
        (L("Grab the mic: three-minute audience game — \"teach the rector one word of Chinese.\"", "拿起话筒：三分钟观众游戏——“教校长说一个中文词”。"), "o_game", {"tone": "improvise", "set": {"show": "game"}}),
    ], prompt="The guzheng player is late")
    s.scene("o_swap", [L("The dragon comes out early, slightly uncoordinated and enormously loud. Nobody notices the change. Everybody notices the dragon.", "龙提前出场了，稍微有点不协调，声势却特别大。没人注意到顺序变了。所有人都注意到了那条龙。")], "after")
    s.scene("o_game", [L("The rector learns 羊. He says it four times, delighted. The audience applauds. The guzheng player arrives during the applause and thinks it's for her.", "校长学会了“羊”。他高兴地说了四遍。观众鼓掌。古筝演奏者正好在掌声中赶到，以为是给她的。")], "after")
    s.chat("after", [
        ("ilie", L("Excellent evening. The rector was very impressed. Now: the summer camp. Irina will send you the call for applications on Monday.", "非常精彩的晚上。校长印象非常深刻。下一步：夏令营。Irina 周一会把报名通知发给您。", ("the call for applications", "call-apps", "报名通知、申请征集。"))),
    ], "after2")
    s.chat("after2", [
        ("parent", L("Hello, my daughter is 17 and a half. Is she eligible for the summer camp in China? She will be 18 in August. Also, her passport expires in September. Thank you!", "您好，我女儿十七岁半。她有资格参加去中国的夏令营吗？她八月满18岁。另外，她的护照九月到期。谢谢！",
                    ("eligible", "eligible", "有资格的、符合条件的。")), mail("Summer camp question", "Email · 11:48 PM")),
    ], "eg1")
    s.gate("eg1", ["quotes=get", "nate=talk", "program=negotiate"], "end_goat", "eg2")
    s.gate("eg2", ["quotes=split"], "end_audit", "eg3")
    s.gate("eg3", ["program=squeeze"], "end_late", "end_gala")
    s.end("end_goat", "羊", "Monday: Mr. Dobre approves the invoice in four minutes, a record. Nate sends you a photo-booth picture of Linda in a goat hat. Irina's email has a subject line you've been waiting for — and a forty-page attachment.", hidden=True,
          zh="周一：Dobre 先生四分钟就批了发票，创了纪录。Nate 给你发来一张拍照区的照片：Linda 戴着一顶山羊帽。Irina 的邮件主题正是你等的那个——还附了一份四十页的附件。")
    s.end("end_audit", "Future-you says thanks", "The quotes arrive Thursday. The invoice is reissued Friday morning. Nobody will ever audit this lantern. But if they do, it's clean.",
          zh="报价周四到了。发票周五早上重新开好了。不会有人来审计这批灯笼。但就算有，也干干净净。")
    s.end("end_late", "8:47 PM", "It ends at 8:47. The rector leaves at 8:01, during the magic trick. Tyler says it's \"the most famous he's ever been.\"",
          zh="晚会8:47才结束。校长8:01就走了，正好在魔术表演的时候。Tyler 说这是他“这辈子最出名的时刻”。")
    s.end("end_gala", "Happy New Year", "Red lanterns, a slightly late guzheng, a dragon with ten legs. In the group photo everyone is holding up 羊 cards, and nobody agrees what's on them. 新年快乐.",
          zh="红灯笼、稍微迟到的古筝、一条有十条腿的龙。合影里每个人都举着“羊”字卡片，却没人对卡片上是什么动物达成一致。新年快乐。")
    return s.pack()


def packs():
    return [ep1(), ep2()]
