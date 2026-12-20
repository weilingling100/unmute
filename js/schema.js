// Unmute · content-pack validation (pure, testable in Node)
// v2 game types + v1 legacy types (still accepted so old imported packs and backups stay valid)
export const PACK_TYPES = ['episode', 'deck', 'phrases', 'overheard', 'world', 'reflex', 'intent', 'scene', 'ear'];
export const LEGACY_TYPES = ['reflex', 'intent', 'scene', 'ear'];
import { successors, reachable } from './game/engine.js';

const NODE_TYPES = ['msg', 'say', 'scene', 'choice', 'read', 'wait', 'gate', 'event', 'ret', 'end'];
function checkNodes(nodes, start, at, { allowRet = false } = {}) {
  const errs = [];
  if (!nodes || typeof nodes !== 'object') return [`${at}: 缺少 nodes`];
  if (!nodes[start]) errs.push(`${at}: start 节点不存在：${start}`);
  for (const [id, n] of Object.entries(nodes)) {
    const e = m => errs.push(`${at}.${id}: ${m}`);
    if (!NODE_TYPES.includes(n.t)) { e(`未知节点类型 ${n.t}`); continue; }
    if (n.t === 'ret' && !allowRet) e('ret 只能出现在事件卡里');
    if (['msg', 'say', 'scene'].includes(n.t) && !(typeof n.text === 'string' && n.text)) e('缺少 text');
    if (n.t === 'msg' && !n.from) e('msg 缺少 from');
    if (n.t === 'choice') {
      if (!Array.isArray(n.opts) || n.opts.length < 2) e('choice 至少需要 2 个选项');
      (n.opts || []).forEach((o, i) => { if (!o.text) e(`opts[${i}] 缺少 text`); });
    }
    if (n.t === 'read' && (!n.q || !Array.isArray(n.opts) || n.opts.length < 2)) e('read 需要 q 和至少 2 个解读');
    if (n.t === 'read') (n.opts || []).forEach((o, i) => { if (!['likely', 'possible', 'unlikely'].includes(o.fit)) e(`opts[${i}].fit 必须是 likely / possible / unlikely`); });
    if (n.t === 'end' && !n.title) e('end 缺少 title');
    if (n.t === 'gate' && !Array.isArray(n.if)) e('gate.if 必须是条件列表');
    for (const s of successors(n)) if (!s || !nodes[s]) e(`指向不存在的节点：${s}`);
    if (n.text && n.text.includes('{slot}') && !n.slot) e('文本里有 {slot} 但没有 slot 设置');
    for (const o of (n.opts || [])) if (o.text && o.text.includes('{slot}') && !o.slot) e('选项里有 {slot} 但没有 slot 设置');
    // Tap to Understand: tr = whole-line Chinese, gl = [[surface, phraseId, contextNote], ...]
    const checkHelp = (o, where) => {
      if (o.tr !== undefined && typeof o.tr !== 'string') e(`${where}tr 必须是文字`);
      if (o.gl === undefined) return;
      if (!Array.isArray(o.gl)) return e(`${where}gl 必须是数组`);
      o.gl.forEach((g, j) => {
        if (!Array.isArray(g) || typeof g[0] !== 'string' || typeof g[1] !== 'string' || (g[2] !== undefined && typeof g[2] !== 'string')) return e(`${where}gl[${j}] 应为 [短语原文, 短语 id, 语境说明]`);
        if (o.text && !o.text.includes(g[0])) e(`${where}gl[${j}]「${g[0]}」不在这句台词里`);
      });
    };
    checkHelp(n, '');
    (n.opts || []).forEach((o, i) => checkHelp(o, `opts[${i}].`));
    // Echo: alternative wordings
    const checkAlts = (o, where) => {
      if (o.alts === undefined) return;
      if (!Array.isArray(o.alts)) return e(`${where}alts 必须是数组`);
      o.alts.forEach((a, j) => {
        if (!a || !isStr(a.text)) return e(`${where}alts[${j}] 需要 text`);
        if (a.text.includes('{slot}')) e(`${where}alts[${j}] 不能含 {slot}`);
        checkHelp(a, `${where}alts[${j}].`);
      });
    };
    checkAlts(n, '');
    (n.opts || []).forEach((o, i) => checkAlts(o, `opts[${i}].`));
  }
  if (!errs.length) {
    const seen = reachable(nodes, start);
    for (const id of Object.keys(nodes)) if (!seen.has(id)) errs.push(`${at}.${id}: 从 start 无法到达`);
  }
  return errs;
}
export const AUDIO_SOURCES = {
  tts:     '普通 TTS',
  studio:  '高质量示范音频',
  natural: '真实自然语流',
};

