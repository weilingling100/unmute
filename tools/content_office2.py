"""Office Hours · Season 1 "Fall Semester" — episodes 3–8.
Same world, same rules: fictional people and institutions; emails, team chat and face-to-face scenes;
every line written with its Chinese, chunks linked to the shared phrase library (Echo)."""
from story_kit import Story, L
from content_office import CAST as BASE, mail

CAST = dict(BASE)
CAST.update({
    "greg": {"name": "Greg", "bio": "Teaches academic writing. Fifteen years at the center. Writes emails like closing arguments.", "color": "#6D6875", "rel": "colleague",
             "reg": ["neutral", "work", "polite", "casual"]},
    "mei": {"name": "Mei", "bio": "Sophomore from Chicago. Speaks Mandarin at home with her grandma. Can't read a single character.", "color": "#D1495B", "rel": "student",
            "reg": ["casual", "neutral", "slang", "polite"]},
    "brooks": {"name": "Mr. Brooks", "bio": "Tyler's father. Writes in complete paragraphs. Copies everyone.", "color": "#8D6E63", "rel": "parent",
               "reg": ["neutral", "polite", "work"]},
})
TEAM = mail("", "Team chat")


def meta(n, title, tagline, when, cast_ids):
    cast = {k: CAST[k] for k in cast_ids}
    return dict(id=f"office-s1-e{n}", type="episode", world="office", ui="story", version=1, rev=0, season=1, seasonTitle="Fall Semester",
                order=n, title=title, tagline=tagline, when=when, cast=cast, rel="work", start="start")


# ---------------------------------------------------------------- episode 3
def ep3():
    s = Story(**meta(3, "Reply all", "Greg hit Reply All. Everyone saw it. Now it's your move.", "Monday, 7:52 AM", ["greg", "linda", "sofia"]))
    s.chat("start", [
        ("greg", L("Hi all, just a gentle reminder that Room 204 is a shared space. On Friday it was left with glitter on the floor, three extension cords on the desk and a lantern hanging from the projector. Some of us teach at 8 AM. Moving forward, I'd appreciate it if we could all leave the room the way we found it. Thanks, Greg",
                   "大家好，温馨提醒一下，204教室是公共空间。上周五，地上全是亮片，桌上放着三根插线板，投影仪上还挂着一个灯笼。我们有些人早上8点就有课。今后，希望大家都能让教室保持原样。谢谢，Greg",
                   ("just a gentle reminder", "gentle-reminder", "听起来很温和，其实是在批评。"), ("Some of us", "some-of-us", "不点名，但大家都知道在说谁。"),
                   ("Moving forward", "moving-forward", "职场用语：“今后”。"), ("I'd appreciate it if", "appreciate-it-if", "礼貌的要求，语气越客气，往往越不满。")),
         mail("Room 204 (again)", "Email · Reply all")),
    ], "s1")
    s.scene("s1", [L("The lantern was yours. So was the glitter. Everyone on the staff list knows it, because the email went to everyone on the staff list. Including Linda.", "灯笼是你的。亮片也是你的。全体员工都知道，因为这封邮件发给了全体员工。包括 Linda。")], "sofia1")
    s.chat("sofia1", [
        ("sofia", L("Translation: \"Narak, I saw the lantern and I have feelings.\"", "翻译一下：“Narak，我看到那个灯笼了，我很有意见。”"), TEAM),
        ("sofia", L("In Romanian we say he has a fly on his hat. Meaning: guilty about something else. Just saying.", "罗马尼亚语里我们说他“帽子上有只苍蝇”。意思是：他心里另有事。我只是说说。",
                    ("Just saying", "just-saying", "“我只是说说”——给自己的评论留退路。")), TEAM),
    ], "c1")
    s.choice("c1", [
        (L("Reply all: \"Hi Greg, that was me — sorry about that. I'll make sure 204 is reset after every event. Thanks for flagging it.\"",
           "回复全部：“Greg 你好，是我——抱歉。每次活动后我都会把204教室恢复原样。谢谢你指出来。”",
           ("Thanks for flagging it", "flag", "flag = 指出问题。道谢能让对方没法继续发火。")), "r_all", {"tone": "own it publicly", "set": {"greg_reply": "public"}}),
        (L("Reply only to Greg: \"Hi Greg, the lantern was mine — sorry. Next time, could you just tell me directly?\"",
           "只回复 Greg：“Greg 你好，灯笼是我的——抱歉。下次你能直接跟我说吗？”",
           ("tell me directly", "directly", "请对方直接沟通，而不是群发。")), "r_dm", {"tone": "private & direct", "set": {"greg_reply": "private"}}),
        (L("Don't email. Walk down to his office.", "不发邮件。直接走到他办公室去。"), "r_walk", {"tone": "face to face", "set": {"greg_reply": "walk"}}),
    ], prompt="How do you answer?")
    s.chat("r_all", [
        ("linda", L("Thanks, both. Let's keep 204 tidy, team! 🙏", "谢谢你们俩。大家都保持204整洁哦！🙏"), mail("Re: Room 204 (again)", "Email · Reply all")),
        ("sofia", L("You killed him with kindness. Beautiful. Brutal.", "你用善意把他打败了。漂亮。狠。", ("killed him with kindness", "kill-with-kindness", "用礼貌和善意回应对方的刻薄。")), TEAM),
    ], "office")
    s.chat("r_dm", [
        ("greg", L("Fair enough. In my defense, it was 7:58 and the lantern was on fire. Metaphorically.", "说得对。为我自己辩护一句，当时是7:58，那个灯笼“着火”了。比喻意义上的。",
                   ("Fair enough", "fair-enough", "勉强承认对方有理。"), ("In my defense", "in-my-defense", "为自己辩解的开场。")), mail("Re: Room 204 (again)")),
        ("greg", L("Coffee? 2 PM? I'll explain the glitter rage.", "喝杯咖啡？下午2点？我解释一下我对亮片的怒火。"), mail("Re: Room 204 (again)")),
    ], "office")
    s.scene("r_walk", [L("Greg's door is open. His desk is perfectly clean except for a framed photo, face down, and a stack of papers with a red folder on top.", "Greg 的门开着。他的桌子一尘不染，只有一个扣着放的相框，和一叠最上面放着红色文件夹的纸。")], "office")
    s.chat("office", [
        ("greg", L("Okay. That email was… more than the glitter deserved.", "好吧。那封邮件……对那点亮片来说太过分了。")),
        ("greg", L("They're cutting my 8 AM section next semester. I found out Friday. By email. Reply all, actually.", "下学期他们要砍掉我早上8点的班。我周五才知道的。通过邮件。其实也是回复全部。")),
        ("greg", L("So I took it out on a lantern. Not my finest moment.", "所以我把气撒在了一个灯笼上。不是我最光彩的时刻。",
                   ("took it out on", "take-it-out", "把气撒在（无关的人或事上）。"), ("Not my finest moment", "finest-moment", "自嘲地承认自己做得不好。"))),
    ], "r1")
    s.read("r1", "Why did Greg's email really go to everyone?", [
        ("He was upset about losing his class and needed somewhere to put it.", "likely", "He found out on Friday, by email, in front of everyone. On Monday, he did the same thing to someone else."),
        ("He genuinely cares about the glitter.", "possible", "He does teach at 8 AM. Glitter is forever."),
        ("He wanted Linda to see you making a mess.", "unlikely", "If that were the plan, he wouldn't be telling you all this now."),
    ], "c2", zh="人在别处受了委屈，常常会把情绪发在不相干的小事上。听懂这一点，比争对错更重要。")
    s.choice("c2", [
        (L("I'm sorry. That's a rough way to find out. Do you want help making the case to keep it?", "真遗憾。用这种方式知道太难受了。你需要我帮你争取保留这个班吗？",
           ("making the case", "make-the-case", "提出理由去争取。")), "help", {"tone": "ally", "set": {"greg": "ally"}}),
        (L("That sucks. And — for the record — the glitter was a lot. I'll clean up better.", "这太糟了。还有——说句公道话——那些亮片确实挺多的。我会收拾得更干净。",
           ("That sucks", "that-sucks", "口语，“太糟了”，同事之间可以说，正式场合不说。"), ("for the record", "for-the-record", "说句公道话。")), "truce", {"tone": "honest", "set": {"greg": "truce"}}),
        (L("I get it. But next time, talk to me before you hit Reply All.", "我理解。但下次，按“回复全部”之前先跟我说。"), "boundary", {"tone": "boundary", "set": {"greg": "boundary"}}),
    ], prompt="Greg, off the record")
    s.chat("help", [
        ("greg", L("…You'd do that?", "……你愿意这么做？")),
        ("greg", L("Okay. I have data. I always have data. I just didn't have anyone who wanted to read it.", "好。我有数据。我一向有数据。只是之前没人愿意看。")),
    ], "end_g")
    s.chat("truce", [("greg", L("Deal. And I'll stop writing emails at 7:52 in the morning. Probably.", "成交。我以后也不在早上7:52写邮件了。大概吧。"))], "end_g")
    s.chat("boundary", [("greg", L("That's fair. I'd want the same.", "这很公平。换作是我也会这么要求。", ("That's fair", "p.fair", "Greg 也会说这句——只是很少。")))], "end_g")
    s.gate("end_g", ["greg=ally"], "end_ally", "end_g2")
    s.gate("end_g2", ["greg=truce"], "end_truce", "end_clear")
    s.end("end_ally", "Data and a lantern", "By Thursday, Greg has sent you a twelve-page spreadsheet and the subject line \"Thank you (seriously).\" It's the friendliest email he has ever written.",
          zh="到周四，Greg 发来一份十二页的表格，邮件主题是“谢谢你（真心的）”。这是他写过最友好的一封邮件。")
    s.end("end_truce", "Glitter treaty", "Room 204 now has a shared checklist taped to the door. Item 7, in Greg's handwriting: \"Lanterns: allowed. Glitter: we'll talk.\"",
          zh="204教室门上现在贴着一张共用清单。第7条是 Greg 的笔迹：“灯笼：可以。亮片：再议。”")
    s.end("end_clear", "Direct line", "Greg never hits Reply All on you again. He walks to your door instead, every time — even when it's just to ask if you have a stapler.",
          zh="Greg 再也没有对你用过“回复全部”。他每次都直接走到你门口——哪怕只是来问你有没有订书机。")
    return s.pack()


