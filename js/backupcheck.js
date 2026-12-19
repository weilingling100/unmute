// Unmute · deep backup validation (pure, testable in Node).
// Import is all-or-nothing: any error rejects the whole file and nothing is written.
import { SCHEMA_VERSION } from './store.js';
import { validatePack } from './schema.js';

// v1 legacy types + v2 game types
const EVENT_TYPES = new Set(['attempt', 'scene-turn', 'scene-complete', 'diary', 'session', 'choice', 'read', 'expr', 'ending', 'overheard', 'episode-start', 'gloss', 'save']);
const RATINGS = new Set(['easy', 'good', 'off', 'stuck']);
const B64 = /^[A-Za-z0-9+/]*={0,2}$/;
const isObj = v => v && typeof v === 'object' && !Array.isArray(v);
const isStr = v => typeof v === 'string' && v.length > 0;
const isNum = v => typeof v === 'number' && Number.isFinite(v);
const okTs = v => isNum(v) && v > 946684800000 && v < 4102444800000; // 2000 … 2100

export function isValidBase64(s) {
  if (typeof s !== 'string' || !s.length || s.length % 4 !== 0 || !B64.test(s)) return false;
  return true;
}

/** Returns {errors: string[], warnings: string[]} — errors block the import. */
export function checkBackup(obj, { decode } = {}) {
  const errors = [], warnings = [];
  const err = m => { if (errors.length < 50) errors.push(m); };
  if (!isObj(obj)) return { errors: ['不是有效的 JSON 对象'], warnings };
  if (obj.app !== 'unmute') err('不是 Unmute 备份文件（缺少 app: "unmute"）');
  if (!isNum(obj.schemaVersion)) err('缺少 schemaVersion');
  else if (obj.schemaVersion > SCHEMA_VERSION) err('备份来自更新版本的 Unmute，请先更新应用');
  if (!Array.isArray(obj.events)) err('缺少 events 列表');
  if (errors.length) return { errors, warnings };

  // events
  const ids = new Set();
  obj.events.forEach((e, i) => {
    const at = `events[${i}]`;
    if (!isObj(e)) return err(`${at} 不是对象`);
    if (!isStr(e.id)) err(`${at}.id 缺失`);
    else if (ids.has(e.id)) err(`${at}.id 在文件内重复：${e.id}`);
    else ids.add(e.id);
    if (!okTs(e.ts)) err(`${at}.ts 不是有效时间`);
    if (!EVENT_TYPES.has(e.type)) err(`${at}.type 未知：${e.type}`);
    if (e.itemId !== null && e.itemId !== undefined && typeof e.itemId !== 'string') err(`${at}.itemId 类型错误`);
    if (e.data !== undefined && !isObj(e.data)) err(`${at}.data 必须是对象`);
    const d = e.data || {};
    if (e.type === 'attempt' && !RATINGS.has(d.rating)) err(`${at}.data.rating 无效`);
    for (const k of ['speakSec', 'estSec', 'onsetMs']) if (d[k] !== undefined && d[k] !== null && !(isNum(d[k]) && d[k] >= 0)) err(`${at}.data.${k} 必须是非负数字`);
  });

  // entities
  const ent = obj.entities;
  if (ent !== undefined) {
    if (!isObj(ent)) err('entities 必须是对象');
    else for (const kind of ['stuck', 'saved']) {
      const list = ent[kind];
      if (list === undefined) continue;
      if (!Array.isArray(list)) { err(`entities.${kind} 必须是列表`); continue; }
      list.forEach((x, i) => {
        const at = `entities.${kind}[${i}]`;
        if (!isObj(x)) return err(`${at} 不是对象`);
        if (!isStr(x.id)) err(`${at}.id 缺失`);
        if (x.kind !== kind) err(`${at}.kind 应为 ${kind}`);
        if (!isNum(x.updatedAt)) err(`${at}.updatedAt 缺失`);
        if (!x.deleted && kind === 'stuck' && !isStr(x.text)) err(`${at}.text 缺失`);
        if (!x.deleted && kind === 'saved' && !isStr(x.text)) err(`${at}.text 缺失`);
      });
    }
  }

  // user content packs
  if (obj.userPacks !== undefined) {
    if (!Array.isArray(obj.userPacks)) err('userPacks 必须是列表');
    else obj.userPacks.forEach((p, i) => { const e = validatePack(p); if (e.length) err(`userPacks[${i}]（${p && p.id}）：${e[0]}`); });
  }

  // recordings
  if (obj.recordings !== undefined) {
    if (!Array.isArray(obj.recordings)) err('recordings 必须是列表');
    else obj.recordings.forEach((r, i) => {
      const at = `recordings[${i}]`;
      if (!isObj(r)) return err(`${at} 不是对象`);
      if (!isStr(r.id)) err(`${at}.id 缺失`);
      if (!isStr(r.mime) || !/^audio\//.test(r.mime)) err(`${at}.mime 必须是音频类型`);
      if (!okTs(r.createdAt)) err(`${at}.createdAt 不是有效时间`);
      if (!isValidBase64(r.data)) err(`${at}.data 不是有效的 Base64 录音数据`);
      else if (decode) { try { const n = decode(r.data); if (!n) err(`${at}.data 解码后为空`); } catch (_) { err(`${at}.data 无法解码`); } }
    });
  }

  if (obj.settings !== undefined && !isObj(obj.settings)) err('settings 必须是对象');
  if (obj.sceneProgress !== undefined && !isObj(obj.sceneProgress)) err('sceneProgress 必须是对象');
  if (obj.gameState !== undefined) {
    if (!isObj(obj.gameState)) err('gameState 必须是对象');
    else for (const [k, v] of Object.entries(obj.gameState)) {
      if (!/^(run|final|oh|game):/.test(k)) err(`gameState 键名无效：${k}`);
      if (!isObj(v)) err(`gameState.${k} 必须是对象`);
      else if (v.updatedAt !== undefined && !isNum(v.updatedAt)) err(`gameState.${k}.updatedAt 必须是数字`);
    }
  }
  if (obj.recordings && obj.recordings.length) warnings.push(`这份备份含 ${obj.recordings.length} 段 v1 旧版录音。2.0 不再使用录音，它们会原样保存，可在“数据与内容”里删除。`);
  return { errors, warnings };
}
