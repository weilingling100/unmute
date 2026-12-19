"""Text Me · Season 1 — five episodes. Narak (Nar) teaches Mandarin at a university in Iași.
Maya: her best friend from a summer program, back home in Chicago. Funny, dramatic, loyal, mid-crisis.
Ethan: American software engineer working remotely from Iași until March. Warm, awkward, self-deprecating.
Every choice is a legitimate personality. No affection meters: the story remembers what you did."""
from story_kit import Story

CAST = {
    "maya": {"name": "Maya", "bio": "Best friend since a summer program in Beijing. Lives in Chicago. Just did something impulsive.", "color": "#E07A5F"},
    "ethan": {"name": "Ethan", "bio": "From Portland. Remote software engineer, in Iași until March. Strong opinions about cheese.", "color": "#3D7EA6"},
}
THREADS = {
    "maya": {"title": "Maya"},
    "ethan": {"title": "+40 742 •• •• 18", "after": {"flag": "ethan_saved", "title": "Ethan"}},
}


def meta(n, title, tagline, when):
    return dict(id=f"textme-s1-e{n}", type="episode", world="textme", version=1, season=1, order=n,
                title=title, tagline=tagline, when=when, cast=CAST, threads=THREADS, start="start")


def ep1():
    s = Story(**meta(1, "New phone, who dis?", "Maya has news. Someone has your scarf.", "Monday, 9:12 PM"))
    s.chat("start", [
        ("maya", "NAR."),
        ("maya", "nar nar nar"),
        ("maya", "ok I have news", {"x": ["p.i-have-news"]}),
        ("maya", "are you sitting down"),
        ("maya", "actually don't sit down. lie down. it's that kind of news"),
    ], "c1", th="maya")
    s.choice("c1", [
        ("omg what. spill ☕", "news", {"tone": "curious", "x": ["p.spill"]}),
        ("lying down. emotionally prepared. go", "news", {"tone": "deadpan"}),
        ("is this a good news or a bad news situation", "news_unsure", {"tone": "cautious"}),
    ], prompt="Reply to Maya", th="maya")
    s.chat("news", [
        ("maya", "I QUIT MY JOB"),
        ("maya", "like today. at 3pm. in a meeting."),
        ("maya", "I said, and I quote, \"I think I'm done here\" and walked out"),
    ], "fine", th="maya")
    s.chat("news_unsure", [
        ("maya", "honestly? unclear"),
        ("maya", "I quit my job. today. in the middle of a meeting."),
    ], "fine", th="maya")
    s.chat("fine", [
        ("maya", "anyway it's whatever", {"x": ["p.its-whatever"]}),
        ("maya", "I'm fine", {"x": ["p.im-fine"]}),
        ("maya", "totally fine"),
    ], "r1", th="maya")
    s.read("r1", "Maya says she's \"totally fine.\" What do you hear?", [
        ("She's relieved. The job was making her miserable.", "possible", "She did walk out on her own terms, so relief is real too."),
        ("She's scared and putting on a brave face.", "likely", "\"It's whatever\" + \"I'm fine\" + \"totally fine\" — three reassurances in a row usually means it's not fine."),
        ("She wants you to tell her she made a mistake.", "unlikely", "Nothing she wrote asks for a verdict."),
    ], "c2", th="maya", zh="连说三次“没事”，往往说明其实有事。")
    s.choice("c2", [
        ("wait. are you actually ok? like, really?", "caring", {"tone": "caring", "set": {"maya_style": "caring"}}),
        ("the AUDACITY. iconic. I'm so proud of you", "hype", {"tone": "hype", "x": ["p.the-audacity"], "set": {"maya_style": "hype"}}),
        ("ok but… do you have a plan? rent? health insurance?", "practical", {"tone": "practical", "set": {"maya_style": "practical"}}),
    ], prompt="What do you say?", th="maya")
    s.chat("caring", [
        ("maya", "…ok no. I'm a little freaked out"),
        ("maya", "like 40% proud, 60% what have I done"),
        ("maya", "thanks for asking tho. for real"),
    ], "pizza", th="maya")
    s.chat("hype", [
        ("maya", "RIGHT??"),
        ("maya", "ok I needed that"),
        ("maya", "ngl I'm also lowkey panicking", {"x": ["p.ngl", "p.lowkey"]}),
        ("maya", "but mostly iconic"),
    ], "pizza", th="maya")
    s.chat("practical", [
        ("maya", "ugh. yes mom"),
        ("maya", "kidding. kind of."),
        ("maya", "I have like 3 months of savings and zero plan. so. that tracks", {"x": ["p.that-tracks"]}),
    ], "pizza", th="maya")
    s.chat("pizza", [
        ("maya", "ok I'm gonna go eat an entire pizza and stare at the ceiling"),
        ("maya", "call you this weekend?"),
    ], "c3", th="maya")
    s.choice("c3", [
        ("always. text me if you spiral 💛", "bye", {"tone": "warm"}),
        ("I'm down. Saturday?", "bye", {"tone": "easy", "x": ["p.im-down"]}),
        ("only if you send pics of the pizza", "bye", {"tone": "playful"}),
    ], prompt="Reply", th="maya")
    s.chat("bye", [("maya", "😂 deal")], "w1", th="maya")
    s.wait("w1", "40 minutes later", 0.66, "eth", th="ethan")
    s.chat("eth", [
        ("ethan", "hey! is this Narak?"),
        ("ethan", "it's Ethan — from the language exchange night at Café Acuarela"),
        ("ethan", "tall, bad Romanian, very strong opinions about cheese"),
        ("ethan", "you left your scarf on the chair 😅"),
    ], "c4", th="ethan")
    s.choice("c4", [
        ("oh no, the green one?? thank you for rescuing it!", "scarf", {"tone": "warm", "set": {"ethan_saved": True}}),
        ("ah yes. Mr. Strong Opinions About Cheese. hi 😄", "scarf", {"tone": "teasing", "set": {"ethan_saved": True, "ethan_vibe": "playful"}}),
        ("Hi Ethan. Thanks for letting me know.", "scarf_polite", {"tone": "reserved", "set": {"ethan_saved": True, "ethan_vibe": "reserved"}}),
    ], prompt="Reply to the unknown number", th="ethan")
    s.chat("scarf", [
        ("ethan", "the green one, yes. it's safe. it's had a long night"),
        ("ethan", "so…"),
        ("ethan", "want me to drop it off, or…"),
        ("ethan", "should I hold it hostage over coffee?", {"x": ["p.hold-hostage"]}),
    ], "end_hostage", th="ethan")
    s.chat("scarf_polite", [
        ("ethan", "of course! it's in safe hands"),
        ("ethan", "honestly I'd rather not hand it over in a sad plastic bag on a street corner"),
        ("ethan", "coffee this week? you get your scarf back, I get to hear the rest of your take on Romanian pastries"),
    ], "end_polite", th="ethan")
    s.end("end_hostage", "Hostage situation", "Your scarf is being held hostage. Maya is eating an entire pizza. Tuesday is going to be interesting.")
    s.end("end_polite", "The polite route", "You kept it friendly and professional. Ethan, apparently, still wants to talk about pastries.")
    return s.pack()


