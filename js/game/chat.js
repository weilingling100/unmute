// Text Me renderer: a phone-style messenger with one tab per conversation.
import { h, icon, mount } from '../ui.js';
import * as help from './help.js';

const initials = n => (n || '?').replace(/[^A-Za-z]/g, '').slice(0, 1).toUpperCase() || '#';

export function chatRenderer(el, pack) {
  const threads = pack.threads || {};
  const cast = pack.cast || {};
  const panes = {}, tabs = {};
  let active = null, st = null;
  const handlers = {};

  const back = h('button', { class: 'icon-btn ghost', 'aria-label': 'Back', onclick: () => handlers.back && handlers.back() }, icon('back'));
  const diffBtn = h('button', { class: 'diff-pill' });
  const tabRow = h('div', { class: 'thread-tabs', role: 'tablist' });
  const banner = h('div', { class: 'banner', 'aria-live': 'polite' });
  const scroller = h('div', { class: 'chat-scroll', onclick: () => handlers.tapAhead && handlers.tapAhead() });
  const composer = h('div', { class: 'composer' });
  const meta = h('div', { class: 'chat-meta' }, h('div', { class: 'ep-when' }, pack.when || ''), h('div', { class: 'ep-title' }, pack.title));

  mount(el, h('div', { class: 'chat-app' },
    h('header', { class: 'chat-head' }, back, h('div', { class: 'grow' }, meta), diffBtn),
    tabRow, banner, scroller, composer));

  const titleOf = id => {
    const t = threads[id] || { title: id };
    const f = st ? { ...st.world, ...st.flags } : {};
    return t.after && f[t.after.flag] ? t.after.title : t.title;
  };
  const colorOf = id => (threads[id] && threads[id].color) || (cast[id] && cast[id].color) || '#888';

  function ensure(th) {
    th = th || Object.keys(threads)[0] || 'main';
    if (!panes[th]) {
      panes[th] = h('div', { class: 'pane', 'data-th': th });
      scroller.append(panes[th]);
      tabs[th] = h('button', { class: 'thread-tab', role: 'tab', onclick: e => { e.stopPropagation(); show(th); } },
        h('span', { class: 'av', style: { background: colorOf(th) } }, initials(titleOf(th))),
        h('span', { class: 'tname' }, titleOf(th)), h('span', { class: 'dot' }));
      tabRow.append(tabs[th]);
    }
    return th;
  }
  function show(th) {
    active = th;
    for (const [k, p] of Object.entries(panes)) p.hidden = k !== th;
    for (const [k, t] of Object.entries(tabs)) { t.classList.toggle('on', k === th); if (k === th) t.classList.remove('unread'); }
    end();
  }
  function end() { requestAnimationFrame(() => { scroller.scrollTop = scroller.scrollHeight; }); }
  function refreshTitles() { for (const [k, t] of Object.entries(tabs)) { t.querySelector('.tname').textContent = titleOf(k); t.querySelector('.av').textContent = initials(titleOf(k)); } }

  function chips(x) {
    if (!x || !x.length || !handlers.chipsOn) return null;
    return h('div', { class: 'chips' }, x.map(id => h('button', { class: 'chip', onclick: e => { e.stopPropagation(); handlers.phrase && handlers.phrase(id); } }, h('span', {}, '✦'), handlers.phraseText ? handlers.phraseText(id) : id)));
  }

  // a bubble with tappable chunks; tapping the bubble itself shows the line in Chinese
  function bubble(e, cls) {
    const { tr, gl } = help.helpFor(e);
    const b = h('div', { class: 'bubble' + (cls || '') }, help.lineNodes(e.text, gl, { where: pack.title }));
    const t = help.trLine(tr);
    help.tapToTranslate(b, t);
    return [b, t];
  }
  function entryEl(e) {
    if (e.k === 'msg') {
      const who = cast[e.from] ? cast[e.from].name : e.from;
      const group = threads[e.th] && threads[e.th].group;   // group chats show who is talking
      return h('div', { class: 'row-msg them' }, group ? h('span', { class: 'sender', style: { color: colorOf(e.from) } }, who) : null,
        bubble(e), chips(help.chipIds(e.x, help.helpFor(e).gl)), group ? null : h('span', { class: 'sr' }, who));
    }
    if (e.k === 'me') return h('div', { class: 'row-msg me' }, bubble(e, e.own ? ' own' : ''), e.own ? h('span', { class: 'own-tag' }, 'your own words') : null);
    if (e.k === 'wait') return h('div', { class: 'divider' }, e.label);
    if (e.k === 'read') return h('div', { class: 'thought' }, '✎ You read it as: ', h('i', {}, e.opts[e.pick] ? e.opts[e.pick].text : ''));
    if (e.k === 'scene') { const { tr, gl } = help.helpFor(e); return h('div', { class: 'divider' }, h('div', {}, help.lineNodes(e.text, gl, { where: pack.title })), help.trLine(tr)); }
    if (e.k === 'event') return h('div', { class: 'divider' }, e.title);
    return null;
  }

  return {
    onBack(fn) { handlers.back = fn; },
    onTapAhead(fn) { handlers.tapAhead = fn; },
    onPhrase(fn) { handlers.phrase = fn; },
    setChips(on, textFn) { handlers.chipsOn = on; handlers.phraseText = textFn; },
    setDiff(d, onChange) {
      const order = ['easy', 'normal', 'challenge'], label = { easy: 'Easy', normal: 'Normal', challenge: 'Challenge' };
      const paint = () => { diffBtn.textContent = label[d]; diffBtn.dataset.d = d; };
      paint();
      diffBtn.onclick = () => { d = order[(order.indexOf(d) + 1) % 3]; paint(); onChange(d); };
    },
    update(state) { st = state; refreshTitles(); },
    add(e, { animate }) {
      const th = ensure(e.th);
      const node = entryEl(e);
      if (!node) return;
      if (animate) node.classList.add('pop');
      panes[th].append(node);
      if (active !== th) {
        if (animate && active) {
          banner.replaceChildren(h('span', { class: 'av', style: { background: colorOf(th) } }, initials(titleOf(th))), h('b', {}, titleOf(th)), h('span', {}, e.text || ''));
          banner.classList.add('show');
          setTimeout(() => banner.classList.remove('show'), 2200);
        }
        show(th);
      }
      end();
    },
    typing(from, th) {
      th = ensure(th);
      if (active !== th) show(th);
      const t = h('div', { class: 'row-msg them typing' }, h('div', { class: 'bubble' }, h('i'), h('i'), h('i')));
      panes[th].append(t); end();
      return () => t.remove();
    },
    note(text) { const th = active || ensure(null); panes[th].append(h('div', { class: 'divider soft' }, text)); },
    composer(content) { mount(composer, content); end(); },
    ending(n, actions) {
      mount(composer, h('div', { class: 'ending' + (n.hidden ? ' hidden-end' : '') },
        h('div', { class: 'end-kicker' }, n.hidden ? 'Hidden ending unlocked' : 'Ending unlocked'),
        h('h2', {}, n.title), h('p', {}, n.text),
        h('div', { class: 'end-actions' }, actions.map(a => h('a', { class: 'btn ' + (a.primary ? 'primary' : 'ghost'), href: a.go }, a.label)))));
      end();
    },
  };
}
