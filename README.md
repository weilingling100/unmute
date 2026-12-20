# Unmute 2.5 · a story game in American English

Unmute is a story game written in American English. Narak teaches Mandarin in Iași. Her best friend Maya has just quit her job in Chicago, and someone named Ethan is holding her scarf hostage. You play by reading, choosing and sometimes writing your own replies.

The first playable version contains:

| World | What's in it |
| --- | --- |
| Text Me | 10 episodes: Season 1 (5) and Season 2 "Before March" (5), which starts from how Season 1 ended. Binge Mode by default, Real-Time Mode optional. |
| Passport | 10 trips across Europe, the US, Turkey, Japan and Romania, each with three stops, budget and energy, random event cards (Europe, USA and Japan decks) and several endings, at least one hidden. Familiar faces come back only if you met them. |
| Maple Street | 10 episodes (two seasons): a parallel life as a visiting teacher in Denver — neighbors, potlucks, small talk, American everyday life. |
| Between the Lines | 10 episodes (two seasons): a parallel life in a Los Angeles sitcom writers' room. At key lines you choose how you *take* what someone said; the story follows your reading, and what they really meant is revealed only when the episode ends. |
| Office Hours | 10 episodes in story mode: Season 1 "Fall Semester" (8) and Season 2 "Spring Semester" (2) — a new university partnership, program coordination, events and finance. All people and institutions are fictional. |
| Overheard | 30 lines; one new line unlocks per day. Nothing expires and there are no streaks. |
| Phrasebook | 56 expressions with four levels: seen → understood → chosen → used it myself |

What this version does not include: a microphone, recordings, speech recognition, text-to-speech, paid APIs, daily tasks or required review. To write your own replies you use a text box, which works with your device's keyboard dictation.

## Running

The app uses ES modules, so it has to be served from an address. Opening `index.html` directly does not work.

- **Local:** `python3 -m http.server 8000` in this folder, then open `http://localhost:8000`.
- **GitHub Pages (same address as before):** replace the repository's files with this folder and push. Offline caching only works over https.
- **iPhone / iPad:** open the address in Safari → Share → Add to Home Screen.

## Design rules that are enforced in code

- **Difficulty:** Easy, Normal and Challenge all play the full story and earn the same XP (tested). You can switch at any time with the pill at the top of an episode.
- **No single right answer:** a choice changes flags, and the story responds to those flags. Subtext questions mark each answer as "Most likely", "Possible" or "Less likely", each with its reason. There are no affection meters.
- **Writing your own reply:** matching is by keywords only. The app suggests the closest reply option and you confirm it. It never claims to grade meaning.
- **Hidden review:** some lines contain expression slots (`{slot}`). These are filled with a phrase you have met but not yet mastered. Review never appears as a separate task.
- **Pause and exit:** you can pause or exit anywhere. Every line is saved as it appears, and runs resume exactly where you left them.

## Content packs (no code changes needed)

Content lives in `content/*.json` and is listed in `content/manifest.json`. You can also import packs in the app: Settings → Data & content.

| Type | Contents |
| --- | --- |
| `episode` | A story graph. `world` is `textme` or `passport`. Nodes: `msg`, `say`, `scene`, `choice`, `read`, `wait`, `gate`, `event`, `end` |
| `deck` | Event cards for `event` nodes. Each card ends with a `ret` node |
| `phrases` | Phrasebook entries: `text`, `en` (plain-English meaning), `zh` (optional, collapsed by default), `fn` (function used by slots). Story chunks add `lex: true`, `reg`, `tone`, `ex` |
| `world` | A world on the home page: `world` id, `title`, `tagline`, `blurb`, `colors` (two), `order`, `ui` (`chat` · `story` · `journey`) |
| `overheard` | `line`, `ctx`, `q`, `opts`, `answer`, `clues`, `explain`, `zh`, `x` |

The easiest way to write stories is the Python kit in `tools/`. Write a story in `tools/content_*.py`, then run `python3 tools/build_content.py`. The app validates every pack on import: missing nodes, unreachable nodes and broken slots are all reported. To write a new episode with Claude, share `tools/story_kit.py` and one existing episode file as the format reference.

**Tap to Understand.** Any `msg`, `say`, `scene` node or choice option can carry `tr` (the whole line in Chinese) and `gl` (underlined chunks: `[surface as it appears in the line, phrase id, what it means in this line]`). The phrase id must exist in a `phrases` pack. In the kit, Chinese lives in `tools/content_zh_*.py` and chunk entries in `tools/content_gloss.py`; the build fails if a line has no translation or a chunk isn't found in its line.

