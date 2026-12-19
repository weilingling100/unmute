// Unmute · system text-to-speech (offline) and browser speech recognition (optional layer)
const synth = window.speechSynthesis || null;
let voices = [];
const PREFERRED = ['Samantha', 'Ava', 'Allison', 'Susan', 'Zoe', 'Evan', 'Nathan', 'Tom', 'Alex', 'Aaron', 'Nicky', 'Google US English', 'Microsoft Aria', 'Microsoft Guy', 'Microsoft Jenny'];

function loadVoices() {
  if (!synth) return [];
  const all = synth.getVoices();
  const us = all.filter(v => /en[-_]US/i.test(v.lang));
  const rank = v => { const i = PREFERRED.findIndex(p => v.name.includes(p)); return (i < 0 ? 99 : i) - (/enhanced|premium|natural/i.test(v.name) ? 50 : 0); };
  voices = (us.length ? us : all.filter(v => /^en/i.test(v.lang))).sort((a, b) => rank(a) - rank(b));
  return voices;
}
if (synth) { loadVoices(); synth.addEventListener && synth.addEventListener('voiceschanged', loadVoices); }

export const tts = {
  available: !!synth,
  voices() { return voices.length ? voices : loadVoices(); },
  pick(name, fallbackIndex = 0) {
    const list = this.voices();
    return list.find(v => v.name === name) || list[fallbackIndex] || list[0] || null;
  },
  /** speak(text, {voice: 'A'|'B', rate}) → resolves when finished (or fails silently) */
  speak(text, { voice = 'A', rate = 1, settings = {} } = {}) {
    return new Promise(resolve => {
      if (!synth || !text) return resolve(false);
      try {
        synth.cancel();
        const u = new SpeechSynthesisUtterance(text);
        const v = voice === 'B' ? this.pick(settings.voiceB, 1) : this.pick(settings.voiceA, 0);
        if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
        u.rate = Math.max(0.5, Math.min(1.5, rate * (settings.rate || 1)));
        let done = false;
        const fin = ok => { if (!done) { done = true; resolve(ok); } };
        u.onend = () => fin(true); u.onerror = () => fin(false);
        synth.speak(u);
        setTimeout(() => fin(false), 2500 + text.length * 120); // safety: iOS sometimes never fires onend
      } catch (_) { resolve(false); }
    });
  },
  stop() { try { synth && synth.cancel(); } catch (_) {} },
};

const SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;

export const recognizer = {
  available: !!SR,
  /** Start listening. Returns {stop(): Promise<{text, ok, error}>}. Never throws. */
  start({ onPartial } = {}) {
    if (!SR) return { stop: async () => ({ text: '', ok: false, error: 'unsupported' }) };
    let r, finalText = '', interim = '', error = null, ended = false, endResolve;
    const endP = new Promise(res => { endResolve = res; });
    try {
      r = new SR();
      r.lang = 'en-US'; r.interimResults = true; r.continuous = true; r.maxAlternatives = 1;
      r.onresult = ev => {
        interim = '';
        for (let i = ev.resultIndex; i < ev.results.length; i++) {
          const res = ev.results[i];
          if (res.isFinal) finalText += ' ' + res[0].transcript; else interim += ' ' + res[0].transcript;
        }
        onPartial && onPartial((finalText + ' ' + interim).trim());
      };
      r.onerror = ev => { error = ev.error || 'error'; };
      r.onend = () => { ended = true; endResolve(); };
      r.start();
    } catch (e) {
      error = 'start-failed';
      ended = true; endResolve();
    }
    return {
      stop: async () => {
        if (!ended) { try { r.stop(); } catch (_) {} }
        await Promise.race([endP, new Promise(res => setTimeout(res, 1800))]);
        const text = (finalText + ' ' + interim).replace(/\s+/g, ' ').trim();
        return { text, ok: !!text, error };
      },
    };
  },
};
