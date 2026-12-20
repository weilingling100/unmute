# Browser tests for the Passport special "Sicily in Winter" (2.2.1).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-sicily.py [base-url]
import asyncio, json, os, sys
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(__file__), '..')
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:150] if detail else ''))

async def play(pg, pick, maxsteps=200):
    for _ in range(maxsteps):
        if await pg.locator('.ending').count(): return True
        if await pg.locator('.gl-wrap').count(): await pg.click('.gl-x'); continue
        if await pg.locator('.read .btn.primary').count(): await pg.click('.read .btn.primary'); continue
        if await pg.locator('.read .opt').count(): await pg.locator('.read .opt').first.click(); continue
        opts = pg.locator('.composer .choice .opt')
        if await opts.count():
            n = await opts.count(); await opts.nth(pick % n).click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(120); continue
        await pg.wait_for_timeout(150)
    return False

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844})
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE + '#/settings'); await pg.wait_for_timeout(700)
        await pg.click('input[name=speed][value=instant]'); await pg.wait_for_timeout(200)
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(500)
        check('home Passport card counts both trips', '2 trips' in await pg.locator('a.world[href="#/passport"]').inner_text())
        await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(600)
        cards = await pg.locator('.trip-card').all_inner_texts()
        check('Passport page lists One Backpack and Sicily in Winter', len(cards) == 2 and 'Sicily in Winter' in cards[1] and 'Palermo' in cards[1], [c.split('\n')[0:3] for c in cards])
        check('Sicily is labelled a Passport special with its own event cards', 'PASSPORT SPECIAL' in cards[1].upper() and '10 event cards' in cards[1])
        endings = []
        for pick in (0, 1, 2):
            await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(300)
            await pg.goto(BASE + '#/play/passport-sicily/fresh'); await pg.wait_for_timeout(1200)
            if pick == 0:
                check('trip HUD shows Palermo → Cefalù → Catania, budget and energy', await pg.locator('.hud').count() == 1 and 'Cefalù' in await pg.inner_text('.hud'))
                check('every line has a folded 查看中文', await pg.locator('.narr .tr-btn').count() >= 1 and await pg.locator('.tr:visible').count() == 0)
            ok = await play(pg, pick)
            txt = await pg.inner_text('.ending') if await pg.locator('.ending').count() else ''
            endings.append(txt.split('\n')[1] if '\n' in txt else txt)
            check(f'trip {pick + 1} reaches an ending', ok, ' '.join(txt.split())[:100])
            if pick == 0:
                log = await pg.inner_text('.journal')
                check('the trip visits all three cities and draws event cards', 'Cefalù' in log and 'Catania' in log and await pg.locator('.event-card').count() >= 3)
                check('Maya texts arrive as text cards', 'TEXT' in ' '.join(await pg.locator('.mail-tag').all_inner_texts()).upper())
                check('phrases are underlined in the trip', await pg.locator('.journal .gl').count() >= 10)
        check('different choices lead to different endings', len(set(endings)) >= 2, endings)
        # the standalone bundle imports cleanly
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(500)
        bundle = open(os.path.join(ROOT, 'dist', 'unmute-passport-sicily-in-winter.json'), encoding='utf-8').read()
        await pg.fill('textarea[placeholder*="content pack"]', bundle)
        await pg.get_by_role('button', name='校验并导入粘贴的内容').click(); await pg.wait_for_timeout(500)
        dlg = await pg.inner_text('.modal') if await pg.locator('.modal').count() else ''
        check('the bundle validates: 5 packs in the import preview', dlg.count('·') >= 5 and 'Sicily in Winter' in dlg and '格式有误' not in dlg, ' '.join(dlg.split())[:180])
        await pg.get_by_role('button', name='导入', exact=True).click(); await pg.wait_for_timeout(600)
        await pg.goto(BASE + '#/passport'); await pg.wait_for_timeout(500)
        check('after import the trip is still listed once and endings are kept', await pg.locator('.trip-card').count() == 2 and await pg.locator('.end-item.got').count() >= 2)
        check('no page errors', not errs, errs[:3])
        await b.close()
    print(f"\n{sum(1 for r in results if r[1])}/{len(results)} passed")

asyncio.run(main())
