// Story scenes: advanced ONLY by speaking. No option buttons, no timer.
import { h, icon, mount, toast } from '../ui.js';
import { speakBox, tally } from '../speak.js';
import { tts } from '../speech.js';
import { detectKeys, chooseBranch } from '../store.js';
import { log, addStuck, sceneProgress, setSceneProgress } from '../data.js';

const FUNCTION_WORDS = new Set('a an the to of in on at for and or but so is are was were be been am i you he she it we they me my your our their this that there here do does did have has had can could would will just um uh oh hey hi'.split(' '));

function keywordsOnly(line) {
  return line.split(/(\s+)/).map(w => {
    const bare = w.toLowerCase().replace(/[^a-z']/g, '');
    if (!bare || /^\s+$/.test(w)) return w;
    return FUNCTION_WORDS.has(bare) ? '·'.repeat(Math.min(3, bare.length)) : w;
  }).join('');
}

const LEVELS = { full: '完整字幕', keywords: '仅关键词', audio: '只听声音' };

export async function runScene(el, { pack, settings, onDone }) {
  const prog = (await sceneProgress(pack.id)) || { node: pack.start, completions: 0, updatedAt: 0 };
  let level = settings.subtitle !== 'auto' ? settings.subtitle
    : prog.completions === 0 ? 'full' : prog.completions === 1 ? 'keywords' : 'audio';
  let turnCount = 0;
  const total = tally();

  intro();

  function intro() {
    const resume = prog.node && prog.node !== pack.start && pack.nodes[prog.node] && !pack.nodes[prog.node].end;
    mount(el, h('div', { class: 'card scene-intro' },
      h('div', { class: 'eyebrow' }, pack.season || '剧情'),
      h('h2', {}, pack.title),
      h('p', {}, pack.intro_zh),
      h('div', { class: 'cast' }, Object.values(pack.characters || {}).map(c => h('div', { class: 'cast-item' }, h('b', {}, c.name), h('span', {}, c.role_zh)))),
      h('p', { class: 'muted sm' }, `剧情只靠你开口推进，没有选项，也不计时。本次字幕：${LEVELS[level]}${prog.completions ? `（第 ${prog.completions + 1} 次体验）` : ''}。`),
      h('div', { class: 'row gap wrap' },
        resume ? h('button', { class: 'btn primary lg', onclick: () => play(prog.node) }, '从上次的地方继续') : null,
        h('button', { class: 'btn ' + (resume ? 'ghost' : 'primary lg'), onclick: () => play(pack.start) }, resume ? '从头开始' : '开始'))));
  }

  async function play(nid) {
    const n = pack.nodes[nid];
    await setSceneProgress(pack.id, { ...prog, node: nid, updatedAt: Date.now() });
    if (n.end) return ending(n);
    const ch = (pack.characters || {})[n.speaker] || { name: n.speaker, voice: 'A' };
    const say = () => tts.speak(n.line, { voice: ch.voice || 'A', settings });

    let curLevel = level;
    const lineEl = h('p', { class: 'bubble-text' });
    const renderLine = () => {
      lineEl.textContent = curLevel === 'full' ? n.line : curLevel === 'keywords' ? keywordsOnly(n.line) : '（只听声音）';
      lineEl.classList.toggle('muted', curLevel === 'audio');
    };
    renderLine();
    const hintBox = h('div', { class: 'hints hidden' }, (n.hints || []).map(x => h('div', {}, x)));
    let lastResult = null;
    const turn = tally();
    const checks = h('div', { class: 'checks' });
    const contBtn = h('button', { class: 'btn primary', disabled: true, onclick: () => afterSpeak(n, false) }, '确认并继续');

    mount(el, h('div', { class: 'card scene' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, pack.title), h('span', { class: 'muted sm' }, LEVELS[curLevel])),
      h('div', { class: 'bubble npc' },
        h('div', { class: 'bubble-who' }, ch.name, h('span', {}, ch.role_zh || '')),
        lineEl,
        h('div', { class: 'row gap' },
          h('button', { class: 'btn ghost sm', onclick: say }, icon('replay'), '再听'),
          curLevel !== 'full' ? h('button', { class: 'btn ghost sm', onclick: e => { curLevel = 'full'; renderLine(); e.currentTarget.remove(); } }, icon('eye'), '显示字幕') : null)),
      h('div', { class: 'task' }, h('div', { class: 'bubble-who' }, '你的任务'), h('p', {}, n.task_zh),
        (n.hints || []).length ? h('button', { class: 'link', onclick: () => hintBox.classList.toggle('hidden') }, '需要一点提示？') : null, hintBox),
      speakBox({ settings, label: '点按开始，用英语回应', onResult: r => { lastResult = r; turn.add(r); renderChecks(r); contBtn.disabled = false; } }),
      checks,
      h('div', { class: 'row end' },
        h('button', { class: 'btn ghost', onclick: () => afterSpeak(n, true) }, '说不出来'),
        contBtn)));
    say();

    function renderChecks(r) {
      const { hits, uncertain } = r.srOk ? detectKeys(r.transcript, n.must) : { hits: {}, uncertain: {} };
      checks.replaceChildren(
        h('div', { class: 'label' }, '你说到了哪些？请确认后继续'),
        r.srOk ? h('p', { class: 'note' }, '关键词辅助检测：根据识别文字里的关键词预先勾选，只是提示，不判断说法是否正确或得体。否定或部分肯定的说法可能误判，请以你自己的确认为准。') : null,
        ...n.must.map(m => h('label', { class: 'check' + (uncertain[m.key] ? ' unsure' : '') },
          h('input', { type: 'checkbox', 'data-key': m.key, checked: hits[m.key] ? true : null }),
          h('span', {}, m.label_zh),
          uncertain[m.key] ? h('small', { class: 'unsure-tag' }, '可能是否定说法，请确认') : null)));
    }

    async function afterSpeak(node, stuck) {
      const hits = {};
      if (!stuck) checks.querySelectorAll('input[type=checkbox]').forEach(c => { hits[c.dataset.key] = c.checked; });
      turnCount++; total.add(turn.data());
      await log('scene-turn', pack.id + ':' + nid, { hits, ...turn.data(), sr: !!(lastResult && lastResult.srOk), keywordAssist: !!(lastResult && lastResult.srOk), stuck });
      if (stuck) {
        await addStuck({ text: `${pack.title}：${node.task_zh}`, answer: (node.versions || [])[0]?.text || '', sourceItemId: pack.id + ':' + nid, domain: pack.domain });
        toast('已收进卡壳日志');
      }
      const target = chooseBranch(node, hits);
      const again = tally();
      mount(el, h('div', { class: 'card scene' },
        h('div', { class: 'row between' }, h('span', { class: 'tag' }, '参考说法'), h('span', { class: 'muted sm' }, '点一句可以听')),
        h('p', { class: 'quote' }, '“' + node.line + '”'),
        h('div', { class: 'versions' }, (node.versions || []).map(v => h('button', { class: 'version', onclick: () => tts.speak(v.text, { settings }) },
          h('span', { class: 'v-tone' }, v.tone), h('span', { class: 'v-text' }, v.text), icon('play')))),
        node.subtext ? h('div', { class: 'subtext' },
          h('div', { class: 'label' }, node.subtext.question_zh),
          h('ul', {}, node.subtext.readings.map(r => h('li', {}, h('b', {}, r.reading_zh), h('span', {}, r.cue_zh)))),
          node.subtext.note_zh ? h('p', { class: 'muted sm' }, node.subtext.note_zh) : null) : null,
        h('div', { class: 'label' }, '想再说一遍？（可选）'),
        speakBox({ settings, label: '点按再说一遍', onResult: r => { again.add(r); } }),
        h('div', { class: 'row end' }, h('button', { class: 'btn primary', onclick: async () => {
          if (again.count) { await log('scene-turn', pack.id + ':' + nid + ':again', again.data()); total.add(again.data()); }
          play(target);
        } }, '继续剧情'))));
    }
  }

  async function ending(n) {
    prog.completions = (prog.completions || 0) + 1;
    await setSceneProgress(pack.id, { node: pack.start, completions: prog.completions, updatedAt: Date.now() });
    await log('scene-complete', pack.id, { turns: turnCount });
    mount(el, h('div', { class: 'card center' },
      h('div', { class: 'eyebrow' }, '本集结束'),
      h('h2', {}, pack.title),
      h('p', {}, n.outro_zh),
      h('p', { class: 'muted' }, `你回应了 ${turnCount} 次${total.data().speakSec ? `，实测开口约 ${Math.round(total.data().speakSec)} 秒` : ''}。不同的说法会走向不同的结局，下次字幕会更少一些。`),
      h('button', { class: 'btn primary lg', onclick: () => onDone && onDone() }, '完成')));
  }
}
