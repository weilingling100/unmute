# Browser regression tests for Unmute 2.0 (Playwright + Chromium).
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
        if await pg.locator('.read .btn.primary').count():
            await pg.click('.read .btn.primary'); await pg.wait_for_timeout(250); continue
        if await pg.locator('.read .opt').count():
            await pg.locator('.read .opt').first.click(); await pg.wait_for_timeout(250); continue
        opts = pg.locator('.composer .choice .opt')
        if await opts.count():
            n = await opts.count(); await opts.nth(min(pick, n - 1)).click(); await pg.wait_for_timeout(300); continue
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
        check('version 2.0.0', await pg.evaluate('window.__unmute.version') == '2.0.0')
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

        # Backup round trip: export → clear → restore
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        async with pg.expect_download() as dl: await pg.get_by_role('button', name='导出备份文件').click()
        d = await dl.value; full = OUT + '/v2.json'; await d.save_as(full)
        bk = json.load(open(full))
        check('backup carries game state (runs, finals, overheard)', any(k.startswith('final:') for k in bk.get('gameState', {})) and bk['schemaVersion'] == 2)
        await pg.evaluate("indexedDB.deleteDatabase('unmute')"); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(500)
        check('after wipe, progress is gone', 'endings' not in await pg.inner_text('.ep-list'))
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        await pg.set_input_files('#backup-file', full); await pg.wait_for_selector('.modal')
        await pg.get_by_role('button', name='恢复（覆盖）').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name='覆盖', exact=True).click(); await pg.wait_for_timeout(1200)
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(600)
        check('restore brings back endings and unlocks', 'endings' in await pg.inner_text('.ep-list'))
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
