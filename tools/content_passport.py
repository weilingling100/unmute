"""Passport · Run 1 — "One Backpack": Iași → Kraków → Vienna → Ljubljana.
Resources: budget (€), energy (0-5). Random event cards at every stop; no two runs play the same."""
from story_kit import Story

CAST = {
    "jake": {"name": "Jake", "bio": "From Columbus, Ohio. Backpacking Europe on a gap year. Talks a lot. Means well.", "color": "#C9822B"},
    "priya": {"name": "Priya", "bio": "Travel writer from Austin. Always on deadline, always in a café.", "color": "#7A5BA6"},
    "clerk": {"name": "Ticket clerk", "bio": "", "color": "#6B7280"},
    "host": {"name": "Hostel desk", "bio": "", "color": "#6B7280"},
    "local": {"name": "Local", "bio": "", "color": "#6B7280"},
}


def run1():
    s = Story(id="passport-run1", type="episode", world="passport", version=1, order=1, replayable=True,
              title="One Backpack", tagline="Three cities, €320, zero plan.", when="Spring break",
              cast=CAST, start="start", resources={"budget": 320, "energy": 4},
              stops=[{"id": "krakow", "name": "Kraków"}, {"id": "vienna", "name": "Vienna"}, {"id": "ljubljana", "name": "Ljubljana"}])
    s.scene("start", [
        "Friday, 10:40 PM. Iași train station.",
        "You have one backpack, €320, a week off, and absolutely no plan beyond the first ticket.",
        "The night train to Kraków hisses on platform 2.",
    ], "jake1", {"stop": "krakow"})
    s.chat("jake1", [
        ("jake", "Hey! Mind if I take the top bunk?", {"x": ["p.mind-if"]}),
        ("jake", "I'm Jake. Ohio. I talk a lot — sorry in advance."),
    ], "c1")
    s.choice("c1", [
        ("Go for it! I'm Narak.", "jake_friendly", {"tone": "friendly", "set": {"jake": "friend"}}),
        ("Sure. Fair warning: I'm planning to sleep the whole way.", "jake_polite", {"tone": "polite boundary", "set": {"jake": "polite"}}),
        ("Only if you promise not to snore.", "jake_tease", {"tone": "teasing", "set": {"jake": "friend"}}),
    ], prompt="Your new roommate")
    s.chat("jake_friendly", [
        ("jake", "Narak! Cool name. Where are you headed after Kraków?", {"x": ["p.where-headed"]}),
        ("me", "Honestly? No idea yet."),
        ("jake", "No way. Same. We're basically the same person.", {"x": ["p.no-way"]}),
    ], "arrive")
    s.chat("jake_polite", [
        ("jake", "Totally. I'll be quiet as a mouse."),
        ("jake", "…a mouse who has a lot of thoughts about Polish dumplings. But a quiet one."),
    ], "arrive")
    s.chat("jake_tease", [
        ("jake", "I can't promise that. Nobody has ever told me the truth about my snoring."),
        ("jake", "You'll be the first. I trust you."),
    ], "arrive")
    s.scene("arrive", ["Saturday, 7:15 AM. Kraków. The old town smells like coffee and fresh pretzels."], "ev1")
    s.event("ev1", "eu-events", "tour")
    s.chat("tour", [
        ("jake", "Hey! A bunch of us are doing the free walking tour at ten."),
        ("jake", "You down?", {"x": ["p.im-down"]}),
    ], "c2")
    s.choice("c2", [
        ("I'm down! Let's go.", "tour_yes", {"tone": "social", "fx": {"energy": -1, "budget": -10}, "set": {"jake": "friend"}, "note": "−1 energy · €10 tip for the guide"}),
        ("{slot} — I want to wander on my own.", "tour_solo", {"tone": "independent", "slot": {"fn": "decline_soft", "def": "p.ill-pass"}, "fx": {"energy": -1}, "note": "−1 energy"}),
        ("Can I take a rain check? I need a nap first.", "tour_nap", {"tone": "self-care", "x": ["p.rain-check"], "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Walking tour?")
    s.scene("tour_yes", ["The guide is hilarious, Jake asks eleven questions, and you learn that the trumpet call from St. Mary's tower stops mid-note on purpose."], "train")
    s.scene("tour_solo", ["You get lost in Kazimierz, find a bookshop with a cat asleep on the poetry shelf, and don't regret it at all."], "train")
    s.scene("tour_nap", ["You sleep for two glorious hours. Later, Jake sends you a blurry photo of a dragon statue: 'you missed this. it breathes FIRE.'"], "train")
    s.chat("train", [
        ("clerk", "Vienna? There's the 9:20 for 79 euros."),
        ("clerk", "Or the 6:05 tomorrow morning for 49."),
    ], "c3", )
    s.choice("c3", [
        ("The 6:05, please. I can sleep on the train.", "vienna", {"tone": "budget", "fx": {"budget": -49, "energy": -1}, "note": "−€49 · −1 energy"}),
        ("The 9:20, please.", "vienna", {"tone": "comfort", "fx": {"budget": -79}, "note": "−€79"}),
        ("Is there any way you could check for anything cheaper?", "train_ask", {"tone": "negotiating", "x": ["p.is-there-any-way"]}),
    ], prompt="Ticket to Vienna")
    s.chat("train_ask", [
        ("clerk", "…There's a saver fare on the 7:40. 55 euros. Last seat."),
        ("me", "I'll take it. Thank you so much!"),
    ], "vienna_saver")
    s.scene("vienna_saver", ["You got a good deal just by asking nicely. Noted."], "vienna", {"fx": {"budget": -55}})
    s.scene("vienna", ["Vienna. Grand buildings, serious coffee, and every café table taken by someone writing a novel."], "ev2", {"stop": "vienna"})
    s.event("ev2", "eu-events", "priya1")
    s.chat("priya1", [
        ("priya", "Sorry — is this seat taken? Every café in this city is full of people writing novels."),
        ("priya", "I'm one of them, technically. I'm Priya. Travel writer, permanently on deadline."),
    ], "c4")
    s.choice("c4", [
        ("Please, sit! I'm Narak. What are you writing about?", "priya_chat", {"tone": "curious", "set": {"priya": "friend"}}),
        ("Go ahead. I'm just here for the cake, honestly.", "priya_chat", {"tone": "easygoing", "set": {"priya": "friend"}}),
        ("Sure — I'm about to head out anyway.", "priya_short", {"tone": "brief"}),
    ], prompt="A stranger at your table")
    s.chat("priya_chat", [
        ("priya", "Ten ways to do Vienna on a budget. Which is funny, because this cake was eleven euros."),
        ("priya", "Hey — random, but I have an extra standing-room ticket for the opera tonight. Five euros. You in?"),
    ], "c5")
    s.choice("c5", [
        ("No way. Yes! Absolutely.", "opera", {"tone": "spontaneous", "x": ["p.no-way"], "fx": {"budget": -5, "energy": -1}, "set": {"opera": True}, "note": "−€5 · −1 energy"}),
        ("That sounds amazing, but I'm exhausted. {slot}", "no_opera", {"tone": "honest", "slot": {"fn": "decline_soft", "def": "p.rain-check"}, "fx": {"energy": 1}, "note": "+1 energy"}),
    ], prompt="Opera tonight?")
    s.scene("opera", [
        "Three hours standing in the back row of the Vienna State Opera.",
        "Your feet hurt. You almost cry at the end. Priya definitely cries.",
        "\"Totally worth it,\" she says on the way out. You agree.",
    ], "to_lj", {"x": ["p.worth-it"]})
    s.scene("no_opera", ["You sleep like a stone. Priya sends a photo of the chandelier with no caption — just a single crying emoji."], "to_lj")
    s.scene("priya_short", ["You leave her the table and a nod. Somewhere, a novel gets written."], "to_lj")
    s.scene("to_lj", ["Ljubljana. A green river, dragons on the bridges, and the calmest city you've ever seen."], "ev3", {"stop": "ljubljana"})
    s.event("ev3", "eu-events", "dinner_gate")
    s.gate("dinner_gate", ["jake=friend", "priya=friend"], "dinner_both", "dinner_gate2")
    s.gate("dinner_gate2", ["jake=friend"], "dinner_jake", "solo_end")
    s.chat("dinner_both", [
        ("jake", "Okay this is wild. Priya, you know Narak?"),
        ("priya", "Vienna opera crew! Small continent."),
        ("jake", "We're doing dinner by the river. No arguments."),
    ], "bill")
    s.chat("dinner_jake", [
        ("jake", "NARAK. You're in Ljubljana too?? Dinner. By the river. I insist."),
    ], "bill")
    s.chat("bill", [
        ("local", "Here's the bill — 72 euros together."),
        ("jake", "So how do we wanna do this?"),
    ], "c6")
    s.choice("c6", [
        ("Should we just split it?", "bill_split", {"tone": "fair", "x": ["p.split"], "fx": {"budget": -24}, "note": "−€24"}),
        ("Put your wallets away — my treat.", "bill_treat", {"tone": "generous", "x": ["p.my-treat"], "fx": {"budget": -72}, "set": {"treated": True}, "note": "−€72"}),
        ("I only had soup — mind if I just pay for mine?", "bill_mine", {"tone": "practical", "x": ["p.mind-if"], "fx": {"budget": -11}, "note": "−€11"}),
    ], prompt="The bill")
    s.chat("bill_split", [("jake", "Perfect. Easy math. My favorite kind of math.")], "final")
    s.chat("bill_treat", [("jake", "Wait, seriously?? You're a legend."), ("priya", "Next one's on us. That's a promise.")], "final")
    s.chat("bill_mine", [("jake", "Totally fair. I ordered three things, that's on me.")], "final")
    s.scene("solo_end", ["You eat a bowl of soup by the river, alone and perfectly happy, watching the light go gold on the water."], "final")
    s.gate("final", ["opera", "jake=friend", "priya=friend"], "end_crew", "final2")
    s.gate("final2", ["budget<100"], "end_broke", "final3")
    s.gate("final3", ["energy<=1"], "end_tired", "end_smooth")
    s.end("end_crew", "The standing-room crew", "A Jake, a Priya, an opera, and a river dinner. You came with one backpack and you're leaving with a group chat.", hidden=True)
    s.end("end_broke", "Broke but happy", "Your wallet is crying. You are not. Long story — and you'll tell it for years.")
    s.end("end_tired", "Sleep for a week", "You saw everything and slept almost nothing. Your bed back in Iași has never looked better.")
    s.end("end_smooth", "Smooth traveler", "Three cities, zero disasters, money left over. Who are you?")
    return s.pack()


def card(cid, title, nodes_fn):
    s = Story(id=cid, title=title, start="start")
    nodes_fn(s)
    p = s.pack()
    return {"id": cid, "title": title, "start": "start", "nodes": p["nodes"]}


def deck():
    cards = []

    def overbooked(s):
        s.chat("start", [("host", "Hmm… I don't see a booking under that name. And we're full tonight.")], "c")
        s.choice("c", [
            ("I have the confirmation right here — there must be a mix-up.", "a", {"tone": "polite & firm", "x": ["p.mix-up"]}),
            ("Is there any way you could check again? Maybe under my first name?", "a", {"tone": "polite request", "x": ["p.is-there-any-way"]}),
            ("Okay… do you know anywhere nearby with a bed?", "b", {"tone": "flexible", "fx": {"budget": -20}, "note": "−€20 (pricier place)"}),
        ], prompt="Overbooked")
        s.chat("a", [("host", "Oh! Found it — it was under 'Narak Narak'. Sorry about that! Here's your key.")], "end")
        s.scene("b", ["She sends you to a guesthouse two streets over. Nicer, quieter — and twenty euros more."], "end")
        s.ret("end")
    cards.append(card("ev-overbooked", "Overbooked", overbooked))

    def declined(s):
        s.chat("start", [("local", "Sorry, it says declined. Do you have another card?")], "c")
        s.choice("c", [
            ("Hang on — let me try again. Sometimes it does this abroad.", "a", {"tone": "calm", "x": ["p.hang-on"]}),
            ("Can I pay cash instead? Keep the change.", "b", {"tone": "practical", "x": ["p.keep-the-change"], "fx": {"budget": -3}, "note": "−€3 (rounded up)"}),
        ], prompt="Card declined")
        s.scene("a", ["Second try: approved. Your heart rate slowly returns to normal."], "end")
        s.scene("b", ["You hand over a note. The barista smiles for the first time all day."], "end")
        s.ret("end")
    cards.append(card("ev-declined", "Card declined", declined))

    def platform(s):
        s.chat("start", [("local", "This train? No, no — this one goes to Budapest.")], "c")
        s.choice("c", [
            ("Wait, seriously? Which platform do I need?", "a", {"tone": "quick"}),
            ("No way. Okay — I'm running.", "a", {"tone": "dramatic", "x": ["p.no-way"], "fx": {"energy": -1}, "note": "−1 energy"}),
        ], prompt="Wrong platform")
        s.scene("a", ["Platform 7. You make it with forty seconds to spare and a new respect for reading signs."], "end")
        s.ret("end")
    cards.append(card("ev-platform", "Wrong platform", platform))

    def concert(s):
        s.scene("start", ["Turning into a courtyard, you find a string quartet playing to twelve people and a pigeon."], "c")
        s.choice("c", [
            ("Stay till the end and drop a few euros in the case", "a", {"tone": "generous", "fx": {"budget": -5, "energy": 1}, "set": {"quartet": True}, "note": "−€5 · +1 energy"}),
            ("Listen for one song, then keep exploring", "b", {"tone": "curious"}),
        ], prompt="Secret concert", free=False)
        s.chat("a", [("local", "Thank you for staying. Most people walk past. Where are you from?")], "a2")
        s.chat("a2", [("me", "Romania, by way of China. Long story.", {"x": ["p.long-story"]}), ("local", "The best people always have a long story.")], "end")
        s.scene("b", ["The music follows you down the street for a whole block."], "end")
        s.ret("end")
    cards.append(card("ev-concert", "Secret concert", concert))

    def taxi(s):
        s.chat("start", [("local", "Forty euros."), ("me", "Forty? The app said twelve.")], "c")
        s.choice("c", [
            ("That's a rip-off. I'll pay what the meter says.", "a", {"tone": "firm", "x": ["p.rip-off"], "fx": {"budget": -12}, "note": "−€12"}),
            ("I think there's been a mistake — the meter says twelve.", "a", {"tone": "polite & firm", "fx": {"budget": -12}, "note": "−€12"}),
            ("…Fine. Here.", "b", {"tone": "tired", "fx": {"budget": -40}, "note": "−€40"}),
        ], prompt="Taxi trouble")
        s.chat("a", [("local", "…Okay, okay. Twelve.")], "end")
        s.scene("b", ["You pay, and spend the next ten minutes composing the perfect comeback in your head."], "end")
        s.ret("end")
    cards.append(card("ev-taxi", "Taxi trouble", taxi))

    def snore(s):
        s.scene("start", ["2:14 AM. The man in bunk 4 snores like a motorcycle going uphill."], "c")
        s.choice("c", [
            ("Earplugs, pillow over head, accept your fate", "a", {"tone": "stoic", "fx": {"energy": -1}, "note": "−1 energy"}),
            ("Ask the front desk: is there any way I could switch beds?", "b", {"tone": "proactive", "x": ["p.is-there-any-way"]}),
        ], prompt="The snorer", free=False)
        s.scene("a", ["You sleep. Sort of. In twenty-minute pieces."], "end")
        s.chat("b", [("host", "Of course — there's a free bed in room 2. Here's the key. Sorry about him!")], "end")
        s.ret("end")
    cards.append(card("ev-snore", "The snorer", snore))

    def rain(s):
        s.scene("start", ["The sky opens. Not rain — a wall of water. Everyone runs for doorways."], "c")
        s.choice("c", [
            ("Duck into the nearest bookstore and wait it out", "a", {"tone": "cozy", "fx": {"energy": 1, "budget": -8}, "note": "+1 energy · −€8 (you bought a book)"}),
            ("Run for it. It's just water.", "b", {"tone": "bold", "fx": {"energy": -1}, "note": "−1 energy"}),
        ], prompt="Downpour", free=False)
        s.scene("a", ["Forty minutes, one hot chocolate and one secondhand paperback later, the sun is back."], "end")
        s.scene("b", ["You arrive soaked and laughing. When someone asks why your hair is wet: \"Long story.\""], "end", {"x": ["p.long-story"]})
        s.ret("end")
    cards.append(card("ev-rain", "Downpour", rain))

    def phone(s):
        s.chat("start", [("local", "Excuse me — is this your phone? It was on the bench by the museum.")], "c")
        s.choice("c", [
            ("Oh my gosh, thank you! What do I owe you? Let me buy you a coffee.", "a", {"tone": "grateful", "x": ["p.what-do-i-owe"], "fx": {"budget": -4}, "note": "−€4"}),
            ("Thank you so much — you just saved my whole trip.", "b", {"tone": "warm"}),
        ], prompt="Lost and found")
        s.chat("a", [("local", "Nothing! But I'll never say no to coffee.")], "end")
        s.chat("b", [("local", "Happens to everyone. Enjoy the city!")], "end")
        s.ret("end")
    cards.append(card("ev-phone", "Lost and found", phone))

    return {"id": "eu-events", "type": "deck", "version": 1, "title": "Europe · event cards", "world": "passport", "cards": cards}