# ---------------------------------------------------------------- episode 4
def ep4():
    s = Story(**meta(4, "Feedback sandwich", "Linda observed your class. Amara got a B+. Everyone needs honest feedback — including you.", "Wednesday, 4:10 PM", ["linda", "amara", "sofia"]))
    s.scene("start", [L("Linda sat in the back of your class this morning, taking notes and smiling at everything. Now you're in her office. There's a bowl of candy between you, like a hostage negotiation.",
                        "今天上午 Linda 坐在你教室后排，一边记笔记一边对什么都微笑。现在你在她办公室里。你们中间放着一碗糖，像在谈判人质。",
                        ("like a hostage negotiation", "p.hold-hostage", "又是“人质”的比喻——这次是在办公室。"))], "l1")
    s.chat("l1", [
        ("linda", L("So! Overall, really great. The students love you. The energy was great. The tones activity was great.", "那么！总体来说，真的很棒。学生们很喜欢你。气氛很棒。声调练习很棒。")),
        ("linda", L("Maybe just… consider the pacing a little? But honestly, great.", "也许只是……考虑一下节奏？不过说真的，很棒。",
                    ("consider the pacing", "consider", "“考虑一下……”是委婉地提意见。"))),
    ], "r1")
    s.read("r1", "What is Linda actually telling you?", [
        ("There's one real note — pacing — wrapped in a lot of \"great.\"", "likely", "This is the feedback sandwich: praise, one soft criticism, more praise. The middle is the part she wrote down."),
        ("Everything was perfect and she's just being thorough.", "possible", "Maybe. But people rarely mention pacing for no reason."),
        ("She's unhappy with your teaching overall.", "unlikely", "Nothing in her tone or words suggests that."),
    ], "c1", zh="“三明治式反馈”：表扬—一句温和的批评—再表扬。中间那句才是重点。")
    s.choice("c1", [
        (L("Thank you! Can I ask about the pacing? What would you have changed — be as specific as you can.", "谢谢！我能问问节奏的问题吗？你会怎么改——请尽量具体一点。",
           ("be as specific as you can", "be-specific", "主动要求具体反馈，显得专业又自信。")), "l_spec", {"tone": "ask for detail", "set": {"linda_fb": "asked"}}),
        (L("Real talk — what's the one thing you'd fix if you were me?", "说实话——如果你是我，你会改的那一件事是什么？", ("Real talk", "real-talk", "Maya 的口头禅，用在上司面前有点大胆，但很真诚。")), "l_spec", {"tone": "direct", "set": {"linda_fb": "asked"}}),
        (L("Great, thank you! I'll keep that in mind.", "太好了，谢谢！我会记住的。", ("keep that in mind", "keep-in-mind", "礼貌地接受，但也可能就此结束话题。")), "l_soft", {"tone": "polite", "set": {"linda_fb": "polite"}}),
    ], prompt="Reply to Linda")
    s.chat("l_spec", [
        ("linda", L("Oh, I love that you asked. Okay. You spent twenty minutes on tones and four on the dialogue. The back row checked out around minute twelve.",
                    "哦，我很喜欢你问这个。好。你在声调上花了二十分钟，对话只花了四分钟。后排大概在第十二分钟就走神了。",
                    ("checked out", "checked-out", "走神了、不在状态。"))),
        ("linda", L("Shorter drills, more talking to each other. That's it. That's the note.", "练习短一点，让他们多互相说。就这些。这就是我的意见。")),
    ], "amara")
    s.scene("l_soft", [L("You leave with a handful of candy and a vague feeling that you missed something. Later, you find her notes on the shared drive. Page one, underlined twice: \"back row lost at 12 min.\"",
                         "你抓了一把糖离开，隐约觉得错过了什么。后来你在共享盘里找到了她的笔记。第一页，划了两道线：“后排第12分钟就跟丢了。”")], "amara")
    s.chat("amara", [
        ("amara", L("Hi Professor, I hope you're well! I was wondering if you could take another look at my quiz. I got a B+ and I think question 6 might have been graded incorrectly? I wrote mǎi instead of mài but I meant mài. Sorry!! — Amara",
                    "老师好，希望您一切都好！我想请您再看一下我的小测。我得了B+，我觉得第6题可能判错了？我写的是 mǎi，不是 mài，但我想写的是 mài。抱歉！！——Amara",
                    ("I was wondering if you could", "wondering-if", "非常委婉的请求句式。"), ("take another look", "another-look", "再看一下。")),
         mail("Quiz regrade (sorry!!)")),
    ], "r2")
    s.read("r2", "What is Amara really asking for?", [
        ("For you to change the grade because she \"meant\" the right answer.", "likely", "She admits she wrote mǎi. \"I meant mài\" is a request for credit she didn't earn."),
        ("For an explanation of why it was wrong.", "possible", "Maybe — but she already knows why."),
        ("She thinks you made an adding mistake.", "unlikely", "Her own email describes the answer she wrote."),
    ], "c2", zh="她承认自己写的是 mǎi。“我本来想写 mài”其实是在请求不该得的分。这时需要温和但诚实的反馈。")
    s.choice("c2", [
        (L("Hi Amara, I took another look. The grade stays — mǎi and mài are different words, and that's exactly what the question tests. But a B+ on this quiz is genuinely good.",
           "Amara 你好，我又看了一遍。分数不变——mǎi 和 mài 是不同的词，这正是这道题要考的。不过这次小测拿B+真的很不错。",
           ("The grade stays", "stays", "清楚地说明决定，不含糊。")), "a_honest", {"tone": "honest & kind", "set": {"amara_fb": "honest"}}),
        (L("Hi Amara, I hear you. Let's not change the grade — let's make sure it never happens again. Office hours, Thursday at 2?",
           "Amara 你好，我明白你的想法。分数我们不改——但我们来确保下次不再错。周四下午2点答疑时间？",
           ("I hear you", "p.i-hear-you", "先接住情绪，再说“不”。")), "a_coach", {"tone": "coach", "set": {"amara_fb": "coach"}}),
        (L("Hi Amara, fine — I'll give you the point this time.", "Amara 你好，好吧——这次给你这一分。"), "a_give", {"tone": "give in", "set": {"amara_fb": "gave"}}),
    ], prompt="Reply to Amara")
    s.chat("a_honest", [("amara", L("That's fair. Honestly, I knew. I just needed someone to say it. Thank you for not making it weird.", "这很公平。说实话，我知道的。我只是需要有人说出来。谢谢您没让这事变得尴尬。",
                                    ("making it weird", "make-it-weird", "没让场面变尴尬。")), mail("Re: Quiz regrade (sorry!!)"))], "sofia")
    s.chat("a_coach", [("amara", L("Thursday at 2. I'm bringing a list. A short list. Medium.", "周四下午2点。我会带一张清单。一张短清单。中等长度吧。"), mail("Re: Quiz regrade (sorry!!)"))], "sofia")
    s.chat("a_give", [("amara", L("Thank you so much!!! 🙏", "太谢谢您了！！！🙏"), mail("Re: Quiz regrade (sorry!!)"))], "sofia_give")
    s.chat("sofia_give", [
        ("sofia", L("Did you just give Amara a point for mǎi?", "你刚才是不是因为 mǎi 给了 Amara 一分？"), TEAM),
        ("sofia", L("Three other students already asked me if they can \"mean\" their answers too.", "已经有三个学生问我，他们能不能也“本来想写”对的答案了。"), TEAM),
    ], "sofia")
    s.chat("sofia", [("sofia", L("Okay, your turn. My thesis advisor said my chapter was \"interesting.\" Interesting good or interesting bad?", "好，轮到你了。我的论文导师说我那一章很“有意思”。是好的有意思，还是坏的有意思？"), TEAM)], "c3")
    s.choice("c3", [
        (L("Ask him. Exactly like I asked Linda: \"Can you be specific?\"", "问他。就像我问 Linda 那样：“你能说具体一点吗？”"), "end_gate", {"tone": "pass it on", "set": {"sofia_fb": True}}),
        (L("\"Interesting\" is never good. Sorry. Coffee?", "“有意思”从来都不是好话。抱歉。喝咖啡吗？"), "end_gate", {"tone": "blunt"}),
    ], prompt="Sofia needs a second opinion")
    s.gate("end_gate", ["linda_fb=asked", "amara_fb=honest|coach"], "end_both", "end_gate2")
    s.gate("end_gate2", ["amara_fb=gave"], "end_point", "end_note")
    s.end("end_both", "The middle of the sandwich", "You asked for the hard part and gave the hard part, kindly, on the same day. By Friday your class has shorter drills — and Amara is the one explaining mǎi and mài to the back row.",
          zh="同一天里，你主动要了难听的那部分反馈，也温和地给出了难听的那部分反馈。到周五，你的课练习变短了——而在后排给大家讲 mǎi 和 mài 区别的，是 Amara。")
    s.end("end_point", "One point", "It was one point. It became a policy question, three emails and a long talk with Linda about \"consistency.\" Next time, you'll hold the line — gently.",
          zh="只是一分。结果变成了一个政策问题、三封邮件，以及和 Linda 关于“一致性”的长谈。下次，你会坚持原则——温和地。")
    s.end("end_note", "Noted", "Feedback given, feedback taken, candy eaten. Some notes land on the first try. Some you find on a shared drive.",
          zh="反馈给了，反馈收了，糖也吃了。有些意见一次就能听进去。有些要在共享盘里才找得到。")
    return s.pack()