def ep2():
    s = Story(**meta(2, "Hostage negotiations", "Coffee, or not coffee?", "Tuesday, 7:48 AM"))
    s.gate("start", ["ethan_vibe=reserved"], "morning_polite", "morning")
    s.chat("morning", [
        ("ethan", "ok in the cold light of morning I realize \"hostage\" was a strong word for 11pm"),
        ("ethan", "the scarf is fine. it's watching Netflix"),
    ], "c1", th="ethan")
    s.chat("morning_polite", [
        ("ethan", "morning! scarf still safe and sound"),
        ("ethan", "no rush on the coffee thing, by the way"),
    ], "c1", th="ethan")
    s.choice("c1", [
        ("fine. I'll negotiate. Thursday after 5?", "thu", {"tone": "direct", "set": {"coffee": "yes"}}),
        ("you're on. but I'm choosing the café", "pick", {"tone": "teasing", "x": ["p.youre-on"], "set": {"coffee": "yes"}}),
        ("this week's crazy — can I just grab it Friday at the café? quick handoff", "handoff", {"tone": "careful", "set": {"coffee": "handoff"}}),
        ("I'm swamped this week, honestly. {slot}", "later", {"tone": "honest", "x": ["p.swamped"], "slot": {"fn": "decline_soft", "def": "p.rain-check"}, "set": {"coffee": "later"}}),
    ], prompt="What about coffee?", th="ethan")
    s.chat("thu", [
        ("ethan", "Thursday after 5 works"),
        ("ethan", "I'll bring the scarf. and an open mind about pastries"),
    ], "maya", th="ethan")
    s.chat("pick", [("ethan", "a woman who negotiates. respect."), ("ethan", "where are we going?")], "c1b", th="ethan")
    s.choice("c1b", [
        ("Café Acuarela. the scene of the crime", "date", {"tone": "playful"}),
        ("there's a tiny place near Copou Park. best hot chocolate in the city", "date", {"tone": "warm", "set": {"place": "copou"}}),
    ], prompt="Pick a place", th="ethan")
    s.chat("date", [
        ("ethan", "perfect. Thursday 5:30?"),
        ("ethan", "it's a date", {"x": ["p.its-a-date"]}),
        ("ethan", "I mean— it's a plan. a scarf exchange plan"),
    ], "r1", th="ethan")
    s.read("r1", "Ethan wrote \"it's a date\" — then corrected himself. What's going on?", [
        ("He's interested and said a bit more than he meant to.", "likely", "The instant correction is the tell."),
        ("It's just an expression for \"it's settled.\"", "possible", "True — but then why correct it so fast?"),
        ("He regrets asking you.", "unlikely", "He's still confirming the time."),
    ], "maya", th="ethan", zh="“It's a date”既可以是“说定了”，也可以是“这是约会”。他立刻改口，说明他意识到了第二层意思。")
    s.chat("handoff", [
        ("ethan", "totally. no pressure", {"x": ["p.no-pressure"]}),
        ("ethan", "Friday handoff it is. I'll be the guy clutching a green scarf like it owes him money"),
    ], "maya", th="ethan")
    s.chat("later", [
        ("ethan", "no worries at all!", {"x": ["p.no-worries"]}),
        ("ethan", "rain check accepted. the scarf will wait patiently"),
        ("ethan", "…might start charging rent though"),
    ], "maya", th="ethan")
    s.wait("maya", "Later that evening", 9, "m1", th="maya")
    s.chat("m1", [
        ("maya", "update: I ate the pizza"),
        ("maya", "also I applied to 0 jobs and watched 4 hours of a show where people renovate barns"),
        ("maya", "WAIT"),
        ("maya", "you've been weirdly quiet today. something happened. spill", {"x": ["p.spill"]}),
    ], "c2", th="maya")
    s.choice("c2", [
        ("a guy from the language exchange has my scarf. that's it. that's the story", "deflect", {"tone": "low-key", "set": {"told_maya": "some"}}),
        ("ok so. there's a guy. he's holding my scarf hostage. we might get coffee", "tell", {"tone": "open", "set": {"told_maya": "all"}}),
        ("nothing!! tell me about the barns", "dodge", {"tone": "private", "set": {"told_maya": "none"}}),
    ], prompt="What do you tell Maya?", th="maya")
    s.chat("deflect", [
        ("maya", "\"that's it\" she says"),
        ("maya", "nar. NAR."),
        ("maya", "I'm going to need his last name, his star sign and a photo"),
    ], "real", th="maya")
    s.chat("tell", [
        ("maya", "I'M SCREAMING"),
        ("maya", "a SCARF HOSTAGE?? this is a rom-com"),
        ("maya", "ok what's he like"),
    ], "c3", th="maya")
    s.choice("c3", [
        ("tall, funny, terrible at Romanian", "tell2", {"tone": "warm"}),
        ("too early to tell, honestly", "tell2", {"tone": "careful"}),
        ("he's an engineer. so: confident about everything", "tell2", {"tone": "teasing"}),
    ], prompt="Describe him", th="maya")
    s.chat("tell2", [("maya", "noted. filed. I'm invested"), ("maya", "keep me posted or I riot")], "real", th="maya")
    s.chat("dodge", [
        ("maya", "nice try"),
        ("maya", "the barn show is incredible btw. but nice try"),
        ("maya", "I'll get it out of you eventually"),
    ], "real", th="maya")
    s.chat("real", [
        ("maya", "anyway. real talk for a sec"),
        ("maya", "my mom called. she thinks I'm having a breakdown"),
        ("maya", "am I having a breakdown? 😅"),
    ], "c4", th="maya")
    s.choice("c4", [
        ("you're having a pivot. it's different. it just looks the same from the outside", "pivot", {"tone": "reframing"}),
        ("maybe a small one. which is allowed. want to make a list of next steps together?", "pivot_list", {"tone": "practical-kind"}),
        ("your mom's not totally wrong to worry… but you'll figure it out", "honest", {"tone": "honest", "x": ["p.figure-it-out"]}),
    ], prompt="Answer honestly — your way", th="maya")
    s.chat("pivot", [("maya", "\"a pivot.\" ok I'm stealing that"), ("maya", "thank you. seriously")], "endgate", th="maya")
    s.chat("pivot_list", [("maya", "a LIST. you're so you"), ("maya", "yes. tomorrow. thank you")], "endgate", th="maya")
    s.chat("honest", [("maya", "ugh. I know."), ("maya", "it's just weird hearing it"), ("maya", "ok. pivot season. we'll figure it out")], "endgate", th="maya")
    s.gate("endgate", ["coffee=yes"], "end_date", "endgate2")
    s.gate("endgate2", ["coffee=handoff"], "end_handoff", "end_later")
    s.end("end_date", "Thursday, 5:30", "There's a coffee on your calendar and a scarf on its way home. Maya has filed a formal request for updates.")
    s.end("end_handoff", "Quick handoff", "Friday at the café. Short and simple — or so you think.")
    s.end("end_later", "Rain check", "You kept your week for yourself. The scarf waits patiently; Ethan says it's started charging rent.")
    return s.pack()