```json
{"t": "msg", "from": "ethan", "text": "I get to hear the rest of your take on Romanian pastries",
 "tr": "我能听你把对罗马尼亚糕点的看法讲完",
 "gl": [["I get to hear", "g.get-to", "“我能有机会听”——他把见面说成对自己的奖励。"], ["the rest of", "g.the-rest-of", "上次你们聊到一半。"], ["your take on", "g.take-on", "你的看法。"]]}
```

Node examples:

```json
{"t": "msg", "th": "maya", "from": "maya", "text": "ok I have news", "x": ["p.i-have-news"], "next": "n2"}
{"t": "choice", "th": "maya", "prompt": "Reply", "opts": [{"text": "spill", "tone": "curious", "set": {"style": "hype"}, "next": "n3"}, {"text": "go on", "next": "n3"}]}
{"t": "read", "q": "What do you hear?", "opts": [{"text": "…", "fit": "likely", "why": "…"}, {"text": "…", "fit": "possible", "why": "…"}], "next": "n4"}
{"t": "gate", "if": ["coffee=yes", "budget<100"], "then": "a", "else": "b"}
{"t": "end", "title": "Rain check", "text": "…", "hidden": false}
```

### Versions: structure vs. revision

- `version` = the story **structure** (nodes, choices, flags). Change it only when the graph changes; a saved run of that episode then restarts (endings and the Phrasebook are kept).
- `rev` = the content **revision** (typos, translations, notes, examples). Bump it for every fix. Saved runs continue and show the corrected text, because each logged line stores its node id and is re-read from the current pack.
- When two copies of a pack exist, the higher `version` wins, then the higher `rev`; an imported pack beats the built-in copy only if it is at least as new.

### Echo: lines that bring phrases back

Any line or option can carry `alts`: other wordings with the same meaning and the same story effect, each with its own `tr` and `gl`. The engine picks the wording whose phrase is most worth meeting again (looked up in Chinese → met but not mastered → new situation → new), never one outside the speaker's registers (`cast.<id>.reg`), and never the same phrase twice in an episode. With nothing to practise it shows the authored line. Each character also has a relation (`cast.<id>.rel`: friend, boss, student…), which is how the Phrasebook knows the situations you met a phrase in.

In the kit, write lines with their Chinese in one place: `L("English", "中文", ("surface", "chunk-id", "这里的意思"), alts=[L(...)])`. New chunks go in a glossary module (`tools/content_gloss_s2.py`, `tools/content_gloss_office.py`); reuse existing ids whenever possible. `python3 tools/build_content.py` refuses to build if any line lacks Chinese or any chunk isn't found, and prints a report of length, chunks, slang and cross-world recurrence.

## Data

- All progress lives in IndexedDB in your browser. It is an append-only event log plus saved run states (`run:`, `final:`, `game:` keys).
- Export and import backups in Settings → Data & content. Merging keeps every record from both devices and removes duplicates; for game state, the more recently updated copy wins. Restoring replaces the data on this device. A snapshot is saved automatically before every import and after every episode.
- **v1 compatibility:** v1 backups, v1 content packs and v1 learning records still import. Any v1 voice-diary recordings are kept as they are, and you can delete them on the Data page.

## Tests

- `node tests/logic.test.mjs`: content validation, an exhaustive walk of every Text Me choice path, 12,000 random Passport trips, engine rules, XP parity across difficulties, and backup compatibility.
- `python3 tests/browser-regress.py http://localhost:8765 [v1-backup.json]`: plays the game end to end in Chromium (needs Python Playwright).
- `python3 tests/browser-v22.py http://localhost:8765`: worlds, story mode, Office Hours, Season 2, content revisions reaching saved runs, phrase situations.
- `python3 tests/browser-sicily.py http://localhost:8765`: the Sicily in Winter special and its standalone import file.
- `python3 tests/browser-v23.py http://localhost:8765`: the six 2.3 trips (two playthroughs each, money shown in €, $ or lei) and Office Hours Season 1.
- `python3 tests/browser-v25.py http://localhost:8765`: Maple Street and Between the Lines, the take mechanic and its end-of-episode recap.
- `python3 tests/browser-v24.py http://localhost:8765`: the 2.4 stories — Passport trips 9–10 (three playthroughs each, € and ¥), Office Hours Season 2, Text Me Season 2 episodes 4–5.