# ---------------------------------------------------------------- episode 5
def ep5():
    s = Story(**meta(5, "Placement", "Mei speaks Mandarin better than the textbook. She can't read a word of it.", "Tuesday, 10:50 AM", ["mei", "linda", "daniel", "tyler"]))
    s.scene("start", [L("Week five. You ask the class how to say \"I'm hungry.\" Before anyone else opens their mouth, a voice from the third row answers — fast, perfect, with an accent from somewhere near Fujian.",
                        "第五周。你问全班“我饿了”怎么说。还没等别人张嘴，第三排就有人答了——又快又标准，带着一点福建附近的口音。")], "m1")
    s.chat("m1", [
        ("mei", L("Wǒ è le. Also, wǒ è sǐ le, if you're really hungry. That's what my grandma says.", "我饿了。还有，如果真的很饿，就说“我饿死了”。我奶奶就这么说。")),
        ("tyler", L("Okay, that's not fair. She's basically a cheat code.", "好吧，这不公平。她简直就是开了外挂。", ("a cheat code", "cheat-code", "游戏里的作弊码——这里说她“开了外挂”。"))),
    ], "m2")
    s.scene("m2", [L("After class, Mei waits by your desk with her placement form.", "下课后，Mei 拿着分班表在你桌边等着。")], "m3")
    s.chat("m3", [
        ("mei", L("So, I'm super bored. No offense. Can I move up to Intermediate? Like, this week?", "那个，我超级无聊。没有冒犯的意思。我能升到中级班吗？比如说，这周？",
                  ("No offense", "no-offense", "先说“无意冒犯”，再说可能冒犯的话。"))),
        ("mei", L("I talk to my grandma every Sunday. In Mandarin. For like an hour.", "我每个星期天都跟我奶奶聊天。用普通话。大概一个小时。")),
    ], "c1")
    s.choice("c1", [
        (L("Quick question: can you read this? (You point to 我饿了 on the board.)", "问个问题：你能读这个吗？（你指着白板上的“我饿了”。）"), "read", {"tone": "test", "set": {"mei_test": True}}),
        (L("I believe you. Let me check what Linda's placement policy says.", "我相信你。我查一下 Linda 的分班规定。", ("placement policy", "placement", "分班规定。")), "policy", {"tone": "procedural"}),
    ], prompt="Mei wants to move up")
    s.chat("read", [
        ("mei", L("…That's the hungry one? I mean, I know it's the hungry one, you just said it.", "……这是“饿”的那个？我是说，我知道是“饿”，你刚说过。")),
        ("mei", L("Okay. Fine. I can't read. Not even my own name. My grandma says I'm a duck: loud, can't write.", "好吧。行。我不会读。连我自己的名字都不会。我奶奶说我像只鸭子：嗓门大，不会写字。")),
    ], "policy")
    s.chat("policy", [
        ("linda", L("Placement is by written test, period. If she can't read, Intermediate will eat her alive. But I hear you — she'll be bored in Beginner. Your call on how we handle it.",
                    "分班按笔试，没商量。她要是不会读，中级班会把她生吞了。不过我理解你的意思——她在初级班会无聊。怎么处理你来决定。",
                    ("period", "period", "放在句末：“就这样，没得商量”。"), ("eat her alive", "eat-alive", "夸张：让她吃不消。"),
                    ("Your call", "your-call", "“你来决定”。")), mail("", "Team chat")),
    ], "c2")
    s.choice("c2", [
        (L("Keep her in Beginner, but give her a different job: speaking partner for the class, and reading-only homework for her.", "让她留在初级班，但给她一个不同的角色：做全班的口语搭档，她自己只做阅读作业。",
           ("speaking partner", "speaking-partner", "口语练习搭档。")), "plan_a", {"tone": "creative", "set": {"mei": "partner"}}),
        (L("Let her try Intermediate for two weeks. If she's drowning, she comes back.", "让她试两周中级班。如果跟不上，就回来。", ("drowning", "drowning", "比喻：完全跟不上、要被淹没了。")), "plan_b", {"tone": "let her try", "set": {"mei": "trial"}}),
        (L("Rules are rules. Beginner, same as everyone.", "规矩就是规矩。初级班，跟大家一样。", ("Rules are rules", "rules-are-rules", "坚持规则，不讲例外。")), "plan_c", {"tone": "by the book", "set": {"mei": "rules"}}),
    ], prompt="Your call")
    s.chat("plan_a", [
        ("mei", L("Wait, so I'm like… a TA? Kind of?", "等等，所以我算是……助教？差不多？")),
        ("mei", L("Okay, that's actually kind of cool. Tyler's going to hate it.", "好吧，这其实挺酷的。Tyler 会恨死的。")),
    ], "daniel")
    s.chat("plan_b", [("mei", L("Two weeks. Bet. You won't see me back here.", "两周。赌就赌。你不会再在这儿看到我的。", ("Bet", "bet", "年轻人的俚语：“行，就这么定”。")))], "daniel")
    s.chat("plan_c", [("mei", L("Okay. That's fair, I guess. I'll just… be quiet. Ish.", "好吧。我想这也公平。那我就……安静点。差不多吧。", ("Ish", "ish", "单独一个 ish：“差不多吧”。")))], "daniel")
    s.chat("daniel", [
        ("daniel", L("Hi! Small problem. My ex and I just changed our custody schedule, so I'll have my daughter every other Saturday. Could I switch to the Thursday section on those weeks? Totally fine if that's complicated. — Daniel",
                     "你好！有个小问题。我和前妻刚调整了抚养时间，所以我每隔一个周六要带女儿。那几周我能换到周四的班吗？如果太麻烦也完全没关系。——Daniel",
                     ("every other Saturday", "every-other", "每隔一个周六。"), ("Totally fine if", "totally", "Linda 的那种客气——但需求是真的。")), mail("Saturday class")),
    ], "c3")
    s.choice("c3", [
        (L("Yes, on those weeks. Just let me know by Monday so I can save you a seat.", "可以，那几周就换。周一前告诉我一声，我好给你留座位。", ("save you a seat", "save-seat", "给你留个座。")), "end_gate", {"tone": "organized"}),
        (L("Of course — switch whenever you need. And bring your daughter on a Saturday if you ever want. She can sit with Mei.", "当然——需要时随时换。如果你想，周六也可以带女儿来。她可以跟 Mei 坐一起。"), "end_gate", {"tone": "flexible", "set": {"daniel_kid": True}}),
    ], prompt="Reply to Daniel")
    s.gate("end_gate", ["mei=partner", "daniel_kid"], "end_duck", "end_gate2")
    s.gate("end_gate2", ["mei=trial"], "end_trial", "end_gate3")
    s.gate("end_gate3", ["mei=partner"], "end_partner", "end_rules")
    s.end("end_duck", "The loud duck", "Two Saturdays later, Daniel's eight-year-old and Mei sit in the back, teaching each other characters with a pack of stickers. Mei writes her own name for the first time. She sends a photo to her grandma. Her grandma calls immediately.", hidden=True,
          zh="两个周六后，Daniel 八岁的女儿和 Mei 坐在后排，用一包贴纸互相教汉字。Mei 第一次写出了自己的名字。她拍照发给奶奶。奶奶立刻打来了电话。")
    s.end("end_partner", "Speaking partner", "Mei runs pair practice now. Tyler pretends to resent it. His tones have never been better.",
          zh="现在由 Mei 带同伴练习。Tyler 假装很不服。他的声调从来没这么好过。")
    s.end("end_trial", "Two weeks", "Day nine, Mei is back in your doorway. \"Okay. Intermediate is mostly reading. I hate it. Can I come back — and can I still talk a lot?\"",
          zh="第九天，Mei 又出现在你门口。“好吧。中级班基本全是阅读。我讨厌死了。我能回来吗——还能继续多说话吗？”")
    s.end("end_rules", "Rules are rules", "Mei stays in Beginner and stays quiet. Mostly. On the last day of the month she raises her hand and reads 我饿了 out loud, slowly, off the board. The class claps.",
          zh="Mei 留在了初级班，也安静了。大部分时间。月底最后一天，她举手，慢慢地对着白板读出了“我饿了”。全班鼓掌。")
    return s.pack()


