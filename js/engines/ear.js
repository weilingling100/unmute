// Ear Lab: blind listen → retell gist → annotated reveal → shadow → respond. Every step asks you to speak;
// each can be skipped explicitly, and skips are recorded.
import { h, icon, mount } from '../ui.js';
import { speakBox, rateBar, tally, outputGate } from '../speak.js';
import { tts } from '../speech.js';
import { AUDIO_SOURCES } from '../schema.js';
import { log, addStuck } from '../data.js';
import { trackAudio } from '../lifecycle.js';

function play(it, settings, speed = 1) {
  if ((it.source === 'studio' || it.source === 'natural') && it.audio) {
    const a = trackAudio(new Audio(it.audio)); a.playbackRate = speed;
    const fallback = () => tts.speak(it.text, { settings, rate: speed });
    return new Promise(res => { a.onended = res; a.onpause = res; a.onerror = () => fallback().then(res); a.play().catch(() => fallback().then(res)); });
  }
  return tts.speak(it.text, { settings, rate: (it.rate || 1) * speed });
}

function annotated(it) {
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let html = esc(it.text);
  for (const n of it.notes || []) {
    const span = esc(n.span);
    html = html.replace(span, `<mark title="${esc(n.full || '')}">${span}</mark>`);
  }
  return h('p', { class: 'ear-text', html });
}

export function runEar(el, { items, settings, onDone }) {
  let i = 0;
  next();

  function next() {
    if (i >= items.length) return onDone && onDone();
    const it = items[i];
    const t = tally();
    const skipped = [];
    const src = AUDIO_SOURCES[it.source || 'tts'];
    const srcTag = h('span', { class: 'tag src-' + (it.source || 'tts') }, src);
    const speedRow = h('div', { class: 'row gap' }, [0.8, 1, 1.2].map(s => h('button', { class: 'btn ghost sm', onclick: () => play(it, settings, s) }, s + '×')));

    // Step 1 + 2: blind listen, retell the gist in English
    const g1 = outputGate({ content: h('div', { class: 'row end' }, h('button', { class: 'btn primary', onclick: reveal }, '揭晓')),
      hint: '先用英语说说你听到了什么，再揭晓。', skipLabel: '没听懂，直接揭晓', onSkip: () => skipped.push('retell') });
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, 'Ear Lab · ' + (it.tags || []).join(' · ')), srcTag),
      h('div', { class: 'ear-listen' },
        h('button', { class: 'play-big', 'aria-label': '播放', onclick: () => play(it, settings) }, icon('play')),
        h('p', { class: 'muted' }, '盲听，不看文字。可以多听几遍。'), speedRow),
      (it.source || 'tts') === 'tts' ? h('p', { class: 'note' }, '普通 TTS 发音偏清晰，真实语流里的吞音和语调变化会更明显。') : null,
      h('div', { class: 'label' }, '用英语说出你听到的大意，以及对方的态度'),
      speakBox({ settings, label: '点按开始复述', onResult: r => { t.add(r); g1.open(); } }),
      g1.el));
    play(it, settings);

    function reveal() {
      const g2 = outputGate({ content: h('div', { class: 'row end' }, h('button', { class: 'btn primary', onclick: respond }, '下一步：回应')),
        hint: '跟读一遍再进入下一步。', skipLabel: '跳过跟读', onSkip: () => skipped.push('shadow') });
      mount(el, h('div', { class: 'card' },
        h('div', { class: 'row between' }, h('span', { class: 'tag' }, '揭晓'), srcTag.cloneNode(true)),
        annotated(it),
        it.full && it.full !== it.text ? h('p', { class: 'muted' }, '完整形式：' + it.full) : null,
        h('ul', { class: 'ear-notes' }, (it.notes || []).map(n => h('li', {}, h('b', {}, n.span), ' → ', n.full, h('span', { class: 'muted' }, ' · ' + n.zh)))),
        h('p', {}, h('b', {}, '大意：'), it.gist_zh),
        h('div', { class: 'subtext' }, h('div', { class: 'label' }, '可能的解读（不止一种）'),
          h('ul', {}, it.readings.map(r => h('li', {}, h('b', {}, r.reading_zh), h('span', {}, r.cue_zh)))),
          it.note_zh ? h('p', { class: 'muted sm' }, it.note_zh) : null),
        h('div', { class: 'label' }, '跟读一遍'),
        h('div', { class: 'row gap' }, h('button', { class: 'btn ghost sm', onclick: () => play(it, settings, 0.8) }, icon('play'), '慢速'), h('button', { class: 'btn ghost sm', onclick: () => play(it, settings) }, icon('play'), '原速')),
        speakBox({ settings, label: '点按开始跟读', onResult: r => { t.add(r); g2.open(); } }),
        g2.el));
    }

    function respond() {
      let couldNotSay = false;
      const finishRate = rateBar(async rating => {
        await log('attempt', it.id, { rating, mode: 'ear', ...t.data(), skipped, couldNotSay });
        if (rating === 'stuck' || rating === 'off') await addStuck({ text: `听懂并回应：“${it.text}”`, answer: (it.responses || [])[0] || '', sourceItemId: it.id, domain: 'ear' });
        i++; setTimeout(next, 250);
      });
      const refs = h('details', { class: 'more' }, h('summary', {}, '参考回应'),
        h('div', { class: 'versions' }, (it.responses || []).map(x => h('button', { class: 'version', onclick: () => tts.speak(x, { settings }) }, h('span', { class: 'v-text' }, x), icon('play')))));
      const g3 = outputGate({ content: [refs, finishRate], hint: '先开口回应，再看参考和自评。', skipLabel: '说不出来，看参考', onSkip: () => { couldNotSay = true; } });
      mount(el, h('div', { class: 'card' },
        h('div', { class: 'row between' }, h('span', { class: 'tag' }, '回应')),
        h('p', { class: 'quote' }, '“' + it.text + '”'),
        h('p', {}, h('b', {}, '任务：'), it.respond_zh),
        speakBox({ settings, label: '点按开始回应', onResult: r => { t.add(r); g3.open(); } }),
        g3.el));
    }
  }
}
