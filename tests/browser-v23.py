# Browser tests for Unmute 2.3 (six new Passport trips, Office Hours episodes 3–8).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-v23.py [base-url]
import asyncio, sys
from playwright.async_api import async_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:150] if detail else ''))

TRIPS = [('passport-north', 'Copenhagen', '€90'), ('passport-adriatic', 'Split', '€120'), ('passport-atlantic', 'Sintra', '€105'),
         ('passport-nyc', 'Brooklyn', '$175'), ('passport-west', 'Moab', '$350'), ('passport-home', 'Brașov', '185 lei')]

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

        await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(700)
        cards = await pg.locator('.trip-card').all_inner_texts()
        check('Passport lists 10 trips', len(cards) == 10, [c.split('\n')[0] for c in cards])
        for (tid, stop, money), c in zip(TRIPS, cards[2:]):
            check(f'{tid}: card shows its route and starting money ({money})', stop in c and money in c, ' '.join(c.split())[:140])
        home_card = cards[7] if len(cards) > 7 else ''
        check('Home Turf card has no event-card count (no random cards there)', 'event cards' not in home_card)

        for tid, stop, money in TRIPS:
            for pick in (0, 1):
                await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(250)
                await pg.goto(BASE + f'#/play/{tid}/fresh'); await pg.wait_for_timeout(1000)
                if pick == 0:
                    hud = await pg.inner_text('.hud') if await pg.locator('.hud').count() else ''
                    check(f'{tid}: HUD shows route and money', stop in hud and money in hud, ' '.join(hud.split())[:120])
                    btn = pg.locator('.tr-btn').first
                    if await btn.count():
                        await btn.click(); await pg.wait_for_timeout(150)
                        check(f'{tid}: first line has its folded Chinese', await pg.locator('.tr:visible').count() >= 1)
                        await btn.click(); await pg.wait_for_timeout(100)
                ok = await step(pg, pick)
                end = await pg.inner_text('.ending') if await pg.locator('.ending').count() else ''
                check(f'{tid}: playthrough (option {pick + 1}) reaches an ending', ok and bool(end), ' '.join(end.split())[:90])

        # tap a chunk in a new trip
        await pg.goto(BASE + '#/play/passport-nyc/fresh'); await pg.wait_for_timeout(1200)
        for _ in range(6):
            if await pg.locator('.gl').count(): break
            await step(pg, 0, maxsteps=1)
        if await pg.locator('.gl').count():
            await pg.locator('.gl').first.click(); await pg.wait_for_timeout(300)
            check('Tap to Understand opens on a new-trip phrase', await pg.locator('.gl-card').count() == 1)
            if await pg.get_by_role('button', name='中文解释').count():
                await pg.get_by_role('button', name='中文解释').click(); await pg.wait_for_timeout(150)
            check('…with a Chinese explanation', await pg.locator('.gl-card').count() == 1 and any('\u4e00' <= ch <= '\u9fff' for ch in await pg.inner_text('.gl-card')))
            await pg.click('.gl-x')
        else:
            check('Tap to Understand opens on a new-trip phrase', False, 'no underlined chunk found')

        # Office Hours: 8 episodes, unlocked one by one
        await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(600)
        check('Office Hours lists 10 episodes', await pg.locator('.ep-row').count() == 10)
        for n in range(1, 9):
            await pg.goto(BASE + f'#/play/office-s1-e{n}'); await pg.wait_for_timeout(1200)
            ok = await step(pg, pick=(n % 2))
            check(f'office-s1-e{n} reaches an ending', ok and await pg.locator('.ending').count() == 1)
        await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(600)
        check('after playing Season 1, only Spring Semester episode 2 is still locked', await pg.locator('.ep-row.locked').count() == 1)

        check('no page errors', not errs, errs[:3])
        await b.close()
    print(f"\n{sum(1 for r in results if r[1])}/{len(results)} passed")

asyncio.run(main())
