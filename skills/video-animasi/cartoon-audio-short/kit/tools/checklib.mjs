// Camera + contact checkers for the cartoon-audio-short engine. Measured WITHOUT rendering, from the same pure
// functions the renderer uses (story.js camAt / actorsAt). They only WARN: every line says PASS or FAIL with its number,
// nothing is ever changed. Units: metres, frames, degrees, px of the 1920 px output height.
// Ported from github.com/WinkLore/cartoon-shorts-kit checkers/camera_check.ts + checkers/contacts.ts (MIT, see
// vendor/LICENSE-cartoon-shorts-kit.txt) and adapted to this engine: plain JS, camAt() {pos, look, fov, roll},
// cuts taken from SHOTS, impact kicks exempt, 2D billboard cards instead of a 3D skeleton.

const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const len = (a) => Math.hypot(a[0], a[1], a[2]);
const norm = (a) => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const fwd = (c) => norm(sub(c.look, c.pos));
const ang = (a, b) => (Math.acos(Math.max(-1, Math.min(1, dot(a, b)))) * 180) / Math.PI;
const ok = (b) => (b ? 'PASS' : 'FAIL');
const n1 = (x) => x.toFixed(1);
const cm = (m) => `${(m * 100).toFixed(1)} cm`;
const mm = (m) => `${(m * 1000).toFixed(1)} mm`;
const D2R = Math.PI / 180;

// ---------------- shapes (signed distance, + outside / - inside) ----------------
/** horizontal plane at height y0 (deck, floor, water) */
export const plane = (y0 = 0) => (p) => p[1] - y0;
export const sphere = (c, r) => (p) => Math.hypot(p[0] - c[0], p[1] - c[1], p[2] - c[2]) - r;
/** axis-aligned box from min [x,y,z] to max [x,y,z] (houses, walls, roofs as boxes, crates) */
export const box = (min, max) => (p) => {
  const c = [(min[0] + max[0]) / 2, (min[1] + max[1]) / 2, (min[2] + max[2]) / 2], h = [(max[0] - min[0]) / 2, (max[1] - min[1]) / 2, (max[2] - min[2]) / 2];
  const q = [Math.abs(p[0] - c[0]) - h[0], Math.abs(p[1] - c[1]) - h[1], Math.abs(p[2] - c[2]) - h[2]];
  return Math.hypot(Math.max(q[0], 0), Math.max(q[1], 0), Math.max(q[2], 0)) + Math.min(Math.max(q[0], q[1], q[2]), 0);
};
/** upright capsule: axis at (x, z) from y0 to y1, radius r (pillars, trees, posts, a character card) */
export const capsuleY = (x, z, y0, y1, r) => (p) => { const y = Math.min(y1, Math.max(y0, p[1])); return Math.hypot(p[0] - x, p[1] - y, p[2] - z) - r; };
/** union of several shapes */
export const union = (...s) => (p) => Math.min(...s.map((f) => f(p)));
/** air (m) from a ball (a head, a hand, the camera) to a surface */
export const airTo = (surface, center, r = 0) => surface(center) - r;

// ---------------- camera ----------------
// stills: smootherstep glides ease to rest at their keys (the house style), so a few slow frames at shot edges are normal
export const CAMERA_DEFAULTS = { maxCuts: Infinity, minShot: 15, jumpMetres: 3, jumpDegrees: 20, stillPx: 0.5, maxStillPct: 20, maxStillRun: 10,
  maxRoll: 18, maxRollStep: 2, maxFov: 112, height: 1920, aspect: 9 / 16 };

/** on-screen motion between two camera frames in px/f: view turn + lateral parallax at the look distance + zoom (fov change and dolly) */
export function screenMotion(a, b, height = 1920) {
  const pxDeg = height / b.fov, turn = ang(fwd(a), fwd(b)) * pxDeg;
  const d = len(sub(b.look, b.pos)), v = fwd(b), p = sub(b.pos, a.pos), fr = dot(p, v);
  const per = len([p[0] - fr * v[0], p[1] - fr * v[1], p[2] - fr * v[2]]);
  const lateral = (per / Math.max(0.3, d)) * (180 / Math.PI) * pxDeg * 0.5;
  const zoom = (Math.abs(b.fov - a.fov) / b.fov + Math.abs(fr) / Math.max(0.3, d)) * (height / 4);
  return turn + lateral + zoom;
}