# ---------------------------------------------------------------- episode 6
def ep6():
    s = Story(**meta(6, "Dumpling Night", "Sixty sign-ups, forty pounds of flour, one fire alarm and a folder of receipts.", "Thursday, 3:00 PM", ["sofia", "linda", "greg", "tyler", "amara", "mei"]))
    s.chat("start", [
        ("linda", L("Quick update on Dumpling Night: we're at sixty sign-ups. The room holds forty. Also, finance needs every receipt by Monday or we can't get reimbursed. Thoughts?", "Dumpling Night 最新情况：报名六十人。教室只能坐四十人。另外，财务要求周一前交齐所有收据，不然没法报销。大家怎么看？",
                    ("get reimbursed", "reimbursed", "报销。"), ("Thoughts?", "thoughts", "职场里征求意见的简短说法。")), TEAM),
        ("sofia", L("My thought is that I need a nap and a bigger room.", "我的想法是：我需要午睡，还需要一间更大的教室。"), TEAM),
    ], "c1")
    s.choice("c1", [
        (L("Two shifts: 5:00 and 6:30. Twenty minutes to fold, ten to eat, everyone goes home happy.", "分两场：5点和6点半。二十分钟包，十分钟吃，大家开开心心回家。"), "shifts", {"tone": "organizer", "set": {"plan": "shifts"}}),
        (L("Ask Greg. Room 101 is huge and he has a key.", "问 Greg。101教室很大，而且他有钥匙。"), "greg", {"tone": "ask a favor", "set": {"plan": "greg"}}),
        (L("First forty to confirm get a spot. Waitlist for the rest.", "前四十个确认的人有位置。其余的排候补。", ("Waitlist", "waitlist", "候补名单。")), "waitlist", {"tone": "by the numbers", "set": {"plan": "waitlist"}}),
    ], prompt="Sixty people, forty seats")
    s.chat("shifts", [("linda", L("Love it. Very efficient. Very \"we have done this before.\"", "太好了。很高效。很有“我们干过这事”的感觉。"), TEAM)], "receipts")
    s.gate("greg", ["greg=ally|truce"], "greg_yes", "greg_maybe")
    s.chat("greg_yes", [("greg", L("101 is yours. Bring me two dumplings and we're even.", "101归你了。给我两个饺子，我们就扯平了。", ("we're even", "even", "我们扯平了，谁也不欠谁。")), TEAM)], "receipts", )
    s.chat("greg_maybe", [("greg", L("101 is available. Please return the chairs to their original… you know what, just return the chairs.", "101可以用。请把椅子放回原来的……算了，把椅子放回去就行。"), TEAM)], "receipts")
    s.chat("waitlist", [("tyler", L("Wait, is there a waitlist? Can I be on it? Can I be first on it?", "等等，有候补名单？我能排上吗？我能排第一个吗？"), TEAM)], "receipts")
    s.scene("receipts", [L("You open your purchases folder. Flour, cabbage, pork, three kinds of vinegar, eight rolling pins. Seven receipts. You remember buying from nine places.", "你打开采购文件夹。面粉、白菜、猪肉、三种醋、八根擀面杖。七张收据。你记得自己去了九个地方买东西。")], "c2")
    s.choice("c2", [
        (L("Text the two shops and ask for copies. Politely. Today.", "给那两家店发消息要收据副本。客气地。今天就发。"), "rc_a", {"tone": "chase it", "set": {"receipts": "chased"}}),
        (L("Write a short note to finance explaining the missing two. Honesty first.", "给财务写个简短说明，解释缺的那两张。诚实第一。"), "rc_b", {"tone": "transparent", "set": {"receipts": "note"}}),
        (L("Pay for those two yourself. It's thirty-one lei. Life is short.", "那两张的钱自己付吧。三十一列伊。人生苦短。"), "rc_c", {"tone": "let it go", "set": {"receipts": "paid"}}),
    ], prompt="Two missing receipts")
    s.chat("rc_a", [("me", L("Hi! I bought rolling pins from you on Tuesday for a university event. Is there any way you could send me a copy of the receipt? Thank you so much!", "你好！我周二在你们店为大学活动买了擀面杖。有没有可能发我一份收据副本？非常感谢！",
                             ("Is there any way you could", "p.is-there-any-way", "这句话你已经在好几个国家用过了。")))], "night")
    s.chat("rc_b", [("me", L("Hi! Two receipts for Dumpling Night went missing — small amounts, 31 lei total. Happy to explain or sign a statement. Sorry for the hassle!", "你好！Dumpling Night 有两张收据丢了——金额很小，一共31列伊。我很乐意解释或签一份说明。抱歉添麻烦了！",
                             ("Sorry for the hassle", "hassle", "抱歉给你添麻烦。")))], "night")
    s.scene("rc_c", [L("Thirty-one lei is a fair price for never thinking about this again.", "花三十一列伊，换来再也不用想这件事，很值。")], "night")
    s.scene("night", [
        L("6:41 PM. Forty-three students, flour on every surface, and a rolling-pin sword fight Sofia pretends not to see.", "晚上6:41。四十三个学生，每个平面上都是面粉，还有一场 Sofia 假装没看见的擀面杖击剑。"),
        L("Then the fire alarm goes off. Someone put the steamer directly under the smoke detector.", "然后火警响了。有人把蒸锅直接放在了烟雾报警器下面。"),
    ], "alarm")
    s.chat("alarm", [
        ("tyler", L("I didn't do it! …I didn't NOT do it.", "不是我干的！……也不能说不是我干的。")),
        ("amara", L("Everyone stay calm! Exits are to the left! I read the safety plan!", "大家保持冷静！出口在左边！我看过安全预案！")),
        ("mei", L("Bro, it's steam.", "兄弟，那是蒸汽。", ("Bro", "bro", "年轻人的口头称呼，不分男女都可能用。"))),
    ], "c3")
    s.choice("c3", [
        (L("Okay — everybody out, calmly, like Amara said. Then we come back and finish.", "好——大家有序出去，就像 Amara 说的。然后再回来接着包。"), "out", {"tone": "calm leader", "set": {"alarm": "calm"}}),
        (L("(Grab the steamer, open the window, and fan the detector with a dumpling tray.)", "（抓起蒸锅，打开窗户，用饺子托盘对着报警器扇风。）"), "fan", {"tone": "fix it", "set": {"alarm": "fan"}}),
    ], prompt="The fire alarm")
    s.scene("out", [L("Forty-three people stand in the November cold holding raw dumplings. Daniel, who came with his daughter, starts a counting game in Chinese. By the time security waves everyone back in, half the class can count to twenty.",
                      "四十三个人站在十一月的寒风里，手里捧着生饺子。和女儿一起来的 Daniel 用中文开始了数数游戏。等保安挥手让大家回去时，半个班已经能数到二十了。")], "end_gate")
    s.scene("fan", [L("It works. Somehow. The alarm stops. Everyone cheers. Greg, passing in the hallway, gives you a slow, impressed nod.", "居然成功了。不知怎么就成了。警报停了。大家欢呼。Greg 正好从走廊经过，慢慢地、赞许地冲你点了点头。")], "end_gate")
    s.gate("end_gate", ["receipts=chased|note", "alarm=calm"], "end_smooth", "end_gate2")
    s.gate("end_gate2", ["alarm=fan"], "end_hero", "end_flour")
    s.end("end_smooth", "Every receipt", "Monday, 9:02 AM, finance replies: \"All received. Thank you for being so organized!\" You print it out. It's the best email you've ever gotten.",
          zh="周一上午9:02，财务回复：“全部收到。谢谢你这么有条理！”你把它打印了出来。这是你收到过最好的一封邮件。")
    s.end("end_hero", "Dumpling tray hero", "The video of you fanning a smoke detector with a dumpling tray has 4,000 views on the student group chat. It has done more for enrollment than any flyer.",
          zh="你用饺子托盘扇烟雾报警器的视频，在学生群里有了四千次播放。它对招生的帮助比任何传单都大。")
    s.end("end_flour", "Flour everywhere", "Dumplings: delicious. Room 101: never the same. Linda's summary: \"Chaotic, joyful, over budget by thirty-one lei. Ten out of ten.\"",
          zh="饺子：好吃。101教室：再也回不到从前了。Linda 的总结：“混乱、开心、超预算三十一列伊。满分。”")
    return s.pack()


