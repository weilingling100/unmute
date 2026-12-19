// Stuck log review: say it in a fresh attempt, then compare with the saved answer.
import { h, icon, mount, toast, DOMAINS } from '../ui.js';
import { speakBox, rateBar, tally } from '../speak.js';
import { tts } from '../speech.js';
import { log, saveEntity } from '../data.js';

export function claudePrompt(entry) {
  return `我在练习美式英语口语。我想表达：「${entry.text}」${entry.note ? `（情境：${entry.note}）` : ''}\n请给我 3 个地道的美式说法：正式、随意、亲近各一个，每个附一句中文说明使用场合。`;
}

export function runStuck(el, { entries, settings, onDone }) {
  let i = 0;
  next();
  function next() {
    if (i >= entries.length) return onDone && onDone();
    const e = entries[i];
    const t = tally();
    const revealBtn = h('button', { class: 'btn primary', disabled: true, onclick: () => reveal(false) }, '看参考');
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, '卡壳复习 · ' + (DOMAINS[e.domain] || e.domain || '我的记录')), h('span', { class: 'muted sm' }, `${i + 1} / ${entries.length}`)),
      h('div', { class: 'intent' }, h('div', { class: 'bubble-who' }, '再试一次'), h('p', { class: 'intent-zh' }, e.text), e.note ? h('p', { class: 'muted' }, e.note) : null),
      speakBox({ settings, onResult: r => { t.add(r); revealBtn.disabled = false; } }),
      h('div', { class: 'row end' }, h('button', { class: 'btn ghost', onclick: () => reveal(true) }, '还是说不出来'), revealBtn)));

    function reveal(couldNotSay) {
      const ans = h('textarea', { class: 'input', rows: 2, placeholder: '还没有参考说法。可以把地道说法写在这里，下次复习时显示。' }, e.answer || '');
      mount(el, h('div', { class: 'card' },
        h('p', { class: 'intent-zh sm' }, e.text),
        e.answer ? h('button', { class: 'version', onclick: () => tts.speak(e.answer, { settings }) }, h('span', { class: 'v-text' }, e.answer), icon('play')) : null,
        h('details', { class: 'more' }, h('summary', {}, e.answer ? '修改参考说法' : '添加参考说法'),
          ans,
          h('div', { class: 'row gap' },
            h('button', { class: 'btn ghost sm', onclick: async () => { e.answer = ans.value.trim(); await saveEntity('stuck', e); toast('已保存'); } }, '保存'),
            h('button', { class: 'btn ghost sm', onclick: async () => { try { await navigator.clipboard.writeText(claudePrompt(e)); toast('已复制，可以粘贴给 Claude'); } catch (_) { toast('复制失败'); } } }, icon('copy'), '复制提问给 Claude'))),
        rateBar(async rating => {
          await log('attempt', 'stuck:' + e.id, { rating: couldNotSay && rating !== 'stuck' ? 'stuck' : rating, mode: 'stuck', ...t.data(), couldNotSay });
          i++; setTimeout(next, 250);
        }, couldNotSay ? ['stuck'] : undefined)));
    }
  }
}
