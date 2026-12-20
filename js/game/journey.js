// Passport renderer: a travel journal with a route, a budget and an energy meter.
import { h, icon, mount } from '../ui.js';
import * as help from './help.js';

export function journeyRenderer(el, pack, { label = 'Passport' } = {}) {
  const cast = pack.cast || {};
  const handlers = {};
  const back = h('button', { class: 'icon-btn ghost', 'aria-label': 'Back', onclick: () => handlers.back && handlers.back() }, icon('back'));
  const diffBtn = h('button', { class: 'diff-pill' });
  const route = h('div', { class: 'route' });
  const budget = h('div', { class: 'res' }), energy = h('div', { class: 'res' });
  // Story mode (2.2): no route / budget / energy unless the pack has them
  const hasHud = !!((pack.stops && pack.stops.length) || (pack.resources && Object.keys(pack.resources).length));
  const story = h('div', { class: 'journal', onclick: () => handlers.tapAhead && handlers.tapAhead() });
  const composer = h('div', { class: 'composer' });
  mount(el, h('div', { class: 'journey-app' },
    h('header', { class: 'journey-head' }, back, h('div', { class: 'grow' }, h('div', { class: 'ep-when' }, pack.when ? label + ' · ' + pack.when : label), h('div', { class: 'ep-title' }, pack.title)), diffBtn),
    hasHud ? h('div', { class: 'hud' }, route, h('div', { class: 'res-row' }, budget, energy)) : null,
    story, composer));
  const end = () => requestAnimationFrame(() => { story.scrollTop = story.scrollHeight; });

  function paintHud(st) {
    if (!hasHud) return;
    const stops = pack.stops || [];
    const cur = stops.findIndex(s => s.id === st.stop);
    route.replaceChildren(...stops.flatMap((s, i) => [
      i ? h('span', { class: 'leg' + (i <= cur ? ' done' : '') }) : null,
      h('span', { class: 'stop' + (i < cur ? ' done' : i === cur ? ' here' : '') }, h('i'), h('b', {}, s.name)),
    ]).filter(Boolean));
    budget.replaceChildren(h('span', { class: 'lbl' }, 'Budget'), h('b', {}, ((c, n) => c.length > 1 ? n + ' ' + c : c + n)(pack.currency || '€', st.res.budget ?? 0)));
    const e = st.res.energy ?? 0;
    energy.replaceChildren(h('span', { class: 'lbl' }, 'Energy'), h('span', { class: 'pips' }, [0, 1, 2, 3, 4].map(i => h('i', { class: i < e ? 'on' : '' }))));
  }
  function chips(x) {
    if (!x || !x.length || !handlers.chipsOn) return null;
    return h('div', { class: 'chips' }, x.map(id => h('button', { class: 'chip', onclick: ev => { ev.stopPropagation(); handlers.phrase && handlers.phrase(id); } }, h('span', {}, '✦'), handlers.phraseText ? handlers.phraseText(id) : id)));
  }
  function para(e, cls) {
    const { tr, gl } = help.helpFor(e);
    const p = h('p', { class: cls || null }, help.lineNodes(e.text, gl, { where: pack.title }));
    const t = help.trLine(tr);
    help.tapToTranslate(p, t);
    return [p, t];
  }
  function entryEl(e) {
    if (e.k === 'scene') return h('div', { class: 'narr' }, para(e), chips(help.chipIds(e.x, help.helpFor(e).gl)));
    if (e.k === 'msg') {
      const c = cast[e.from] || { name: e.from, color: '#888' };
      const mail = e.n && pack.nodes && pack.nodes[e.n] && pack.nodes[e.n].mail;
      if (mail) return h('div', { class: 'mail' },   // an email: sender, subject, body
        h('div', { class: 'mail-head' }, h('span', { class: 'av', style: { background: c.color } }, c.name[0]), h('div', { class: 'grow' }, h('b', {}, c.name), mail.subject ? h('div', { class: 'mail-subj' }, mail.subject) : null), h('span', { class: 'mail-tag' }, mail.via || 'Email')),
        para(e), chips(help.chipIds(e.x, help.helpFor(e).gl)));
      return h('div', { class: 'line them' }, h('span', { class: 'who', style: { color: c.color } }, c.name), para(e), chips(help.chipIds(e.x, help.helpFor(e).gl)));
    }
    if (e.k === 'me' && e.n && pack.nodes && pack.nodes[e.n] && pack.nodes[e.n].take) return h('div', { class: 'narr soft take-log' }, h('span', { class: 'think' }, 'You take it as'), para(e));
    if (e.k === 'me') return h('div', { class: 'line me' }, h('span', { class: 'who' }, 'Narak'), para(e, e.own ? 'own' : ''), e.own ? h('span', { class: 'own-tag' }, 'your own words') : null);
    if (e.k === 'event') return h('div', { class: 'event-card' }, h('span', {}, 'Event card'), h('b', {}, e.title));
    if (e.k === 'read') return h('div', { class: 'narr soft' }, h('p', {}, '✎ You read it as: ' + (e.opts[e.pick] ? e.opts[e.pick].text : '')));
    if (e.k === 'wait') return h('div', { class: 'narr soft' }, h('p', {}, e.label));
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
    update(st) { paintHud(st); },
    add(e, { animate }) { const n = entryEl(e); if (!n) return; if (animate) n.classList.add('pop'); story.append(n); end(); },
    typing(from) {
      const c = cast[from] || { name: from };
      const t = h('div', { class: 'line them typing' }, h('span', { class: 'who' }, c.name), h('p', {}, h('i'), h('i'), h('i')));
      story.append(t); end();
      return () => t.remove();
    },
    note(text) { story.append(h('div', { class: 'narr soft' }, h('p', {}, text))); },
    composer(content) { mount(composer, content); end(); },
    ending(n, actions, takes) {
      const recap = takes && takes.length ? h('div', { class: 'takes' }, h('div', { class: 'takes-head' }, 'Between the lines'),
        takes.map(t => h('div', { class: 'take-item' + (t.hit ? ' hit' : '') },
          t.said ? h('p', { class: 'said' }, '“' + t.said + '”') : null,
          h('div', { class: 'take-row' }, h('span', { class: 'lbl' }, 'You took it as'), h('span', {}, t.took), help.trLine(t.tookTr)),
          h('div', { class: 'take-row' }, h('span', { class: 'lbl' }, t.hit ? 'Spot on — they meant' : 'What they meant'), h('span', {}, t.meant), help.trLine(t.meantTr))))) : null;
      mount(composer, h('div', { class: 'ending' + (n.hidden ? ' hidden-end' : '') },
        h('div', { class: 'end-kicker' }, n.hidden ? 'Hidden ending unlocked' : hasHud ? 'Trip complete' : 'Ending unlocked'),
        h('h2', {}, n.title), h('p', {}, n.text), recap,
        h('div', { class: 'end-actions' }, actions.map(a => h('a', { class: 'btn ' + (a.primary ? 'primary' : 'ghost'), href: a.go }, a.label)))));
      end();
    },
  };
}
