"""Office Hours · Season 1 "Fall Semester" — episodes 1–2.
Narak teaches Mandarin in English at a fictional university language center in Iași.
Real work, fictional people: course inquiries, beginners signing up, extra sections, classroom moments,
chasing forms, festival volunteers, colleagues. Story mode: emails, team chat and face-to-face scenes.
"""
from story_kit import Story, L

CAST = {
    "linda": {"name": "Linda", "bio": "Program director. American, warm, permanently in back-to-back meetings. Asks for things very politely — and needs them anyway.", "color": "#4F6D7A", "rel": "boss",
              "reg": ["neutral", "polite", "work", "casual"]},
    "sofia": {"name": "Sofia", "bio": "Teaching assistant from Iași, finishing her master's. Dry humor, perfect English, occasionally translates Romanian idioms word for word.", "color": "#C0804A", "rel": "colleague",
              "reg": ["casual", "neutral", "playful", "work"]},
    "tyler": {"name": "Tyler", "bio": "Exchange student from Texas. Polite to a fault, confident to a fault, looking for an easy A.", "color": "#B5523B", "rel": "student",
              "reg": ["casual", "polite", "neutral", "slang"]},
    "amara": {"name": "Amara", "bio": "Pre-med exchange student from Maryland. Brilliant, anxious, apologizes in every sentence.", "color": "#5E8C61", "rel": "student",
              "reg": ["neutral", "polite", "casual"]},
    "daniel": {"name": "Daniel", "bio": "41, works full-time, knows zero Chinese. Wants to sign up for the beginner course.", "color": "#7B6FA6", "rel": "prospective student",
               "reg": ["neutral", "polite", "casual"]},
}


def world():
    return {"id": "world-office", "type": "world", "world": "office", "version": 1, "title": "Office Hours",
            "tagline": "Inquiries, placements, reply-all — and your students.",
            "blurb": "Fall semester at the language center. Emails, team chat, a projector that only works if you hold the cable.",
            "colors": ["#5B6C8F", "#2F3E5C"], "order": 1, "ui": "story"}


def meta(n, title, tagline, when):
    return dict(id=f"office-s1-e{n}", type="episode", world="office", ui="story", version=1, rev=0, season=1, seasonTitle="Fall Semester",
                order=n, title=title, tagline=tagline, when=when, cast=CAST, rel="work", start="start")


def mail(subject, via="Email"):
    return {"mail": {"subject": subject, "via": via}}


