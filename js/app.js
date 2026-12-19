// Unmute · app shell, routing, session building, pages
import { h, $, mount, icon, toast, modal, fmtDate, DOMAINS } from './ui.js';
import { db, requestPersistence, storageEstimate, memoryOnly } from './db.js';
import * as data from './data.js';
import { stats, pickItems, stuckStatus, SCHEDULER_NAME } from './store.js';
import { stopAll, activeCount } from './lifecycle.js';

export const APP_VERSION = '1.0.1';
window.__unmute = { version: APP_VERSION, activeCount };
import { loadPacks, itemsOf, scenes, scene, parsePacks, describePack, saveUserPacks, removeUserPack, byType } from './content.js';
import { downloadBackup, buildBackup, previewImport, applyImport, saveSnapshot, listSnapshots, restoreSnapshot } from './backup.js';
import { tts, recognizer } from './speech.js';
import { mic } from './speak.js';
import { micState } from './audio.js';
import { runReflex } from './engines/reflex.js';
import { runSSS } from './engines/sss.js';
import { runScene } from './engines/scene.js';
import { runEar } from './engines/ear.js';
import { runDiary, diaryList } from './engines/diary.js';
import { runStuck, claudePrompt } from './engines/stuck.js';

const view = () => $('#view');
const MODES = {
  low: { name: '低精力', time: '3–5 分钟', desc: '几道 3 秒反应 + 30 秒声音日记' },
  daily: { name: '日常', time: '10–15 分钟', desc: '反应热身、一段剧情或语气练习、卡壳复习、声音日记' },
  deep: { name: '沉浸', time: '30–45 分钟', desc: '完整剧情、Ear Lab、语气换装、卡壳复习' },
  free: { name: '自由探索', time: '不限', desc: '随意挑剧季、场景和练习，不影响任何安排' },
};

// ---------- boot ----------
async function boot() {
  await loadPacks();
  requestPersistence();
  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    navigator.serviceWorker.register('sw.js').catch(() => {});
  }
  window.addEventListener('hashchange', route);
  document.addEventListener('click', e => { const a = e.target.closest('[data-go]'); if (a) { e.preventDefault(); location.hash = a.dataset.go; } });
  route();
}

function setTab(name) {
  document.querySelectorAll('.tabbar a').forEach(a => a.classList.toggle('on', a.dataset.tab === name));
}

