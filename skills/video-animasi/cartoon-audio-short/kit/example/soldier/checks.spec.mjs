// Checks for "The Soldier Who Never Left": what checks.mjs cannot guess from story.js on its own.
// Copied to the project as checks.spec.mjs by setup.ps1 (only if missing): rewrite it for each new short.
// Every user note that can be measured becomes a line here, and `node checks.mjs` must end in RESULT: PASS before the full render.
// Shapes come from checklib.mjs: plane(y), box(min, max), sphere(c, r), capsuleY(x, z, y0, y1, r), union(...).
const DECK = 6, HALF = 26, BW = 2.3; // the same numbers main.js builds the bridge with
import { box, union } from './checklib.mjs';
const GATE = union(box([-20.75, DECK, 2.4], [-19.65, DECK + 5.5, 3.5]), box([-20.75, DECK, -3.5], [-19.65, DECK + 5.5, -2.4]), box([-20.8, DECK + 5.45, -3.6], [-19.6, DECK + 6.35, 3.6]));

export default ({ lib }) => ({
  // impact shakes are read from story.js `export const KICKS`; sweeps: [{ f0, f1 }] for whip pans (jumps allowed inside)
  // camera: { maxCuts, minShot, stillPx, maxStillPct, maxStillRun, maxRoll, maxRollStep, maxFov }   (limits, optional)
  // cards:  { cardR, standTol, minCardAir, minCamAir, maxStep }                                     (limits, optional)

  // intended swaps: the helmet drawn on the old soldier becomes its own card when the workers lift it
  planned: [{ name: 'helmet', from: 318, to: 345 }],

  // the hero must stay in the 9:16 frame whenever the shot is about him (chest point, 1.1 m above the soles)
  // ACCEPTED (user's choice, 2026-12-16): during the hook pull-back the soldier slides out at the left edge (f26-35) and the
  // camera grazes the near gate pillar (f26-28). A fix that kept him framed was tried and rejected: the original move looks better.
  // So those frames are left out on purpose. In a new short, do not copy these gaps: fix the camera instead.
  inFrame: [
    { name: 'legion', from: 0, to: 25 },
    { name: 'legion', from: 36, to: 149 },
    { name: 'legion', from: 214, to: 277 },
    { name: 'old', from: 278, to: 353 },
    { name: 'old', from: 456, to: 482 },
  ],

  // the camera never passes through solid set pieces (signed distance, metres)
  camSolids: [
    { name: 'deck planks', surface: lib.box([-HALF + 1, DECK - 0.28, -BW], [HALF - 1, DECK, BW]) },
    { name: 'railings', surface: lib.union(lib.box([-HALF + 2, DECK, BW - 0.24], [HALF - 2, DECK + 1.2, BW]), lib.box([-HALF + 2, DECK, -BW], [HALF - 2, DECK + 1.2, -BW + 0.24])) },
    { name: 'gate pillars + lintel (before the pull-back)', to: 23, surface: GATE },
    { name: 'gate pillars + lintel (after the pull-back)', from: 31, surface: GATE },
    { name: 'river surface', surface: lib.plane(0), minAir: 0.5 },
  ],

  // touches: [{ name, point: (F) => [x,y,z], radius, surface, maxGap, maxBite, from, to }]   a hand or prop resting on something
  // feet:    [{ name, foot: (F) => [x,y,z], ground, tol, maxSlide, minOnGround, from, to }]  something that must stay planted
  // clear:   [{ name, air: (F) => metres, minAir, from, to }]                                 air between two things
});