def ep3():
    s = Story(**meta(3, "haha", "Two letters. A lot of thoughts.", "Thursday, 9:40 PM"))
    s.gate("start", ["coffee=later"], "nomeet", "met")
    s.chat("met", [
        ("ethan", "so… on a scale of 1 to 10"),
        ("ethan", "how weird was it when I knocked over the entire sugar thing"),
    ], "c1", th="ethan")
    s.choice("c1", [
        ("a solid 7. the waiter's face was a 10 though", "m_tease", {"tone": "teasing"}),
        ("honestly? it was kind of cute", "m_flirt", {"tone": "flirty", "set": {"flirted": True}}),
        ("don't worry about it! I had a really nice time", "m_warm", {"tone": "warm"}),
    ], prompt="Reply to Ethan", th="ethan")
    s.chat("m_tease", [("ethan", "a 7 is generous. I'll take it"), ("ethan", "I had a really good time tho")], "invite", th="ethan")
    s.chat("m_flirt", [
        ("ethan", "cute. ok. I'm choosing to only hear that word"),
        ("ethan", "for the record it was a deliberate move. very smooth", {"x": ["p.smooth"]}),
    ], "invite", th="ethan")
    s.chat("m_warm", [("ethan", "glad my sugar crimes didn't scare you off"), ("ethan", "I had a great time too")], "invite", th="ethan")
    s.chat("nomeet", [
        ("ethan", "hey! scarf report: still safe, slightly judgmental"),
        ("ethan", "I know this week was crazy for you, so no pressure on anything"),
    ], "invite", th="ethan")
    s.chat("invite", [
        ("ethan", "random question"),
        ("ethan", "you said you've never been to Brașov??"),
        ("ethan", "there's a Christmas market thing next weekend. a few of us are taking the train up. you should come"),
    ], "c2", th="ethan")
    s.choice("c2", [
        ("omg I'd love that!! I've wanted to go forever. I heard the old town is gorgeous and there's a hike up Tâmpa?? wait who's going? how are you getting there? should I bring anything??", "haha", {"tone": "excited", "set": {"invite": "excited"}}),
        ("sounds fun! let me check my schedule and get back to you?", "maybe", {"tone": "open", "set": {"invite": "maybe"}}),
        ("that's sweet, but a weekend trip feels like a lot this early. coffee again first?", "slow", {"tone": "boundary", "x": ["p.take-it-slow"], "set": {"invite": "slow"}}),
    ], prompt="The Brașov invite", th="ethan")
    s.chat("haha", [("ethan", "haha")], "r1", th="ethan")
    s.read("r1", "You sent a long, excited message. Ethan replied: \"haha\". Thoughts?", [
        ("He's not that interested after all.", "possible", "A short reply can feel cold — but one message is not enough evidence."),
        ("He's busy and replied on the go.", "likely", "\"haha\" often means \"saw it, will answer properly in a bit.\""),
        ("He's laughing at you.", "unlikely", "He invited you five minutes ago."),
    ], "c3", th="ethan", zh="一条简短回复不足以说明对方的态度，先别急着下结论。")
    s.choice("c3", [
        ("put the phone down and wait", "wait1", {"tone": "patient"}),
        ("send: lol sorry, that was a LOT of questions", "selfaware", {"tone": "self-aware"}),
        ("text Maya immediately", "maya_panic", {"tone": "human"}),
    ], prompt="What do you do?", th="ethan", free=False)
    s.wait("wait1", "1 hour later", 1, "answers", th="ethan")
    s.chat("selfaware", [("ethan", "no!! I love the questions")], "answers", th="ethan")
    s.chat("maya_panic", [
        ("me", "he said \"haha\""),
        ("me", "just \"haha\""),
        ("maya", "ok don't panic"),
        ("maya", "men text like they're paying per letter"),
        ("maya", "give it an hour. I'm on standby"),
    ], "wait2", th="maya")
    s.wait("wait2", "1 hour later", 1, "answers", th="ethan")
    s.chat("answers", [
        ("ethan", "sorry!! was on a call with my sister"),
        ("ethan", "ok answers: 4 of us. train friday after work. bring warm socks. that's the whole list"),
        ("ethan", "really glad you want to come"),
    ], "maya2", th="ethan")
    s.chat("maybe", [
        ("ethan", "of course! no pressure", {"x": ["p.no-pressure"]}),
        ("ethan", "just let me know by Wednesday-ish so I can book tickets?"),
    ], "maya2", th="ethan")
    s.chat("slow", [
        ("ethan", "totally fair", {"x": ["p.fair"]}),
        ("ethan", "coffee again first. I'll even try not to destroy the sugar"),
    ], "maya2", th="ethan")
    s.chat("maya2", [
        ("maya", "ok I need a debrief but first MY news"),
        ("maya", "I have an interview. in Denver. thursday"),
        ("maya", "so if I go silent it's because I'm practicing my \"greatest weakness\" answer in the mirror"),
    ], "c4", th="maya")
    s.choice("c4", [
        ("you're gonna crush it. ok, practice round: what's your greatest weakness?", "m_practice", {"tone": "supportive"}),
        ("Denver?? since when do you want to move to Denver?", "m_denver", {"tone": "surprised", "set": {"maya_tension": True}}),
        ("omg GO. call me after, I mean it", "m_call", {"tone": "cheering", "set": {"promised_call": True}}),
    ], prompt="Reply to Maya", th="maya")
    s.chat("m_practice", [("maya", "\"I care too much\" 🙄"), ("maya", "kidding. I'll send you my real answer later")], "endgate", th="maya")
    s.chat("m_denver", [
        ("maya", "since… last week?"),
        ("maya", "it's not a big deal", {"x": ["p.not-a-big-deal"]}),
        ("maya", "anyway gtg"),
    ], "r2", th="maya")
    s.read("r2", "\"It's not a big deal. anyway gtg.\" What might Maya be feeling?", [
        ("It is a big deal, and your surprise stung a little.", "likely", "Short reply, quick exit, right after a question that sounded skeptical."),
        ("She really just had to go.", "possible", "People do have to go sometimes."),
        ("She doesn't care what you think.", "unlikely", "She told you first."),
    ], "endgate", th="maya")
    s.chat("m_call", [("maya", "WILL DO 💛"), ("maya", "ok. mirror time")], "endgate", th="maya")
    s.gate("endgate", ["invite=slow"], "end_slow", "end_weekend")
    s.end("end_weekend", "Weekend plans", "A train to Brașov might be in your future. And a friend in Chicago is about to walk into the most important interview of her year.")
    s.end("end_slow", "Slow and steady", "You said what you wanted — coffee first. Ethan said \"totally fair\" and meant it.")
    return s.pack()