# ---------------------------------------------------------------- episode 1
def ep1():
    s = Story(**meta(1, "Syllabus day", "Nine new sign-ups, one ladder of questions, and a student who wants an easy A.", "Monday, 8:10 AM"))
    s.scene("start", [
        L("Monday, 8:10 AM. Fourteen new emails. The first one is from someone you've never met.", "周一早上8:10。十四封新邮件。第一封来自一个你从没见过的人。"),
    ], "d1")
    s.chat("d1", [
        ("daniel", L("Hi! I saw the flyer for the beginner Mandarin course. I'm 41, I work full-time, and I know literally zero Chinese. Is that okay, or is the class for people who already know some? Also, is it too late to sign up? Thanks so much, Daniel",
                     "你好！我看到了零基础普通话课程的传单。我41岁，全职上班，一句中文都不会。这样可以吗，还是这门课是给有基础的人上的？另外，现在报名还来得及吗？非常感谢，Daniel",
                     ("know literally zero Chinese", "zero-plan", "用 zero 强调“完全不会”，很口语。"),
                     ("is it too late to", "too-late-to", "问“现在还来得及吗”，报名咨询里最常见的问题。")), mail("Quick question about Chinese classes")),
    ], "c1")
    s.choice("c1", [
        (L("Hi Daniel, absolutely — the course is designed for total beginners, and registration is open until Friday. I'll send you the form!",
           "你好 Daniel，当然可以——这门课就是为零基础学员设计的，报名到周五截止。我把报名表发给你！",
           ("designed for total beginners", "designed-for", "说明课程定位，让对方安心。")), "d_a", {"tone": "welcoming", "set": {"daniel": "welcome"}}),
        (L("Hi Daniel, great question! No Chinese needed at all. Before I send the form — can I ask what made you want to learn?",
           "你好 Daniel，问得好！完全不需要中文基础。发表格之前——我能问问你为什么想学吗？",
           ("great question", "great-question", "回答前先肯定对方的问题，很常见的礼貌开场。"),
           ("what made you want to", "what-made-you", "问动机的自然说法，比 why 柔和。")), "d_b", {"tone": "curious", "set": {"daniel": "why"}}),
        (L("Hi Daniel! Zero Chinese is the perfect amount. Our oldest beginner last year was 67 😊 Form attached!",
           "你好 Daniel！零基础正合适。我们去年年纪最大的零基础学员67岁 😊 报名表在附件里！",
           ("the perfect amount", "perfect-amount", "幽默地把“零基础”说成优点。")), "d_c", {"tone": "warm", "set": {"daniel": "funny"}}),
    ], prompt="Reply to Daniel")
    s.chat("d_a", [("daniel", L("Amazing, thank you! One more thing — I travel for work sometimes. Is it a problem if I miss a class here and there?",
                                "太好了，谢谢！还有一件事——我有时要出差。偶尔缺一两次课会有问题吗？",
                                ("here and there", "here-and-there", "偶尔、零星地。")), mail("Re: Quick question about Chinese classes"))], "d_a2")
    s.chat("d_a2", [("me", L("Not a problem — I post the slides after every class, and you can catch up in office hours.", "没问题——我每节课后都会上传课件，你也可以来答疑时间补课。",
                             ("catch up", "catch-up", "把落下的进度补上。"), ("office hours", "office-hours", "老师固定的答疑时间——也是这个世界的名字。")))], "linda")
    s.chat("d_b", [("daniel", L("Honestly? My daughter started Chinese at school and I want to be able to help with her homework. Is that silly?",
                                "说实话？我女儿在学校开始学中文了，我想能帮她做作业。这很傻吗？",
                                ("Honestly?", "honestly", "他在坦白真正的原因。")), mail("Re: Quick question about Chinese classes"))], "d_b2")
    s.chat("d_b2", [("me", L("Not silly at all. That's one of the best reasons I've heard. Form attached!", "一点都不傻。这是我听过最好的理由之一。报名表在附件里！",
                             ("Not silly at all", "not-at-all", "完全否定对方的担心。")))], "linda")
    s.chat("d_c", [("daniel", L("67! Okay, now I have no excuse 😄 Signing up tonight.", "67岁！好吧，我没借口了 😄 今晚就报名。",
                                ("I have no excuse", "no-excuse", "被说服了，带着幽默。")), mail("Re: Quick question about Chinese classes"))], "linda")

    s.chat("linda", [
        ("linda", L("Morning! Quick ask — we got nine more beginner sign-ups over the weekend. Any chance you could take a second section on Thursdays, 5 to 6:30? Totally fine if not, I know your plate is full.",
                    "早！有个小请求——周末又有九个零基础学员报名了。你有没有可能周四5点到6点半再开一个班？不行也完全没关系，我知道你手上事情很多。",
                    ("Quick ask", "quick-ask", "职场里提出小请求的开场，显得不给压力。"),
                    ("Any chance you could", "any-chance", "非常礼貌的请求方式，给对方留余地。"),
                    ("your plate is full", "p.on-my-plate", "“你手上事情很多”，同一个比喻换了说法。"),
                    alts=[L("Morning! Got a sec? We got nine more beginner sign-ups over the weekend. Any chance you could take a second section on Thursdays, 5 to 6:30? Totally fine if not, I know your plate is full.",
                            "早！有空吗？周末又有九个零基础学员报名了。你有没有可能周四5点到6点半再开一个班？不行也完全没关系，我知道你手上事情很多。",
                            ("Got a sec?", "p.got-a-sec", "职场里开口前先问“有空吗”。"),
                            ("Any chance you could", "any-chance", "非常礼貌的请求方式，给对方留余地。"),
                            ("your plate is full", "p.on-my-plate", "“你手上事情很多”，同一个比喻换了说法。"))]),
         mail("", "Team chat")),
    ], "r1")
    s.read("r1", "Linda says \"Totally fine if not.\" What does she mean?", [
        ("She really needs a yes — and she's also giving you a real, polite way out.", "likely", "Nine sign-ups and no teacher is a real problem. \"Totally fine if not\" is genuine politeness, not a trick: you can say no, but the need doesn't go away."),
        ("She doesn't care either way.", "unlikely", "She wouldn't message you at 8 AM on a Monday about something she doesn't care about."),
        ("It's a test of how committed you are.", "unlikely", "American workplace requests often come with an exit. Taking it is normal."),
    ], "c2", zh="美式职场的请求常常留一个“可以拒绝”的台阶。这是真的礼貌，但需求也是真的。")
    s.choice("c2", [
        (L("Happy to! Thursdays work. Can we cap it at 15?", "乐意！周四可以。能把人数上限定在15个吗？",
           ("Happy to!", "happy-to", "职场里爽快答应的常用说法。"), ("cap it at 15", "cap-at", "设定上限。")), "l_a", {"tone": "yes, with a limit", "set": {"thursday": "yes"}}),
        (L("I'd love to help, but I can't do Thursdays this term. Could I do Saturday mornings instead?", "我很想帮忙，但这学期周四我真的不行。改成周六上午可以吗？",
           ("I'd love to help, but", "love-to-but", "先表达意愿再拒绝，是礼貌拒绝的标准结构。")), "l_b", {"tone": "counteroffer", "set": {"thursday": "counter"}}),
        (L("Let me check my schedule and get back to you by noon?", "我查一下日程，中午前回复你？",
           ("check my schedule", "check-my-schedule", "第一季你也这么说过——这次是在工作里。"), ("get back to you", "get-back-to-you", "给出明确的回复时间。")), "l_c", {"tone": "take time", "set": {"thursday": "later"}}),
    ], prompt="Reply to Linda")
    s.chat("l_a", [("linda", L("You're a lifesaver. Fifteen is perfect.", "你真是救星。15个正好。", ("You're a lifesaver", "lifesaver", "强烈的感谢。")), mail("", "Team chat"))], "class")
    s.chat("l_b", [("linda", L("Ooh, Saturday might actually work better for the working adults. Let me look into rooms.", "哦，周六说不定对上班族更合适。我去看看有没有教室。",
                               ("look into", "look-into", "调查、了解一下。")), mail("", "Team chat"))], "class")
    s.chat("l_c", [("linda", L("Of course! Noon is great 🙏", "当然！中午很好 🙏",
                               alts=[L("No worries! Noon is great 🙏", "没问题！中午很好 🙏", ("No worries", "p.no-worries", "同一个表达，从朋友之间换到了上司口中。"))]), mail("", "Team chat"))], "class")

    s.scene("class", [
        L("10:00 AM. Room 204. Twenty-two students and a projector that only works if someone holds the cable.", "上午10点。204教室。二十二个学生，还有一台必须有人扶着线才能用的投影仪。"),
        L("You write 你好 on the board. A hand goes up before you've put the marker down.", "你在白板上写下“你好”。马克笔还没放下，就有人举手了。"),
    ], "t1")
    s.chat("t1", [
        ("tyler", L("Hi! Yes ma'am. Quick question. Is this class, like, easy? My advisor said it was an easy A.", "嗨！老师好。问个问题。这门课是不是，那个，很简单？我的导师说这门课很容易拿A。",
                    ("Yes ma'am", "yes-maam", "美国南方的礼貌称呼，有时听起来客气得过头。"), ("like,", "like-really", "填充词 like，让问题听起来随意——在课堂上有点太随意了。"), ("an easy A", "easy-a", "轻松拿A的课。"))),
    ], "t1s")
    s.scene("t1s", [L("Twenty-one people turn to look at you. In the front row, a student named Amara looks horrified on your behalf.", "二十一个人转头看你。前排一个叫 Amara 的学生替你露出了惊恐的表情。",
                      ("on your behalf", "on-behalf", "替你（感到尴尬）。"))], "c3")
    s.choice("c3", [
        (L("It's easy to start and hard to fake. Ask me again after the tones.", "入门很容易，糊弄很难。学完声调再来问我。",
           ("hard to fake", "hard-to-fake", "装不出来——你得真学。")), "t_a", {"tone": "witty", "set": {"tyler": "witty"}}),
        (L("Here's the deal: practice ten minutes a day and you'll do great. Skip that and it gets hard, fast.", "是这样的：每天练十分钟，你会学得很好。不练的话，很快就会变难。",
           ("Here's the deal", "heres-the-deal", "开门见山讲规则的口语开场。")), "t_b", {"tone": "clear", "set": {"tyler": "clear"}}),
        (L("Let's talk after class, Tyler.", "下课后我们聊聊，Tyler。"), "t_c", {"tone": "private", "set": {"tyler": "private"}}),
    ], prompt="The whole class is watching")
    s.chat("t_a", [("tyler", L("Okay, fair. Respect.", "好吧，有道理。佩服。", ("fair", "p.fair", "他接受了你的回答。"), ("Respect.", "respect", "第一季 Ethan 也这么说过。")))], "tones")
    s.chat("t_b", [("tyler", L("Ten minutes. Got it. That's like one TikTok. Okay, several TikToks.", "十分钟。明白了。差不多就一个短视频。好吧，好几个短视频。",
                               ("Got it", "got-it", "明白了。"), ("like one TikTok", "like", "like 表示“差不多”。")))], "tones")
    s.chat("t_c", [("tyler", L("Yes ma'am. Sorry.", "好的老师。抱歉。", ("Yes ma'am", "yes-maam", "这次带着一点尴尬。"),
                               alts=[L("My bad. Yes ma'am.", "是我不对。好的老师。", ("My bad", "p.my-bad", "学生对老师用 my bad，轻松但有点随便。"), ("Yes ma'am", "yes-maam", "这次带着一点尴尬。"))]))], "tones")
    s.scene("tones", [
        L("For the next fifty minutes, twenty-two people try to say mā, má, mǎ, mà without sounding like a car alarm.", "接下来的五十分钟，二十二个人努力念出 mā、má、mǎ、mà，尽量不像汽车警报。"),
        L("Tyler, annoyingly, is good at it.", "让人有点不爽的是，Tyler 念得挺好。"),
    ], "amara")
    s.chat("amara", [
        ("amara", L("Sorry, sorry — I know you're busy. Is it okay if I record the tones on my phone? I just want to make sure I'm practicing them right.",
                    "抱歉抱歉——我知道您很忙。我可以用手机录一下声调吗？我只是想确保自己练得对。",
                    ("make sure", "make-sure", "确保。"))),
    ], "c4")
    s.choice("c4", [
        (L("Of course. And you don't need to apologize for asking.", "当然可以。而且你问问题不用道歉。",
           ("you don't need to apologize", "no-need-apologize", "温和地点出她的习惯。")), "a_a", {"tone": "kind", "set": {"amara1": "kind"}}),
        (L("Sure! And come to office hours on Wednesday if you want me to listen.", "当然！周三答疑时间来吧，我帮你听听。",
           ("office hours", "office-hours", "老师固定的答疑时间。")), "a_b", {"tone": "practical", "set": {"amara1": "hours"}}),
    ], prompt="Reply to Amara")
    s.chat("a_a", [("amara", L("Okay. Thank you. Sorry — I mean, thank you!", "好的。谢谢您。抱歉——我是说，谢谢！"))], "tylergate")
    s.chat("a_b", [("amara", L("I'll be there. Thank you so much. Sorry!", "我会去的。非常感谢。抱歉！"))], "tylergate")
    s.gate("tylergate", ["tyler=private"], "talk", "door")
    s.chat("talk", [
        ("tyler", L("So, about the easy A thing.", "那个，关于“容易拿A”的事。")),
        ("tyler", L("My dad kind of expects me to pull my GPA up this semester. That's all. I wasn't trying to be a jerk.", "我爸有点指望我这学期把绩点拉上去。就这样。我不是故意找茬。",
                    ("kind of", "kind-of", "轻描淡写——其实压力不小。"), ("pull my GPA up", "pull-up", "把平均绩点提上去。"), ("be a jerk", "jerk", "做个讨厌鬼、找茬。"))),
    ], "c5")
    s.choice("c5", [
        (L("I didn't think you were. Show up and practice, and you'll be fine.", "我没觉得你是。来上课、好好练，你会没问题的。"), "end_gate", {"tone": "reassuring", "set": {"tyler_talk": True}}),
        (L("Thanks for telling me. That's a lot of pressure — let's make a plan.", "谢谢你告诉我。压力挺大的——我们来做个计划吧。",
           ("make a plan", "make-a-plan", "把压力变成具体步骤。")), "end_gate", {"tone": "supportive", "set": {"tyler_talk": True}}),
    ], prompt="Tyler stayed behind")
    s.chat("door", [("tyler", L("Hey — for real, that was a good class.", "嘿——说真的，这节课挺好的。", ("for real", "for-real", "强调是真心的。")))], "end_gate")
    s.gate("end_gate", ["thursday=counter", "daniel=why"], "end_helper", "end_gate2")
    s.gate("end_gate2", ["thursday=yes"], "end_lifesaver", "end_gate3")
    s.gate("end_gate3", ["thursday=counter"], "end_saturday", "end_noon")
    s.end("end_lifesaver", "Lifesaver", "Two sections, forty-one beginners, one projector cable. By the afternoon there's a coffee on your desk with a sticky note: \"You're a lifesaver. —L\"",
          zh="两个班，四十一个零基础学员，一根投影仪线。到了下午，你桌上多了一杯咖啡，便利贴上写着：“你是救星。——L”")
    s.end("end_saturday", "Saturday mornings", "A new section for people who work all week, Saturdays at 10. Linda found a room with a projector that works without anyone holding the cable.",
          zh="给工作日上班的人新开的班，每周六上午10点。Linda 找到了一间投影仪不用人扶也能用的教室。")
    s.end("end_noon", "A better yes", "At 11:58 you said yes — with a cap of fifteen and a room with working outlets. Taking two hours to think made it a better yes.",
          zh="11:58，你答应了——人数上限15人，还要一间插座能用的教室。花两个小时想一想，让这个“好”说得更好。")
    s.end("end_helper", "Homework helper", "Saturday, 10 AM, first class: Daniel sits in the front row with a brand-new notebook. On the first page, in careful pinyin: wǒ shì bàba.", hidden=True,
          zh="周六上午10点，第一节课：Daniel 坐在第一排，拿着一个全新的笔记本。第一页上，他用工整的拼音写着：wǒ shì bàba（我是爸爸）。")
    return s.pack()


