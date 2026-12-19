# Browser regression tests for Unmute v1.0.1 (Playwright + Chromium with a fake microphone).
# Usage: serve the project (python3 -m http.server 8765), then: python3 tests/browser-regress.py [base-url]
import asyncio, json, os
from playwright.async_api import async_playwright
import sys
BASE=(sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765') + '/index.html'
OUT='/tmp/unmute-regress'; os.makedirs(OUT, exist_ok=True)
results=[]
def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ')+name+(' — '+detail if detail else ''))
INIT = """
window.__streams=[]; window.__recorders=[];
const g=navigator.mediaDevices&&navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);
if(g) navigator.mediaDevices.getUserMedia=async c=>{const s=await g(c); window.__streams.push(s); return s;};
const MR=window.MediaRecorder; if(MR){ window.MediaRecorder=class extends MR{constructor(...a){super(...a); window.__recorders.push(this);}}; window.MediaRecorder.isTypeSupported=MR.isTypeSupported; }
"""
LIVE = "() => ({tracks: window.__streams.flatMap(s=>s.getTracks()).filter(t=>t.readyState==='live').length, rec: window.__recorders.filter(r=>r.state!=='inactive').length, active: window.__unmute ? window.__unmute.activeCount() : -1})"
async def btn(pg, name, exact=True): await pg.get_by_role('button', name=name, exact=exact).click()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': '/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}), args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        ctx = await b.new_context(viewport={'width':390,'height':844}, permissions=['microphone'])
        await ctx.add_init_script(INIT)
        pg = await ctx.new_page(); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE+'#/home'); await pg.wait_for_timeout(700)
        check('version shows 1.0.1', await pg.evaluate('window.__unmute.version')=='1.0.1')

        # 1. leave page while recording (scene)
        await pg.goto(BASE+'#/play/scene:scene-love-demo'); await pg.wait_for_timeout(500)
        await btn(pg,'开始'); await pg.wait_for_timeout(500)
        await pg.click('.mic-btn'); await pg.wait_for_timeout(1200)
        st = await pg.evaluate(LIVE); check('recording is live before leaving', st['tracks']>0 and st['rec']>0, json.dumps(st))
        await pg.evaluate("location.hash='#/progress'"); await pg.wait_for_timeout(800)
        st = await pg.evaluate(LIVE); check('leaving page stops mic, recorder and trackers', st=={'tracks':0,'rec':0,'active':0}, json.dumps(st))

        # 2. background during reflex
        await pg.goto(BASE+'#/play/reflex:all'); await pg.wait_for_timeout(500)
        await btn(pg,'开始'); await pg.wait_for_timeout(4000)
        st = await pg.evaluate(LIVE); check('reflex recording live', st['rec']>0, json.dumps(st))
        await pg.evaluate("Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'}); document.dispatchEvent(new Event('visibilitychange'))")
        await pg.wait_for_timeout(600)
        st = await pg.evaluate(LIVE); txt = await pg.inner_text('.stage')
        check('background stops recording + timers', st=={'tracks':0,'rec':0,'active':0}, json.dumps(st))
        check('reflex shows paused card with resume', '已暂停' in txt and '继续第 1 题' in txt)
        await pg.evaluate("Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'visible'})")
        await btn(pg,'继续第 1 题'); await pg.wait_for_timeout(4000)
        st = await pg.evaluate(LIVE); check('resume reopens mic and records again', st['rec']>0, json.dumps(st))
        # 3. leave during TTS wait: no recorder should start afterwards
        await pg.goto(BASE+'#/home'); await pg.wait_for_timeout(300)
        await pg.goto(BASE+'#/play/reflex:all'); await pg.wait_for_timeout(500)
        n0 = await pg.evaluate('window.__recorders.length')
        await btn(pg,'开始'); await pg.wait_for_timeout(300)
        await pg.evaluate("location.hash='#/home'"); await pg.wait_for_timeout(6000)
        st = await pg.evaluate(LIVE); n1 = await pg.evaluate('window.__recorders.length')
        check('leaving mid-exercise leaves nothing running', st['rec']==0 and st['tracks']==0, f'recorders created {n1-n0}, {json.dumps(st)}')

        # 4. say-see-say gate
        await pg.goto(BASE+'#/play/sss:i.thanks'); await pg.wait_for_timeout(500)
        check('sss: reference locked before speaking', await pg.get_by_role('button', name='看看地道说法').is_disabled())
        await btn(pg,'说不出来'); await pg.wait_for_timeout(500)
        check('sss: self-rating hidden until re-say or skip', not await pg.locator('.rate-btn').first.is_visible())
        await pg.click('.mic-btn'); await pg.wait_for_timeout(1500); await pg.click('.mic-btn'); await pg.wait_for_timeout(1200)
        check('sss: self-rating appears after speaking', await pg.locator('.rate-btn').first.is_visible())
        await pg.click('.rate-btn.r-good'); await pg.wait_for_timeout(500)
        check('sss: next step offered after rating', await pg.get_by_role('button', name='下一个').is_visible())

        # 5. ear lab gate
        await pg.goto(BASE+'#/play/ear:all'); await pg.wait_for_timeout(500)
        check('ear: reveal hidden before retell', not await pg.get_by_role('button', name='揭晓', exact=True).is_visible())
        await pg.get_by_role('button', name='没听懂，直接揭晓').click(); await pg.wait_for_timeout(300)
        await btn(pg,'揭晓'); await pg.wait_for_timeout(400)
        check('ear: skip retell allowed and shows readings', '可能的解读' in await pg.inner_text('.stage'))
        check('ear: next step hidden before shadowing', not await pg.get_by_role('button', name='下一步：回应').is_visible())
        await pg.click('.mic-btn'); await pg.wait_for_timeout(1500); await pg.click('.mic-btn'); await pg.wait_for_timeout(1200)
        await btn(pg,'下一步：回应'); await pg.wait_for_timeout(400)
        check('ear: rating hidden before responding', not await pg.locator('.rate-btn').first.is_visible())
        await pg.get_by_role('button', name='说不出来，看参考').click(); await pg.wait_for_timeout(300)
        check('ear: "说不出来" reveals references + rating', await pg.locator('.rate-btn').first.is_visible())

        # 6. scene keyword-assist wording, manual confirm
        await pg.goto(BASE+'#/play/scene:scene-travel-eu-demo'); await pg.wait_for_timeout(500)
        await btn(pg,'开始'); await pg.wait_for_timeout(400)
        await pg.click('.mic-btn'); await pg.wait_for_timeout(1200); await pg.click('.mic-btn'); await pg.wait_for_timeout(1500)
        t = await pg.inner_text('.stage')
        check('scene: manual confirmation required', '请确认后继续' in t and '确认并继续' in t)

        # 7. diary recording, then failed import + replace import keep it
        await pg.goto(BASE+'#/play/diary'); await pg.wait_for_timeout(500)
        await pg.click('.mic-btn'); await pg.wait_for_timeout(2500); await pg.click('.mic-btn'); await pg.wait_for_timeout(1500)
        await btn(pg,'保存并完成'); await pg.wait_for_timeout(1500)
        async def rec_count():
            await pg.goto(BASE+'#/explore'); await pg.wait_for_timeout(700)
            return await pg.locator('#diaries .list-item').count()
        before = await rec_count(); check('diary recording saved', before==1, str(before))
        await pg.goto(BASE+'#/data'); await pg.wait_for_timeout(600)
        async with pg.expect_download() as dl: await pg.get_by_role('button', name='导出备份文件').click()
        d = await dl.value; good=''+OUT+'/full.json'; await d.save_as(good)
        full = json.load(open(good))
        check('export includes recording as Base64', len(full['recordings'])==1 and len(full['recordings'][0]['data'])>100)
        ev_before = len(full['events'])
        # corrupt
        badf = dict(full); badf['recordings']=[dict(full['recordings'][0], data='@@corrupt@@')]
        json.dump(badf, open(OUT+'/bad.json','w'))
        await pg.set_input_files('input[type=file][accept="application/json,.json"]:not([multiple])', OUT+'/bad.json')
        await pg.wait_for_selector('.modal'); mt = await pg.inner_text('.modal')
        check('corrupt backup rejected before any write', '无法导入' in mt and 'Base64' in mt, ' '.join(mt.split())[:120])
        await btn(pg,'好')
        # replace with a backup lacking recordings and with fewer events
        norec = dict(full); norec['recordings']=[]; norec['events']=full['events'][:1]
        json.dump(norec, open(OUT+'/norec.json','w'))
        await pg.set_input_files('input[type=file][accept="application/json,.json"]:not([multiple])', OUT+'/norec.json')
        await pg.wait_for_selector('.modal'); mt=await pg.inner_text('.modal')
        check('preview warns recordings are kept', '不会删除' in mt)
        await btn(pg,'恢复（覆盖）'); await pg.wait_for_timeout(300)
        mt=await pg.inner_text('.modal'); check('replace confirmation states counts', '条练习记录会被替换' in mt, ' '.join(mt.split())[:100])
        await btn(pg,'覆盖'); await pg.wait_for_timeout(1200)
        after = await rec_count(); check('replace restore keeps existing recordings', after==1, str(after))
        # merge full back: events come back, no duplicates
        await pg.goto(BASE+'#/data'); await pg.wait_for_timeout(600)
        await pg.set_input_files('input[type=file][accept="application/json,.json"]:not([multiple])', good)
        await pg.wait_for_selector('.modal'); mt=' '.join((await pg.inner_text('.modal')).split())
        check('merge preview counts new vs duplicate', f'新记录 {ev_before-1} 条，重复 1 条' in mt, mt[:160])
        await btn(pg,'合并'); await pg.wait_for_timeout(1200)
        async with pg.expect_download() as dl: await pg.get_by_role('button', name='导出备份文件').click()
        d = await dl.value; p2=''+OUT+'/after.json'; await d.save_as(p2)
        aft=json.load(open(p2)); ids=[e['id'] for e in aft['events']]
        check('after merge every record present exactly once', set(ids)>=set(e['id'] for e in full['events']) and len(ids)==len(set(ids)), f"{len(ids)} events")
        check('after merge recording not duplicated', len(aft['recordings'])==1)
        check('no page errors', not errs, '; '.join(errs)[:200])
        await ctx.close()

        # 8. no microphone: nothing estimated counted as speaking time
        ctx2 = await b.new_context(viewport={'width':390,'height':844})
        await ctx2.add_init_script("navigator.mediaDevices.getUserMedia=()=>Promise.reject(new DOMException('denied','NotAllowedError'))")
        pg2 = await ctx2.new_page()
        await pg2.goto(BASE+'#/play/sss:i.busy'); await pg2.wait_for_timeout(500)
        await pg2.click('.mic-btn'); await pg2.wait_for_timeout(2500); await pg2.click('.mic-btn'); await pg2.wait_for_timeout(800)
        t2 = await pg2.inner_text('.stage')
        check('no mic: says time is not counted as speaking', '不计入实测开口时间' in t2)
        await btn(pg2,'看看地道说法'); await pg2.wait_for_timeout(400)
        await pg2.get_by_role('button', name='跳过，直接自评').click(); await pg2.click('.rate-btn.r-good'); await pg2.wait_for_timeout(600)
        async with pg2.expect_download() as dl: 
            await pg2.goto(BASE+'#/data'); await pg2.wait_for_timeout(600); await pg2.get_by_role('button', name='导出备份文件').click()
        d=await dl.value; p3=''+OUT+'/nomic.json'; await d.save_as(p3)
        e=[x for x in json.load(open(p3))['events'] if x['type']=='attempt'][0]['data']
        check('no mic: speakSec 0, estSec recorded separately', e['speakSec']==0 and e['estSec']>1, json.dumps(e))
        await ctx2.close(); await b.close()
    json.dump(results, open(OUT+'/regress.json','w'), ensure_ascii=False)
asyncio.run(main())
