#!/usr/bin/env node
// CHECKS WITHOUT RENDERING: measures the camera path and every card contact of the short on all frames, in about a second.
//   node checks.mjs                 (from the project folder; reads web/story.js and, if present, checks.spec.mjs)
//   node checks.mjs --help
// Exit code 0 = all PASS, 1 = something FAILS. It only reports: fix the numbers in web/story.js and run it again.
// The full report is also written to work/checks.txt.
import fs from 'fs';
import path from 'path';
import { pathToFileURL } from 'url';
import * as lib from './checklib.mjs';

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
if (args.includes('--help') || args.includes('-h')) {
  console.log(`checks.mjs: measures the short without rendering it.
  CAMERA  : cuts only at shot starts, shortest shot, still frames, roll, field of view, pace (story.js camAt)
  CARDS   : soles on the ground, air between standing cards, camera never inside a card, no teleport, no pop mid-shot
  CONTACTS: (from checks.spec.mjs) TOUCH / PLANTED / CLEAR, camera clear of solid set pieces, hero in frame
Options: --story web/story.js  --spec checks.spec.mjs  --log work/checks.txt
Exit 0 = all PASS, 1 = something FAILS.`);
  process.exit(0);
}

const root = process.cwd();
const storyPath = path.resolve(root, opt('--story', 'web/story.js'));
const specPath = path.resolve(root, opt('--spec', 'checks.spec.mjs'));
const logPath = path.resolve(root, opt('--log', 'work/checks.txt'));
const story = await import(pathToFileURL(storyPath).href);
for (const k of ['TOTAL', 'SHOTS', 'shotAt', 'camAt', 'actorsAt']) if (!(k in story)) { console.error(`story.js does not export ${k}`); process.exit(1); }

// the card library: the real one if it loads in node, otherwise a stub (draw functions are never called here)
const stub = new Proxy({}, { get: (_, k) => (k === 'headCenter' ? () => 560 : () => 0) });
let T = stub;
try { const p = path.resolve(path.dirname(storyPath), 'toon.js'); if (fs.existsSync(p)) T = await import(pathToFileURL(p).href); } catch { T = stub; }
const actors = (F) => { try { return story.actorsAt(F, T); } catch { T = stub; return story.actorsAt(F, T); } };

let spec = {};
if (fs.existsSync(specPath)) { const m = await import(pathToFileURL(specPath).href); spec = typeof m.default === 'function' ? m.default({ story, lib }) : (m.default || {}); }

const N = story.TOTAL;
const groundAt = spec.groundAt || (() => (story.DECK ?? 0));
const boundaries = spec.cuts || story.SHOTS.map((s) => s.a);
const cam = lib.checkCamera({ frames: N, shot: story.camAt, boundaries, sweeps: spec.sweeps, kicks: spec.kicks || story.KICKS || [], loop: spec.loop, limits: spec.camera });
const cards = lib.checkCards({ frames: N, cams: cam.cams, actors, groundAt, shotOf: (F) => story.shotAt(F).id,
  planned: spec.planned, allowOverlap: spec.allowOverlap, inFrame: spec.inFrame, limits: spec.cards });

// camera vs solid set pieces (houses, roofs, pillars, railings) declared in the spec as signed-distance shapes
const camSolids = (spec.camSolids || []).map((s) => ({ name: `camera <-> ${s.name}`, from: s.from, to: s.to, minAir: s.minAir ?? 0.3, air: (F) => s.surface(cam.cams[F].pos) }));
const con = lib.checkContacts({ frames: N, touches: spec.touches, feet: spec.feet, clear: [...(spec.clear || []), ...camSolids] });

const pass = cam.pass && cards.pass && con.pass;
const report = ['CAMERA', ...cam.lines, '', 'CARDS', ...cards.lines, '', 'CONTACTS',
  ...(con.count ? con.lines : ['(none declared in checks.spec.mjs: add touches / feet / clear / camSolids for set pieces and props)']),
  '', `RESULT: ${pass ? 'PASS' : 'FAIL'}`].join('\n');
fs.mkdirSync(path.dirname(logPath), { recursive: true });
fs.writeFileSync(logPath, report + '\n');
console.log(report);
process.exit(pass ? 0 : 1);