def ep4():
    s = Story(**meta(4, "Read 11:42 PM", "Maya got the job. That's not the whole story.", "Sunday, 11:42 PM"))
    s.chat("start", [
        ("maya", "hey"),
        ("maya", "so I got the job"),
        ("maya", "Denver. January."),
    ], "c1", th="maya")
    s.choice("c1", [
        ("MAYA!!! congratulations!!! 🎉", "m1", {"tone": "excited"}),
        ("wait, seriously?? that's huge. how are you feeling?", "m1", {"tone": "warm"}),
    ], prompt="Reply", th="maya")
    s.gate("m1", ["promised_call"], "m1_call", "m1_plain")
    s.chat("m1_call", [
        ("maya", "thanks"),
        ("maya", "I wanted to tell you thursday. you said call after. I called. twice"),
        ("maya", "but you were busy. in Brașov. which, cool"),
        ("maya", "must be nice", {"x": ["p.must-be-nice"]}),
    ], "r1", th="maya")
    s.chat("m1_plain", [
        ("maya", "thanks"),
        ("maya", "I wanted to tell you thursday. I called. twice"),
        ("maya", "but you were busy. which, cool"),
        ("maya", "must be nice", {"x": ["p.must-be-nice"]}),
    ], "r1", th="maya")
    s.read("r1", "\"must be nice.\" What's underneath that?", [
        ("She feels left out and a bit hurt.", "likely", "Pointed details, flat punctuation, no emoji, almost midnight."),
        ("She's jealous of your new life in general.", "possible", "Big change on her side, fun weekend on yours — it can sting."),
        ("She's joking.", "unlikely", "Maya jokes with emoji and caps. This has neither."),
    ], "c2", th="maya", zh="“Must be nice”常常带着酸意或委屈，不是真心夸你。")
    s.choice("c2", [
        ("I literally texted you good luck before the interview??", "defend", {"tone": "defensive", "set": {"approach": "defend"}}),
        ("you're right. my bad — I should've picked up. I'm really sorry", "apology", {"tone": "apologetic", "x": ["p.my-bad"], "set": {"approach": "apologize"}}),
        ("hey. that sounds like it's about more than two missed calls. can we talk?", "curious", {"tone": "curious", "x": ["p.can-we-talk"], "set": {"approach": "curious"}}),
        ("must be nice to have a job in DENVER, you mean??", "humor", {"tone": "humor", "set": {"approach": "humor"}}),
    ], prompt="This could go a few ways. What feels like you?", th="maya")
    s.chat("defend", [
        ("maya", "\"good luck 🍀\" is not the same as picking up, nar"),
        ("maya", "whatever. it's late"),
    ], "c3", th="maya")
    s.choice("c3", [
        ("ok. that's fair. I'm sorry. I should've picked up", "apology", {"tone": "owning it", "x": ["p.fair"]}),
        ("I hear you. but I need you to tell me when something matters — I'm not a mind reader", "boundary", {"tone": "boundary", "x": ["p.i-hear-you"], "set": {"said_need": True}}),
        ("fine. it's late. talk tomorrow", "space", {"tone": "stepping back"}),
    ], prompt="She's pulling away. Your move.", th="maya")
    s.chat("boundary", [
        ("maya", "…fair", {"x": ["p.fair"]}),
        ("maya", "I'm bad at saying when I need stuff"),
        ("maya", "I need stuff. sometimes."),
    ], "core", th="maya")
    s.chat("apology", [("maya", "…thank you")], "core", th="maya")
    s.chat("curious", [("maya", "ugh. how do you always do that")], "core", th="maya")
    s.chat("humor", [
        ("maya", "😂 I hate you"),
        ("maya", "ok. yes. Denver. I got the job and then I cried in a Target parking lot"),
        ("maya", "but also… you didn't pick up"),
    ], "c5", th="maya")
    s.choice("c5", [
        ("I know. I'm sorry. tell me about the parking lot cry", "core", {"tone": "soft"}),
        ("we were in the mountains with zero signal, I swear. but I'm sorry", "core", {"tone": "explaining"}),
    ], prompt="Reply", th="maya")
    s.chat("core", [
        ("maya", "it's not really the call"),
        ("maya", "you have this whole life there. friends, a maybe-boyfriend, Christmas markets"),
        ("maya", "and I'm about to move to a city where I know literally no one"),
        ("maya", "and I didn't want to say it bc it sounds dumb"),
    ], "c4", th="maya")
    s.choice("c4", [
        ("it doesn't sound dumb at all. I miss you too. a lot", "close", {"tone": "tender", "set": {"maya_close": True}}),
        ("what if I visit you in Denver in the spring? first official visitor", "close", {"tone": "a plan", "set": {"maya_close": True, "promise_visit": True}}),
        ("you know you can call me even when I'm busy, right? like, actually call. I'll pick up", "close", {"tone": "reassuring", "set": {"maya_close": True}}),
        ("I get it. I think I need to sleep on this though — can we talk tomorrow?", "space_kind", {"tone": "pausing", "x": ["p.i-need-space"]}),
    ], prompt="She said the real thing. What do you say?", th="maya")
    s.chat("close", [
        ("maya", "ok I'm crying again but in a good way"),
        ("maya", "thank you for not being weird about this"),
        ("maya", "and FINE. tell me about Brașov. I want every detail"),
    ], "closegate", th="maya")
    s.gate("closegate", ["promise_visit"], "end_visit", "end_close")
    s.chat("space_kind", [
        ("maya", "yeah. ok"),
        ("maya", "thanks for not just going quiet"),
        ("maya", "night nar 💛"),
    ], "end_pause", th="maya")
    s.chat("space", [("maya", "night")], "end_space", th="maya")
    s.end("end_close", "Closer than before", "Some conversations hurt on the way in and help on the way out. This was one of them.")
    s.end("end_visit", "First visitor", "You're going to Denver in the spring. Maya has already made a spreadsheet.", hidden=True)
    s.end("end_pause", "Sleep on it", "Not every talk has to finish tonight. You both said what mattered, and you'll pick it up tomorrow.")
    s.end("end_space", "Read 11:58 PM", "Sometimes it needs a night's sleep. Maya will text again — she always does.")
    return s.pack()