const isStr = v => typeof v === 'string' && v.trim().length > 0;

export function validatePack(p) {
  const errs = [];
  const at = path => msg => errs.push(`${path}: ${msg}`);
  if (!p || typeof p !== 'object') return ['内容包不是 JSON 对象'];
  if (!isStr(p.id)) errs.push('缺少 id');
  if (!PACK_TYPES.includes(p.type)) errs.push(`type 必须是 ${PACK_TYPES.join(' / ')} 之一`);
  if (typeof p.version !== 'number') errs.push('缺少数字 version');
  if (!isStr(p.title)) errs.push('缺少 title');
  if (errs.length) return errs;

  if (p.type === 'episode') {
    if (!isStr(p.world) || !/^[a-z][a-z0-9-]*$/.test(p.world)) errs.push('world 必须是小写英文 id');
    if (p.rev !== undefined && !(Number.isInteger(p.rev) && p.rev >= 0)) errs.push('rev（内容修订号）必须是非负整数');
    for (const [cid, c] of Object.entries(p.cast || {})) if (c.reg !== undefined && !(Array.isArray(c.reg) && c.reg.every(isStr))) errs.push(`cast.${cid}.reg 必须是语域列表`);
    errs.push(...checkNodes(p.nodes, p.start, 'nodes'));
    if (!Object.values(p.nodes || {}).some(n => n.t === 'end')) errs.push('至少需要一个 end 结局');
    return errs;
  }
  if (p.type === 'world') {
    if (!isStr(p.world) || !/^[a-z][a-z0-9-]*$/.test(p.world)) errs.push('world 必须是小写英文 id');
    if (p.ui !== undefined && !['chat', 'story', 'journey'].includes(p.ui)) errs.push('ui 必须是 chat / story / journey');
    if (p.colors !== undefined && !(Array.isArray(p.colors) && p.colors.length === 2 && p.colors.every(isStr))) errs.push('colors 应为两个颜色');
    return errs;
  }
  if (p.type === 'deck') {
    if (!Array.isArray(p.cards) || !p.cards.length) return ['cards 不能为空'];
    p.cards.forEach((c, i) => {
      if (!c.id || !c.title) errs.push(`cards[${i}] 需要 id 和 title`);
      errs.push(...checkNodes(c.nodes, c.start, `cards[${i}]`, { allowRet: true }));
      if (!Object.values(c.nodes || {}).some(n => n.t === 'ret')) errs.push(`cards[${i}] 需要一个 ret 节点返回主线`);
    });
    return errs;
  }
  if (p.type === 'phrases') {
    if (!Array.isArray(p.items) || !p.items.length) return ['items 不能为空'];
    const seen = new Set();
    p.items.forEach((it, i) => {
      if (!it.id || seen.has(it.id)) errs.push(`items[${i}] id 缺失或重复`); seen.add(it.id);
      if (!it.text || !it.en) errs.push(`items[${i}] 需要 text 和 en`);
    });
    return errs;
  }
  if (p.type === 'overheard') {
    if (!Array.isArray(p.items) || !p.items.length) return ['items 不能为空'];
    p.items.forEach((it, i) => {
      if (!it.id || !it.line || !Array.isArray(it.opts) || it.opts.length < 2) errs.push(`items[${i}] 需要 id、line 和至少 2 个选项`);
      if (!(Number.isInteger(it.answer) && it.answer >= 0 && it.answer < (it.opts || []).length)) errs.push(`items[${i}].answer 超出范围`);
    });
    return errs;
  }

  const ids = new Set();
  const uniq = (id, e) => { if (!isStr(id)) e('缺少 id'); else if (ids.has(id)) e(`id 重复：${id}`); else ids.add(id); };

  if (p.type === 'reflex') {
    if (!Array.isArray(p.items) || !p.items.length) return ['items 不能为空'];
    p.items.forEach((it, i) => {
      const e = at(`items[${i}]`);
      uniq(it.id, e);
      if (!['respond', 'express'].includes(it.kind)) e('kind 必须是 respond 或 express');
      if (it.kind === 'respond' && !isStr(it.say)) e('respond 题需要 say（对方说的英文）');
      if (it.kind === 'express' && !isStr(it.intent_zh)) e('express 题需要 intent_zh');
      if (!Array.isArray(it.answers) || !it.answers.length) e('answers 不能为空');
    });
  }
  if (p.type === 'intent') {
    if (!Array.isArray(p.items) || !p.items.length) return ['items 不能为空'];
    p.items.forEach((it, i) => {
      const e = at(`items[${i}]`);
      uniq(it.id, e);
      if (!isStr(it.intent_zh)) e('缺少 intent_zh');
      if (!Array.isArray(it.versions) || it.versions.length < 2) e('versions 至少需要 2 个语气版本');
      (it.versions || []).forEach((v, j) => { if (!isStr(v.text) || !isStr(v.to)) at(`items[${i}].versions[${j}]`)('需要 to 和 text'); });
    });
  }
  if (p.type === 'ear') {
    if (!Array.isArray(p.items) || !p.items.length) return ['items 不能为空'];
    p.items.forEach((it, i) => {
      const e = at(`items[${i}]`);
      uniq(it.id, e);
      if (!isStr(it.text)) e('缺少 text');
      if (!AUDIO_SOURCES[it.source || 'tts']) e('source 必须是 tts / studio / natural');
      if ((it.source === 'studio' || it.source === 'natural') && !isStr(it.audio)) e('studio / natural 素材需要 audio 文件地址');
      if (!Array.isArray(it.readings) || !it.readings.length) e('readings 至少需要 1 种解读');
    });
  }
  if (p.type === 'scene') {
    if (!p.nodes || typeof p.nodes !== 'object') return ['缺少 nodes'];
    if (!p.nodes[p.start]) errs.push('start 指向的节点不存在');
    for (const [nid, n] of Object.entries(p.nodes)) {
      const e = at(`nodes.${nid}`);
      if (n.end) { if (!isStr(n.outro_zh)) e('结束节点需要 outro_zh'); continue; }
      if (!isStr(n.line)) e('缺少 line（对方的台词）');
      if (!isStr(n.task_zh)) e('缺少 task_zh（你的任务）');
      if (!Array.isArray(n.must) || !n.must.length) e('must 至少需要 1 个信息点');
      (n.must || []).forEach(m => { if (!isStr(m.key) || !isStr(m.label_zh)) e('信息点需要 key 和 label_zh'); });
      const targets = [...(n.branches || []).map(b => b.goto), n.else].filter(Boolean);
      if (!targets.length) e('需要 branches 或 else');
      targets.forEach(t => { if (!p.nodes[t]) e(`跳转目标不存在：${t}`); });
      if ('choices' in n || 'options' in n) e('剧情节点不允许出现选项（choices / options）——剧情只靠开口推进');
    }
  }
  return errs;
}

/** Built-in packs are overridden by a user pack with the same id and a higher version. */
/** Which copy of a pack wins: higher structure `version`, then higher content revision `rev`.
 *  An imported pack replaces the built-in one when it is at least as new (same version and rev: yours wins). */
export function newerPack(a, b) {
  if (!b) return true;
  if ((a.version || 0) !== (b.version || 0)) return (a.version || 0) > (b.version || 0);
  return (a.rev || 0) >= (b.rev || 0);
}
export function resolvePacks(builtIn, user) {
  const map = new Map();
  for (const p of builtIn) map.set(p.id, { ...p, _source: 'builtin' });
  for (const p of user) {
    const cur = map.get(p.id);
    if (!cur || newerPack(p, cur)) map.set(p.id, { ...p, _source: 'user' });
  }
  return [...map.values()];
}
