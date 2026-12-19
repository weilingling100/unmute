// Unmute · content-pack validation (pure, testable in Node)
export const PACK_TYPES = ['reflex', 'intent', 'scene', 'ear'];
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
export function resolvePacks(builtIn, user) {
  const map = new Map();
  for (const p of builtIn) map.set(p.id, { ...p, _source: 'builtin' });
  for (const p of user) {
    const cur = map.get(p.id);
    if (!cur || p.version >= cur.version) map.set(p.id, { ...p, _source: 'user' });
  }
  return [...map.values()];
}