# ---------------------------------------------------------------- episode 2
def ep2():
    s = Story(**meta(2, "Quick question", "A 2 AM email, four missing forms and eleven festival volunteers.", "Wednesday, 2:14 AM"))
    s.chat("start", [
        ("amara", L("Hi Professor, I'm so sorry to bother you this late. I just have a quick question about Friday's quiz.", "老师好，这么晚打扰您真的很抱歉。我只是有个关于周五小测的小问题。",
                    ("sorry to bother you", "sorry-to-bother", "礼貌开场，但她说得太重了。"), ("quick question", "quick-question", "说是“小问题”——往往不止一个。")), mail("Quick question (sorry!!)")),
        ("amara", L("Will tones be graded separately, or as part of the overall score? And is it okay to write pinyin without tone marks if we're running out of time?",
                    "声调会单独打分，还是算在总分里？如果时间不够，拼音可以不标声调吗？",
                    ("running out of time", "running-out", "时间快用完了。")), mail("Quick question (sorry!!)")),
        ("amara", L("Also, I've been practicing every day but I still can't hear the difference between the second and third tones, and honestly I'm starting to panic because I've never gotten less than an A and I'm pre-med and I can't",
                    "还有，我每天都在练，可还是听不出第二声和第三声的区别。说实话我开始慌了，因为我从来没拿过低于A的成绩，我是医学预科，我不能",
                    ("honestly", "honestly", "她终于说出真正想说的。"), ("pre-med", "pre-med", "美国医学院预科，压力出了名的大。")), mail("Quick question (sorry!!)")),
        ("amara", L("Sorry. That got long. Please ignore the last part. Thank you!! — Amara", "抱歉。写长了。请忽略最后那部分。谢谢！！——Amara",
                    ("That got long", "got-long", "写着写着就长了。"), ("Please ignore the last part", "ignore-last", "让你“忽略”的部分，往往正是重点。")), mail("Quick question (sorry!!)")),
    ], "r1")
    s.read("r1", "What is Amara's email really about?", [
        ("The last paragraph: she's anxious and needs to hear she's okay.", "likely", "It was sent at 2 AM, labeled \"quick,\" and ends with \"please ignore the last part.\" The part she asks you to ignore is usually the point."),
        ("The quiz logistics.", "possible", "The questions are real, and she does want answers."),
        ("She's hoping for a grade exception.", "unlikely", "She never asks for one. She asks how it works."),
    ], "c0", zh="写在“小问题”后面、又被要求“请忽略”的那部分，往往才是真正的重点。")
    s.scene("c0", [L("8:05 AM. Coffee. You open her email again.", "早上8:05。咖啡。你又打开了她的邮件。")], "c1")
    s.choice("c1", [
        (L("Hi Amara, good questions! Tones are part of the overall score, and yes, pinyin without tone marks is fine if you're short on time. About the last part: the second and third tones confuse almost everyone at first. You're doing fine.",
           "Amara 你好，问得好！声调算在总分里，时间不够的话拼音不标声调也可以。关于最后那部分：第二声和第三声一开始几乎谁都会搞混。你学得挺好的。",
           ("short on time", "short-on-time", "时间不够。"), ("You're doing fine", "doing-fine", "简单直接的安慰。")), "a_a", {"tone": "balanced", "set": {"amara": "balanced"}}),
        (L("Hi Amara, I'm not ignoring the last part 🙂 Second versus third tone trips up almost everyone. Come to office hours today at 2 and we'll work on it together. (Quick answers: overall score; no tone marks is fine.)",
           "Amara 你好，最后那部分我可不会忽略 🙂 第二声和第三声几乎难倒了每个人。今天下午2点来答疑时间，我们一起练。（简单回答：算总分；不标声调可以。）",
           ("trips up", "trip-up", "让人犯错、绊住。"), ("work on it together", "work-on-it", "一起解决，不让她一个人扛。")), "a_b", {"tone": "caring", "set": {"amara": "care"}}),
        (L("Hi Amara, tones are part of the overall score, and pinyin without tone marks is acceptable. Best, Narak", "Amara 你好，声调算在总分里，拼音不标声调可以接受。祝好，Narak",
           ("Best,", "best", "邮件结尾的标准落款，简洁专业。")), "a_c", {"tone": "brief", "set": {"amara": "brief"}}),
    ], prompt="Reply to Amara (8:05 AM)")
    s.chat("a_a", [("amara", L("Thank you SO much. I read \"you're doing fine\" like six times.", "太谢谢您了。“你学得挺好的”这句我读了大概六遍。",
                               ("like six times", "like", "like 放在数字前表示“大概”。")), mail("Re: Quick question (sorry!!)"))], "forms")
    s.chat("a_b", [("amara", L("I'll be there. I'm bringing questions. Sorry in advance 😅", "我会去的。我会带着问题去。先说声抱歉 😅",
                               ("Sorry in advance", "sorry-in-advance", "Passport 里 Jake 也这么说过——这次带着自嘲。")), mail("Re: Quick question (sorry!!)"))], "hours")
    s.scene("hours", [
        L("2:00 PM. Office hours. Amara arrives at 1:58 with a notebook, two pens and a list titled QUESTIONS (SORRY).", "下午2点。答疑时间。Amara 1:58就到了，带着一个笔记本、两支笔，和一张标题为“问题（抱歉）”的清单。"),
        L("You skip the list. You say two words — mǎi and mài, buy and sell — and ask her to point up or down.", "你跳过了清单。你只说两个词——mǎi 和 mài，买和卖——让她指出声调是往上还是往下。"),
        L("She gets it wrong four times. On the fifth, she stops, laughs, and points down.", "她错了四次。第五次，她停下来，笑了，指向下面。"),
    ], "hours2")
    s.chat("hours2", [
        ("amara", L("Wait. I heard it. I actually heard it.", "等等。我听出来了。我真的听出来了。",
                    ("I actually heard it", "actually", "actually 强调“真的、没想到”。"))),
        ("amara", L("Okay. I'm crossing out the rest of the list.", "好。剩下的清单我划掉了。",
                    ("crossing out", "cross-out", "划掉。"))),
    ], "forms")
    s.chat("a_c", [("amara", L("Thank you, Professor!", "谢谢老师！"), mail("Re: Quick question (sorry!!)"))], "forms")

    s.chat("forms", [
        ("linda", L("Hi! Just a heads-up — registration forms for all beginners are due to the dean's office Friday at noon. We're still missing four. List below 🙏",
                    "你好！提前提醒一下——所有零基础学员的报名表周五中午前要交到院长办公室。我们还缺四份。名单在下面 🙏",
                    ("Just a heads-up", "p.heads-up", "职场里提前提醒的标准说法。"), ("due", "due", "截止、到期。")), mail("", "Team chat")),
        ("linda", L("Missing: Tyler B., Ioana P., Ravi S., Daniel K.", "缺：Tyler B.、Ioana P.、Ravi S.、Daniel K."), mail("", "Team chat")),
        ("linda", L("Totally fine if it takes a couple of reminders. Keep me posted!", "催几次才交齐也完全没关系。有进展随时告诉我！",
                    ("Totally fine", "totally", "Linda 的口头禅——真的客气，但截止时间也是真的。"), ("Keep me posted", "keep-me-posted", "Maya 第一季也这么说过——这次是上司在说。")), mail("", "Team chat")),
    ], "c2")
    s.choice("c2", [
        (L("I'll send the four of them a friendly reminder right now.", "我现在就给这四个人发个友好提醒。",
           ("a friendly reminder", "friendly-reminder", "催人时最常用的客气说法。")), "f_a", {"tone": "group email", "set": {"chase": "email"}}),
        (L("I'll message each of them individually — it works better than a group email.", "我分别给他们发消息——比群发邮件管用。",
           ("individually", "individually", "一个一个地。")), "f_b", {"tone": "one by one", "set": {"chase": "dm"}}),
        (L("I'll remind them in class tomorrow and bring paper copies.", "我明天上课时提醒他们，再带几份纸质表。"), "f_c", {"tone": "in person", "set": {"chase": "class"}}),
    ], prompt="Four missing forms")
    s.chat("f_a", [("me", L("Hi all, friendly reminder: your registration form is due Friday at noon. If anything's unclear, just reply to this email!",
                            "大家好，友好提醒：报名表周五中午截止。如果有任何不清楚的地方，直接回复这封邮件就好！",
                            ("If anything's unclear", "anything-unclear", "邀请对方提问，降低催促的压力。")))], "f_res")
    s.chat("f_b", [("me", L("Hi Ravi! Quick reminder — your registration form is due Friday at noon. Need another copy?", "Ravi 你好！提醒一下——你的报名表周五中午截止。需要再给你一份吗？",
                            ("Need another copy?", "another-copy", "主动提供帮助，催得不那么生硬。")))], "f_res")
    s.chat("f_c", [("me", L("Before we start: four of you still owe me a registration form. You know who you are. I have copies 🙂", "上课前说一下：你们当中有四个人还欠我一份报名表。你们自己知道是谁。我带了纸质表 🙂",
                            ("You know who you are", "know-who", "不点名的提醒，带点幽默。")))], "f_res")
    s.scene("f_res", [
        L("By Thursday afternoon: Ioana's form is in. Ravi sends a photo of his on the kitchen table, then the real thing. Daniel drops his off in person, apologizing to the furniture.",
          "到周四下午：Ioana 的表交了。Ravi 先发了一张放在厨房桌上的表格照片，然后交了原件。Daniel 亲自送来，一路对着家具道歉。",
          ("drops his off", "drop-it-off", "顺路送过来。")),
        L("Tyler's is not in.", "Tyler 的还没交。"),
    ], "sofia")
    s.chat("sofia", [
        ("sofia", L("Good news: we have eleven volunteers for the Mid-Autumn Festival on Saturday.", "好消息：周六的中秋活动我们有十一个志愿者了。"), mail("", "Team chat")),
        ("sofia", L("Bad news: eight of them want to do the mooncake tasting and nobody wants to set up chairs.", "坏消息：其中八个人想负责月饼品尝，没人想摆椅子。"), mail("", "Team chat")),
        ("sofia", L("Also, your Tyler signed up for everything. Lanterns, chairs, MC. He's very… enthusiastic.", "还有，你那个 Tyler 什么都报了。灯笼、椅子、主持人。他非常……热情。",
                    ("your Tyler", "your-x", "“你那个 Tyler”——同事之间的打趣。")), mail("", "Team chat")),
    ], "c3")
    s.choice("c3", [
        (L("Text Tyler: love the enthusiasm! One thing first — your form is due tomorrow at noon. Can you get it to me by 10?",
           "给 Tyler 发消息：热情可嘉！不过先办一件事——你的表明天中午截止。10点前能交给我吗？",
           ("love the enthusiasm", "love-the", "先肯定，再提要求。"), ("get it to me", "get-it-to", "把东西交到我手上。")), "ty_a", {"tone": "direct", "set": {"tyler_form": "direct"}}),
        (L("Ask Sofia: can he start volunteering once his form is in? Tell him the form comes first.", "问 Sofia：能不能让他交了表再开始当志愿者？告诉他表格优先。",
           ("comes first", "comes-first", "优先。")), "ty_b", {"tone": "leverage", "set": {"tyler_form": "leverage"}}),
        (L("Find Tyler after class and ask him in person.", "下课后找 Tyler 当面问。", ("in person", "in-person", "当面。")), "ty_c", {"tone": "in person", "set": {"tyler_form": "person"}}),
    ], prompt="Tyler still hasn't sent his form")
    s.chat("ty_a", [("tyler", L("Oh shoot, I totally forgot! On it. You'll have it by 9.", "哎呀，我完全忘了！马上办。9点前给你。",
                                ("Oh shoot", "oh-shoot", "“哎呀”，比骂人话温和的版本。"), ("On it", "on-it", "马上去办。"),
                                alts=[L("Sorry, just saw this! Oh shoot, I totally forgot. On it — you'll have it by 9.", "抱歉，刚看到！哎呀，我完全忘了。马上办——9点前给你。",
                                        ("Sorry, just saw this!", "p.sorry-late", "回复晚了时的标准开场——学生对老师也常用。"), ("Oh shoot", "oh-shoot", "“哎呀”，比骂人话温和的版本。"), ("On it", "on-it", "马上去办。"))]))], "chairs")
    s.chat("ty_b", [("sofia", L("Done. He filled it out in four minutes flat. Leverage is beautiful.", "搞定。他四分钟就填完了。筹码真是个好东西。",
                                ("in four minutes flat", "flat", "整整四分钟——强调很快。")), mail("", "Team chat"))], "chairs")
    s.scene("ty_c", [L("In the hallway, Tyler blinks at you. \"Wait, that was due? Okay. Okay. Can I do it right now?\" He fills it out leaning against the wall.",
                       "走廊里，Tyler 冲你眨眨眼。“等等，那个要交了？好吧，好吧。我能现在填吗？”他靠着墙就填完了。")], "chairs")
    s.chat("chairs", [("sofia", L("So. Who sets up the chairs?", "所以。谁来摆椅子？",
                                  alts=[L("Okay, circling back to the real problem: who sets up the chairs?", "好，回到真正的问题：谁来摆椅子？",
                                          ("circling back", "p.circle-back", "职场用语；Sofia 用它带点自嘲。"))]), mail("", "Team chat"))], "c4")
    s.choice("c4", [
        (L("Put Tyler on chairs. He signed up for everything — chairs are part of everything.", "让 Tyler 摆椅子。他什么都报了——椅子也在“什么都”里面。"), "end_tyler", {"tone": "funny"}),
        (L("Everyone does one shift of chairs, then mooncakes. Fair is fair.", "每个人先摆一轮椅子，再去吃月饼。公平就是公平。",
           ("Fair is fair", "fair-is-fair", "人人一样，谁也别抱怨。")), "end_fair", {"tone": "fair"}),
        (L("I'll do chairs with you. We can talk while we work.", "我跟你一起摆椅子。边干边聊。"), "end_sofia", {"tone": "teamwork", "set": {"sofia_chairs": True}}),
    ], prompt="Sofia needs a plan")
    s.end("end_tyler", "Part of everything", "Tyler set up 140 chairs in 25 minutes and then MC'd the whole festival in surprisingly good Mandarin. You will never tell him the class isn't easy. He's figuring it out.",
          zh="Tyler 二十五分钟摆好了140把椅子，然后用好得出乎意料的普通话主持了整场活动。你永远不会告诉他这门课不简单。他自己正在明白。")
    s.end("end_fair", "Fair is fair", "Everyone grumbled for exactly one shift. Then everyone ate mooncakes. Sofia says it's the first festival in three years without a volunteer meltdown.",
          zh="每个人都只抱怨了一轮。然后大家都吃上了月饼。Sofia 说，这是三年来第一次没有志愿者崩溃的活动。")
    s.end("end_sofia", "Chairs and a conversation", "Two hours, ninety chairs, one long talk about her thesis and your first year in Iași. Sofia's verdict: \"We should set up chairs more often.\"",
          zh="两个小时，九十把椅子，一场关于她的论文和你在雅西第一年的长谈。Sofia 的结论：“我们应该多摆摆椅子。”")
    return s.pack()


def packs():
    return [ep1(), ep2()]
