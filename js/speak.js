// Unmute · the shared "speak" component.
// Layers: (1) speech recognition if enabled and working → (2) recording + playback → (3) no mic: say it aloud, then self-rate.
// Speaking time is only counted when it was actually measured by the onset detector.
import { h, icon } from './ui.js';
import { MicSession, micState, playUrl, audioCtx } from './audio.js';
import { recognizer, tts } from './speech.js';
import { RATINGS } from './store.js';
import { track, onStopAll, generation, isCurrent } from './lifecycle.js';

export const mic = new MicSession();
onStopAll(() => { tts.stop(); mic.close(); });
let activeKeyHandler = null;

/** Accumulates measured speaking seconds and (separately) unmeasured elapsed seconds. */
export function tally() {
  let speak = 0, est = 0, n = 0;
  return {
    add(r) { if (!r) return; speak += r.speakSec || 0; est += r.estSec || 0; n++; },
    get count() { return n; },
    data() { return { speakSec: Math.round(speak * 10) / 10, estSec: Math.round(est * 10) / 10 }; },
  };
}

/**
 * speakBox({settings, label, onResult, onStart}) → element
 * onResult({take, transcript, srTried, srOk, measured, speakSec, estSec, noSpeech, elapsedSec})
 */
export function speakBox({ settings, label = '点按开始说', onResult, onStart }) {
  const useSR = settings.capability === 'speech' && recognizer.available;
  const root = h('div', { class: 'speak' });
  const btn = h('button', { class: 'mic-btn', 'aria-label': label });
  const ring = h('span', { class: 'mic-ring' });
  btn.append(ring, icon('mic'));
  const status = h('div', { class: 'speak-status' }, label);
  const live = h('div', { class: 'speak-live' });
  const after = h('div', { class: 'speak-after' });
  root.append(btn, status, live, after);

  let take = null, sr = null, t0 = 0, recording = false, noMic = false, untrack = null, busy = false;

  const resetButton = () => {
    root.classList.remove('rec');
    btn.replaceChildren(ring, icon('mic'));
    ring.style.setProperty('--lvl', 0);
  };

  function cancel(reason) {
    if (!recording) return;
    recording = false;
    try { take && take.stop(); } catch (_) {}
    try { sr && sr.stop(); } catch (_) {}
    take = null; sr = null;
    resetButton();
    live.textContent = '';
    status.textContent = reason === 'background' ? '应用切到了后台，录音已停止。点按重新开始' : label;
  }

  async function start() {
    if (busy) return;
    busy = true;
    const g = generation();
    audioCtx();
    after.innerHTML = ''; live.textContent = '';
    onStart && onStart();
    const ok = await mic.open();
    busy = false;
    if (!isCurrent(g) || !document.body.contains(root)) { if (ok) mic.close(); return; }
    noMic = !ok;
    t0 = performance.now();
    recording = true;
    untrack = track(cancel);
    root.classList.add('rec');
    btn.replaceChildren(ring, icon('stop'));
    if (noMic) {
      status.textContent = '麦克风不可用：请出声说完，然后点按结束';
    } else {
      status.textContent = '正在听…说完点按结束';
      take = mic.start({ onLevel: v => ring.style.setProperty('--lvl', v.toFixed(2)) });
    }
    sr = useSR ? recognizer.start({ onPartial: t => { live.textContent = t; } }) : null;
  }

  async function stop() {
    if (!recording) return;
    recording = false;
    untrack && untrack();
    resetButton();
    status.textContent = '处理中…';
    const elapsedSec = (performance.now() - t0) / 1000;
    const [t, r] = await Promise.all([take ? take.stop() : null, sr ? sr.stop() : null]);
    take = null; sr = null;
    const measured = !!(t && t.measured);
    const noSpeech = measured && t.onsetMs == null;
    const result = {
      take: t, transcript: r ? r.text : '', srTried: !!r, srOk: !!(r && r.ok), elapsedSec, measured, noSpeech,
      speakSec: measured && !noSpeech ? Math.max(0.3, t.voicedSec || 0) : 0,
      estSec: measured ? 0 : Math.min(elapsedSec, 60),   // unmeasured: kept apart, never counted as speaking time
    };
    renderAfter(result);
    status.textContent = '再说一遍？点按麦克风重录';
    onResult && onResult(result);
  }

  function renderAfter(res) {
    after.innerHTML = '';
    if (res.srTried) {
      if (res.srOk) after.append(h('div', { class: 'transcript' }, h('span', { class: 'tag' }, '语音识别文字 · 仅供参考'), h('p', {}, res.transcript)));
      else after.append(h('div', { class: 'note warn' }, '这次没能识别出文字，已改为“回放 + 自评”，练习照常继续。'));
    }
    if (res.noSpeech) after.append(h('div', { class: 'note warn' }, '没有检测到说话声。如果你确实说了，可能是音量太低；这次不计入开口时间。'));
    if (res.take && res.take.url) {
      after.append(h('button', { class: 'btn ghost sm', onclick: () => playUrl(res.take.url) }, icon('play'), '回放我的录音'));
    } else if (noMic || micState.denied) {
      after.append(h('div', { class: 'note' }, '没有麦克风数据：这次只记录用时，不计入实测开口时间。请根据你刚才说的内容自评。'));
    }
  }

  btn.addEventListener('click', () => (recording ? stop() : start()));
  if (activeKeyHandler) document.removeEventListener('keydown', activeKeyHandler);
  activeKeyHandler = e => {
    if (e.code !== 'Space' || e.target.closest('input,textarea,select,button')) return;
    if (!document.body.contains(root)) return;
    e.preventDefault(); btn.click();
  };
  document.addEventListener('keydown', activeKeyHandler);
  return root;
}

/** Self-rating bar. onRate(ratingKey) */
export function rateBar(onRate, keys = ['easy', 'good', 'off', 'stuck']) {
  return h('div', { class: 'rate' },
    h('div', { class: 'rate-q' }, '这次说得怎么样？（自评）'),
    h('div', { class: 'rate-row' }, keys.map(k => h('button', { class: 'rate-btn r-' + k, onclick: e => {
      e.currentTarget.parentElement.querySelectorAll('button').forEach(b => b.disabled = true);
      e.currentTarget.classList.add('picked');
      onRate(k);
    } }, h('b', {}, RATINGS[k].label), h('small', {}, RATINGS[k].hint)))));
}

/**
 * Output gate: shows `content` only after the learner has spoken (gate.open()) or chosen to skip.
 * Skipping is allowed but recorded.
 */
export function outputGate({ content, skipLabel = '跳过这一步', hint = '先开口说一遍，再继续。', onSkip }) {
  const wrap = h('div', { class: 'gate' });
  const lock = h('div', { class: 'gate-lock' }, h('span', { class: 'muted sm' }, hint),
    h('button', { class: 'link', onclick: () => { onSkip && onSkip(); open(); } }, skipLabel));
  const holder = h('div', { class: 'hidden' }, content);
  wrap.append(lock, holder);
  function open() { lock.remove(); holder.classList.remove('hidden'); }
  return { el: wrap, open };
}