/** project a world point into the frame: {x, y} in -1..1 (inside the frame), z = depth (m, > 0 in front) */
export function project(c, p, aspect = 9 / 16) {
  const f = fwd(c); let r = norm(cross(f, [0, 1, 0])); let u = cross(r, f);
  const t = (c.roll || 0) * D2R, r2 = [0, 1, 2].map((i) => Math.cos(t) * r[i] + Math.sin(t) * u[i]), u2 = [0, 1, 2].map((i) => -Math.sin(t) * r[i] + Math.cos(t) * u[i]);
  r = r2; u = u2;
  const d = sub(p, c.pos), z = dot(d, f), ty = Math.tan((c.fov * D2R) / 2);
  return { x: dot(d, r) / z / (ty * aspect), y: dot(d, u) / z / ty, z };
}

/**
 * spec: { frames, shot(F) -> {pos, look, fov, roll}, boundaries: [frame where a new shot starts],
 *         sweeps: [{f0, f1}] (whip pans: jumps allowed), kicks: [{f, a}] (impact shakes: roll step + jumps exempt for 8 f),
 *         loop: bool, limits: {...CAMERA_DEFAULTS} }
 */
export function checkCamera(spec) {
  const L = { ...CAMERA_DEFAULTS, ...(spec.limits || {}) }, N = spec.frames, H = L.height;
  const bounds = [...new Set(spec.boundaries || [])].sort((a, b) => a - b), sweeps = spec.sweeps || [], kicks = spec.kicks || [];
  const T = []; for (let F = 0; F < N; F++) T.push(spec.shot(F));
  const out = [], verdicts = [], line = (s, pass) => { out.push(pass === undefined ? s : `${s} -> ${ok(pass)}`); if (pass !== undefined) verdicts.push(pass); };

  const nan = T.findIndex((t) => !t || ![...t.pos, ...t.look, t.fov, t.roll || 0].every(Number.isFinite));
  line(`NaN: ${nan < 0 ? 'none' : `at f${nan}`}`, nan < 0);
  if (nan >= 0) return { lines: out, pass: false, cams: T };

  const inSweep = (F) => sweeps.some((s) => F > s.f0 && F <= s.f1);
  const inKick = (F) => kicks.some((k) => F >= k.f && F < k.f + 8);

  // ---- cuts: a jump is only allowed where a new shot starts ----
  const jumps = [];
  for (let F = 1; F < N; F++) { const a = T[F - 1], b = T[F]; if (len(sub(b.pos, a.pos)) > L.jumpMetres || ang(fwd(a), fwd(b)) > L.jumpDegrees) jumps.push(F); }
  const hard = jumps.filter((F) => bounds.includes(F));
  const wild = jumps.filter((F) => !bounds.includes(F) && !inSweep(F) && !inKick(F));
  const soft = bounds.filter((F) => F > 0 && !jumps.includes(F));
  line(`CUTS: ${hard.length} hard cuts at shot starts (${hard.join(' ') || '-'}); ${soft.length} shot changes below the jump limit (${soft.join(' ') || '-'}); limit ${L.maxCuts}`, hard.length <= L.maxCuts);
  line(`UNPLANNED JUMPS: ${wild.length} (${wild.join(' ') || '-'}) camera jumps > ${L.jumpMetres} m or > ${L.jumpDegrees} deg inside a shot (declare a sweep or fix the keys)`, wild.length === 0);
  const edges = [0, ...bounds.filter((F) => F > 0 && F < N), N]; let shortest = Infinity, shortAt = 0;
  for (let i = 0; i < edges.length - 1; i++) { const l = edges[i + 1] - edges[i]; if (l < shortest) { shortest = l; shortAt = edges[i]; } }
  line(`SHORTEST SHOT: ${shortest} f starting f${shortAt} (>= ${L.minShot} f; shorter reads as a flash cut)`, shortest >= L.minShot);

  // ---- still (shot changes are not counted as motion) ----
  const cut = new Set([...jumps, ...bounds]);
  const px = []; for (let F = 1; F < N; F++) if (!cut.has(F)) px.push(screenMotion(T[F - 1], T[F], H));
  const still = px.filter((x) => x < L.stillPx).length, pct = (100 * still) / Math.max(1, px.length), sorted = [...px].sort((a, b) => a - b);
  line(`STILL: ${n1(pct)} % of frames < ${L.stillPx} px/f (<= ${L.maxStillPct} %); median ${n1(sorted[sorted.length >> 1] ?? 0)} px/f, p90 ${n1(sorted[Math.floor(sorted.length * 0.9)] ?? 0)}`, pct <= L.maxStillPct);
  let run = 0, worst = 0, where = 0;
  for (let F = 1; F < N; F++) { if (cut.has(F)) { run = 0; continue; } if (screenMotion(T[F - 1], T[F], H) < L.stillPx) { run++; if (run > worst) { worst = run; where = F; } } else run = 0; }
  line(`STILL RUN: longest ${worst} f${worst ? ` (ends f${where})` : ''} (<= ${L.maxStillRun} f; every hold creeps)`, worst <= L.maxStillRun);

  // ---- roll ----
  let rMax = 0, rF = 0, dMax = 0, dF = 0;
  for (let F = 0; F < N; F++) { const r = T[F].roll || 0; if (Math.abs(r) > rMax) { rMax = Math.abs(r); rF = F; }
    if (F && !cut.has(F) && !inKick(F)) { const d = Math.abs(r - (T[F - 1].roll || 0)); if (d > dMax) { dMax = d; dF = F; } } }
  line(`ROLL: max ${n1(rMax)} deg at f${rF} (<= ${L.maxRoll}) · fastest change ${dMax.toFixed(2)} deg/f at f${dF} (<= ${L.maxRollStep}, kicks exempt)`, rMax <= L.maxRoll && dMax <= L.maxRollStep);

  // ---- field of view ----
  const fovs = T.map((t) => t.fov), fMax = Math.max(...fovs), fMin = Math.min(...fovs);
  const h = (v) => (2 * Math.atan(Math.tan((v * D2R) / 2) * L.aspect)) / D2R;
  line(`FIELD: ${n1(fMin)}-${n1(fMax)} deg vertical = ${n1(h(fMin))}-${n1(h(fMax))} deg horizontal (vertical <= ${L.maxFov})`, fMax <= L.maxFov + 0.01);

  if (spec.loop) { const gap = len(sub(T[N - 1].pos, T[0].pos)) + ang(fwd(T[N - 1]), fwd(T[0])) / 100; line(`LOOP: last frame vs first differ by ${gap.toFixed(4)}`, gap < 0.05); }

  const pace = [];
  for (let i = 0; i < edges.length - 1; i++) { const v = []; for (let F = edges[i] + 1; F < edges[i + 1]; F++) if (!cut.has(F)) v.push(screenMotion(T[F - 1], T[F], H)); v.sort((a, b) => a - b); pace.push(`f${edges[i]}: ${n1(v[v.length >> 1] ?? 0)}`); }
  line(`PACE (median px/f per shot): ${pace.join(' · ')}`);
  return { lines: out, pass: verdicts.every(Boolean), cams: T };
}