async function route() {
  stopAll('leave');
  const [path, arg] = (location.hash.replace(/^#\/?/, '') || 'home').split('/');
  document.body.classList.toggle('in-session', path === 'session' || path === 'play');
  window.scrollTo(0, 0);
  const pages = { home, session, explore, play, stuck, progress, settings, data: dataPage };
  setTab({ session: 'home', play: 'explore', data: 'settings' }[path] || path);
  try { await (pages[path] || home)(arg); }
  catch (e) { console.error(e); mount(view(), h('div', { class: 'card' }, h('h2', {}, '出了点问题'), h('p', { class: 'muted' }, String(e.message || e)), h('button', { class: 'btn primary', 'data-go': '#/home' }, '回到首页'))); }
}

// ---------- session building ----------
async function dueStuck(n) {
  const states = await data.itemStates();
  const list = (await data.entities('stuck')).filter(e => stuckStatus(e, states) === 'active');
  const now = Date.now();
  const ids = pickItems(list.map(e => 'stuck:' + e.id), states, n, now)
    .filter(id => { const s = states[id]; return !s || s.due <= now; });
  return ids.map(id => list.find(e => 'stuck:' + e.id === id)).filter(Boolean);
}
async function pick(type, n) {
  const states = await data.itemStates();
  const all = itemsOf(type);
  const ids = pickItems(all.map(i => i.id), states, n);
  return ids.map(id => all.find(i => i.id === id));
}
async function nextScene() {
  const list = scenes();
  if (!list.length) return null;
  const progs = await Promise.all(list.map(s => data.sceneProgress(s.id)));
  let best = 0;
  list.forEach((s, i) => { const c = (progs[i] && progs[i].completions) || 0, b = (progs[best] && progs[best].completions) || 0; if (c < b) best = i; });
  return list[best];
}

async function buildSession(mode) {
  const settings = await data.getSettings();
  const steps = [];
  const add = (label, fn) => steps.push({ label, fn });
  const day = Math.floor(Date.now() / 86400000);
  if (mode === 'low') {
    const r = await pick('reflex', 6); if (r.length) add('3 秒反应', (el, done) => runReflex(el, { items: r, settings, onDone: done }));
    add('声音日记', (el, done) => runDiary(el, { target: 30, onDone: done }));
  } else if (mode === 'daily') {
    const r = await pick('reflex', 5); if (r.length) add('3 秒反应', (el, done) => runReflex(el, { items: r, settings, onDone: done }));
    const sc = await nextScene();
    if (sc && day % 2 === 0) add('剧情', (el, done) => runScene(el, { pack: sc, settings, onDone: done }));
    else {
      const s = await pick('intent', 1); if (s.length) add('说—看—再说', (el, done) => runSSS(el, { items: s, settings, onDone: done }));
      const e = await pick('ear', 1); if (e.length) add('Ear Lab', (el, done) => runEar(el, { items: e, settings, onDone: done }));
    }
    const st = await dueStuck(2); if (st.length) add('卡壳复习', (el, done) => runStuck(el, { entries: st, settings, onDone: done }));
    add('声音日记', (el, done) => runDiary(el, { target: 60, onDone: done }));
  } else if (mode === 'deep') {
    const r = await pick('reflex', 8); if (r.length) add('3 秒反应', (el, done) => runReflex(el, { items: r, settings, onDone: done }));
    const sc = await nextScene(); if (sc) add('剧情', (el, done) => runScene(el, { pack: sc, settings, onDone: done }));
    const e = await pick('ear', 3); if (e.length) add('Ear Lab', (el, done) => runEar(el, { items: e, settings, onDone: done }));
    const s = await pick('intent', 2); if (s.length) add('说—看—再说', (el, done) => runSSS(el, { items: s, settings, onDone: done }));
    const st = await dueStuck(4); if (st.length) add('卡壳复习', (el, done) => runStuck(el, { entries: st, settings, onDone: done }));
    add('声音日记', (el, done) => runDiary(el, { target: 90, onDone: done }));
  }
  return steps;
}

function runSteps(steps, { title, onFinish }) {
  let k = 0;
  const t0 = Date.now();
  const bar = h('div', { class: 'session-bar' });
  const stage = h('div', { class: 'stage' });
  mount(view(), bar, stage);
  const renderBar = () => mount(bar,
    h('button', { class: 'icon-btn', 'aria-label': '退出', onclick: async () => {
      const v = await modal({ title: '先到这里？', body: '已经完成的练习都已保存，随时可以回来。', buttons: [{ label: '继续练习', value: false }, { label: '结束', value: true, primary: true }] });
      if (v) finish(true);
    } }, icon('close')),
    h('div', { class: 'dots' }, steps.map((s, i) => h('span', { class: 'dot' + (i < k ? ' done' : i === k ? ' now' : '') }, s.label))),
    h('span', { class: 'muted sm' }, title));
  const go = () => {
    if (k >= steps.length) return finish(false);
    renderBar();
    window.scrollTo(0, 0);
    steps[k].fn(stage, () => { k++; stopAll('switch'); go(); });
  };
  const finish = async early => {
    stopAll('leave');
    const minutes = Math.max(1, Math.round((Date.now() - t0) / 60000));
    await data.log('session', null, { title, minutes, steps: k, early });
    await saveSnapshot('练习后自动快照');
    onFinish ? onFinish({ minutes, early, steps: k }) : (location.hash = '#/home');
  };
  go();
}

async function session(mode) {
  if (mode === 'free') { location.hash = '#/explore'; return; }
  const m = MODES[mode] || MODES.daily;
  const steps = await buildSession(mode);
  runSteps(steps, { title: m.name, onFinish: ({ minutes, early }) => {
    mount(view(), h('div', { class: 'card center done-card' },
      h('div', { class: 'eyebrow' }, early ? '今天先到这里' : '完成'),
      h('h2', {}, `${minutes} 分钟，开口了`),
      h('p', { class: 'muted' }, early ? '已经完成的部分都保存好了。下次打开会从轻松的内容开始。' : '今天的练习都保存好了。'),
      h('div', { class: 'row gap center' },
        mode === 'low' ? h('button', { class: 'btn ghost', 'data-go': '#/session/low' }, '再来一点') : null,
        h('button', { class: 'btn primary', 'data-go': '#/home' }, '回到首页'))));
  } });
}

// ---------- pages ----------
async function home() {
  const evs = await data.events();
  const st = stats(evs);
  const last = evs.length ? evs[evs.length - 1].ts : 0;
  const away = last && Date.now() - last > 3 * 86400000;
  const lastBackup = await db.getKV('lastBackup', 0);
  const needBackup = evs.length > 10 && Date.now() - lastBackup > 7 * 86400000;
  const hour = new Date().getHours();
  const hello = away ? 'Welcome back' : hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';
  mount(view(),
    h('header', { class: 'hero' },
      h('div', { class: 'eyebrow' }, 'Unmute'),
      h('h1', {}, hello + (away ? '' : ', Nana')),
      h('p', { class: 'muted' }, away ? '好久不见。今天从轻松的开始就好。' : '今天有多少时间？')),
    h('div', { class: 'modes' }, Object.entries(MODES).map(([k, m]) => h('a', { class: 'mode m-' + k, href: '#/session/' + k },
      h('div', { class: 'mode-time' }, m.time), h('div', { class: 'mode-name' }, m.name), h('div', { class: 'mode-desc' }, m.desc)))),
    h('div', { class: 'stat-line' },
      h('div', {}, h('b', {}, st.monthMin), h('span', {}, '本月实测开口（分钟）')),
      h('div', {}, h('b', {}, st.speakMin), h('span', {}, '累计实测开口（分钟）')),
      h('div', {}, h('b', {}, st.activeDays), h('span', {}, '练习过的天数'))),
    h('button', { class: 'quick-stuck', onclick: quickStuck }, h('span', {}, '＋'), '我刚才有句话说不出来'),
    memoryOnly ? h('div', { class: 'note warn' }, '当前是预览环境，浏览器不允许长期保存数据，关闭页面后记录会消失。正式使用请部署到自己的网址（见 README）。') : null,
    needBackup ? h('div', { class: 'note' }, '已经一周多没有导出备份了。', h('a', { href: '#/data' }, '去备份')) : null);
}

async function quickStuck() {
  const t = h('textarea', { class: 'input', rows: 2, placeholder: '用中文或半中半英写下你想说的话' });
  const n = h('input', { class: 'input', placeholder: '情境（可选）：对谁、在哪' });
  const v = await modal({ title: '记下这句说不出来的话', body: h('div', { class: 'stack' }, t, n), buttons: [{ label: '取消', value: false }, { label: '记下', value: true, primary: true }] });
  if (v && t.value.trim()) { await data.addStuck({ text: t.value.trim(), note: n.value.trim() }); toast('已收进卡壳日志'); }
}

async function explore() {
  const states = await data.itemStates();
  const sc = scenes();
  const progs = await Promise.all(sc.map(s => data.sceneProgress(s.id)));
  const reflex = itemsOf('reflex');
  const domains = [...new Set(reflex.map(r => r.domain))];
  const intents = itemsOf('intent');
  mount(view(),
    h('header', { class: 'page-head' }, h('h1', {}, '自由探索'), h('p', { class: 'muted' }, '想练什么就练什么。这里的练习也会计入进度。')),
    h('section', {}, h('h2', { class: 'section-title' }, '剧情'),
      h('div', { class: 'grid' }, sc.map((s, i) => h('a', { class: 'tile scene-tile d-' + s.domain, href: '#/play/scene:' + s.id },
        h('div', { class: 'eyebrow' }, s.season), h('div', { class: 'tile-title' }, s.title),
        h('div', { class: 'muted sm' }, (progs[i] && progs[i].completions) ? `已体验 ${progs[i].completions} 次` : '还没开始'))))),
    h('section', {}, h('h2', { class: 'section-title' }, '3 秒反应'),
      h('div', { class: 'chips' }, h('a', { class: 'chip', href: '#/play/reflex:all' }, '全部'), domains.map(d => h('a', { class: 'chip', href: '#/play/reflex:' + d }, DOMAINS[d] || d)))),
    h('section', {}, h('h2', { class: 'section-title' }, '说—看—再说'),
      h('div', { class: 'list' }, intents.map(it => h('a', { class: 'list-item', href: '#/play/sss:' + it.id },
        h('div', {}, h('b', {}, it.intent_zh), h('div', { class: 'muted sm' }, it.versions.map(v => v.to).join(' · '))),
        states[it.id] ? h('span', { class: 'tag' }, `练过 ${states[it.id].reps} 次`) : null)))),
    h('section', {}, h('h2', { class: 'section-title' }, 'Ear Lab'),
      h('div', { class: 'row gap wrap' }, h('a', { class: 'btn ghost', href: '#/play/ear:5' }, '听 5 句'), h('a', { class: 'btn ghost', href: '#/play/ear:all' }, '全部听一遍'))),
    h('section', {}, h('h2', { class: 'section-title' }, '声音日记'),
      h('a', { class: 'btn ghost', href: '#/play/diary' }, '录一段'), h('div', { id: 'diaries' })));
  diaryList($('#diaries'));
}

async function play(arg = '') {
  const [kind, id] = arg.split(':');
  const settings = await data.getSettings();
  const back = () => { location.hash = '#/explore'; };
  let steps = [];
  if (kind === 'scene') { const p = scene(id); if (p) steps = [{ label: '剧情', fn: (el, d) => runScene(el, { pack: p, settings, onDone: d }) }]; }
  if (kind === 'reflex') {
    const all = itemsOf('reflex').filter(r => id === 'all' || r.domain === id);
    const st = await data.itemStates();
    const ids = pickItems(all.map(r => r.id), st, 8);
    const items = ids.map(x => all.find(r => r.id === x));
    steps = [{ label: '3 秒反应', fn: (el, d) => runReflex(el, { items, settings, onDone: d }) }];
  }
  if (kind === 'sss') { const it = itemsOf('intent').find(x => x.id === id); if (it) steps = [{ label: '说—看—再说', fn: (el, d) => runSSS(el, { items: [it], settings, onDone: d }) }]; }
  if (kind === 'ear') { const items = id === 'all' ? itemsOf('ear') : await pick('ear', Number(id) || 5); steps = [{ label: 'Ear Lab', fn: (el, d) => runEar(el, { items, settings, onDone: d }) }]; }
  if (kind === 'diary') steps = [{ label: '声音日记', fn: (el, d) => runDiary(el, { target: 60, onDone: d }) }];
  if (kind === 'stuck') { const entries = await dueStuck(10); steps = [{ label: '卡壳复习', fn: (el, d) => runStuck(el, { entries, settings, onDone: d }) }]; }
  if (!steps.length) return back();
  runSteps(steps, { title: '自由探索', onFinish: () => { location.hash = kind === 'stuck' ? '#/stuck' : '#/explore'; } });
}

async function stuck() {
  const states = await data.itemStates();
  const list = (await data.entities('stuck')).sort((a, b) => b.createdAt - a.createdAt);
  const active = list.filter(e => stuckStatus(e, states) === 'active');
  const grad = list.filter(e => stuckStatus(e, states) === 'graduated');
  const due = await dueStuck(99);
  const row = e => h('div', { class: 'list-item' },
    h('div', { class: 'grow' }, h('b', {}, e.text),
      h('div', { class: 'muted sm' }, [DOMAINS[e.domain] || e.domain, e.answer ? '有参考说法' : '待补充参考', states['stuck:' + e.id] ? `复习 ${states['stuck:' + e.id].reps} 次` : '未复习'].filter(Boolean).join(' · '))),
    h('button', { class: 'icon-btn', 'aria-label': '复制提问', onclick: async () => { try { await navigator.clipboard.writeText(claudePrompt(e)); toast('已复制提问，可以粘贴给 Claude'); } catch (_) { toast('复制失败'); } } }, icon('copy')),
    h('button', { class: 'icon-btn', 'aria-label': '删除', onclick: async () => { if (await modal({ title: '删除这条记录？', body: e.text, buttons: [{ label: '取消', value: false }, { label: '删除', value: true, danger: true }] })) { await data.deleteEntity(e.id); stuck(); } } }, icon('trash')));
  mount(view(),
    h('header', { class: 'page-head' }, h('h1', {}, '卡壳日志'), h('p', { class: 'muted' }, '说不出来、说得不对味的地方都在这里。复习时会在新的尝试里重新开口。'), h('p', { class: 'muted sm' }, '复习安排：' + SCHEDULER_NAME + '。连续 3 次“脱口而出”或“想了一下”即毕业。')),
    h('div', { class: 'row gap wrap' },
      h('button', { class: 'btn primary', disabled: due.length ? null : true, 'data-go': '#/play/stuck' }, due.length ? `复习到期的 ${due.length} 条` : '暂无到期复习'),
      h('button', { class: 'btn ghost', onclick: async () => { await quickStuck(); stuck(); } }, '＋ 记一条')),
    h('h2', { class: 'section-title' }, `进行中 · ${active.length}`),
    active.length ? h('div', { class: 'list' }, active.map(row)) : h('p', { class: 'muted' }, '还没有记录。练习中标为“不太对味”或“说不出来”的内容会自动收进来。'),
    grad.length ? h('details', { class: 'more' }, h('summary', {}, `已毕业 · ${grad.length}`), h('div', { class: 'list' }, grad.map(row))) : null);
}

async function progress() {
  const evs = await data.events();
  const st = stats(evs);
  const states = await data.itemStates();
  const stuckList = await data.entities('stuck');
  const graduated = stuckList.filter(e => stuckStatus(e, states) === 'graduated').length;
  const sessions = evs.filter(e => e.type === 'session').slice(-12).reverse();
  const onsets = evs.filter(e => e.type === 'attempt' && e.data && e.data.mode === 'reflex' && e.data.onsetMs != null);
  const avg = arr => arr.length ? (arr.reduce((a, e) => a + e.data.onsetMs, 0) / arr.length / 1000).toFixed(1) : '—';
  const saved = await data.entities('saved');
  mount(view(),
    h('header', { class: 'page-head' }, h('h1', {}, '进度'), h('p', { class: 'muted' }, '只记录累计，不计算连续打卡。开口时间只统计麦克风实测的部分。')),
    h('div', { class: 'stats' },
      [['累计实测开口', st.speakMin + ' 分钟'], ['本月实测开口', st.monthMin + ' 分钟'], ['练习次数', st.attempts], ['剧情完成', st.scenes + ' 次'],
       ['近 30 次平均开口用时', avg(onsets.slice(-30)) + ' 秒'], ['最初 30 次', avg(onsets.slice(0, 30)) + ' 秒'], ['卡壳毕业', graduated + ' / ' + stuckList.length], ['语块花园', saved.length + ' 句']]
        .map(([k, v]) => h('div', { class: 'stat' }, h('span', {}, k), h('b', {}, v)))),
    h('p', { class: 'muted sm' }, `开口用时基于 ${onsets.length} 次实测。${st.estMin ? `另有约 ${st.estMin} 分钟是在没有麦克风时的练习用时，未计入开口统计。` : ''} 复习安排：${SCHEDULER_NAME}。`),
    h('h2', { class: 'section-title' }, '语块花园'),
    saved.length ? h('div', { class: 'list' }, saved.slice().reverse().map(s => h('button', { class: 'list-item', onclick: async () => tts.speak(s.text, { settings: await data.getSettings() }) },
      h('div', {}, h('b', {}, s.text), h('div', { class: 'muted sm' }, s.to || '')), icon('play')))) : h('p', { class: 'muted' }, '在“说—看—再说”里点星标收藏你想用的说法。'),
    h('h2', { class: 'section-title' }, '最近的练习'),
    sessions.length ? h('div', { class: 'list' }, sessions.map(s => h('div', { class: 'list-item' }, h('b', {}, s.data.title || '练习'), h('span', { class: 'muted sm' }, `${fmtDate(s.ts)} · ${s.data.minutes} 分钟`)))) : h('p', { class: 'muted' }, '还没有完成的练习。'));
}

async function settings() {
  const s = await data.getSettings();
  const voices = tts.voices();
  const save = async patch => { await data.saveSettings(patch); toast('已保存'); };
  const voiceSel = key => h('select', { class: 'input', onchange: e => save({ [key]: e.target.value }) },
    h('option', { value: '' }, '自动选择'), voices.map(v => h('option', { value: v.name, selected: s[key] === v.name ? true : null }, `${v.name} (${v.lang})`)));
  const capOpt = (val, title, desc, disabled) => h('label', { class: 'cap' + (disabled ? ' disabled' : '') },
    h('input', { type: 'radio', name: 'cap', value: val, checked: s.capability === val ? true : null, disabled: disabled ? true : null, onchange: () => save({ capability: val }) }),
    h('div', {}, h('b', {}, title), h('div', { class: 'muted sm' }, desc)));
  mount(view(),
    h('header', { class: 'page-head' }, h('h1', {}, '设置')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '能力模式'),
      capOpt('basic', '基础离线模式', '录音、回放、自评。任何设备都能用，不需要网络。'),
      capOpt('speech', '语音识别模式', recognizer.available ? '用浏览器自带识别自动比对你说到的内容（通常需要联网，免费）。识别失败时自动退回回放 + 自评。' : '这个浏览器不支持语音识别。', !recognizer.available),
      capOpt('ai', 'AI 智能模式', '第二阶段开放：个性化改写与语用反馈。第一版不调用任何付费 API。', true),
      h('p', { class: 'muted sm' }, micState.denied ? '麦克风权限被拒绝：练习仍可通过出声说 + 自评完成。可在浏览器设置里重新允许。' : '')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '语音'),
      h('label', { class: 'field' }, h('span', {}, '主要声音'), voiceSel('voiceA')),
      h('label', { class: 'field' }, h('span', {}, '第二角色声音'), voiceSel('voiceB')),
      h('label', { class: 'field' }, h('span', {}, `语速 ${s.rate.toFixed(2)}×`), h('input', { type: 'range', min: '0.7', max: '1.3', step: '0.05', value: s.rate, onchange: e => { save({ rate: Number(e.target.value) }); settings(); } })),
      h('button', { class: 'btn ghost sm', onclick: async () => tts.speak('Hey! How have you been? I was gonna call you, but I got totally swamped.', { settings: await data.getSettings() }) }, icon('play'), '试听'),
      h('p', { class: 'muted sm' }, voices.length ? '在 Mac / iPhone 的“辅助功能 → 朗读内容 → 声音”里下载“增强版 / 高级版”美式语音，听起来会自然很多。' : '没有找到英语语音。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '练习'),
      h('label', { class: 'field' }, h('span', {}, '剧情字幕'), h('select', { class: 'input', onchange: e => save({ subtitle: e.target.value }) },
        [['auto', '自动渐隐（推荐）'], ['full', '完整字幕'], ['keywords', '仅关键词'], ['audio', '只听声音']].map(([v, l]) => h('option', { value: v, selected: s.subtitle === v ? true : null }, l)))),
      h('label', { class: 'field' }, h('span', {}, '3 秒反应的时间窗'), h('select', { class: 'input', onchange: e => save({ reflexWindow: Number(e.target.value) }) },
        [2, 3, 4, 5].map(v => h('option', { value: v, selected: s.reflexWindow === v ? true : null }, v + ' 秒'))))),
    h('p', { class: 'muted sm center' }, `Unmute v${APP_VERSION}`),
    h('a', { class: 'card link-card', href: '#/data' }, h('div', {}, h('b', {}, '数据与内容'), h('div', { class: 'muted sm' }, '备份、恢复、快照、导入内容包')), icon('back')));
}

async function dataPage() {
  const snaps = await listSnapshots();
  const est = await storageEstimate();
  const persisted = navigator.storage && navigator.storage.persisted ? await navigator.storage.persisted().catch(() => false) : false;
  const lastBackup = await db.getKV('lastBackup', 0);
  const withRec = h('input', { type: 'checkbox', checked: true });
  const fileIn = h('input', { type: 'file', accept: 'application/json,.json', class: 'hidden', onchange: e => importBackupFile(e.target.files[0]) });
  const packIn = h('input', { type: 'file', accept: 'application/json,.json', multiple: true, class: 'hidden', onchange: async e => { for (const f of e.target.files) await importPackText(await f.text()); } });
  const paste = h('textarea', { class: 'input mono', rows: 4, placeholder: '粘贴内容包 JSON' });
  const userPacks = await db.all('packs');
  const allPacks = await loadPacks();
  mount(view(),
    h('header', { class: 'page-head' }, h('h1', {}, '数据与内容'), h('p', { class: 'muted' }, '学习数据只保存在这台设备的浏览器里。定期导出备份，换设备或更新网页都不会丢。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '导出备份'),
      h('label', { class: 'check' }, withRec, h('span', {}, '包含声音日记录音（文件会更大）')),
      h('div', { class: 'row gap wrap' }, h('button', { class: 'btn primary', onclick: async () => { try { const n = await downloadBackup({ withRecordings: withRec.checked }); if (n) toast('已导出 ' + n); } catch (_) { toast('这里不能下载文件，请用“复制备份内容”'); } } }, '导出备份文件'),
        h('button', { class: 'btn ghost', onclick: async () => { try { await navigator.clipboard.writeText(JSON.stringify(await buildBackup({ withRecordings: false }))); await db.setKV('lastBackup', Date.now()); toast('已复制（不含录音），可粘贴保存为 .json 文件'); } catch (_) { toast('复制失败'); } } }, '复制备份内容')),
      h('p', { class: 'muted sm' }, lastBackup ? '上次导出：' + fmtDate(lastBackup) : '还没有导出过。在 iPhone / iPad 上可以通过分享菜单存到“文件”或 iCloud Drive。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '导入备份'),
      h('p', { class: 'muted sm' }, '导入前会先显示预览。“合并”保留两边的每一条练习记录并去重；“恢复”让这台设备完全回到备份时的状态。导入前会自动保存一份快照。'),
      h('div', { class: 'row gap wrap' }, h('button', { class: 'btn ghost', onclick: () => fileIn.click() }, '选择备份文件'), h('button', { class: 'btn ghost', onclick: async () => { const t = h('textarea', { class: 'input mono', rows: 6, placeholder: '粘贴备份 JSON' }); if (await modal({ title: '粘贴备份内容', body: t, buttons: [{ label: '取消', value: false }, { label: '下一步', value: true, primary: true }] })) importBackupText(t.value); } }, '粘贴备份内容')), fileIn),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '自动快照'),
      h('p', { class: 'muted sm' }, '每次练习结束都会自动保存一份（不含录音），保留最近 7 份。'),
      snaps.length ? h('div', { class: 'list' }, snaps.map(sn => h('div', { class: 'list-item' },
        h('div', {}, h('b', {}, fmtDate(sn.createdAt)), h('div', { class: 'muted sm' }, `${sn.label} · ${sn.events} 条记录`)),
        h('button', { class: 'btn ghost sm', onclick: async () => {
          if (await modal({ title: '恢复到这份快照？', body: '当前数据会先自动保存一份快照，声音日记录音保持不变。', buttons: [{ label: '取消', value: false }, { label: '恢复', value: true, primary: true }] })) {
            try { await restoreSnapshot(sn.id); toast('已恢复'); } catch (e) { modal({ title: '恢复失败，数据没有改变', body: String(e.message || e) }); }
            dataPage();
          } } }, '恢复')))) : h('p', { class: 'muted' }, '还没有快照。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '内容包'),
      h('div', { class: 'list' }, allPacks.map(p => h('div', { class: 'list-item' },
        h('div', {}, h('b', {}, p.title), h('div', { class: 'muted sm' }, `${p.type} · v${p.version} · ${p._source === 'user' ? '我导入的' : '内置'}`)),
        p._source === 'user' ? h('button', { class: 'icon-btn', 'aria-label': '移除', onclick: async () => { await removeUserPack(p.id); toast('已移除，学习记录保留'); dataPage(); } }, icon('trash')) : null))),
      h('div', { class: 'row gap wrap' }, h('button', { class: 'btn ghost', onclick: () => packIn.click() }, '导入内容包文件'), packIn),
      paste, h('button', { class: 'btn ghost sm', onclick: () => importPackText(paste.value) }, '校验并导入粘贴的内容'),
      h('p', { class: 'muted sm' }, '格式说明见项目里的 README.md。每条内容都有永久 id，更新内容包不会丢失学习记录。')),
    h('section', { class: 'card' }, h('h2', { class: 'section-title' }, '存储'),
      h('p', { class: 'muted sm' }, `${persisted ? '已获得持久存储，浏览器不会自动清理。' : '浏览器尚未授予持久存储，请定期导出备份。'}${est ? ` 已使用约 ${(est.usage / 1048576).toFixed(1)} MB。` : ''}`),
      h('button', { class: 'btn danger sm', onclick: clearAll }, '清空这台设备上的全部数据')));
}

async function importBackupFile(file) { if (file) return importBackupText(await file.text()); }
async function importBackupText(text) {
  const pv = await previewImport(text);
  if (!pv.ok) return modal({ title: '无法导入', body: h('ul', {}, pv.errors.map(e => h('li', {}, e))) });
  const s = pv.summary;
  const v = await modal({ title: '导入预览', body: h('div', { class: 'stack' },
    h('p', {}, `备份时间：${s.exportedAt ? fmtDate(Date.parse(s.exportedAt)) : '未知'}${s.lastPractice ? ` · 最后练习：${fmtDate(s.lastPractice)}` : ''}`),
    h('p', { class: 'muted sm' }, '文件已完整校验通过（记录、卡壳日志、内容包、录音数据）。'),
    (pv.warnings || []).map(w => h('p', { class: 'note' }, w)),
    h('ul', {}, h('li', {}, `练习记录 ${s.events} 条：其中新记录 ${s.newEvents} 条，重复 ${s.duplicateEvents} 条（会自动去重）。这台设备现有 ${s.localEvents} 条。`),
      h('li', {}, `卡壳日志 ${s.stuck} 条（新增 ${s.newEntities}，更新 ${s.updatedEntities}）`),
      h('li', {}, `录音 ${s.recordings} 段（新增 ${s.newRecordings}）`), h('li', {}, `自定义内容包 ${s.packs} 个`))),
    buttons: [{ label: '取消', value: null }, { label: '恢复（覆盖）', value: 'replace', danger: true }, { label: '合并', value: 'merge', primary: true }] });
  if (!v) return;
  if (v === 'replace' && !(await modal({ title: '确定覆盖？', body: `这台设备上的 ${s.localEvents} 条练习记录会被替换为备份里的 ${s.events} 条（导入前会自动保存快照）。录音不会被删除。`, buttons: [{ label: '取消', value: false }, { label: '覆盖', value: true, danger: true }] }))) return;
  let r;
  try { r = await applyImport(pv.data, v); }
  catch (e) { return modal({ title: '导入失败，数据没有改变', body: String(e.message || e) }); }
  await loadPacks(true);
  toast(`完成：新增 ${r.added} 条记录，跳过重复 ${r.duplicates} 条`);
  dataPage();
}

async function importPackText(text) {
  if (!text || !text.trim()) return toast('内容为空');
  const res = parsePacks(text);
  if (!res.ok) return modal({ title: '内容包格式有误', body: h('ul', { class: 'errors' }, res.errors.slice(0, 12).map(e => h('li', {}, e))) });
  const desc = res.packs.map(describePack);
  const v = await modal({ title: '导入内容包', body: h('ul', {}, desc.map(d => h('li', {}, `${d.title}（${d.type} · v${d.version} · ${d.size}）· ${d.replaces}`))), buttons: [{ label: '取消', value: false }, { label: '导入', value: true, primary: true }] });
  if (!v) return;
  await saveUserPacks(res.packs);
  toast('已导入，不需要改代码即可使用');
  dataPage();
}

async function clearAll() {
  const v = await modal({ title: '清空全部数据？', body: '进度、卡壳日志、录音和导入的内容包都会被删除。建议先导出备份。', buttons: [{ label: '取消', value: false }, { label: '先导出备份', value: 'backup' }, { label: '清空', value: true, danger: true }] });
  if (v === 'backup') return downloadBackup({ withRecordings: true });
  if (!v) return;
  if (!(await modal({ title: '再确认一次', body: '清空后无法撤销（除非你有备份文件）。', buttons: [{ label: '取消', value: false }, { label: '确认清空', value: true, danger: true }] }))) return;
  await db.clearAll(); data.invalidate(); await loadPacks(true);
  toast('已清空'); location.hash = '#/home';
}

boot();
