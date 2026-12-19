// Unmute · recording, speech-onset detection, playback.
// Works without speech recognition: recording + playback + self-rating is the base layer.
import { trackAudio } from './lifecycle.js';
let ctx = null;
export function audioCtx() {
  if (!ctx) {
    const C = window.AudioContext || window.webkitAudioContext;
    if (C) ctx = new C();
  }
  if (ctx && ctx.state === 'suspended') ctx.resume().catch(() => {});
  return ctx;
}

export const micState = { available: !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia), denied: false };

function pickMime() {
  if (!window.MediaRecorder) return null;
  for (const m of ['audio/mp4', 'audio/webm;codecs=opus', 'audio/webm', 'audio/aac']) {
    try { if (MediaRecorder.isTypeSupported(m)) return m; } catch (_) {}
  }
  return '';
}

/** A microphone session keeps one stream open (e.g. through a reflex drill) and records many takes. */
export class MicSession {
  constructor() { this.stream = null; }
  async open() {
    if (this.stream) return true;
    if (!micState.available) return false;
    try {
      this.stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
      micState.denied = false;
      return true;
    } catch (e) {
      micState.denied = true;
      return false;
    }
  }
  close() { if (this.stream) { this.stream.getTracks().forEach(t => t.stop()); this.stream = null; } }

  /**
   * Start a take. Options: onLevel(0..1), onOnset(ms), autoStopSilenceMs, maxMs.
   * Returns {stop(): Promise<Take>, startedAt}. Take = {blob,url,durationSec,onsetMs,voicedSec}
   */
  start(opts = {}) {
    const { onLevel, onOnset, onAutoStop, autoStopSilenceMs = 0, maxMs = 90000 } = opts;
    const stream = this.stream;
    const mime = pickMime();
    let rec = null, chunks = [];
    if (stream && mime !== null) {
      try { rec = new MediaRecorder(stream, mime ? { mimeType: mime } : undefined); } catch (_) { rec = null; }
    }
    if (rec) { rec.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); }; rec.start(250); }

    const t0 = performance.now();
    let autoFired = false;
    let onsetMs = null, voicedMs = 0, lastVoice = null, raf = 0, stopped = false, noise = 0.01, frames = 0;
    let analyser = null, buf = null, src = null;
    const ac = stream ? audioCtx() : null;
    if (ac && stream) {
      try {
        src = ac.createMediaStreamSource(stream);
        analyser = ac.createAnalyser(); analyser.fftSize = 1024;
        src.connect(analyser);
        buf = new Float32Array(analyser.fftSize);
      } catch (_) { analyser = null; }
    }
    let lastT = t0;
    const tick = () => {
      if (stopped) return;
      const now = performance.now();
      if (analyser) {
        analyser.getFloatTimeDomainData(buf);
        let sum = 0; for (let i = 0; i < buf.length; i++) sum += buf[i] * buf[i];
        const rms = Math.sqrt(sum / buf.length);
        frames++;
        if (frames < 12) noise = Math.max(noise, rms * 0.9);   // first ~200ms: learn the room
        const thr = Math.max(0.018, noise * 2.6);
        const voiced = rms > thr;
        if (voiced) {
          if (onsetMs === null) { onsetMs = Math.round(now - t0); onOnset && onOnset(onsetMs); }
          voicedMs += now - lastT; lastVoice = now;
        }
        onLevel && onLevel(Math.min(1, rms / 0.12));
        if (!autoFired && autoStopSilenceMs && onsetMs !== null && lastVoice && now - lastVoice > autoStopSilenceMs) { autoFired = true; onAutoStop && onAutoStop(); }
      }
      if (!autoFired && now - t0 > maxMs) { autoFired = true; onAutoStop && onAutoStop(); }
      lastT = now;
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);

    let stopP = null;
    const stop = () => stopP || (stopP = new Promise(resolve => {
      stopped = true;
      cancelAnimationFrame(raf);
      try { src && src.disconnect(); } catch (_) {}
      const durationSec = (performance.now() - t0) / 1000;
      const finish = () => {
        const blob = chunks.length ? new Blob(chunks, { type: (rec && rec.mimeType) || mime || 'audio/mp4' }) : null;
        resolve({
          blob, url: blob ? URL.createObjectURL(blob) : null, durationSec,
          // measured = speech-onset detector was running. Without it we report NO speaking time
          // (only elapsed time), so estimates never pollute the statistics.
          measured: !!analyser, onsetMs: analyser ? onsetMs : null,
          voicedSec: analyser ? voicedMs / 1000 : null, hasAudio: !!blob,
        });
      };
      if (rec && rec.state !== 'inactive') { rec.onstop = finish; try { rec.stop(); } catch (_) { finish(); } }
      else finish();
    }));
    return { stop, startedAt: t0 };
  }
}

export function playUrl(url) {
  return new Promise(resolve => {
    if (!url) return resolve();
    const a = trackAudio(new Audio(url));
    a.onended = resolve; a.onpause = resolve; a.onerror = resolve;
    a.play().catch(resolve);
  });
}