// ---------------- contacts ----------------
const span = (s, N) => [s.from ?? 0, Math.min(N - 1, s.to ?? N - 1)];
const noFrames = (kind, name, a, b) => `${kind} ${name} (f${a}-${b}): the span has no frames -> FAIL`;

/** the classic three: TOUCH (point on a surface), PLANTED (a foot/sole that must stay down), CLEAR (air between two things) */
export function checkContacts(spec) {
  const out = [], verdicts = [], N = spec.frames;
  for (const t of spec.touches || []) {
    const [a, b] = span(t, N);
    if (b < a) { verdicts.push(false); out.push(noFrames('TOUCH', t.name, a, b)); continue; }
    const r = t.radius ?? 0, gapMax = t.maxGap ?? 0.01, biteMax = t.maxBite ?? 0.003;
    let worstGap = -Infinity, gapF = a, worstBite = 0, biteF = a;
    for (let F = a; F <= b; F++) { const d = t.surface(t.point(F)) - r; if (d > worstGap) { worstGap = d; gapF = F; } if (-d > worstBite) { worstBite = -d; biteF = F; } }
    const pass = worstGap <= gapMax && worstBite <= biteMax; verdicts.push(pass);
    out.push(`TOUCH ${t.name} (f${a}-${b}): widest gap ${cm(worstGap)} at f${gapF} (<= ${cm(gapMax)}) · deepest bite ${mm(worstBite)} at f${biteF} (<= ${mm(biteMax)}) -> ${ok(pass)}`);
  }
  for (const p of spec.feet || []) {
    const [a, b] = span(p, N);
    if (b < a) { verdicts.push(false); out.push(noFrames('PLANTED', p.name, a, b)); continue; }
    const g = p.ground ?? 0, tol = p.tol ?? 0.005, slideMax = p.maxSlide ?? 0.002, need = Math.ceil((p.minOnGround ?? 1) * (b - a + 1));
    let sink = 0, sinkF = a, slide = 0, slideF = a, planted = 0, lift = 0, liftF = a, prev = null;
    for (let F = a; F <= b; F++) {
      const q = p.foot(F), gy = typeof g === 'function' ? g(q[0], q[2]) : g, dy = q[1] - gy;
      if (-dy > sink) { sink = -dy; sinkF = F; } if (dy > lift) { lift = dy; liftF = F; }
      const on = Math.abs(dy) <= tol; if (on) planted++;
      if (on && prev) { const s = Math.hypot(q[0] - prev[0], q[2] - prev[2]); if (s > slide) { slide = s; slideF = F; } }
      prev = on ? q : null;
    }
    const pass = planted >= need && sink <= tol && slide <= slideMax; verdicts.push(pass);
    out.push(`PLANTED ${p.name} (f${a}-${b}): on the ground ${planted}/${b - a + 1} f (>= ${need}) · highest lift ${mm(Math.max(0, lift))} at f${liftF} · fastest slide ${mm(slide)}/f at f${slideF} (<= ${mm(slideMax)}) · sinks ${mm(sink)} at f${sinkF} (<= ${mm(tol)}) -> ${ok(pass)}`);
  }
  for (const c of spec.clear || []) {
    const [a, b] = span(c, N);
    if (b < a) { verdicts.push(false); out.push(noFrames('CLEAR', c.name, a, b)); continue; }
    const min = c.minAir ?? 0.03; let worst = Infinity, wf = a;
    for (let F = a; F <= b; F++) { const d = c.air(F); if (d < worst) { worst = d; wf = F; } }
    const pass = worst >= min; verdicts.push(pass);
    out.push(`CLEAR ${c.name} (f${a}-${b}): least air ${Number.isFinite(worst) ? cm(worst) : 'inf'} at f${wf} (>= ${cm(min)}) -> ${ok(pass)}`);
  }
  return { lines: out, pass: verdicts.every(Boolean), count: verdicts.length };
}

