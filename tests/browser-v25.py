# Browser tests for Unmute 2.5 (Maple Street, Between the Lines and the take mechanic).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-v23.py [base-url]
import asyncio, sys
from playwright.async_api import async_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:150] if detail else ''))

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
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(600)
        names = await pg.locator('.world .w-name').all_inner_texts()
        check('home shows all five story worlds (plus Overheard) and nothing locked', all(n in names for n in ['Text Me', 'Passport', 'Office Hours', 'Maple Street', 'Between the Lines']) and await pg.locator('.w-soon').count() == 0, names)
        for w, title in (('maple', 'Maple Street'), ('lines', 'Between the Lines')):
            await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(400)
            card = pg.locator(f'a.world[href="#/world/{w}"]')
            check(f'{title} card links to its world and counts 10 episodes', await card.count() == 1 and '0/10 episodes' in await card.inner_text())
            await pg.goto(BASE + f'#/world/{w}'); await pg.wait_for_timeout(600)
            txt = await pg.inner_text('.view')
            check(f'{title} world page: two seasons, 10 episodes, only episode 1 open', await pg.locator('.ep-row').count() == 10 and await pg.locator('.ep-row.locked').count() == 9 and 'Season 2' in txt, ' '.join(txt.split())[:140])

        # Maple Street episode 1
        await pg.goto(BASE + '#/play/maple-e1'); await pg.wait_for_timeout(1500)
        check('Maple Street plays in story mode (no budget bar)', await pg.locator('.hud').count() == 0 and await pg.locator('.journal').count() == 1)
        check('every line has its folded 查看中文', await pg.locator('.tr-btn').count() >= 1 and await pg.locator('.tr:visible').count() == 0)
        ok = await step(pg, 1)
        check('maple-e1 reaches an ending and offers episode 2', ok and 'Next: Paper or plastic' in await pg.inner_text('.ending'))

        # Between the Lines: takes
        await pg.goto(BASE + '#/play/lines-e1'); await pg.wait_for_timeout(1500)
        for _ in range(30):
            if await pg.locator('.choice.take').count(): break
            if await pg.locator('.composer .choice .opt').count():
                await pg.locator('.composer .choice .opt').first.click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(250); continue
            await pg.wait_for_timeout(250)
        check('a take asks "How do you take it?" and quotes the line', await pg.locator('.choice.take').count() == 1 and 'How do you take it?' in await pg.inner_text('.choice.take') and '“' in await pg.inner_text('.choice.take .said'))
        check('takes have no free-writing box', await pg.locator('.choice.take .reply-input').count() == 0 and await pg.get_by_role('button', name='Write my own reply').count() == 0)
        check('each reading has its own folded Chinese', await pg.locator('.choice.take .opt .tr-btn').count() >= 2)
        await pg.locator('.choice.take .opt').nth(1).click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(500)
        check('your reading shows in the story as "You take it as"', await pg.locator('.take-log').count() == 1 and 'YOU TAKE IT AS' in (await pg.inner_text('.take-log')).upper())
        ok = await step(pg, 1)
        end = await pg.inner_text('.ending') if await pg.locator('.ending').count() else ''
        check('lines-e1 reaches an ending', ok and bool(end))
        check('the ending reveals "Between the lines": each take, your reading and what was meant', await pg.locator('.takes .take-item').count() == 3 and ('WHAT THEY MEANT' in end.upper() or 'SPOT ON' in end.upper()), ' '.join(end.split())[:200])
        check('what was meant has its own folded Chinese', await pg.locator('.takes .tr-btn').count() >= 3)
        check('the recap marks at least one reading as spot on', await pg.locator('.take-item.hit').count() >= 1)

        # a few more episodes in each world, by different paths
        for eid in ['maple-e2', 'maple-e5', 'maple-e10', 'lines-e2', 'lines-e6', 'lines-e10']:
            for pick in (0, 2):
                await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(150)
                await pg.goto(BASE + f'#/play/{eid}/fresh'); await pg.wait_for_timeout(1100)
                ok = await step(pg, pick)
                check(f'{eid} (option {pick + 1}) reaches an ending', ok and await pg.locator('.ending').count() == 1)

        # the other worlds are still all there
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(500)
        check('Text Me still lists 10 episodes', await pg.locator('.ep-row').count() == 10)
        await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(500)
        check('Passport still lists 10 trips', await pg.locator('.trip-card').count() == 10)
        await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(500)
        check('Office Hours still lists 10 episodes', await pg.locator('.ep-row').count() == 10)

        check('no page errors', not errs, errs[:3])
        await b.close()
    print(f"\n{sum(1 for r in results if r[1])}/{len(results)} passed")

asyncio.run(main())
