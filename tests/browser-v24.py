# Browser tests for Unmute 2.4 (Text Me S2 e4–5, Office Hours S2 e1–2, Passport trips 9–10).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-v23.py [base-url]
import asyncio, sys
from playwright.async_api import async_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:150] if detail else ''))

TRIPS = [('passport-layover', 'Bosphorus', '€175'), ('passport-sakura', 'Kyoto', '¥38000')]

async def step(pg, pick=0, maxsteps=200):
    for _ in range(maxsteps):
        if await pg.locator('.ending').count(): return True
        if await pg.locator('.gl-wrap').count():
            await pg.click('.gl-x'); await pg.wait_for_timeout(150); continue
        if await pg.locator('.read .btn.primary').count():
            await pg.click('.read .btn.primary'); await pg.wait_for_timeout(150); continue
        if await pg.locator('.read .opt').count():
            await pg.locator('.read .opt').first.click(); await pg.wait_for_timeout(150); continue
        if await pg.get_by_role('button', name='Switch to Binge Mode & continue').count():
            await pg.get_by_role('button', name='Switch to Binge Mode & continue').click(); await pg.wait_for_timeout(150); continue
        opts = pg.locator('.composer .choice .opt')
        if await opts.count():
            n = await opts.count(); await opts.nth(min(pick, n - 1)).click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(200); continue
        await pg.wait_for_timeout(200)
    return False

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844})
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(900)
        check('version 2.5.0', await pg.evaluate('window.__unmute.version') == '2.5.0')
        await pg.goto(BASE + '#/settings'); await pg.wait_for_timeout(400)
        await pg.click('input[name=speed][value=instant]'); await pg.wait_for_timeout(200)
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(500)
        home = await pg.inner_text('.view')
        check('home cards count 10 trips', '10 trips' in home, ' '.join(home.split())[:200])

        # Passport 9-10
        await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(700)
        cards = await pg.locator('.trip-card').all_inner_texts()
        check('Passport lists 10 trips, the new ones last', len(cards) == 10 and 'Twenty-Six Hours' in cards[8] and 'Sakura Forecast' in cards[9], [c.split('\n')[0] for c in cards])
        for (tid, stop, money), c in zip(TRIPS, cards[8:]):
            check(f'{tid}: card shows its route and starting money ({money})', stop in c and money in c, ' '.join(c.split())[:140])
        for tid, stop, money in TRIPS:
            for pick in (0, 1, 2):
                await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(250)
                await pg.goto(BASE + f'#/play/{tid}/fresh'); await pg.wait_for_timeout(1000)
                if pick == 0:
                    hud = await pg.inner_text('.hud') if await pg.locator('.hud').count() else ''
                    check(f'{tid}: HUD shows route and money', stop in hud and money in hud, ' '.join(hud.split())[:120])
                ok = await step(pg, pick)
                end = await pg.inner_text('.ending') if await pg.locator('.ending').count() else ''
                check(f'{tid}: playthrough (option {pick + 1}) reaches an ending', ok and bool(end), ' '.join(end.split())[:90])

        # Office Hours Season 2
        await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(600)
        txt = await pg.inner_text('.view')
        check('Office Hours shows Season 2 · Spring Semester, locked until Season 1 is done', 'Spring Semester' in txt and await pg.locator('.ep-row.locked').count() >= 2)
        for n in (1, 2):
            for pick in (0, 1):
                await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(200)
                await pg.goto(BASE + f'#/play/office-s2-e{n}/fresh'); await pg.wait_for_timeout(1200)
                if n == 1 and pick == 0:
                    check('Season 2 opens with team chat and email cards', await pg.locator('.mail').count() >= 1)
                    check('every line has its own folded 查看中文', await pg.locator('.tr-btn').count() >= 1 and await pg.locator('.tr:visible').count() == 0)
                ok = await step(pg, pick)
                check(f'office-s2-e{n} (option {pick + 1}) reaches an ending', ok and await pg.locator('.ending').count() == 1)

        # Text Me Season 2 finale
        for n in (4, 5):
            await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(200)
            await pg.goto(BASE + f'#/play/textme-s2-e{n}/fresh'); await pg.wait_for_timeout(1500)
            first = await pg.locator('.row-msg.them .bubble').first.inner_text() if await pg.locator('.row-msg.them .bubble').count() else ''
            if n == 4: check('Season 2 episode 4 opens with Ethan\'s cultural emergency', 'cultural emergency' in first, first)
            ok = await step(pg, 1)
            check(f'textme-s2-e{n} reaches an ending', ok and await pg.locator('.ending').count() == 1)
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(600)
        rows = await pg.locator('.ep-row').all_inner_texts()
        check('Text Me lists 10 episodes', len(rows) == 10, len(rows))

        # a new chunk opens with Chinese
        await pg.goto(BASE + '#/play/passport-sakura/fresh'); await pg.wait_for_timeout(1200)
        for _ in range(8):
            if await pg.locator('.gl').count(): break
            await step(pg, 0, maxsteps=1)
        if await pg.locator('.gl').count():
            await pg.locator('.gl').first.click(); await pg.wait_for_timeout(300)
            if await pg.get_by_role('button', name='中文解释').count():
                await pg.get_by_role('button', name='中文解释').click(); await pg.wait_for_timeout(150)
            check('Tap to Understand works in the new trip, with Chinese', await pg.locator('.gl-card').count() == 1 and any('\u4e00' <= ch <= '\u9fff' for ch in await pg.inner_text('.gl-card')))
            await pg.click('.gl-x')
        else:
            check('Tap to Understand works in the new trip, with Chinese', False, 'no chunk found')

        check('no page errors', not errs, errs[:3])
        await b.close()
    print(f"\n{sum(1 for r in results if r[1])}/{len(results)} passed")

asyncio.run(main())