// ---------------- cards (this engine's 2D billboards) ----------------
export const CARD_DEFAULTS = { cardH: 2.25 * 0.95, cardR: 0.26, standTol: 0.01, standBite: 0.003, standBand: 0.5, minCardAir: 0.03,
  minCamAir: 0.5, maxStep: 0.25, inFrameMargin: 0 };

/** stable name of a card across frames: a.id, or the key up to its first '{' (R() keys are who + JSON) */
export const cardName = (a) => a.id || String(a.key || '?').split('{')[0] || '?';

/**
 * Automatic card checks, measured on every frame of actorsAt():
 *  GROUND   : a standing card (blob not false, soles within standBand of the ground) has its soles ON the ground (<= 1 cm air, <= 3 mm sunk).
 *  CARD AIR : two standing cards keep >= minCardAir between their bodies (seen from above as upright capsules, radius cardR x scale).
 *  CAM AIR  : the camera never comes closer than minCamAir to a card body (camera inside a character).
 *  TELEPORT : inside one shot a card never moves more than maxStep per frame.
 *  POP      : inside one shot a card on screen never vanishes or appears from nothing (list intended swaps in `planned`).
 *  IN FRAME : (only for names listed in inFrame) the card's chest stays inside the 9:16 frame.
 */
export function checkCards(spec) {
  const L = { ...CARD_DEFAULTS, ...(spec.limits || {}) }, N = spec.frames, cams = spec.cams, groundAt = spec.groundAt;
  const shotOf = spec.shotOf, allowPair = new Set((spec.allowOverlap || []).map((p) => p.split('|').sort().join('|')));
  const planned = spec.planned || [], isPlanned = (name, F) => planned.some((p) => (p.name === name || p.name === '*') && F >= (p.from ?? 0) && F <= (p.to ?? N));
  const out = [], verdicts = [];
  const frames = []; for (let F = 0; F < N; F++) {
    const seen = {}, list = (spec.actors(F) || []).map((a) => { let n = cardName(a); seen[n] = (seen[n] || 0) + 1; if (seen[n] > 1) n += '#' + seen[n]; return { ...a, name: n, s: a.s || 1 }; });
    frames.push(list);
  }
  const stands = (a) => { if (a.blob === false || a.float) return false; const g = a.ground ?? groundAt(a.x, a.z); return a.y - g < L.standBand; };
  const capsule = (a) => ({ x: a.x, z: a.z, y0: a.y, y1: a.y + L.cardH * a.s, r: L.cardR * a.s });
  const onScreen = (a, c) => { const p = project(c, [a.x, a.y + 1.1 * a.s, a.z]); return p.z > 0.05 && Math.abs(p.x) <= 1.15 && Math.abs(p.y) <= 1.15; };

  // GROUND
  let gWorst = -Infinity, gF = 0, gName = '-', bWorst = 0, bF = 0, bName = '-', gCount = 0; const gFails = new Map();
  for (let F = 0; F < N; F++) for (const a of frames[F]) if (stands(a)) {
    gCount++; const d = a.y - (a.ground ?? groundAt(a.x, a.z));
    if (d > gWorst) { gWorst = d; gF = F; gName = a.name; } if (-d > bWorst) { bWorst = -d; bF = F; bName = a.name; }
    if (d > L.standTol || -d > L.standBite) gFails.set(a.name, (gFails.get(a.name) || []).concat(F));
  }
  if (gCount) { const pass = gWorst <= L.standTol && bWorst <= L.standBite; verdicts.push(pass);
    out.push(`GROUND: standing cards ${gCount} card-frames · widest air under soles ${cm(Math.max(0, gWorst))} (${gName} f${gF}, <= ${cm(L.standTol)}) · deepest sink ${mm(bWorst)} (${bName} f${bF}, <= ${mm(L.standBite)}) -> ${ok(pass)}`);
    for (const [n, fs] of gFails) out.push(`   ${n}: off the ground on ${fs.length} f (f${fs[0]}-${fs[fs.length - 1]})`); }
  else out.push('GROUND: no standing cards found (nothing to measure)');

  // CARD AIR
  let aWorst = Infinity, aF = 0, aPair = '-', aCount = 0;
  for (let F = 0; F < N; F++) { const st = frames[F].filter(stands);
    for (let i = 0; i < st.length; i++) for (let j = i + 1; j < st.length; j++) {
      const pair = [st[i].name, st[j].name].sort().join('|'); if (allowPair.has(pair)) continue;
      const A = capsule(st[i]), B = capsule(st[j]); if (A.y1 < B.y0 || B.y1 < A.y0) continue;
      aCount++; const d = Math.hypot(A.x - B.x, A.z - B.z) - A.r - B.r; if (d < aWorst) { aWorst = d; aF = F; aPair = pair.replace('|', ' <-> '); } } }
  if (aCount) { const pass = aWorst >= L.minCardAir; verdicts.push(pass); out.push(`CARD AIR: least air between two standing cards ${cm(aWorst)} (${aPair} f${aF}, >= ${cm(L.minCardAir)}) -> ${ok(pass)}`); }
  else out.push('CARD AIR: fewer than two standing cards at once (nothing to measure)');

  // CAM AIR
  let cWorst = Infinity, cF = 0, cName = '-';
  for (let F = 0; F < N; F++) for (const a of frames[F]) { if (a.camOk) continue; const A = capsule(a), d = capsuleY(A.x, A.z, A.y0, A.y1, A.r)(cams[F].pos); if (d < cWorst) { cWorst = d; cF = F; cName = a.name; } }
  if (Number.isFinite(cWorst)) { const pass = cWorst >= L.minCamAir; verdicts.push(pass); out.push(`CAM AIR: camera closest to a card body ${cm(cWorst)} (${cName} f${cF}, >= ${cm(L.minCamAir)}) -> ${ok(pass)}`); }

  // TELEPORT + POP (inside one shot)
  let tWorst = 0, tF = 0, tName = '-'; const pops = [];
  for (let F = 1; F < N; F++) { if (shotOf(F) !== shotOf(F - 1)) continue;
    const prev = new Map(frames[F - 1].map((a) => [a.name, a])), cur = new Map(frames[F].map((a) => [a.name, a]));
    for (const [n, a] of cur) { const p = prev.get(n);
      if (p) { const s = Math.hypot(a.x - p.x, a.y - p.y, a.z - p.z); if (s > tWorst) { tWorst = s; tF = F; tName = n; } }
      else if (onScreen(a, cams[F]) && !isPlanned(n, F)) pops.push(`${n} appears at f${F}`); }
    for (const [n, p] of prev) if (!cur.has(n) && onScreen(p, cams[F - 1]) && !isPlanned(n, F)) pops.push(`${n} vanishes at f${F}`); }
  { const pass = tWorst <= L.maxStep; verdicts.push(pass); out.push(`TELEPORT: fastest card move inside a shot ${cm(tWorst)}/f (${tName} f${tF}, <= ${cm(L.maxStep)}) -> ${ok(pass)}`); }
  { const pass = pops.length === 0; verdicts.push(pass); out.push(`POP: ${pops.length} cards appear/vanish on screen mid-shot${pops.length ? ' (' + pops.slice(0, 8).join('; ') + (pops.length > 8 ? '; ...' : '') + ')' : ''} (intended swaps go in planned) -> ${ok(pass)}`); }

  // IN FRAME (opt-in)
  for (const w of spec.inFrame || []) {
    const [a, b] = span(w, N), m = w.margin ?? L.inFrameMargin; let outF = 0, first = -1, seenF = 0, worstX = 0;
    for (let F = a; F <= b; F++) { const c = frames[F].find((x) => x.name === w.name); if (!c) continue; seenF++;
      const p = project(cams[F], [c.x, c.y + (w.at ?? 1.1) * c.s, c.z]), ax = Math.max(Math.abs(p.x), Math.abs(p.y));
      if (p.z <= 0 || ax > 1 - m) { outF++; if (first < 0) first = F; } worstX = Math.max(worstX, p.z > 0 ? ax : 9); }
    const pass = seenF > 0 && outF === 0; verdicts.push(pass);
    out.push(`IN FRAME ${w.name} (f${a}-${b}): ${seenF ? `${outF}/${seenF} f outside${first >= 0 ? ` (first f${first})` : ''} · worst edge ${n1(worstX * 100)} % of half-frame` : 'never present'} -> ${ok(pass)}`);
  }
  return { lines: out, pass: verdicts.every(Boolean) };
}
