# Browser tests for Unmute 2.2 (worlds, story mode, Season 2, revisions, Echo situations).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-v22.py [base-url]
import asyncio, json, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.join(os.path.dirname(__file__), '..')
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765') + '/index.html'
results = []
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (' — ' + str(detail)[:150] if detail else ''))

async def step(pg, pick=0, until=None, maxsteps=120):
    for _ in range(maxsteps):
        if until and await until(): return True
        if await pg.locator('.ending').count(): return True
        if await pg.locator('.gl-wrap').count():
            await pg.click('.gl-x'); await pg.wait_for_timeout(200); continue
        if await pg.locator('.read .btn.primary').count():
            await pg.click('.read .btn.primary'); await pg.wait_for_timeout(200); continue
        if await pg.locator('.read .opt').count():
            await pg.locator('.read .opt').first.click(); await pg.wait_for_timeout(200); continue
        if await pg.get_by_role('button', name='Switch to Binge Mode & continue').count():
            await pg.get_by_role('button', name='Switch to Binge Mode & continue').click(); await pg.wait_for_timeout(200); continue
        opts = pg.locator('.composer .choice .opt')
        if await opts.count():
            n = await opts.count(); await opts.nth(min(pick, n - 1)).click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(250); continue
        await pg.wait_for_timeout(250)
    return False

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844})
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE + '#/home'); await pg.wait_for_timeout(900)
        check('version 2.2.0', await pg.evaluate('window.__unmute.version') == '2.2.0')
        office = pg.locator('a.world[href="#/world/office"]')
        check('Office Hours is a playable world on the home page', await office.count() == 1 and 'Office Hours' in await office.inner_text())
        soon = await pg.locator('.w-soon').all_inner_texts()
        check('Maple Street and Between the Lines still say Coming soon', any('Maple Street' in t for t in soon) and any('Between the Lines' in t for t in soon) and not any('Office Hours' in t for t in soon))
        await pg.goto(BASE + '#/settings'); await pg.wait_for_timeout(400)
        await pg.click('input[name=speed][value=instant]'); await pg.wait_for_timeout(200)

        # Office Hours: world page + story mode
        await pg.goto(BASE + '#/world/office'); await pg.wait_for_timeout(600)
        txt = await pg.inner_text('.view')
        check('world page lists Season 1 · Fall Semester with 2 episodes', 'Fall Semester' in txt and await pg.locator('.ep-row').count() == 2, ' '.join(txt.split())[:120])
        check('cast shows only characters you can already meet', 'Linda' in txt and 'Tyler' in txt)
        await pg.goto(BASE + '#/play/office-s1-e1'); await pg.wait_for_timeout(1500)
        check('story mode: no route, budget or energy bar', await pg.locator('.hud').count() == 0 and await pg.locator('.journal').count() == 1)
        check('emails show as email cards with sender and subject', await pg.locator('.mail').count() >= 1 and 'Quick question about Chinese classes' in await pg.locator('.mail').first.inner_text())
        check('emails have their own folded 查看中文', await pg.locator('.mail .tr-btn').count() >= 1 and await pg.locator('.mail .tr:visible').count() == 0)
        check('emails keep underlined phrases', await pg.locator('.mail .gl').count() >= 1)
        ok = await step(pg)
        end = await pg.inner_text('.ending') if await pg.locator('.ending').count() else ''
        check('Office Hours episode 1 reaches an ending', ok and bool(end), ' '.join(end.split())[:120])
        check('ending offers the next Office Hours episode', 'Next: Quick question' in end)
        await pg.get_by_role('link', name='Back').click(); await pg.wait_for_timeout(500)
        check('Back returns to the Office Hours world page', '#/world/office' in pg.url)
        await pg.goto(BASE + '#/play/office-s1-e2'); await pg.wait_for_timeout(1200)
        ok2 = await step(pg, pick=1)
        check('Office Hours episode 2 reaches an ending', ok2 and await pg.locator('.ending').count() == 1)
        team = await pg.locator('.mail-tag').all_inner_texts()
        check('team chat messages are labelled', any('TEAM CHAT' in t.upper() for t in team))

        # Phrasebook: situations
        await pg.goto(BASE + '#/phrasebook'); await pg.wait_for_timeout(600)
        cards = pg.locator('.pb-card:not(.locked)')
        found = False
        for i in range(min(await cards.count(), 25)):
            await cards.nth(i).click(); await pg.wait_for_selector('.gl-card')
            if await pg.locator('.gl-ctx').count():
                found = 'Office Hours' in await pg.inner_text('.gl-ctx'); 
            await pg.click('.gl-x'); await pg.wait_for_timeout(200)
            if found: break
        check('phrase cards say where you met them (situation: world · relation)', found)

        # Text Me: seasons + Season 2 locked until Season 1 is done
        await pg.goto(BASE + '#/textme'); await pg.wait_for_timeout(600)
        heads = await pg.locator('.section-title').all_inner_texts()
        check('Text Me groups episodes by season', any('Season 2' in h and 'Before March' in h for h in heads), heads)
        rows = await pg.locator('.ep-row').all_inner_texts()
        check('Season 2 is locked until Season 1 is finished', len(rows) == 8 and await pg.locator('.ep-row.locked').count() >= 3)

        # Season 2 episode 1 plays; then a content revision reaches the saved run
        await pg.goto(BASE + '#/play/textme-s2-e1'); await pg.wait_for_timeout(1500)
        await step(pg, until=lambda: pg.locator('.composer .choice .opt').count())
        first = await pg.locator('.row-msg.them .bubble').first.inner_text()
        check('Season 2 episode 1 starts in Denver', 'DENVER' in first, first)
        await pg.locator('.composer .choice .opt').first.click(position={'x': 8, 'y': 10}); await pg.wait_for_timeout(600)
        pack = json.load(open(os.path.join(ROOT, 'content', 'textme-s2-e1.json')))
        pack['rev'] = 1
        pack['nodes']['start']['text'] = 'happy new year from DENVER!! 🏔️'
        pack['nodes']['start']['tr'] = '来自丹佛的新年快乐！！🏔️（修订版）'
        await pg.goto(BASE + '#/data'); await pg.wait_for_timeout(600)
        await pg.fill('textarea[placeholder*="content pack"]', json.dumps(pack, ensure_ascii=False))
        await pg.get_by_role('button', name='校验并导入粘贴的内容').click(); await pg.wait_for_timeout(500)
        dlg = await pg.inner_text('.modal') if await pg.locator('.modal').count() else ''
        check('import preview says this is a content revision that keeps saves', '内容修订' in dlg and '存档' in dlg, ' '.join(dlg.split())[:160])
        await pg.get_by_role('button', name='导入', exact=True).click(); await pg.wait_for_timeout(600)
        await pg.goto(BASE + '#/play/textme-s2-e1'); await pg.wait_for_timeout(1500)
        first2 = await pg.locator('.row-msg.them .bubble').first.inner_text()
        check('the saved run continues and shows the revised line', 'DENVER!!' in first2 and await pg.locator('.row-msg.me').count() >= 1, first2)
        await pg.locator('.row-msg.them .tr-btn').first.click(); await pg.wait_for_timeout(200)
        check('…with the revised Chinese', '修订版' in await pg.locator('.row-msg.them .tr').first.inner_text())
        ok3 = await step(pg, pick=2)
        check('Season 2 episode 1 reaches an ending', ok3 and await pg.locator('.ending').count() == 1)

        check('no page errors', not errs, errs[:3])
        await b.close()
    print(f"\n{sum(1 for r in results if r[1])}/{len(results)} passed")

asyncio.run(main())