# ---------------------------------------------------------------- episode 7
def ep7():
    s = Story(**meta(7, "My dad says", "Tyler's midterm grade went home. His father's reply went to everyone.", "Monday, 8:30 AM", ["brooks", "tyler", "linda", "sofia"]))
    s.chat("start", [
        ("brooks", L("Dear Professor, I'm writing regarding Tyler's midterm grade of C+. Tyler tells me he attends every class and that the grading criteria were never made clear. I'm sure you understand that his GPA matters a great deal for his future. I'd like to schedule a call at your earliest convenience. Regards, Robert Brooks (cc: Program Director)",
                     "教授您好，我写信是关于 Tyler 期中考试 C+ 的成绩。Tyler 告诉我，他每节课都来了，而且评分标准从未讲清楚。我相信您能理解，他的绩点对他的未来非常重要。我希望尽早和您通个电话。此致，Robert Brooks（抄送：项目主任）",
                     ("I'm writing regarding", "writing-regarding", "正式邮件的开头。"), ("at your earliest convenience", "earliest-convenience", "非常正式的“尽快”，听起来礼貌，其实带着压力。"),
                     ("cc: Program Director", "cc", "抄送上级——这是一种施压信号。")), mail("Tyler's midterm grade")),
    ], "r1")
    s.read("r1", "What is Mr. Brooks really doing?", [
        ("Putting pressure on you — politely — by copying your boss.", "likely", "The cc line is the message. \"At your earliest convenience\" sounds polite; it isn't optional."),
        ("Asking honestly what happened.", "possible", "He might want to understand. He also already believes Tyler's version."),
        ("Threatening legal action.", "unlikely", "Nothing in the email goes near that."),
    ], "linda", zh="抄送上级本身就是信息。“在您方便的时候尽早”听起来礼貌，但并不是可有可无的。")
    s.chat("linda", [("linda", L("Saw it. You've got my full support. Stick to the facts, keep it short, and invite Tyler into the conversation. Want me on the call?", "看到了。我完全支持你。只讲事实，简短，并且把 Tyler 也拉进来。需要我参加电话吗？",
                                 ("Stick to the facts", "stick-to-facts", "只讲事实，不带情绪。"), ("You've got my full support", "full-support", "上级给你撑腰。")), TEAM)], "c1")
    s.choice("c1", [
        (L("Yes, please — I'd love you on the call.", "好的，拜托了——希望你能参加。"), "lc_yes", {"tone": "backup", "set": {"linda_call": True}}),
        (L("Thanks — I'll handle it, and I'll loop you in afterward.", "谢谢——我自己处理，结束后跟你同步。", ("loop you in", "loop-in", "让你知道进展。")), "lc_no", {"tone": "own it"}),
    ], prompt="Reply to Linda")
    s.chat("lc_yes", [("linda", L("Done. I'll mostly listen and nod.", "好。我主要就是听和点头。"), TEAM)], "tyler")
    s.chat("lc_no", [("linda", L("Love that. Keep me posted.", "很好。随时告诉我进展。", ("Keep me posted", "keep-me-posted", "Linda 也这么说过——她信任你。")), TEAM)], "tyler")
    s.chat("tyler", [
        ("tyler", L("Hey, I just saw my dad's email. I'm so sorry. I didn't tell him to do that.", "嘿，我刚看到我爸的邮件。真的对不起。我没让他这么做。")),
        ("tyler", L("I told him I go to every class. Which is true. I didn't tell him I don't do the homework. Which is also true.", "我跟他说我每节课都去了。这是真的。我没跟他说我不做作业。这也是真的。")),
    ], "c2")
    s.choice("c2", [
        (L("Thanks for telling me. Would you be willing to join the call and say that part yourself?", "谢谢你告诉我。你愿意参加电话，自己说出这部分吗？"), "t_join", {"tone": "invite him in", "set": {"tyler_call": True}}),
        (L("I appreciate that. I'll keep the call about facts: attendance, homework, quiz scores.", "谢谢你。电话里我只讲事实：出勤、作业、小测成绩。"), "t_facts", {"tone": "facts"}),
        (L("That's between you and your dad. My job is the grade.", "那是你和你爸之间的事。我的职责是成绩。"), "t_line", {"tone": "boundary"}),
    ], prompt="Reply to Tyler")
    s.chat("t_join", [("tyler", L("…Yeah. Okay. That's probably the adult thing to do. I hate it.", "……嗯。好吧。这大概是成年人该做的事。我讨厌这样。"))], "call")
    s.chat("t_facts", [("tyler", L("Okay. Fair. That's… fair.", "好吧。公平。这……很公平。", ("Fair", "p.fair", "被说服时的简短回应。")))], "call")
    s.chat("t_line", [("tyler", L("Yes ma'am. Got it.", "好的老师。明白。", ("Yes ma'am", "yes-maam", "这次听起来有点受伤。")))], "call")
    s.scene("call", [L("Tuesday, 4:00 PM. Video call. Mr. Brooks is in a car, parked. His camera shows mostly the ceiling.", "周二下午4点。视频通话。Brooks 先生坐在一辆停着的车里。他的摄像头基本只拍到了车顶。")], "call1")
    s.chat("call1", [("brooks", L("Thank you for making the time. I'll be direct. Tyler says the expectations weren't clear.", "谢谢你抽出时间。我直说了。Tyler 说要求没讲清楚。",
                                  ("making the time", "make-time", "专门抽出时间。"), ("I'll be direct", "be-direct", "“我直说了”——美国人表示要谈正事。")))], "c3")
    s.choice("c3", [
        (L("I understand. Here's the syllabus, page two, and Tyler's homework record — four of nine submitted. Attendance is perfect, which is great.", "我理解。这是课程大纲第二页，还有 Tyler 的作业记录——九次交了四次。出勤是满的，这很好。",
           ("which is great", "which-is-allowed", "肯定好的部分，让事实不那么刺耳。")), "c_fact", {"tone": "facts", "set": {"call": "facts"}}),
        (L("I hear you. I want Tyler to succeed too. Can we look at what's missing together?", "我理解你的意思。我也希望 Tyler 能成功。我们能一起看看缺了什么吗？",
           ("I hear you", "p.i-hear-you", "先承认对方的关切。")), "c_team", {"tone": "partner", "set": {"call": "team"}}),
    ], prompt="On the call")
    s.gate("c_fact", ["tyler_call"], "c_tyler", "c_dad")
    s.gate("c_team", ["tyler_call"], "c_tyler", "c_dad")
    s.chat("c_tyler", [
        ("tyler", L("Dad, it's on me. I didn't do the homework. She told us on day one: ten minutes a day.", "爸，是我的问题。我没做作业。她第一天就跟我们说了：每天十分钟。",
                    ("it's on me", "thats-on-me", "是我的责任。"))),
        ("brooks", L("…I see.", "……我明白了。")),
        ("brooks", L("Well. Then I owe the professor an apology. And you owe me a conversation.", "好吧。那我欠教授一个道歉。你欠我一次谈话。")),
    ], "end_gate")
    s.chat("c_dad", [
        ("brooks", L("Four of nine. I see. He didn't mention that.", "九次交了四次。我明白了。他没提这个。")),
        ("brooks", L("What can he do to bring it up before finals?", "期末之前他能做些什么把成绩拉上来？", ("bring it up", "pull-up", "把成绩提上来。"))),
    ], "c4")
    s.choice("c4", [
        (L("Turn in the missing homework by Friday for half credit, and come to office hours twice a week.", "周五前补交缺的作业，可以拿一半分数；每周来两次答疑时间。", ("half credit", "half-credit", "一半分数。")), "end_gate", {"tone": "a plan", "set": {"plan_tyler": True}}),
        (L("Exactly what he was told on day one: show up, practice, ask for help.", "就是第一天跟他说的：来上课，多练习，需要帮助就问。"), "end_gate", {"tone": "consistent"}),
    ], prompt="A way forward")
    s.gate("end_gate", ["tyler_call"], "end_owned", "end_gate2")
    s.gate("end_gate2", ["plan_tyler"], "end_plan", "end_held")
    s.end("end_owned", "It's on me", "Thursday, Tyler turns in five homework assignments at once, stapled, with a sticky note: \"Late. My bad. Won't happen again.\" Under it, smaller: \"Thanks for not throwing me under the bus.\"",
          zh="周四，Tyler 一次交了五份作业，订在一起，贴着一张便利贴：“迟交了。我的错。不会再有了。”下面还有一行小字：“谢谢你没把我推出去挡枪。”")
    s.end("end_plan", "Half credit", "Mr. Brooks sends a two-line email — \"Thank you. Plan received.\" — and, for the first time, doesn't copy anyone.",
          zh="Brooks 先生发来一封两行的邮件——“谢谢。计划收到。”——这是他第一次没有抄送任何人。")
    s.end("end_held", "Hold the line", "The grade stays a C+. The syllabus stays the same. Linda's verdict, by text: \"Textbook. Calm, clear, kind. 👏\"",
          zh="成绩还是C+。课程大纲也没变。Linda 发来短信评价：“教科书级别。冷静、清楚、友善。👏”")
    return s.pack()


