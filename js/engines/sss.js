// Say → See → Say again. Untimed. One intent, several relationship / register versions.
// Output first: references appear only after you've spoken (or explicitly chosen "说不出来").
import { h, icon, mount, DOMAINS, toast } from '../ui.js';
import { speakBox, rateBar, tally, outputGate } from '../speak.js';
import { tts } from '../speech.js';
import { log, addStuck, saveEntity, entities } from '../data.js';

export function runSSS(el, { items, settings, onDone }) {
  let i = 0;
  next();

  function next() {
    if (i >= items.length) return onDone && onDone();
    const it = items[i];
    let seen = 0;
    try { seen = Number(localStorage.getItem('sss-rot-' + it.id) || 0); localStorage.setItem('sss-rot-' + it.id, String(seen + 1)); } catch (_) {}
    step1(it, seen % it.versions.length, 0);
  }

  function step1(it, targetIdx, round) {
    const target = it.versions[targetIdx];
    const t = tally();
    const cont = h('button', { class: 'btn primary', disabled: true, onclick: () => reveal(it, targetIdx, t, round, false) }, '看看地道说法');
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, DOMAINS[it.domain] || '说—看—再说'), round ? h('span', { class: 'tag accent' }, '换装挑战') : null),
      h('div', { class: 'intent' },
        h('div', { class: 'bubble-who' }, '你想表达'),
        h('p', { class: 'intent-zh' }, it.intent_zh),
        it.context_zh ? h('p', { class: 'muted' }, it.context_zh) : null,
        h('div', { class: 'to' }, h('span', {}, '对象'), h('b', {}, target.to))),
      h('p', { class: 'muted sm' }, '不计时。先用你自己的英语说，说完才能看参考。'),
      speakBox({ settings, onResult: r => { t.add(r); cont.disabled = false; } }),
      h('div', { class: 'row end' }, h('button', { class: 'btn ghost', onclick: () => reveal(it, targetIdx, t, round, true) }, '说不出来'), cont)));
  }

  async function reveal(it, targetIdx, t1, round, couldNotSay) {
    const saved = new Set((await entities('saved')).map(s => s.itemId + '|' + s.text));
    const t2 = tally();
    let skippedAgain = false;
    const versions = h('div', { class: 'versions' }, h('div', { class: 'label' }, '同一个意思，不同的关系与场合'),
      it.versions.map((v, j) => {
        const key = it.id + '|' + v.text;
        const star = h('button', { class: 'icon-btn' + (saved.has(key) ? ' on' : ''), 'aria-label': '收藏为我的说法', onclick: async e => {
          e.stopPropagation();
          if (star.classList.contains('on')) return;
          await saveEntity('saved', { itemId: it.id, text: v.text, to: v.to }); star.classList.add('on'); toast('已收进语块花园');
        } }, icon('star'));
        return h('div', { class: 'version' + (j === targetIdx ? ' target' : ''), onclick: () => tts.speak(v.text, { settings }) },
          h('span', { class: 'v-tone' }, v.to), h('span', { class: 'v-text' }, v.text),
          v.note_zh ? h('span', { class: 'v-note' }, v.note_zh) : null, star);
      }));
    const after = h('div', { class: 'row end after-rate' });
    const rate = rateBar(async rating => {
      const d1 = t1.data(), d2 = t2.data();
      await log('attempt', it.id, { rating, mode: 'sss', target: it.versions[targetIdx].to,
        speakSec: d1.speakSec + d2.speakSec, estSec: d1.estSec + d2.estSec, couldNotSay, skippedAgain });
      if (rating === 'stuck' || rating === 'off') await addStuck({ text: `${it.intent_zh}（对${it.versions[targetIdx].to}）`, answer: it.versions[targetIdx].text, sourceItemId: it.id, domain: it.domain });
      const nextIdx = (targetIdx + 1) % it.versions.length;
      after.replaceChildren(
        round < 1 ? h('button', { class: 'btn ghost', onclick: () => step1(it, nextIdx, round + 1) }, `换装：对「${it.versions[nextIdx].to}」再说`) : null,
        h('button', { class: 'btn primary', onclick: () => { i++; next(); } }, '下一个'));
    });
    const gate = outputGate({ content: [rate, after], hint: '先照着你喜欢的说法再说一遍，然后自评。', skipLabel: '跳过，直接自评', onSkip: () => { skippedAgain = true; } });
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, '对比'), h('span', { class: 'muted sm' }, '点一句可以听')),
      h('p', { class: 'intent-zh sm' }, it.intent_zh),
      versions,
      h('div', { class: 'label' }, `再对「${it.versions[targetIdx].to}」说一遍`),
      speakBox({ settings, onResult: r => { t2.add(r); gate.open(); } }),
      gate.el));
  }
}
