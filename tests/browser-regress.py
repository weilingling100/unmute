# Browser regression tests for Unmute 2.1 (Playwright + Chromium).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-regress.py [base-url] [v1-backup.json]
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
V1 = sys.argv[2] if len(sys.argv) > 2 else None
OUT = '/tmp/unmute-v2-regress'; os.makedirs(OUT, exist_ok=True)
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:140] if detail else ''))
SPY = """window.__spy={gum:0,sr:0,tts:0};
if(navigator.mediaDevices){navigator.mediaDevices.getUserMedia=()=>{window.__spy.gum++;return Promise.reject(new Error('blocked'))}}
window.SpeechRecognition=window.webkitSpeechRecognition=function(){window.__spy.sr++};
if(window.speechSynthesis){window.speechSynthesis.speak=()=>{window.__spy.tts++}}"""

async def step(pg, pick=0, until=None, maxsteps=80):
    for _ in range(maxsteps):
        if until and await until(): return True
        if await pg.locator('.ending').count(): return True
        if await pg.locator('.gl-wrap').count():
            await pg.click('.gl-x'); await pg.wait_for_timeout(250); continue
        if await pg.locator('.read .btn.primary').count():
            await pg.click('.read .btn.primary'); await pg.wait_for_timeout(250); continue
        if await pg.locator('.read .opt').count():
            await pg.locator('.read .opt').first.click(); await pg.wait_for_timeout(250); continue
        opts = pg.locator('.composer .choice .opt')
        if await opts.count():
            n = await opts.count(); await opts.nth(min(pick, n - 1)).click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(300); continue
        await pg.wait_for_timeout(300)
    return False