# ---------------------------------------------------------------- episode 8
def ep8():
    s = Story(**meta(8, "Holiday party", "Last day of the semester. Small talk, a toast, and a secret in a red folder.", "Friday, 5:30 PM", ["linda", "greg", "sofia", "amara", "tyler", "mei", "daniel"]))
    s.scene("start", [L("The staff room has been transformed by one string of lights, a bowl of punch nobody trusts and a playlist Sofia describes as \"aggressively festive.\"", "教师休息室被改造了：一串彩灯、一碗没人敢喝的潘趣酒，还有一个被 Sofia 形容为“节日气氛浓到吓人”的歌单。",
                        ("aggressively festive", "aggressively-nice", "用 aggressively 夸张一切：热闹得有点“咄咄逼人”。"))], "small")
    s.chat("small", [
        ("linda", L("Narak! So — any fun plans for the break?", "Narak！那么——假期有什么好玩的计划吗？", ("any fun plans for the break", "fun-plans", "美式职场派对的标准寒暄。"))),
    ], "c1")
    s.choice("c1", [
        (L("I'm going to Sicily! Mostly to eat. Possibly only to eat.", "我要去西西里！主要是去吃。可能只是去吃。"), "sm_a", {"tone": "excited"}),
        (L("Honestly? Sleep. Then more sleep. Then a dumpling.", "说实话？睡觉。然后再睡。然后吃个饺子。"), "sm_b", {"tone": "honest"}),
        (L("Not much yet. You?", "还没什么计划。你呢？", ("You?", "and-you", "把问题抛回去，寒暄的基本功。")), "sm_c", {"tone": "turn it around"}),
    ], prompt="Small talk with Linda")
    s.chat("sm_a", [("linda", L("Stop. I'm so jealous. Bring me back a cannoli. I'm only half joking.", "别说了。我太羡慕了。给我带个奶油卷回来。我只有一半是开玩笑。",
                                ("only half joking", "half-joking", "“半开玩笑”——其实是认真的。")))], "toast")
    s.chat("sm_b", [("linda", L("That's the most honest answer I've gotten all night. Respect.", "这是我今晚听到最诚实的回答。佩服。", ("Respect", "respect", "简短的赞赏：“佩服”。")))], "toast")
    s.chat("sm_c", [("linda", L("Ohio. My mother's house. Eleven relatives and one bathroom. Pray for me.", "俄亥俄。我妈家。十一个亲戚，一个卫生间。为我祈祷吧。"))], "toast")
    s.chat("toast", [("linda", L("Okay, everyone! Before the punch runs out — Narak, would you say a few words? First semester, first toast.", "好了，大家！趁潘趣酒还没喝完——Narak，你能说几句吗？第一个学期，第一次祝酒。"))], "c2")
    s.choice("c2", [
        (L("To the people who held the projector cable. Literally and figuratively.", "敬那些帮忙扶着投影仪线的人。字面意义上的，也是比喻意义上的。", ("Literally and figuratively", "literally-figuratively", "一语双关：既是真的扶线，也是在说互相支持。")), "t_cable", {"tone": "warm & funny", "set": {"toast8": "cable"}}),
        (L("To a semester of glitter, fire alarms and very long emails. I wouldn't change any of it. Well — maybe the glitter.", "敬这个充满亮片、火警和超长邮件的学期。我一点都不想改。嗯——也许亮片除外。"), "t_jokes", {"tone": "roast", "set": {"toast8": "roast"}}),
        (L("Short and sweet: thank you. I came here not knowing anyone. Now I do.", "简短一点：谢谢你们。我来的时候谁都不认识。现在我认识了。", ("Short and sweet", "short-sweet", "“简短而真诚”。")), "t_short", {"tone": "sincere", "set": {"toast8": "sincere"}}),
    ], prompt="Your toast")
    s.chat("t_cable", [("sofia", L("I held that cable for six weeks. I want it on my CV.", "那根线我扶了六个星期。我要把这写进简历。"))], "red")
    s.chat("t_jokes", [("greg", L("For the record, the emails were the appropriate length.", "郑重声明，那些邮件的长度是恰当的。", ("For the record", "for-the-record", "“郑重声明”——Greg 式的自我辩护。")))], "red")
    s.chat("t_short", [("amara", L("Okay, I'm crying. Sorry. Not sorry.", "好吧，我哭了。抱歉。也不抱歉。", ("Sorry. Not sorry.", "sorry-not-sorry", "“说抱歉但其实不抱歉”——流行说法。")))], "red")
    s.scene("red", [L("Later, by the coat rack, Greg is holding the red folder you saw on his desk in October.", "后来，在衣帽架旁，Greg 拿着你十月在他桌上见过的那个红色文件夹。")], "greg")
    s.gate("greg", ["greg=ally"], "g_ally", "g_other")
    s.chat("g_ally", [
        ("greg", L("Your spreadsheet idea worked. They're keeping my 8 AM.", "你的表格主意奏效了。他们保留了我早上8点的课。")),
        ("greg", L("But that's not the folder. The folder is this: I'm retiring in June. You're the first person I've told. Because you read the data.", "但这个文件夹不是为那件事。文件夹里是这个：我明年六月退休。你是我告诉的第一个人。因为你看了那些数据。")),
    ], "c3")
    s.chat("g_other", [
        ("greg", L("I'm retiring in June. Linda knows. Now you do.", "我明年六月退休。Linda 知道。现在你也知道了。")),
        ("greg", L("I'm telling you because someone needs to take over Room 204. And you're the only one who's ever decorated it.", "我告诉你，是因为得有人接手204教室。而你是唯一一个装饰过它的人。")),
    ], "c3")
    s.choice("c3", [
        (L("Greg. Congratulations. Also — who's going to fix my emails?", "Greg。恭喜你。还有——以后谁来帮我挑邮件的毛病？"), "g_a", {"tone": "warm joke", "set": {"greg_end": "joke"}}),
        (L("I'm really going to miss you. I mean it.", "我真的会想你的。我是认真的。", ("I mean it", "i-mean-it", "强调这是真心话。")), "g_b", {"tone": "sincere", "set": {"greg_end": "sincere"}}),
        (L("Room 204 is in good hands. Glitter-free. Mostly.", "204教室会被照顾好的。不会有亮片。基本不会。", ("in good hands", "in-safe-hands", "放心交给我。"), ("Mostly", "mostly", "最后留一个小玩笑。")), "g_c", {"tone": "promise", "set": {"greg_end": "room"}}),
    ], prompt="Greg's news")
    s.chat("g_a", [("greg", L("I'll leave you a style guide. Forty pages. You'll hate it.", "我给你留一本写作风格指南。四十页。你会恨它的。"))], "cards")
    s.chat("g_b", [("greg", L("…Don't make me cry at an office party. I have a reputation.", "……别让我在办公室派对上哭。我是有名声要维护的。"))], "cards")
    s.chat("g_c", [("greg", L("\"Mostly\" is doing a lot of work in that sentence.", "这句话里的“基本”承担了不少工作。", ("doing a lot of work", "heavy-lifting", "调侃某个词“承担了太多意思”。")))], "cards")
    s.scene("cards", [L("On your way out, Sofia hands you an envelope. Inside: cards from your students. Tyler's says \"Thanks for being tough. Mostly.\" Mei's is written entirely in pinyin. Amara's is four pages long.",
                        "你离开时，Sofia 递给你一个信封。里面是学生们写的卡片。Tyler 写着“谢谢你够严格。基本上。”Mei 的全用拼音写。Amara 的有四页长。")], "end_gate")
    s.gate("end_gate", ["greg=ally", "amara_fb=honest|coach", "mei=partner", "tyler_call"], "end_all", "end_gate2")
    s.gate("end_gate2", ["greg_end=sincere|room"], "end_204", "end_break")
    s.end("end_all", "Fall Semester", "You walk home through the first snow with an envelope of cards, a forty-page style guide promised, and the strange, good feeling of belonging somewhere you didn't know in September. Every thread you pulled this semester held.", hidden=True,
          zh="你踩着初雪走回家，手里有一信封的卡片、一本被许诺的四十页写作指南，还有一种奇怪而美好的感觉：你属于了一个九月时还完全陌生的地方。这个学期你拉起的每一根线，都牢牢地连着。")
    s.end("end_204", "Room 204", "In June, Greg hands you a key on a ring with a tiny ceramic lemon. \"From Sicily,\" he says. \"I asked someone. Don't make it weird.\"",
          zh="六月，Greg 递给你一把钥匙，钥匙圈上挂着一个小小的陶瓷柠檬。“西西里来的，”他说，“我托人带的。别搞得太煽情。”")
    s.end("end_break", "Winter break", "The lights go off one by one. The punch remains untouched, a monument. Next semester will be different — it always is — but you'll know where the cable is.",
          zh="彩灯一盏一盏熄灭。那碗潘趣酒一口没动，像一座纪念碑。下学期会不一样——总是这样——但你会知道那根线在哪儿。")
    return s.pack()


