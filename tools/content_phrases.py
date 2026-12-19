"""Phrasebook: every expression the stories can teach. id -> entry.
en: plain-English meaning (shown first). zh: optional Chinese aid (collapsed by default).
fn: function, used by expression slots to swap in phrases you haven't mastered yet."""

P = [
 # --- friends & texting ---
 ("p.i-have-news", "ok I have news", "I'm about to tell you something big.", "我有大消息要说", "announce", "casual", "textme", "ok I have news. are you sitting down?"),
 ("p.spill", "spill", "Tell me everything (usually gossip).", "快说，全都告诉我", "ask_details", "casual", "textme", "You went quiet. Something happened. Spill."),
 ("p.lowkey", "lowkey", "A little / secretly / without making a big deal.", "有点儿；暗暗地", "soften", "casual", "textme", "I'm lowkey panicking."),
 ("p.ngl", "ngl", "Not gonna lie — honestly.", "说实话", "soften", "casual", "textme", "ngl that was kind of amazing."),
 ("p.that-tracks", "that tracks", "That makes sense, given what I know.", "这倒说得通", "agree", "casual", "textme", "Three months of savings and zero plan? That tracks."),
 ("p.im-dead", "I'm dead", "That's so funny I can't handle it.", "笑死我了", "react_funny", "casual", "textme", "He tripped over the sugar AGAIN?? I'm dead."),
 ("p.the-audacity", "the audacity", "I can't believe they dared to do that (often admiring or outraged).", "也太敢了吧（夸张的赞叹或愤慨）", "react_shock", "casual", "textme", "You quit in the middle of a meeting? The audacity. Iconic."),
 ("p.its-whatever", "it's whatever", "I'm pretending this doesn't bother me.", "无所谓啦（常常其实有所谓）", "downplay", "casual", "textme", "Anyway, it's whatever."),
 ("p.im-fine", "I'm fine", "Can mean exactly that — or the opposite. Watch the context.", "我没事（可能是反话）", "downplay", "neutral", "textme", "I'm fine. Totally fine."),
 ("p.not-a-big-deal", "it's not a big deal", "Often said when something actually matters.", "没什么大不了（常常其实很在意）", "downplay", "neutral", "textme", "It's not a big deal. Anyway, gotta go."),
 ("p.im-down", "I'm down", "Yes, I'd like to do that.", "我去 / 算我一个", "accept", "casual", "textme", "Brunch Saturday? I'm down."),
 ("p.youre-on", "you're on", "Challenge accepted — let's do it.", "一言为定 / 接受挑战", "accept", "casual", "textme", "Loser buys coffee? You're on."),
 ("p.its-a-date", "it's a date", "It's settled (and sometimes: it's literally a date).", "就这么定了（也可能真的是约会）", "accept", "casual", "textme", "Thursday at 5:30? It's a date."),
 ("p.rain-check", "can I take a rain check?", "Can we do this another time? (a friendly no for now)", "改天行吗？（友好地推迟）", "decline_soft", "casual", "textme", "I'm wiped tonight — can I take a rain check?"),
 ("p.cant-make-it", "I can't make it", "I'm not able to come.", "我去不了", "decline_soft", "neutral", "textme", "Ah, I can't make it this time."),
 ("p.ill-pass", "I think I'll pass this time", "A gentle no, thanks.", "这次就不去了", "decline_soft", "neutral", "textme", "That sounds fun, but I think I'll pass this time."),
 ("p.no-pressure", "no pressure", "You don't have to — only if you want.", "别有压力，随你", "reassure", "casual", "textme", "Come if you want — no pressure."),
 ("p.no-worries", "no worries", "It's fine, don't worry about it.", "没关系", "reassure", "casual", "textme", "No worries at all!"),
 ("p.hold-hostage", "hold (something) hostage", "Playfully keep something until the other person does what you want.", "（开玩笑地）扣着不还", "tease", "playful", "textme", "Should I hold your scarf hostage over coffee?"),
 ("p.smooth", "smooth", "(Teasing) That was a slick move — or it wasn't.", "（调侃）真够“潇洒”的", "tease", "playful", "textme", "Knocking over the sugar? Very smooth."),
 ("p.sorry-late", "sorry, just saw this!", "Apologizing for a late reply, lightly.", "抱歉，刚看到！", "apologize_light", "casual", "textme", "sorry, just saw this! yes I'm in."),
 ("p.my-bad", "my bad", "My mistake, sorry (casual).", "我的错", "apologize_light", "casual", "textme", "My bad — I totally forgot to call."),
 ("p.must-be-nice", "must be nice", "Often passive-aggressive: I'm a bit jealous or hurt.", "（酸溜溜）你可真好啊", "passive_aggressive", "casual", "textme", "A whole weekend in the mountains? Must be nice."),
 ("p.can-we-talk", "can we talk?", "I want to have a real conversation about something.", "我们能聊聊吗？", "open_talk", "neutral", "textme", "Hey. Can we talk?"),
 ("p.i-hear-you", "I hear you", "I understand how you feel (even if I see it differently).", "我明白你的感受", "acknowledge", "neutral", "textme", "I hear you. And I need you to tell me when something matters."),
 ("p.fair", "fair", "That's a fair point; I accept that.", "有道理 / 说得对", "agree", "casual", "textme", "Fair. I'm bad at saying what I need."),
 ("p.that-came-out-wrong", "that came out wrong", "I didn't mean it the way it sounded.", "我不是那个意思", "repair", "neutral", "textme", "Wait, that came out wrong."),
 ("p.i-need-space", "I need a little space", "I need some time alone — it's not an attack.", "我需要一点空间", "boundary", "neutral", "textme", "I think I need a little space first, if that's ok."),
 ("p.not-ready", "I'm not ready for that yet", "Not now — maybe later. A clear, kind boundary.", "我还没准备好", "boundary", "neutral", "textme", "That feels a bit soon. I'm not ready for that yet."),
 ("p.take-it-slow", "can we take it slow?", "Let's not rush this relationship.", "我们慢慢来好吗？", "boundary", "neutral", "textme", "I like you — can we take it slow?"),
 ("p.into-you", "I'm really into you", "I like you (romantically) a lot.", "我真的很喜欢你", "affection", "intimate", "textme", "Ok, I'll just say it: I'm really into you."),
 ("p.figure-it-out", "we'll figure it out", "We'll find a solution together.", "我们会想到办法的", "reassure", "neutral", "textme", "No plan yet? We'll figure it out."),
 ("p.check-in", "just checking in", "I'm asking how you are (no big reason).", "就想问问你怎么样", "care", "neutral", "textme", "Hey, just checking in. How did the interview go?"),
 ("p.text-me-when", "text me when you get home", "I care that you're safe.", "到家了给我发个消息", "care", "casual", "textme", "Have fun! Text me when you get home."),
 ("p.bail", "bail (on someone)", "Cancel plans, often at the last minute.", "临时放鸽子", "cancel", "casual", "textme", "Sorry to bail on you last minute."),
 ("p.ghosting", "ghosting", "Suddenly stopping all contact without explanation.", "突然消失、不再回复", "describe", "casual", "overheard", "That's when I realized he was ghosting me."),
 ("p.hmu", "hmu", "Hit me up — contact me.", "有事找我 / 联系我", "invite", "casual", "overheard", "Free this weekend? hmu."),
 # --- work ---
 ("p.swamped", "I'm swamped", "I have way too much to do.", "忙疯了", "busy", "neutral", "work", "I'm swamped this week — can it wait till Monday?"),
 ("p.on-my-plate", "a lot on my plate", "Many responsibilities right now.", "手上事情很多", "busy", "neutral", "work", "I've got a lot on my plate right now."),
 ("p.circle-back", "let's circle back", "Let's return to this later (sometimes: never).", "回头再说", "postpone", "work", "work", "Great point. Let's circle back on that."),
 ("p.touch-base", "touch base", "Briefly check in with each other.", "碰个头、简单沟通一下", "meet", "work", "work", "Can we touch base tomorrow morning?"),
 ("p.heads-up", "just a heads-up", "A quick early warning.", "提前跟你说一声", "warn", "neutral", "work", "Just a heads-up: the room changed."),
 ("p.got-a-sec", "got a sec?", "Do you have a moment?", "有空吗？", "ask_time", "casual", "work", "Hey, got a sec?"),
 # --- travel ---
 ("p.mind-if", "mind if I…?", "Is it ok if I…? (polite)", "我…可以吗？", "ask_permission", "polite", "travel", "Mind if I take the top bunk?"),
 ("p.mix-up", "there must be a mix-up", "A polite way to say: you made a mistake.", "一定是哪里弄错了", "complain_soft", "polite", "travel", "I have a confirmation — there must be a mix-up."),
 ("p.is-there-any-way", "is there any way you could…?", "A soft but serious request.", "有没有可能……？", "request", "polite", "travel", "Is there any way you could check again?"),
 ("p.rip-off", "that's a rip-off", "That price is unfairly high.", "这是宰人", "complain", "casual", "travel", "Forty euros for that ride? That's a rip-off."),
 ("p.what-do-i-owe", "what do I owe you?", "How much should I pay you?", "我该给你多少钱？", "pay", "neutral", "travel", "Thanks for grabbing my ticket — what do I owe you?"),
 ("p.split", "should we split it?", "Each person pays part of the bill.", "我们平摊吧？", "pay", "casual", "travel", "Should we just split it three ways?"),
 ("p.my-treat", "my treat", "I'll pay for this.", "我请客", "pay", "casual", "travel", "Put your wallet away — my treat."),
 ("p.keep-the-change", "keep the change", "You don't need to give me change back.", "不用找了", "pay", "neutral", "travel", "Here's twenty. Keep the change."),
 ("p.hang-on", "hang on", "Wait a moment.", "等一下", "wait", "casual", "travel", "Hang on — is this the train to Vienna?"),
 ("p.where-headed", "where are you headed?", "Where are you going?", "你要去哪儿？", "small_talk", "casual", "travel", "So where are you headed after this?"),
 ("p.worth-it", "totally worth it", "It was difficult or expensive, but good.", "完全值得", "evaluate", "casual", "travel", "Five hours standing at the opera. Totally worth it."),
 ("p.no-way", "no way", "I can't believe it! (surprise) / absolutely not (refusal)", "不会吧！/ 绝对不行", "react_shock", "casual", "travel", "No way — you're from Ohio too?"),
 ("p.long-story", "long story", "It's complicated; I'll explain later (or never).", "说来话长", "deflect", "casual", "travel", "Why is my hair wet? Long story."),
]


def phrase_pack():
    items = []
    for pid, text, en, zh, fn, reg, world, ex in P:
        items.append({"id": pid, "text": text, "en": en, "zh": zh, "fn": fn, "reg": reg, "world": world, "ex": ex})
    return {"id": "phrases-core", "type": "phrases", "version": 2, "title": "Phrasebook · core", "items": items}
