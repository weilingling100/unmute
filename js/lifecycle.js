// Unmute · lifecycle: one place that stops everything that might still be running
// (story timers, pending prompts) when you leave a page.
const disposers = new Set();
const audios = new Set();
let gen = 0;

/** Register a cleanup function. Returns an unregister function. */
export function track(fn) { disposers.add(fn); return () => disposers.delete(fn); }

/** Current generation; anything started under an older generation must not start new work. */
export const generation = () => gen;
export const isCurrent = g => g === gen;

/** Track an <audio> element so it can be paused on cleanup. */
export function trackAudio(a) { audios.add(a); a.addEventListener('ended', () => audios.delete(a)); return a; }

let hooks = [];
/** Extra global stoppers (tts, mic) registered by other modules to avoid import cycles. */
export function onStopAll(fn) { hooks.push(fn); }

export function stopAll(reason = 'leave') {
  gen++;
  for (const d of [...disposers]) { try { d(reason); } catch (_) {} }
  disposers.clear();
  for (const a of audios) { try { a.pause(); a.src = ''; } catch (_) {} }
  audios.clear();
  for (const h of hooks) { try { h(reason); } catch (_) {} }
}

export const activeCount = () => disposers.size;

// v2: nothing records audio any more, so going to the background no longer stops the story.