def packs():
    return [ep3(), ep4(), ep5(), ep6(), ep7(), ep8()]


# ---------------------------------------------------------------- Echo: other wordings of a few lines
def _alt(pk, nid, *alts):
    pk["nodes"][nid]["alts"] = list(alts)


def _echo(pks):
    e = {p["id"]: p for p in pks}
    _alt(e["office-s1-e3"], "r_dm", L("My bad. In my defense, it was 7:58 and the lantern was on fire. Metaphorically.", "是我不对。我得为自己辩护一下，那是7:58，而且那个灯笼着火了。比喻意义上的。",
                                       ("My bad", "p.my-bad", "同事之间轻松认错——从 Greg 嘴里说出来有点难得。"), ("In my defense", "in-my-defense", "我得为自己辩护一下。")))
    _alt(e["office-s1-e3"], "truce", L("Deal. No pressure, but I'll also stop writing emails at 7:52 in the morning. Probably.", "成交。不给你压力，不过我也会停止在早上7:52写邮件。大概吧。",
                                        ("No pressure", "p.no-pressure", "这里是自嘲：其实是在给自己压力。")))
    _alt(e["office-s1-e5"], "plan_c", L("Okay. I hear you. I'll just… be quiet. Ish.", "好吧。我明白你的意思。我就……安静点。差不多吧。",
                                         ("I hear you", "p.i-hear-you", "学生对老师说：我理解，但不一定开心。"), ("Ish", "ish", "“差不多吧”，给自己留余地。")))
    _alt(e["office-s1-e6"], "greg_yes", L("No worries — 101 is yours. Bring me two dumplings and we're even.", "没问题——101归你了。给我带两个饺子，我们就扯平了。",
                                           ("No worries", "p.no-worries", "Greg 也会说这么轻松的话了。"), ("we're even", "even", "我们扯平了。")))
    _alt(e["office-s1-e7"], "lc_no", L("Love that. Touch base with me after the call?", "很好。打完电话跟我碰个头？",
                                        ("Touch base", "p.touch-base", "上司让你事后简单汇报一下。")))
    _alt(e["office-s1-e7"], "c_tyler", L("Dad, my bad. I didn't do the homework. She told us on day one: ten minutes a day.", "爸，是我的错。我没做作业。她第一天就跟我们说了：每天十分钟。",
                                          ("my bad", "p.my-bad", "对父亲当众认错，用的却是很轻的 my bad——Tyler 的风格。")))
    e["office-s1-e8"]["rev"] = 1   # 2.4: Chinese notes no longer refer to other worlds
    _alt(e["office-s1-e8"], "small", L("Narak! Got a sec? Any fun plans for the break?", "Narak！有空吗？假期有什么好玩的计划吗？",
                                        ("Got a sec?", "p.got-a-sec", "派对上也这样开口——Linda 的职业病。"), ("Any fun plans for the break", "fun-plans", "放假前的标配寒暄。")))
    more = {
        "office-s1-e4": [("Overall", "overall", "“总体来说”——后面往往跟着一个“但是”。"),
                         ("That's the note", "the-note", "“就这一条意见”——note 在这里是反馈意见。"),
                         ("graded incorrectly", "graded", "判分判错了。")],
        "office-s1-e6": [("Quick update", "quick-update", "职场消息常见开头。"), ("sign-ups", "sign-ups", "报名人数。"), ("holds forty", "holds", "（房间）能容纳四十人。"),
                         ("goes home happy", "home-happy", "皆大欢喜。"), ("you know what", "you-know-what", "说到一半改主意：“算了”。"),
                         ("Honesty first", "honesty-first", "诚实优先。"), ("Life is short", "life-short", "人生苦短——为小事花点钱也值。"),
                         ("pretends not to see", "pretend-not", "假装没看见。"), ("I didn't NOT do it", "didnt-not", "双重否定的玩笑：不能说不是我干的。"),
                         ("Everyone stay calm", "stay-calm", "大家保持冷静。")],
    }
    for pid, tags in more.items():
        for surface, cid, note in tags:
            for n in e[pid]["nodes"].values():
                hit = next((o for o in [n, *(n.get("opts") or [])] if surface in (o.get("text") or "") and "tr" in o), None)
                if hit:
                    hit.setdefault("gl", []).append([surface, cid, note]); break
            else:
                raise KeyError(f"{pid}: {surface}")
    return pks


_packs_plain = packs


def packs():
    return _echo(_packs_plain())
