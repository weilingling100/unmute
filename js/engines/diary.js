// Voice diary: free speaking, saved and replayable; compare with your older self.
import { h, icon, mount, fmtDate } from '../ui.js';
import { speakBox } from '../speak.js';
import { playUrl } from '../audio.js';
import { log, saveRecording, recordings } from '../data.js';

const TOPICS = [
  'What was the best part of your day?', 'Tell me about a student who surprised you recently.',
  'Describe the view from your window right now.', 'What are you looking forward to this week?',
  'Talk about a place you want to travel to and why.', 'What is something small that made you happy today?',
  'Describe a conversation you had today, in English.', 'What would you do with a completely free day?',
  'Tell me about a mistake you learned from.', 'What do you miss most about home?',
];

export async function runDiary(el, { target = 60, onDone }) {
  const topic = TOPICS[Math.floor(Date.now() / 86400000) % TOPICS.length];
  const past = await recordings('diary');
  const oldest = past.length >= 3 ? past[past.length - 1] : null;
  let last = null;
  const doneBtn = h('button', { class: 'btn primary', disabled: true, onclick: async () => {
    doneBtn.disabled = true;
    if (last.take && last.take.blob) await saveRecording('diary', last.take.blob, { seconds: Math.round(last.take.durationSec), topic });
    await log('diary', null, { speakSec: last.speakSec, estSec: last.estSec, measured: last.measured, topic, hasAudio: !!(last.take && last.take.blob) });
    onDone && onDone();
  } }, '保存并完成');

  mount(el, h('div', { class: 'card' },
    h('div', { class: 'eyebrow' }, '声音日记'),
    h('h2', {}, `自由说大约 ${target} 秒`),
    h('p', { class: 'topic' }, topic),
    h('p', { class: 'muted sm' }, '不计时，也不评分。想说什么都可以，话题只是起点。不满意可以重录，保存的是最后一次。'),
    speakBox({ settings: { capability: 'basic' }, label: '点按开始说', onResult: r => { last = r; doneBtn.disabled = false; } }),
    oldest ? h('div', { class: 'note' }, `想听听 ${fmtDate(oldest.createdAt)} 的自己吗？`,
      h('button', { class: 'btn ghost sm', onclick: () => playUrl(URL.createObjectURL(oldest.blob)) }, icon('play'), '播放最早的日记')) : null,
    h('div', { class: 'row end' }, doneBtn)));
}

export async function diaryList(el) {
  const list = await recordings('diary');
  if (!list.length) return mount(el, h('p', { class: 'muted' }, '还没有声音日记。'));
  mount(el, h('div', { class: 'list' }, list.map(r => h('div', { class: 'list-item' },
    h('div', {}, h('b', {}, fmtDate(r.createdAt)), h('div', { class: 'muted sm' }, (r.topic || '') + (r.seconds ? ` · ${r.seconds} 秒` : ''))),
    h('button', { class: 'icon-btn', 'aria-label': '播放', onclick: () => playUrl(URL.createObjectURL(r.blob)) }, icon('play'))))));
}
