// Unmute · AI mode extension point (phase 3). Not used in v1: no paid API is ever called.
// When AI mode is added, implement these functions and keep the return shapes.
// Engines already degrade gracefully when they return null.

/**
 * Pragmatic feedback on one spoken attempt.
 * @returns {Promise<null | {
 *   meaning: 'clear'|'partly'|'unclear',
 *   register: string,          // e.g. "a bit too blunt for your dean"
 *   naturalness: string,
 *   versions: {tone: string, text: string}[],
 *   stuckItems: {text: string, answer: string}[]
 * }>}
 */
export async function feedback(/* { intent_zh, target, transcript, settings } */) { return null; }

/** Free conversation turn with a scene character. */
export async function reply(/* { scene, character, history, transcript, settings } */) { return null; }

/** Generate a content pack draft from a description (validated by schema.js before import). */
export async function draftPack(/* { description, type, settings } */) { return null; }

export const aiAvailable = () => false;
