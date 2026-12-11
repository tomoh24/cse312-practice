(() => {
'use strict';
const KEY = 'p312.v1';
const EXAM = new Date('2026-12-14T12:30:00-08:00');
const COLORS = {counting:'#d2463c',probability:'#2f6fe0',expectation:'#2f9e5b',discrete:'#c98a1b',continuous:'#8a4fd0',clt:'#0f8b8d',joint:'#d6672a',bounds:'#5b6472',mle:'#b0367a',markov:'#3b7d3b'};

let DB = {topics: [], problems: []};
let S = load();
let listCtx = [];          // ids of the current list, for prev/next
const $ = (s, el = document) => el.querySelector(s);
const esc = v => String(v).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

function load(){
  let s = {};
  try { s = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { s = {}; }
  return Object.assign({status:{}, pinned:{}, notes:{}, recent:[], solvedLog:[], hints:{}, sol:{}, firstSeen:{}, session:null}, s);
}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
const dayKey = d => d.getFullYear() + '-' + String(d.getMonth()+1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0');
const byId = id => DB.problems.find(p => p.id === id);
const topic = id => DB.topics.find(t => t.id === id);
const status = id => S.status[id] || 'new';
/* Topic icons: 24×24 line glyphs, drawn in white on the glossy topic tile */
const ICONS = {
  counting:   '<path d="M5 5v14M9 5v14M13 5v14M17 5v14"/><path d="M3 16L20 8"/>',
  probability:'<rect x="4" y="4" width="16" height="16" rx="4"/><circle cx="9" cy="9" r="1.3" fill="currentColor" stroke="none"/><circle cx="15" cy="15" r="1.3" fill="currentColor" stroke="none"/><circle cx="15" cy="9" r="1.3" fill="currentColor" stroke="none"/><circle cx="9" cy="15" r="1.3" fill="currentColor" stroke="none"/>',
  expectation:'<path d="M4 9h16"/><path d="M12 9v9"/><path d="M8.5 18h7"/><path d="M6 9l-2.5 5h5z"/><path d="M18 9l-2.5 5h5z"/>',
  discrete:   '<path d="M4 20h16"/><path d="M6.5 20v-6M10.5 20V7M14.5 20v-9M18.5 20v-4"/>',
  continuous: '<path d="M3 19c3 0 4-11 9-11s6 11 9 11"/><path d="M3 19h18"/>',
  clt:        '<path d="M17.5 5H6.5l5.5 7-5.5 7h11"/>',
  joint:      '<path d="M4 4v16h16"/><circle cx="9" cy="14" r="1.3" fill="currentColor" stroke="none"/><circle cx="12" cy="10" r="1.3" fill="currentColor" stroke="none"/><circle cx="15" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="17" cy="7" r="1.3" fill="currentColor" stroke="none"/>',
  bounds:     '<path d="M15 12.6c2 2.9 3.9 4.9 6 5.4V19h-6z" fill="currentColor" stroke="none" opacity=".6"/><path d="M3 19c3 0 4-12 8-12 3 0 5 8 10 11"/><path d="M15 5v14"/><path d="M3 19h18"/>',
  mle:        '<path d="M3 19c3.5 0 5-12 9-12s5.5 12 9 12"/><path d="M12 3v4"/><circle cx="12" cy="7" r="2"/>',
  markov:     '<circle cx="6" cy="7" r="2.5"/><circle cx="18" cy="7" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8.5 7h7"/><path d="M16.8 9.2l-3.6 6.6"/><path d="M10.8 15.8L7.2 9.2"/><path d="M13 5l2.5 2-2.5 2"/>'
};
const tile = (p, lg) => { const tid = p.topic || p.id, t = topic(tid);
  return `<span class="tile${lg?' lg':''}" style="--tc:${COLORS[tid]}" title="${esc(t.name)}" aria-label="${esc(t.name)}" role="img"><svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[tid] || ''}</svg></span>`; };
const stBadge = id => { const s = status(id); return `<span class="st ${s}">${s==='solved'?'Solved':s==='review'?'Review':'New'}</span>`; };
const math = el => { if (window.renderMathInElement) { try { renderMathInElement(el, {delimiters:[{left:'\\(',right:'\\)',display:false},{left:'\\[',right:'\\]',display:true}], throwOnError:false}); } catch (e) {} } };

function setStatus(id, s){
  const before = status(id);
  if (S.status[id] === s) delete S.status[id]; else S.status[id] = s;
  if (status(id) === 'solved' && before !== 'solved') S.solvedLog.push({id, d: dayKey(new Date())});
  if (before === 'solved' && status(id) !== 'solved') S.solvedLog = S.solvedLog.filter(x => x.id !== id);
  save();
}
function touch(id){ if (!S.firstSeen[id]) S.firstSeen[id] = dayKey(new Date()); S.recent = [id, ...S.recent.filter(x => x !== id)].slice(0, 8); save(); }

/* ── Sidebar ───────────────────────────────────── */
function renderSide(route){
  document.querySelectorAll('#nav a').forEach(a => a.classList.toggle('on', a.dataset.view === route.view && !route.topic));
  $('#side-topics').innerHTML = DB.topics.map(t => {
    const ps = DB.problems.filter(p => p.topic === t.id), done = ps.filter(p => status(p.id) === 'solved').length;
    return `<a href="#/problems/${t.id}" class="${route.topic===t.id?'on':''}">${tile({topic:t.id})}<span>${esc(t.name)}</span><span class="n">${done}/${ps.length}</span></a>`;
  }).join('');
  const pins = Object.keys(S.pinned).map(byId).filter(Boolean);
  $('#side-pinned').innerHTML = pins.length ? pins.map(p => `<a href="#/p/${p.id}">${tile(p)}<span>${esc(p.title)}</span></a>`).join('') : '<div class="empty">Pin a problem to keep it here</div>';
  const rec = S.recent.map(byId).filter(Boolean).slice(0, 4);
  $('#side-recent').innerHTML = rec.length ? rec.map(p => `<a href="#/p/${p.id}">${tile(p)}<span>${esc(p.title)}</span></a>`).join('') : '<div class="empty">Nothing opened yet</div>';
}

/* ── Home ──────────────────────────────────────── */
function home(){
  const now = new Date(), h = now.getHours();
  const greet = h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening';
  const left = Math.max(0, EXAM - now), days = Math.floor(left / 864e5), hrs = Math.floor(left / 36e5) % 24;
  const total = DB.problems.length, solved = DB.problems.filter(p => status(p.id) === 'solved').length;
  const today = S.solvedLog.filter(x => x.d === dayKey(now)).length;
  const review = DB.problems.filter(p => status(p.id) === 'review');
  const cov = DB.topics.map(t => { const ps = DB.problems.filter(p => p.topic === t.id); return {t, n: ps.length, done: ps.filter(p => status(p.id) === 'solved').length}; })
    .sort((a, b) => a.done / a.n - b.done / b.n);
  const weakest = cov[0].t;
  const next = [...review, ...cov.flatMap(c => DB.problems.filter(p => p.topic === c.t.id && status(p.id) === 'new').slice(0, 1))].slice(0, 4);
  const rec = S.recent.map(byId).filter(Boolean).slice(0, 4);
  const barColor = ['var(--green)', 'var(--grey)', 'var(--blue)'];
  listCtx = DB.problems.map(p => p.id);
  return `
  <div class="eyebrow">${now.toLocaleDateString(undefined,{weekday:'long',month:'short',day:'numeric'})}</div>
  <div style="display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px"><h1>${greet}</h1><button class="btn primary lg" data-go="session">Start a mixed set <span class="arr">→</span></button></div>
  <p class="sub">${left > 0 ? `${days ? days + 'd ' : ''}${hrs}h until the final · Mon Dec 14, 12:30 pm` : 'The final has started. Good luck!'}</p>
  <div class="grid">
    <section class="card"><h2>Solved<span class="r">${total - solved} to go</span></h2>
      <div class="big">${solved} <span style="color:var(--faint);font-weight:400">/ ${total}</span></div>
      <div class="delta${today?'':' neg'}" style="${today?'':'color:var(--muted)'}">${today ? `▲ ${today} solved today` : 'None solved yet today'}</div>
      <svg class="spark" id="spark" aria-label="Problems solved over the last 7 days"></svg>
    </section>
    <section class="card"><h2>Coverage by topic<span class="r">weakest first</span></h2>
      ${cov.slice(0, 3).map((c, i) => `<div class="bar-row"><div class="bar-top"><b>${esc(c.t.name)}</b><span>${c.done} / ${c.n}</span></div><div class="bar"><i style="width:${100*c.done/c.n}%;background:${barColor[i]}"></i></div></div>`).join('')}
      <a class="row" href="#/problems" style="padding:6px 0;color:var(--muted);font-size:13px">See all ten topics →</a>
    </section>
    <section class="card"><h2>Recent</h2>
      ${rec.length ? rec.map(p => `<a class="row" href="#/p/${p.id}">${tile(p)}<span class="t">${esc(p.title)}</span>${stBadge(p.id)}</a>`).join('') : '<p class="sub" style="font-size:14px">Problems you open show up here.</p>'}
    </section>
    <section class="card"><h2>Up next<span class="r">${review.length} flagged for review</span></h2>
      ${next.map(p => `<a class="row" href="#/p/${p.id}">${tile(p)}<span class="t">${esc(p.title)}<div class="meta">${esc(topic(p.topic).name)} · ${p.difficulty}</div></span><span class="v">~${p.minutes} min</span></a>`).join('') || '<p class="sub">Everything’s solved. Try a mixed set.</p>'}
    </section>
  </div>
  <div class="chips">
    <button class="chip-q" data-go="hard">Give me a random <b>hard</b> problem</button>
    <button class="chip-q" data-go="weak">Something from <b>${esc(weakest.name)}</b></button>
    <button class="chip-q" data-go="review">Redo what I <b>flagged</b></button>
    <button class="chip-q" data-go="session">Start a <b>mixed set of 5</b></button>
  </div>
  <div class="ask" id="ask" role="button" tabindex="0">Search for a problem, topic or tool…<span class="go">↑</span></div>`;
}
function drawSpark(){
  const s = $('#spark'); if (!s) return;
  const W = s.clientWidth, H = s.clientHeight, days = [];
  for (let i = 6; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); days.push(dayKey(d)); }
  let run = S.solvedLog.filter(x => x.d < days[0]).length;
  const pts = days.map(d => (run += S.solvedLog.filter(x => x.d === d).length));
  const max = Math.max(4, ...pts), x = i => 4 + i * (W - 8) / 6, y = v => H - 6 - v / max * (H - 16);
  const line = pts.map((v, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join('');
  s.setAttribute('viewBox', `0 0 ${W} ${H}`);
  s.innerHTML = `<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f9e5b" stop-opacity=".22"/><stop offset="1" stop-color="#2f9e5b" stop-opacity="0"/></linearGradient></defs>
    <path d="${line}L${x(6)},${H}L${x(0)},${H}Z" fill="url(#g)"/><path d="${line}" fill="none" stroke="#2f9e5b" stroke-width="2" stroke-linejoin="round"/>
    <circle cx="${x(6)}" cy="${y(pts[6])}" r="3.5" fill="#2f9e5b"/>`;
}

/* ── Problem list ──────────────────────────────── */
const F = {topic: '', diff: '', st: '', q: ''};
function listView(route){
  if (route.view === 'review') { F.topic = ''; F.diff = ''; F.st = 'review'; }
  else if (route.topic !== undefined) F.topic = route.topic || '';
  const q = F.q.toLowerCase();
  const ps = DB.problems.filter(p => (!F.topic || p.topic === F.topic) && (!F.diff || p.difficulty === F.diff) && (!F.st || status(p.id) === F.st)
    && (!q || (p.title + ' ' + p.tool + ' ' + topic(p.topic).name + ' ' + p.statement).toLowerCase().includes(q)));
  listCtx = ps.map(p => p.id);
  const seg = (k, opts) => `<div class="seg" role="group">${opts.map(([v, l]) => `<button data-f="${k}" data-v="${v}" class="${F[k]===v?'on':''}">${l}</button>`).join('')}</div>`;
  const title = route.view === 'review' ? 'Review queue' : F.topic ? topic(F.topic).name : 'All problems';
  return `
  <div class="eyebrow">${ps.length} problem${ps.length===1?'':'s'}</div>
  <h1>${esc(title)}</h1>
  <p class="sub">${route.view === 'review' ? 'Problems you flagged. Redo each one cold, then mark it solved.' : 'Every problem is original and in scope for the final.'}</p>
  <div class="filters">
    <select class="sel" id="f-topic" aria-label="Topic"><option value="">All topics</option>${DB.topics.map(t => `<option value="${t.id}"${F.topic===t.id?' selected':''}>${esc(t.name)}</option>`).join('')}</select>
    ${seg('diff', [['', 'Any'], ['easy', 'Easy'], ['medium', 'Medium'], ['hard', 'Hard']])}
    ${seg('st', [['', 'All'], ['new', 'New'], ['review', 'Review'], ['solved', 'Solved']])}
  </div>
  <section class="card list">
    ${ps.length ? ps.map(p => `<a class="row" href="#/p/${p.id}">${tile(p, true)}<span class="t">${esc(p.title)}<div class="meta">${esc(topic(p.topic).name)} · ${esc(p.tool)}</div></span><span class="diff hide-sm${p.difficulty==='hard'?' hard':''}">${p.difficulty}</span><span class="v meta hide-sm">~${p.minutes} min</span>${stBadge(p.id)}</a>`).join('')
      : `<div class="empty-state">${F.st === 'review' ? 'Nothing flagged. Use “Needs review” on any problem you miss.' : 'No problems match these filters.'}</div>`}
  </section>`;
}

/* ── Problem detail ────────────────────────────── */
let showSol = false;
function problemBody(p, inSession){
  const shown = S.hints[p.id] || 0, st = status(p.id);
  return `
  <div class="pv">
    <div>
      <section class="card"><div class="statement">${p.statement}</div>
        ${p.hints.slice(0, shown).map((h, i) => `<div class="hint"><b>Hint ${i+1}.</b> ${h}</div>`).join('')}
        <div class="actions">
          <button class="btn" id="b-hint" ${shown >= p.hints.length ? 'disabled' : ''}>${shown >= p.hints.length ? 'No more hints' : `Show hint ${shown+1} of ${p.hints.length}`}</button>
          <button class="btn dark" id="b-sol">${showSol ? 'Hide solution' : 'Show solution'}</button>
        </div>
      </section>
      ${showSol ? `<section class="card" style="margin-top:16px"><h2>Solution</h2><ol class="steps">${p.steps.map(s => `<li>${s}</li>`).join('')}</ol><div class="answer"><b>Answer</b>${p.answer}</div></section>` : ''}
      <div class="actions">
        <button class="btn good${st==='solved'?' on':''}" id="b-solved">✓ ${st==='solved'?'Solved':'Mark solved'}</button>
        <button class="btn warn${st==='review'?' on':''}" id="b-review">⚑ ${st==='review'?'Flagged for review':'Needs review'}</button>
        <button class="btn" id="b-pin">${S.pinned[p.id] ? '★ Pinned' : '☆ Pin'}</button>
      </div>
      ${inSession ? '' : (() => { const i = listCtx.indexOf(p.id), pr = listCtx[i-1], nx = listCtx[i+1];
        return `<div class="nav-pn"><a class="btn" ${pr ? `href="#/p/${pr}"` : 'aria-disabled="true"'}>← Previous</a><a class="btn primary" ${nx ? `href="#/p/${nx}"` : 'aria-disabled="true"'}>Next <span class="arr">→</span></a></div>`; })()}
      <div class="kb">Keys: <kbd>H</kbd> hint · <kbd>S</kbd> solution · <kbd>D</kbd> solved · <kbd>R</kbd> review${inSession ? '' : ' · <kbd>J</kbd>/<kbd>K</kbd> next/prev'}</div>
    </div>
    <aside class="card side-card">
      <h2>Details</h2>
      <dl><dt>Topic</dt><dd>${esc(topic(p.topic).name)}</dd><dt>Tool</dt><dd>${esc(p.tool)}</dd><dt>Difficulty</dt><dd>${p.difficulty} · about ${p.minutes} min</dd><dt>Status</dt><dd>${stBadge(p.id)}</dd></dl>
      <h2 style="margin-top:16px">Notes</h2>
      <textarea id="notes" placeholder="Where you got stuck, the trick that worked…">${esc(S.notes[p.id] || '')}</textarea>
    </aside>
  </div>`;
}
function problemView(id){
  const p = byId(id); if (!p) return '<div class="empty-state">That problem doesn’t exist.</div>';
  touch(id);
  if (!listCtx.length) listCtx = DB.problems.map(x => x.id);
  return `<div class="eyebrow">${esc(topic(p.topic).name)} · ${p.difficulty}</div><h1 style="display:flex;align-items:center;gap:12px">${tile(p, true)}${esc(p.title)}</h1>${problemBody(p, false)}`;
}

/* ── Mixed set ─────────────────────────────────── */
function newSession(n){
  const pool = DB.problems.filter(p => status(p.id) !== 'solved');
  const src = pool.length >= n ? pool : DB.problems.slice();
  for (let i = src.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [src[i], src[j]] = [src[j], src[i]]; }
  const picked = [], seen = new Set();
  for (const p of src) if (!seen.has(p.topic) && picked.length < n) { picked.push(p.id); seen.add(p.topic); }
  for (const p of src) if (picked.length < n && !picked.includes(p.id)) picked.push(p.id);
  S.session = {ids: picked, i: 0, started: Date.now()}; save();
}
function sessionView(){
  const se = S.session;
  if (!se || se.i >= se.ids.length) {
    const done = se ? se.ids : [];
    return `<div class="eyebrow">Mixed set</div><h1>${done.length ? 'Set complete' : 'Practice like the exam'}</h1>
      <p class="sub">${done.length ? `${done.filter(id => status(id) === 'solved').length} of ${done.length} solved, ${done.filter(id => status(id) === 'review').length} flagged for review.` : 'Problems from different topics, unsolved first, so you practice picking the right tool without the topic label to help.'}</p>
      <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr))">
        ${[[5, 'Quick', '~25 min'], [8, 'Standard', '~40 min'], [12, 'Exam length', '~60 min']].map(([n, l, t]) => `<button class="card row" data-start="${n}" style="display:block;text-align:left;cursor:pointer;font:inherit"><h2>${l}</h2><div class="big">${n}</div><div class="meta">problems · ${t}</div></button>`).join('')}
      </div>`;
  }
  const p = byId(se.ids[se.i]); touch(p.id);
  return `<div class="eyebrow">Mixed set · problem ${se.i + 1} of ${se.ids.length}</div>
    <div class="sess-top"><div class="dots">${se.ids.map((id, k) => `<i class="${k === se.i ? 'cur' : status(id) === 'solved' ? 'done' : status(id) === 'review' ? 'rev' : ''}"></i>`).join('')}</div>
    <button class="btn primary" id="s-next" style="margin-left:auto">${se.i + 1 === se.ids.length ? 'Finish set' : 'Next problem <span class="arr">→</span>'}</button></div>
    <h1 style="margin-top:16px">${esc(p.title)}</h1><p class="sub" style="font-size:13px">Topic hidden until you open the solution: ${showSol ? esc(topic(p.topic).name) : '—'}</p>
    ${problemBody(p, true)}`;
}

/* ── Progress ──────────────────────────────────── */
function progressView(){
  const now = new Date(), PS = DB.problems, N = PS.length;
  const st = id => status(id);
  const solved = PS.filter(p => st(p.id) === 'solved'), review = PS.filter(p => st(p.id) === 'review');
  const clean = solved.filter(p => !S.sol[p.id] && !(S.hints[p.id] > 0));
  const withHint = solved.filter(p => S.hints[p.id] > 0 && !S.sol[p.id]);
  const peeked = solved.filter(p => S.sol[p.id]);
  const minsLeft = PS.filter(p => st(p.id) !== 'solved').reduce((a, p) => a + p.minutes, 0);
  const left = Math.max(0, EXAM - now), sunday = new Date(2026, 11, 13), today0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const daysLeft = Math.max(1, Math.round((sunday - today0) / 864e5) + 1);
  const pace = Math.ceil((N - solved.length) / daysLeft);
  const days = []; for (let i = 13; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); days.push(d); }
  const perDay = days.map(d => S.solvedLog.filter(x => x.d === dayKey(d)).length), maxDay = Math.max(1, ...perDay);
  const active = new Set(S.solvedLog.map(x => x.d));
  let streak = 0; for (let i = 0; ; i++) { const d = new Date(); d.setDate(d.getDate() - i); if (active.has(dayKey(d))) streak++; else if (i > 0 || !active.size) break; else continue; }

  const rows = DB.topics.map(t => {
    const ps = PS.filter(p => p.topic === t.id), n = ps.length;
    const s = ps.filter(p => st(p.id) === 'solved'), r = ps.filter(p => st(p.id) === 'review');
    const diff = ['easy', 'medium', 'hard'].map(d => [ps.filter(p => p.difficulty === d && st(p.id) === 'solved').length, ps.filter(p => p.difficulty === d).length]);
    const hints = ps.reduce((a, p) => a + (S.hints[p.id] || 0), 0), sols = ps.filter(p => S.sol[p.id]).length;
    const ind = s.filter(p => !S.sol[p.id]).length;
    const score = (s.length - 0.5 * s.filter(p => S.sol[p.id]).length) / n;
    const label = s.length === n ? ['Done', 'solved'] : r.length && r.length >= s.length ? ['Needs work', 'review'] : score >= .6 ? ['Strong', 'solved'] : s.length || r.length ? ['In progress', 'new'] : ['Not started', 'new'];
    return {t, n, s: s.length, r: r.length, u: n - s.length - r.length, diff, hints, sols, ind, score, label};
  }).sort((a, b) => a.score - b.score || b.r - a.r);

  const diffTot = ['easy', 'medium', 'hard'].map(d => { const ps = PS.filter(p => p.difficulty === d); return [d, ps.filter(p => st(p.id) === 'solved').length, ps.length]; });
  const ins = [];
  const notStarted = rows.filter(r => r.s + r.r === 0);
  if (!solved.length) ins.push(['Start anywhere', 'Nothing solved yet. A <a href="#/session">mixed set of 5</a> is a quick way to see where you stand.']);
  if (rows[0] && solved.length) ins.push([`Weakest: ${esc(rows[0].t.name)}`, `${rows[0].s} of ${rows[0].n} solved${rows[0].r ? `, ${rows[0].r} flagged` : ''}. <a href="#/problems/${rows[0].t.id}">Work through it next</a>.`]);
  if (review.length) ins.push([`${review.length} flagged for review`, `Redo them cold before learning anything new. <a href="#/review">Open the review queue</a>.`]);
  if (solved.length >= 4) { const share = peeked.length / solved.length; ins.push([`${Math.round(100 * clean.length / solved.length)}% solved with no help`, share > .4 ? `You opened the solution on ${peeked.length} of ${solved.length} solves. Retry those in a few days without it.` : withHint.length ? `${withHint.length} solve${withHint.length === 1 ? '' : 's'} needed a hint but not the solution, which is good practice.` : 'Nice: almost everything solved without help.']); }
  const hard = diffTot[2]; if (solved.length && hard[1] === 0) ins.push(['No hard problems yet', `Exams always have some. <button class="link" data-go="hard">Try one now</button>.`]);
  if (notStarted.length && solved.length) ins.push([`${notStarted.length} topic${notStarted.length === 1 ? '' : 's'} untouched`, notStarted.map(r => `<a href="#/problems/${r.t.id}">${esc(r.t.name)}</a>`).join(', ') + '.']);
  if (left > 0 && solved.length < N) ins.push(['Pace to finish', `${N - solved.length} left (about ${Math.round(minsLeft / 6) / 10} h). That's ~${pace} a day to finish by Sunday.`]);
  const near = rows.filter(r => r.n - r.s > 0 && r.n - r.s <= 2 && r.s > 0); if (near.length) ins.push(['Almost there', near.map(r => `${esc(r.t.name)} (${r.n - r.s} left)`).join(', ') + '.']);

  return `
  <div class="eyebrow">Progress</div>
  <h1>${solved.length ? `${Math.round(100 * solved.length / N)}% of the bank solved` : 'Your progress'}</h1>
  <p class="sub">${solved.length} of ${N} problems · ${review.length} flagged · ${active.size} active day${active.size === 1 ? '' : 's'}</p>
  <div class="kpis">
    <div class="card kpi"><h2>Solved</h2><div class="big">${solved.length}<span class="of"> / ${N}</span></div><div class="bar"><i style="width:${100 * solved.length / N}%;background:var(--green)"></i></div></div>
    <div class="card kpi"><h2>No help used</h2><div class="big">${clean.length}</div><div class="meta">${withHint.length} with hints · ${peeked.length} after the solution</div></div>
    <div class="card kpi"><h2>Streak</h2><div class="big">${streak}<span class="of"> day${streak === 1 ? '' : 's'}</span></div><div class="meta">${perDay[13]} solved today</div></div>
    <div class="card kpi"><h2>Time left in bank</h2><div class="big">${Math.round(minsLeft / 6) / 10}<span class="of"> h</span></div><div class="meta">~${pace}/day to finish by Sunday</div></div>
  </div>

  <div class="pgrid">
    <section class="card"><h2>Insights</h2>
      ${ins.length ? `<ul class="ins">${ins.map(([h, b]) => `<li><b>${h}</b><span>${b}</span></li>`).join('')}</ul>` : '<p class="sub">Solve a few problems to see insights.</p>'}
    </section>
    <section class="card"><h2>Last 14 days<span class="r">${perDay.reduce((a, b) => a + b, 0)} solved</span></h2>
      <div class="days" role="img" aria-label="Problems solved per day over the last 14 days">${perDay.map((v, i) => `<div class="day${i === 13 ? ' today' : ''}" title="${days[i].toLocaleDateString(undefined, {weekday: 'short', month: 'short', day: 'numeric'})}: ${v} solved"><span class="dv">${v || ''}</span><i style="height:${v ? Math.max(8, 100 * v / maxDay) : 3}%"></i><span class="dl">${days[i].toLocaleDateString(undefined, {weekday: 'narrow'})}</span></div>`).join('')}</div>
      <h2 style="margin-top:18px">By difficulty</h2>
      ${diffTot.map(([d, a, b]) => `<div class="bar-row"><div class="bar-top"><b>${d[0].toUpperCase() + d.slice(1)}</b><span>${a} / ${b}</span></div><div class="bar"><i style="width:${100 * a / b}%;background:${d === 'easy' ? 'var(--green)' : d === 'medium' ? 'var(--blue)' : 'var(--red)'}"></i></div></div>`).join('')}
    </section>
  </div>

  <section class="card" style="margin-top:16px">
    <h2>By topic<span class="r">weakest first</span></h2>
    <div class="legend"><span><i style="background:var(--green)"></i>Solved</span><span><i style="background:#e6b54a"></i>Flagged</span><span><i style="background:rgba(0,0,0,.1)"></i>Not yet</span></div>
    <div class="scroll"><table class="tt">
      <thead><tr><th>Topic</th><th class="w">Progress</th><th>Easy</th><th>Med</th><th>Hard</th><th>Hints</th><th>Solutions viewed</th><th>Status</th></tr></thead>
      <tbody>${rows.map(r => `<tr>
        <td><a href="#/problems/${r.t.id}" class="tl">${tile({topic: r.t.id})}<span>${esc(r.t.name)}</span></a></td>
        <td class="w"><div class="stack" title="${r.s} solved, ${r.r} flagged, ${r.u} not yet"><i style="width:${100 * r.s / r.n}%;background:var(--green)"></i><i style="width:${100 * r.r / r.n}%;background:#e6b54a"></i></div><span class="frac">${r.s}/${r.n}</span></td>
        ${r.diff.map(([a, b]) => `<td class="num">${b ? `${a}/${b}` : '–'}</td>`).join('')}
        <td class="num">${r.hints}</td><td class="num">${r.sols}</td>
        <td><span class="st ${r.label[1]}">${r.label[0]}</span></td></tr>`).join('')}</tbody>
    </table></div>
  </section>
  <p class="kb" style="margin-top:16px">Progress is stored in this browser. <button class="link" id="b-reset">Reset all progress</button></p>`;
}

/* ── Router ────────────────────────────────────── */
function parse(){
  const h = location.hash.replace(/^#\/?/, '').split('/');
  if (h[0] === 'p' && h[1]) return {view: 'problem', id: h[1]};
  if (h[0] === 'problems') return {view: 'problems', topic: h[1] || ''};
  if (h[0] === 'review') return {view: 'review'};
  if (h[0] === 'session') return {view: 'session'};
  if (h[0] === 'progress') return {view: 'progress'};
  return {view: 'home'};
}
let lastId = null;
function render(){
  const r = parse(), v = $('#view');
  if (r.view === 'problem' && r.id !== lastId) { showSol = false; }
  lastId = r.view === 'problem' ? r.id : r.view === 'session' && S.session ? S.session.ids[S.session.i] : null;
  v.innerHTML = r.view === 'home' ? home() : r.view === 'problem' ? problemView(r.id) : r.view === 'session' ? sessionView() : r.view === 'progress' ? progressView() : listView(r);
  renderSide(r); math(v); drawSpark();
  $('#side').classList.remove('open');
}
function current(){ const r = parse(); return r.view === 'problem' ? byId(r.id) : r.view === 'session' && S.session && S.session.i < S.session.ids.length ? byId(S.session.ids[S.session.i]) : null; }

/* ── Events ────────────────────────────────────── */
document.addEventListener('click', e => {
  const t = e.target.closest('button,[data-go],#ask'); if (!t) return;
  const p = current();
  if (t.id === 'b-hint' && p) { S.hints[p.id] = Math.min(p.hints.length, (S.hints[p.id] || 0) + 1); save(); render(); }
  else if (t.id === 'b-sol') { showSol = !showSol; if (showSol && p) { S.sol[p.id] = true; save(); } render(); }
  else if (t.id === 'b-solved' && p) { setStatus(p.id, 'solved'); render(); }
  else if (t.id === 'b-review' && p) { setStatus(p.id, 'review'); render(); }
  else if (t.id === 'b-pin' && p) { if (S.pinned[p.id]) delete S.pinned[p.id]; else S.pinned[p.id] = true; save(); render(); }
  else if (t.id === 's-next') { S.session.i++; showSol = false; save(); render(); scrollTo(0, 0); }
  else if (t.dataset.start) { newSession(+t.dataset.start); showSol = false; render(); }
  else if (t.dataset.f) { F[t.dataset.f] = t.dataset.v; render(); }
  else if (t.dataset.go) {
    const g = t.dataset.go;
    if (g === 'session') { newSession(5); location.hash = '#/session'; render(); }
    else if (g === 'review') location.hash = '#/review';
    else if (g === 'hard') { const c = DB.problems.filter(x => x.difficulty === 'hard' && status(x.id) !== 'solved'); const pick = (c.length ? c : DB.problems.filter(x => x.difficulty === 'hard'))[Math.floor(Math.random() * (c.length || 1))]; location.hash = '#/p/' + pick.id; }
    else if (g === 'weak') { const w = DB.topics.map(t => ({t, r: DB.problems.filter(x => x.topic === t.id && status(x.id) === 'solved').length / DB.problems.filter(x => x.topic === t.id).length})).sort((a, b) => a.r - b.r)[0].t; const c = DB.problems.filter(x => x.topic === w.id && status(x.id) !== 'solved'); location.hash = '#/p/' + (c[0] || DB.problems.find(x => x.topic === w.id)).id; }
  }
  else if (t.id === 'ask' || t.id === 'open-search' || t.id === 'open-search-m') openPal();
  else if (t.id === 'b-reset') { if (t.dataset.arm) { const keep = S.session; S = load(); S = Object.assign(S, {status:{}, pinned:{}, notes:{}, recent:[], solvedLog:[], hints:{}, sol:{}, firstSeen:{}, session:null}); save(); render(); } else { t.dataset.arm = '1'; t.textContent = 'Click again to erase everything'; setTimeout(() => { if (t.isConnected) { delete t.dataset.arm; t.textContent = 'Reset all progress'; } }, 4000); } }
  else if (t.id === 'open-side') $('#side').classList.add('open');
  else if (t.id === 'close-side') $('#side').classList.remove('open');
});
document.addEventListener('change', e => { if (e.target.id === 'f-topic') { location.hash = e.target.value ? '#/problems/' + e.target.value : '#/problems'; } });
document.addEventListener('input', e => { if (e.target.id === 'notes') { const p = current(); if (p) { S.notes[p.id] = e.target.value; save(); } } });
document.addEventListener('keydown', e => {
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openPal(); return; }
  if (!$('#palette').hidden || /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) return;
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  const k = e.key.toLowerCase(), r = parse();
  const click = id => { const b = document.getElementById(id); if (b && !b.disabled) b.click(); };
  if (k === 'h') click('b-hint'); else if (k === 's') click('b-sol'); else if (k === 'd') click('b-solved'); else if (k === 'r') click('b-review');
  else if (r.view === 'problem' && (k === 'j' || k === 'k')) { const i = listCtx.indexOf(r.id), n = listCtx[i + (k === 'j' ? 1 : -1)]; if (n) location.hash = '#/p/' + n; }
  else if (k === '/' ) { e.preventDefault(); openPal(); }
});

/* ── Command palette ───────────────────────────── */
let palSel = 0, palItems = [];
function openPal(){ $('#palette').hidden = false; const i = $('#pal-input'); i.value = ''; palSel = 0; fillPal(''); setTimeout(() => i.focus(), 0); }
function closePal(){ $('#palette').hidden = true; }
function fillPal(q){
  q = q.toLowerCase().trim();
  const views = [['#/home', 'Home'], ['#/problems', 'All problems'], ['#/review', 'Review queue'], ['#/session', 'Mixed set']].map(([h, n]) => ({h, n, kind: 'Go to'}));
  const tps = DB.topics.map(t => ({h: '#/problems/' + t.id, n: t.name, kind: 'Topic', tile: tile({topic: t.id})}));
  const ps = DB.problems.map(p => ({h: '#/p/' + p.id, n: p.title, kind: topic(p.topic).name + ' · ' + p.difficulty, tile: tile(p), hay: (p.title + ' ' + p.tool + ' ' + topic(p.topic).name + ' ' + p.statement).toLowerCase()}));
  palItems = [...views, ...tps, ...ps].filter(x => !q || (x.hay || x.n.toLowerCase()).includes(q)).slice(0, 40);
  palSel = Math.min(palSel, Math.max(0, palItems.length - 1));
  $('#pal-list').innerHTML = palItems.length ? palItems.map((x, i) => `<button class="row${i === palSel ? ' sel-on' : ''}" data-h="${x.h}">${x.tile || '<span class="tile" style="--tc:#bdb3a8">→</span>'}<span class="t">${esc(x.n)}</span><span class="meta">${esc(x.kind)}</span></button>`).join('') : '<div class="empty-state">No matches</div>';
}
$('#pal-input').addEventListener('input', e => { palSel = 0; fillPal(e.target.value); });
$('#pal-input').addEventListener('keydown', e => {
  if (e.key === 'ArrowDown') { palSel = Math.min(palItems.length - 1, palSel + 1); fillPal(e.target.value); e.preventDefault(); }
  else if (e.key === 'ArrowUp') { palSel = Math.max(0, palSel - 1); fillPal(e.target.value); e.preventDefault(); }
  else if (e.key === 'Enter' && palItems[palSel]) { location.hash = palItems[palSel].h; closePal(); }
  else if (e.key === 'Escape') closePal();
});
$('#pal-list').addEventListener('click', e => { const b = e.target.closest('[data-h]'); if (b) { location.hash = b.dataset.h; closePal(); } });
$('#palette').addEventListener('click', e => { if (e.target.id === 'palette') closePal(); });

window.addEventListener('hashchange', () => { render(); scrollTo(0, 0); });
window.addEventListener('resize', drawSpark);

fetch('data/problems.json').then(r => r.json()).then(d => { DB = d; render(); })
  .catch(() => { $('#view').innerHTML = '<div class="empty-state">Couldn’t load the problem bank. Refresh to try again.</div>'; });
})();