def ep5():
    s = Story(**meta(5, "So… what are we?", "Ethan says the thing.", "Tuesday, 10:05 PM"))
    s.chat("start", [
        ("ethan", "ok I've been thinking"),
        ("ethan", "and maybe this is too much for a text"),
        ("ethan", "but I'm terrible at saying things in person, as proven by the sugar incident"),
        ("ethan", "I really like spending time with you. like, a lot"),
        ("ethan", "I'm here till March, and after that I honestly don't know. which is part of why I'm saying it now"),
    ], "r1", th="ethan")
    s.read("r1", "What is Ethan actually asking?", [
        ("He wants to be exclusive, right now.", "possible", "Maybe — but he didn't ask that directly."),
        ("He's telling you how he feels and the uncertainty, and wants to know where you stand.", "likely", "He names both his feelings and March. That's an honest check-in."),
        ("He's saying goodbye.", "unlikely", "People don't say goodbye with \"I really like spending time with you.\""),
    ], "c1", th="ethan")
    s.choice("c1", [
        ("I really like you too. I'd like to see where this goes", "yes", {"tone": "open-hearted", "set": {"rel": "yes"}}),
        ("I like you too — but March makes me nervous. can we take it slow and see?", "slow", {"tone": "careful", "x": ["p.take-it-slow"], "set": {"rel": "slow"}}),
        ("I like hanging out with you, but I'm not looking for anything serious right now", "friends", {"tone": "clear", "set": {"rel": "friends"}}),
        ("can I think about it? I don't want to give you a half answer", "think", {"tone": "thoughtful", "set": {"rel": "think"}}),
    ], prompt="What do you actually want?", th="ethan")
    s.chat("think", [("ethan", "of course. take your time"), ("ethan", "{slot}. I mean it", {"slot": {"any": ["p.no-pressure", "p.no-worries"], "def": "p.no-pressure"}})], "w1", th="ethan")
    s.wait("w1", "The next morning", 10, "c1b", th="ethan")
    s.choice("c1b", [
        ("ok. I thought about it. I really like you too. let's see where this goes", "yes", {"tone": "open-hearted", "set": {"rel": "yes"}}),
        ("I like you — and I'd like to take it slow", "slow", {"tone": "careful", "x": ["p.take-it-slow"], "set": {"rel": "slow"}}),
        ("I thought about it, and I think I'd rather stay friends", "friends", {"tone": "clear", "set": {"rel": "friends"}}),
    ], prompt="Good morning. Your answer:", th="ethan")
    s.chat("yes", [
        ("ethan", "ok wow. I was fully prepared to throw my phone in the river"),
        ("ethan", "I'd like that a lot"),
        ("ethan", "one more thing, and you can absolutely say no"),
        ("ethan", "I'm video calling my parents for Christmas and my mom keeps asking about \"the teacher\""),
        ("ethan", "would you want to say hi?"),
    ], "c2", th="ethan")
    s.choice("c2", [
        ("haha sure, I'd love to say hi!", "parents_yes", {"tone": "game", "set": {"parents": "yes"}}),
        ("that feels a bit soon for me. I'm not saying no — just not yet", "parents_later", {"tone": "boundary", "x": ["p.not-ready"], "set": {"parents": "later"}}),
        ("\"the teacher\"?? what exactly have you been telling her", "parents_tease", {"tone": "teasing"}),
    ], prompt="Meet his parents (on video)?", th="ethan")
    s.chat("parents_tease", [
        ("ethan", "only good things. mostly about the scarf"),
        ("ethan", "so is that a yes or a \"let me hide from your mother\" 😅"),
    ], "c3", th="ethan")
    s.choice("c3", [
        ("fine. yes. I'll charm your mother", "parents_yes", {"tone": "game", "set": {"parents": "yes"}}),
        ("hiding from your mother. for now", "parents_later", {"tone": "boundary", "set": {"parents": "later"}}),
    ], prompt="Well?", th="ethan")
    s.chat("parents_yes", [("ethan", "she's going to ask you 40 questions about China. I apologize in advance")], "realgate", th="ethan")
    s.chat("parents_later", [
        ("ethan", "totally. that's completely fair"),
        ("ethan", "thanks for telling me instead of just going quiet"),
        ("ethan", "I'll tell my mom \"the teacher\" is busy being mysterious"),
    ], "realgate", th="ethan")
    s.gate("realgate", ["maya_close", "told_maya=all"], "maya_vet", "end_real")
    s.chat("maya_vet", [
        ("maya", "ok I can FEEL that something happened"),
        ("maya", "did he say the thing"),
        ("maya", "I'm making a group chat. I need to vet him. this is non-negotiable"),
    ], "c4", th="maya")
    s.choice("c4", [
        ("absolutely not", "end_group", {"tone": "mortified"}),
        ("…fine. be nice", "end_group", {"tone": "resigned"}),
    ], prompt="Maya wants to make a group chat", th="maya", free=False)
    s.chat("slow", [
        ("ethan", "slow is good. slow is great"),
        ("ethan", "honestly that takes some pressure off me too"),
        ("ethan", "same café next week? I'll bring my own sugar"),
    ], "end_slow", th="ethan")
    s.chat("friends", [
        ("ethan", "ah. ok"),
        ("ethan", "honestly, thank you for being straight with me"),
        ("ethan", "I'd still really like to be friends. if that's not weird"),
    ], "c5", th="ethan")
    s.choice("c5", [
        ("not weird at all. I'd like that", "friends_yes", {"tone": "warm"}),
        ("I'd like that — but I think I need a little space first, if that's ok", "friends_space", {"tone": "boundary", "x": ["p.i-need-space"]}),
    ], prompt="Reply", th="ethan")
    s.chat("friends_yes", [("ethan", "deal. I'll still send you cheese opinions"), ("ethan", "unsolicited. daily")], "end_friends", th="ethan")
    s.chat("friends_space", [("ethan", "of course. take all the time you need"), ("ethan", "the scarf and I will be fine")], "end_space", th="ethan")
    s.end("end_real", "Something real", "It's new, it's a little scary, and March is a question for later. Tonight, it's simple: you both said yes.")
    s.end("end_group", "The group chat", "\"Maya added you and Ethan to 'VETTING COMMITTEE 🔍'.\" Ethan's first message: \"hi Maya. I come in peace. and with references.\"", hidden=True)
    s.end("end_slow", "Taking it slow", "No labels yet, no rush — just another coffee next week. Sometimes slow is exactly the right speed.")
    s.end("end_friends", "Friends who send memes", "You were honest, he was kind about it, and now you get unsolicited cheese opinions every day. Not a bad deal.")
    s.end("end_space", "A little space", "You set a boundary and he respected it. Whatever happens next, it starts from there.")
    return s.pack()


def packs():
    return [ep1(), ep2(), ep3(), ep4(), ep5()]