async def setting(pg, name, value):
    await pg.goto(BASE + '#/settings'); await pg.wait_for_timeout(400)
    await pg.click(f'input[name={name}][value={value}]'); await pg.wait_for_timeout(250)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': '/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}))
        ctx = await b.new_context(viewport={'width': 390, 'height': 844})
        await ctx.add_init_script(SPY)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(800)
        check('version 2.5.0', await pg.evaluate('window.__unmute.version') == '2.5.0')
        check('home shows worlds, no study-time stats', await pg.locator('.world').count() >= 5 and 'minutes' not in (await pg.inner_text('.view')).lower())
        await setting(pg, 'speed', 'instant')

        # Episode 1, Normal
        await pg.goto(BASE + '#/play/textme-s1-e1'); await pg.wait_for_timeout(800)
        await step(pg, until=lambda: pg.locator('.read').count())
        readtxt = await pg.inner_text('.composer')
        await step(pg, until=lambda: pg.locator('.readings').count())
        rtxt = await pg.inner_text('.readings')
        check('subtext read shows several reasonable answers', all(k in rtxt for k in ['Most likely', 'Possible']), rtxt.replace('\n', ' ')[:100])
        ok = await step(pg)
        check('episode 1 reaches an ending', ok and await pg.locator('.ending').count())
        check('ending offers next episode', 'Next:' in await pg.inner_text('.ending'))

        # Episode 2: exit midway and resume
        await pg.goto(BASE + '#/play/textme-s1-e2'); await pg.wait_for_timeout(800)
        await step(pg, maxsteps=2)
        await pg.click('.chat-head .icon-btn'); await pg.wait_for_timeout(600)
        check('can exit any time; world page shows in progress', 'In progress' in await pg.inner_text('.ep-list'))
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(600)
        check('home continue card points at the open episode', 'Hostage negotiations' in await pg.inner_text('.continue'))
        n_before = await pg.evaluate("(async()=>{return 0})()")
        await pg.click('.continue'); await pg.wait_for_timeout(1000)
        check('resume restores history', await pg.locator('.row-msg').count() >= 3 and 'Picking up' in await pg.inner_text('.chat-scroll'))

        # Challenge mode: own words
        await step(pg, until=lambda: pg.locator('.composer .choice').count())
        await pg.click('.diff-pill'); await pg.wait_for_timeout(300)
        check('difficulty pill cycles to Challenge', (await pg.inner_text('.diff-pill')) == 'Challenge')
        await step(pg, until=lambda: pg.locator('.reply-input').count())
        check('switching difficulty mid-scene updates the reply panel; challenge shows a text box first', await pg.locator('.reply-input').count() == 1)
        await pg.fill('.reply-input', "Sorry, I'm swamped this week. Can I take a rain check?")
        await pg.click('.send'); await pg.wait_for_timeout(300)
        mt = await pg.inner_text('.match')
        check('own reply: keyword match only suggests, you confirm', 'you decide' in mt, mt.replace(chr(10),' ')[:120])
        await pg.locator('.match .opt').first.click(); await pg.wait_for_timeout(400)
        check('own words shown as your bubble', await pg.locator('.own-tag').count() >= 1)
        await pg.click('.diff-pill'); await pg.wait_for_timeout(200)  # Challenge -> Easy
        await step(pg, until=lambda: pg.locator('.opt-tone').count())
        check('easy shows tone labels on options', await pg.locator('.opt-tone').count() > 0)
        ok = await step(pg)
        check('episode 2 finishes after own-words reply', ok)

        # Real-time mode: wait persists across reload, can switch to binge
        await setting(pg, 'mode', 'realtime')
        await pg.goto(BASE + '#/play/textme-s1-e1/fresh'); await pg.wait_for_timeout(800)
        await step(pg, until=lambda: pg.locator('.waiting').count())
        check('real-time mode pauses at a wait', await pg.locator('.waiting').count() == 1, await pg.inner_text('.composer'))
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(300)
        await pg.goto(BASE + '#/play/textme-s1-e1'); await pg.wait_for_timeout(1000)
        check('wait survives leaving and coming back', await pg.locator('.waiting').count() == 1)
        await pg.get_by_role('button', name='Switch to Binge Mode & continue').click(); await pg.wait_for_timeout(600)
        ok = await step(pg)
        check('switching to Binge continues the story', ok)

        # Passport
        await pg.goto(BASE + '#/play/passport-run1/fresh'); await pg.wait_for_timeout(800)
        b0 = await pg.inner_text('.res-row')
        await step(pg, pick=1, until=lambda: pg.locator('.event-card').count())
        check('Passport draws an event card', await pg.locator('.event-card').count() >= 1)
        check('Passport narration and lines have 查看中文 too', await pg.locator('.narr .tr-btn').count() >= 1 and await pg.locator('.line .tr-btn').count() >= 1)
        ok = await step(pg, pick=1)
        b1 = await pg.inner_text('.res-row')
        check('Passport trip ends, budget changes', ok and b0 != b1, b1.replace('\n', ' '))

        # Overheard
        await pg.goto(BASE + '#/overheard'); await pg.wait_for_timeout(500)
        await pg.click('.today'); await pg.wait_for_timeout(500)
        opts = pg.locator('.oh .opt'); n = await opts.count()
        texts = [await opts.nth(i).inner_text() for i in range(n)]
        # click a wrong one first if possible (answer is unknown here: try in order until solved)
        for i in range(n):
            if await pg.locator('.oh-result').count(): break
            await opts.nth(i).click(); await pg.wait_for_timeout(250)
        check('Overheard resolves with explanation', await pg.locator('.oh-result').count() == 1)

        # Phrasebook + Me
        await pg.goto(BASE + '#/phrasebook'); await pg.wait_for_timeout(500)
        head = await pg.inner_text('.page-head h1')
        check('phrasebook collects expressions met in play', int(head.split(' ')[0]) >= 10, head)
        check('locked phrases hint where they can be found', 'Find it in' in await pg.inner_text('.pb-grid'))
        await pg.goto(BASE + '#/me'); await pg.wait_for_timeout(500)
        me_txt = await pg.inner_text('.view')
        check('Me shows level, endings and an own-words count', 'Level' in me_txt and 'endings found' in me_txt and 'same XP' in me_txt)

        # ---------- Tap to Understand ----------
        await pg.goto(BASE + '#/settings'); await pg.wait_for_timeout(400)
        check('language help defaults to Tap for Help', await pg.locator('input[name=assist][value=tap]').is_checked())
        await setting(pg, 'speed', 'relaxed')
        await pg.goto(BASE + '#/play/textme-s1-e1/fresh'); await pg.wait_for_timeout(300)
        await pg.wait_for_selector('.row-msg .gl', timeout=15000)
        check('chunks are underlined, translations hidden by default', await pg.locator('.row-msg .gl').count() >= 1 and await pg.locator('.row-msg .tr:visible').count() == 0)
        nb = await pg.locator('.row-msg.them:not(.typing)').count()
        check('every message has its own folded 查看中文 button', await pg.locator('.row-msg.them:not(.typing) .tr-btn').count() >= nb - 1 and nb >= 1 and '查看中文' in await pg.locator('.row-msg .tr-btn').first.inner_text())
        await pg.locator('.row-msg .tr-btn').first.click(); await pg.wait_for_timeout(200)
        check('查看中文 unfolds the line in Chinese right below it', await pg.locator('.row-msg .tr:visible').count() == 1 and '收起中文' in await pg.locator('.row-msg .tr-btn').first.inner_text(), await pg.locator('.row-msg .tr:visible').first.inner_text() if await pg.locator('.row-msg .tr:visible').count() else '')
        await pg.locator('.row-msg .tr-btn').first.click(); await pg.wait_for_timeout(150)
        check('tapping again folds it', await pg.locator('.row-msg .tr:visible').count() == 0)
        await pg.locator('.row-msg .gl').first.click(); await pg.wait_for_selector('.gl-card')
        card = await pg.inner_text('.gl-card')
        check('phrase card: expression, meaning, another example', 'another way to use it' in card.lower() and await pg.locator('.gl-expr').count() == 1, ' '.join(card.split())[:120])
        check('Chinese stays folded until asked', await pg.locator('.gl-zh:visible').count() == 0)
        n0 = await pg.locator('.row-msg').count()
        await pg.wait_for_timeout(3500)
        check('the story pauses while a card is open', await pg.locator('.row-msg').count() == n0)
        await pg.click('.gl-zh-btn'); await pg.wait_for_timeout(150)
        zh = await pg.inner_text('.gl-zh')
        check('中文解释 shows meaning, this-context note and tone', '中文' in zh and '这里' in zh and '语气' in zh, ' '.join(zh.split())[:120])
        gid = await pg.locator('.row-msg .gl').first.get_attribute('data-gl')
        await pg.click('.gl-save'); await pg.wait_for_timeout(200)
        check('one tap saves to Phrasebook', 'Saved' in await pg.inner_text('.gl-save'))
        await pg.get_by_role('button', name='Back to the story').click(); await pg.wait_for_timeout(300)
        check('looked-up chunk is marked for practice in the story', 'again' in (await pg.locator(f'.gl[data-gl="{gid}"]').first.get_attribute('class')))
        await pg.wait_for_function("document.querySelectorAll('.row-msg').length > %d" % n0, timeout=15000)
        check('closing the card resumes the story', True)
        await step(pg, until=lambda: pg.locator('.composer .choice .opt').count())
        await pg.wait_for_timeout(200)
        og = pg.locator('.composer .choice .opt .gl')
        if await og.count():
            await og.first.click(); await pg.wait_for_selector('.gl-card')
            check('tapping a chunk inside a reply explains it instead of sending it', await pg.locator('.composer .choice').count() == 1)
            await pg.click('.gl-x'); await pg.wait_for_timeout(250)
        no = await pg.locator('.composer .choice .opt').count()
        check('every reply option has its own 查看中文', await pg.locator('.composer .choice .opt .tr-btn').count() == no)
        await pg.locator('.composer .choice .opt .tr-btn').first.click(); await pg.wait_for_timeout(200)
        check('unfolding a reply\'s Chinese does not send it', await pg.locator('.composer .choice').count() == 1 and await pg.locator('.opt .tr:visible').count() == 1)
        await pg.locator('.composer .choice .opt').first.click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(400)
        check('your chosen reply keeps a 查看中文 button', await pg.locator('.row-msg.me .tr-btn').count() >= 1)
        await pg.goto(BASE + '#/phrasebook'); await pg.wait_for_timeout(500)
        await pg.locator('.fchip', has_text='Saved').click(); await pg.wait_for_timeout(150)
        check('saved chunk appears under Saved', await pg.locator('.pb-card:not(.locked)').count() >= 1)
        await pg.locator('.fchip', has_text='Practicing').click(); await pg.wait_for_timeout(150)
        check('looked-up chunk appears under Practicing', await pg.locator('.pb-again').count() >= 1)
        await setting(pg, 'speed', 'instant')
        await setting(pg, 'assist', 'english')
        await pg.goto(BASE + '#/play/textme-s1-e1/fresh'); await pg.wait_for_timeout(1500)
        await pg.locator('.row-msg.them .bubble').first.click(position={'x': 6, 'y': 16}); await pg.wait_for_timeout(200)
        check('English Only: no underlines, no Chinese', await pg.locator('.gl').count() == 0 and await pg.locator('.tr').count() == 0 and await pg.locator('.tr-btn').count() == 0)
        await setting(pg, 'assist', 'full')
        await pg.goto(BASE + '#/play/textme-s1-e1/fresh'); await pg.wait_for_timeout(1500)
        check('Full Support: Chinese under each line and reply', await pg.locator('.row-msg .tr:visible').count() >= 3 and await pg.locator('.opt .tr:visible').count() >= 2)
        await pg.locator('.row-msg .gl').first.click(); await pg.wait_for_selector('.gl-card')
        check('Full Support: card opens with Chinese already shown', await pg.locator('.gl-zh:visible').count() == 1)
        await pg.click('.gl-x'); await pg.wait_for_timeout(250)
        await setting(pg, 'assist', 'tap')
        await pg.goto(BASE + '#/play/textme-s1-e2'); await pg.wait_for_timeout(1200)
        check('older saved runs get help too (lines matched from the packs)', await pg.locator('.row-msg .gl').count() >= 1)

        # Backup round trip: export → clear → restore
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        async with pg.expect_download() as dl: await pg.get_by_role('button', name='导出备份文件').click()
        d = await dl.value; full = OUT + '/v2.json'; await d.save_as(full)
        bk = json.load(open(full))
        check('backup carries game state (runs, finals, overheard)', any(k.startswith('final:') for k in bk.get('gameState', {})) and bk['schemaVersion'] == 2)
        check('backup carries look-ups and saved phrases', any(e['type'] == 'save' for e in bk['events']) and any(e['type'] == 'gloss' for e in bk['events']))
        await pg.evaluate("indexedDB.deleteDatabase('unmute')"); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(500)
        check('after wipe, progress is gone', 'endings' not in await pg.inner_text('.ep-list'))
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        await pg.set_input_files('#backup-file', full); await pg.wait_for_selector('.modal')
        await pg.get_by_role('button', name='恢复（覆盖）').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name='覆盖', exact=True).click(); await pg.wait_for_timeout(1200)
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(600)
        el_txt = await pg.inner_text('.ep-list')
        check('restore brings back endings, unlocks and open runs', ('endings' in el_txt or 'In progress' in el_txt) and el_txt.count('Locked') <= 2, ' '.join(el_txt.split())[:160])
        await pg.goto(BASE + '#/phrasebook'); await pg.wait_for_timeout(500)
        await pg.locator('.fchip', has_text='Saved').click(); await pg.wait_for_timeout(150)
        check('restore brings back saved phrases', await pg.locator('.pb-card:not(.locked)').count() >= 1)
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        await pg.set_input_files('#backup-file', full); await pg.wait_for_selector('.modal')
        mt = ' '.join((await pg.inner_text('.modal')).split())
        check('re-importing the same backup finds only duplicates', '新 0 条' in mt, mt[:120])
        await pg.get_by_role('button', name='取消').click()

        # Legacy v1 backup (with recordings) still imports
        if V1 and os.path.exists(V1):
            await pg.set_input_files('#backup-file', V1); await pg.wait_for_selector('.modal')
            mt = await pg.inner_text('.modal')
            check('v1 backup accepted, legacy recordings explained', '旧版录音' in mt, ' '.join(mt.split())[:100])
            await pg.get_by_role('button', name='合并', exact=True).click(); await pg.wait_for_timeout(1200)
            check('legacy recordings can be deleted from Data page', await pg.get_by_role('button', name='删除旧版录音').count() == 1)
            await pg.get_by_role('button', name='删除旧版录音').click(); await pg.wait_for_timeout(200)
            await pg.get_by_role('button', name='删除', exact=True).click(); await pg.wait_for_timeout(600)
            check('legacy recordings removed', await pg.get_by_role('button', name='删除旧版录音').count() == 0)

        spy = await pg.evaluate('window.__spy')
        check('no microphone, speech recognition or TTS was ever used', spy == {'gum': 0, 'sr': 0, 'tts': 0}, spy)
        check('no page errors', not errs, '; '.join(errs)[:200])
        await b.close()
    json.dump(results, open(OUT + '/regress.json', 'w'), ensure_ascii=False)
    print(f"{sum(r[1] for r in results)}/{len(results)} passed")
asyncio.run(main())
