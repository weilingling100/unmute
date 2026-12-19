// 3-second reflex drill — the ONLY timed exercise in Unmute.
import { h, icon, mount, DOMAINS } from '../ui.js';
import { mic, rateBar } from '../speak.js';
import { tts } from '../speech.js';
import { playUrl, audioCtx } from '../audio.js';
import { log, addStuck } from '../data.js';
import { track, generation, isCurrent } from '../lifecycle.js';

export function runReflex(el, { items, settings, onDone }) {
  const win = Math.max(2, Math.min(5, settings.reflexWindow || 3));
  let i = 0, onsets = [], noMic = false;

  intro();

  function intro() {
    mount(el, h('div', { class: 'card center' },
      h('div', { class: 'eyebrow' }, '3 秒反应'),
      h('h2', {}, `${items.length} 道题，听到就开口`),
      h('p', { class: 'muted' }, `只有这个练习计时：${win} 秒内开口即可，说得不完美没关系。说完会自动停止，也可以点“说完了”。`),
      h('button', { class: 'btn primary lg', onclick: () => { audioCtx(); next(); } }, '开始')));
  }

  function paused(reason) {
    mount(el, h('div', { class: 'card center' },
      h('div', { class: 'eyebrow' }, '已暂停'),
      h('h2', {}, reason === 'background' ? '应用切到了后台' : '练习已暂停'),
      h('p', { class: 'muted' }, '录音和计时都已停止，这一题没有记录。'),
      h('button', { class: 'btn primary lg', onclick: () => next() }, `继续第 ${i + 1} 题`)));
  }

  async function next() {
    if (i >= items.length) return finish();
    const g = generation();
    noMic = !(await mic.open());          // reopen if it was closed by a pause / background
    if (!isCurrent(g)) return;
    const it = items[i];
    const isRespond = it.kind === 'respond';
    let showText = false;
    const textEl = h('p', { class: 'bubble-text blurred' }, it.say || '');
    const num = h('span', {}, win);
    const ringEl = h('div', { class: 'countdown', style: { '--dur': win + 's' } }, num);
    const status = h('div', { class: 'speak-status' }, isRespond ? '听…' : '准备…');
    const doneBtn = h('button', { class: 'btn ghost', disabled: true }, '说完了');
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, DOMAINS[it.domain] || it.domain), h('span', { class: 'muted sm' }, `${i + 1} / ${items.length}`)),
      isRespond
        ? h('div', { class: 'bubble' }, h('div', { class: 'bubble-who' }, '对方说'), textEl,
            h('div', { class: 'row gap' },
              h('button', { class: 'btn ghost sm', onclick: () => tts.speak(it.say, { settings }) }, icon('replay'), '再听'),
              h('button', { class: 'btn ghost sm', onclick: () => { showText = !showText; textEl.classList.toggle('blurred', !showText); } }, icon('eye'), '文字')))
        : h('div', { class: 'intent' }, h('div', { class: 'bubble-who' }, '用英语说'), h('p', { class: 'intent-zh' }, it.intent_zh)),
      h('div', { class: 'reflex-zone' }, ringEl, status, doneBtn),
      noMic ? h('p', { class: 'note' }, '麦克风不可用：开口时间无法测量，这一组只做出声练习和自评。') : null));

    let timer = 0, tickId = 0, take = null, finished = false, preTimer = 0;
    const untrack = track(reason => {
      finished = true;
      clearTimeout(timer); clearInterval(tickId); clearTimeout(preTimer);
      try { take && take.stop(); } catch (_) {}
      take = null;
      paused(reason);
    });

    const begin = () => {
      if (!isCurrent(g) || finished) return;
      const t0 = performance.now();
      ringEl.classList.add('run');
      status.textContent = '开口！';
      doneBtn.disabled = false;
      let left = win;
      tickId = setInterval(() => { left--; num.textContent = Math.max(0, left); if (left <= 0) clearInterval(tickId); }, 1000);
      timer = setTimeout(() => { if (!take || take.onset == null) { ringEl.classList.add('late'); status.textContent = '超过时间也没关系，说出来就好'; } }, win * 1000);
      const end = async () => {
        if (finished) return; finished = true;
        untrack();
        clearTimeout(timer); clearInterval(tickId);
        ringEl.classList.remove('run');
        const res = take ? await take.stop() : { measured: false, onsetMs: null, voicedSec: null };
        take = null;
        res.elapsedSec = (performance.now() - t0) / 1000;
        reveal(it, res);
      };
      doneBtn.onclick = end;
      if (!noMic) {
        take = mic.start({
          onOnset: ms => { take && (take.onset = ms); clearInterval(tickId); num.textContent = '✓'; status.textContent = `开口用时 ${(ms / 1000).toFixed(1)} 秒`; ringEl.classList.add(ms <= win * 1000 ? 'hit' : 'late'); },
          onLevel: v => ringEl.style.setProperty('--lvl', v.toFixed(2)),
          autoStopSilenceMs: 1600, maxMs: 20000, onAutoStop: end,
        });
      }
    };
    if (isRespond) tts.speak(it.say, { settings }).then(begin);
    else preTimer = setTimeout(begin, 700);
  }

  function reveal(it, res) {
    const measured = !!res.measured;
    const detected = measured && res.onsetMs != null;
    const onsetTxt = !measured ? '开口时间未测量（无麦克风）' : detected ? `开口用时 ${(res.onsetMs / 1000).toFixed(1)} 秒（实测）` : '没有检测到说话声';
    if (detected) onsets.push(res.onsetMs);
    mount(el, h('div', { class: 'card' },
      h('div', { class: 'row between' }, h('span', { class: 'tag' }, onsetTxt), h('span', { class: 'muted sm' }, `${i + 1} / ${items.length}`)),
      it.kind === 'respond' ? h('p', { class: 'quote' }, '“' + it.say + '”') : h('p', { class: 'quote' }, it.intent_zh),
      res.url ? h('button', { class: 'btn ghost sm', onclick: () => playUrl(res.url) }, icon('play'), '回放我的录音') : null,
      h('div', { class: 'versions' }, h('div', { class: 'label' }, '可以这样说'),
        it.answers.map(a => h('button', { class: 'version', onclick: () => tts.speak(a.text, { settings }) },
          h('span', { class: 'v-tone' }, a.tone), h('span', { class: 'v-text' }, a.text), icon('play')))),
      rateBar(async rating => {
        await log('attempt', it.id, {
          rating, mode: 'reflex',
          onsetMs: detected ? res.onsetMs : null,
          speakSec: detected ? Math.max(0.3, res.voicedSec || 0) : 0,
          estSec: measured ? 0 : Math.min(res.elapsedSec || 0, 60),
          measured,
        });
        if (rating === 'stuck' || rating === 'off') {
          await addStuck({ text: it.kind === 'respond' ? `回应：“${it.say}”` : it.intent_zh, answer: it.answers[0].text, sourceItemId: it.id, domain: it.domain });
        }
        i++; setTimeout(next, 250);
      })));
  }

  function finish() {
    const avg = onsets.length ? (onsets.reduce((a, b) => a + b, 0) / onsets.length / 1000).toFixed(1) : null;
    mount(el, h('div', { class: 'card center' },
      h('div', { class: 'eyebrow' }, '完成'),
      h('h2', {}, avg ? `平均开口用时 ${avg} 秒` : '这一组完成了'),
      h('p', { class: 'muted' }, avg ? `基于 ${onsets.length} 题实测数据。` : '这一组没有实测的开口时间。', '标为“不太对味”或“说不出来”的题已收进卡壳日志。'),
      h('button', { class: 'btn primary lg', onclick: () => onDone && onDone() }, '继续')));
  }
}
