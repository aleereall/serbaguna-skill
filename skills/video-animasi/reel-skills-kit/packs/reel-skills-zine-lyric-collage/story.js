// Zine lyric collage. Mixed-media analog zine kinetic typography on creased kraft paper:
// halftone photocopy cutouts with masking tape, 4-layer type, animated red wax crayon marks,
// and giant photo-masked cutout hero letters ("Side A -> Note -> Side B Final Cut").
(() => {
  const { W, H, seg, clamp, lerp, hash, rng, text, E } = RS;
  const COND = 'Impact, "Arial Narrow", "Haettenschweiler", sans-serif';
  const MONO = '"Courier New", Consolas, monospace';
  const HAND = '"Segoe Script", "Brush Script MT", "Comic Sans MS", Georgia, serif';
  const C = {
    paper: '#ddd5c7',
    paperDark: '#c8beaa',
    ink: '#151311',
    red: '#c94a3e',
    redDeep: '#a63329',
    tape: 'rgba(234, 224, 198, 0.76)',
    strip: '#ece5d7',
    cyan: '#28a3b8',
    white: '#f4eee2',
  };
  const SH = ['rgba(24,18,10,0.34)', 5, 8, 12];

  // Editable lyric/text config (override via window.ZINE_LINES in brief.js for any song/quote)
  const L = Object.assign({
    issueA: 'ISSUE 09 // SIDE A',
    issueB: 'ISSUE 09 // SIDE B // FINAL CUT',
    noteTag: 'NOTE // 02:14 AM',
    pageTag: 'P. 04 // DO NOT DIAL',
    b1Top: 'SUDAH CUKUP,',
    b1Sub: 'HAPUS SEMUA',
    b2Ghost: 'DI SINI,',
    b2Main: '...BERHENTI',
    b3Main: 'HARAP STOP',
    b3Script: 'calling...',
    b4Line1: 'i will be fine...',
    b4Line2: 'jalan sendiri',
    b5Pre: 'I WILL BE',
    b5Hero: 'FINE',
    b5Post: 'TANPA DRAMA LAGI',
    b6Strip: 'OMONG KOSONG',
  }, globalThis.ZINE_LINES || {});

  const SP = {};

  // ---- 1. Warm creased kraft/newsprint paper background with fibers, speckles & fold shadow ----
  const makePaper = (seed, foldType = 'diag') => RS.cache('zine_paper_' + seed + '_' + foldType, (g, w, h) => {
    const r = rng(seed * 97 + 11);
    const bg = g.createRadialGradient(w * 0.5, h * 0.45, 90, w * 0.5, h * 0.5, h * 0.72);
    bg.addColorStop(0, '#e5ded1');
    bg.addColorStop(0.62, C.paper);
    bg.addColorStop(1, '#c3b8a3');
    g.fillStyle = bg;
    g.fillRect(0, 0, w, h);

    // Subtle organic paper clouding
    for (let i = 0; i < 42; i++) {
      const x = r() * w, y = r() * h, rad = 40 + r() * 140;
      const gr = g.createRadialGradient(x, y, 4, x, y, rad);
      gr.addColorStop(0, r() > 0.5 ? 'rgba(130,112,84,0.045)' : 'rgba(255,250,240,0.055)');
      gr.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = gr;
      g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
    }

    // Fine fiber specks & photocopy dust
    for (let i = 0; i < 650; i++) {
      const x = r() * w, y = r() * h, sz = 0.6 + r() * 1.9;
      g.fillStyle = r() > 0.35 ? `rgba(40,32,24,${(0.05 + r() * 0.14).toFixed(3)})` : `rgba(255,252,244,${(0.1 + r() * 0.18).toFixed(3)})`;
      g.fillRect(x, y, sz, sz * (0.7 + r() * 1.5));
    }

    // Physical folded paper crease shadow
    g.save();
    if (foldType === 'diag') {
      g.translate(w * 0.5, h * 0.82);
      g.rotate(-0.22);
      const fl = g.createLinearGradient(0, -45, 0, 55);
      fl.addColorStop(0, 'rgba(0,0,0,0)');
      fl.addColorStop(0.45, 'rgba(55,44,30,0.11)');
      fl.addColorStop(0.5, 'rgba(255,250,240,0.18)');
      fl.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = fl;
      g.fillRect(-w, -45, w * 2, 100);
    } else if (foldType === 'vert') {
      const fl = g.createLinearGradient(w * 0.46, 0, w * 0.56, 0);
      fl.addColorStop(0, 'rgba(0,0,0,0)');
      fl.addColorStop(0.46, 'rgba(48,38,26,0.12)');
      fl.addColorStop(0.52, 'rgba(255,252,245,0.22)');
      fl.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = fl;
      g.fillRect(w * 0.46, 0, w * 0.1, h);
    }
    g.restore();

    RS.grain(g, 0.13, seed, { blend: 'multiply', scale: 1.35 });
    RS.vignette(g, 0.20, '58,46,30');
  });

  // ---- 2. Corner + registration marks & tilted editorial monospace header ----
  const crosshair = (g, x, y, s = 14) => {
    g.save();
    g.strokeStyle = 'rgba(25,22,19,0.52)';
    g.lineWidth = 1.4;
    g.beginPath();
    g.moveTo(x - s, y); g.lineTo(x + s, y);
    g.moveTo(x, y - s); g.lineTo(x, y + s);
    g.stroke();
    g.restore();
  };

  const zineHeader = (g, label, { align = 'center', bottomMarks = false, dots = false, y = 104 } = {}) => {
    crosshair(g, 48, 62, 14);
    crosshair(g, W - 48, 80, 14);
    if (bottomMarks) {
      crosshair(g, 48, H - 150, 13);
      crosshair(g, W - 48, H - 150, 13);
    }
    g.save();
    g.translate(W / 2, y);
    g.rotate(0.022);
    text(g, label, align === 'left' ? -W / 2 + 54 : 0, 0, {
      font: MONO, weight: 700, size: 15, align, color: 'rgba(21,19,17,0.78)', ls: 2.2,
    });
    g.strokeStyle = 'rgba(21,19,17,0.24)';
    g.lineWidth = 1;
    g.beginPath();
    g.moveTo(-W * 0.43, 14);
    g.lineTo(W * 0.43, 14);
    g.stroke();
    if (dots) {
      RS.disc(g, W * 0.37, -5, 4.2, C.red);
      RS.disc(g, W * 0.40, -5, 4.2, C.cyan);
    }
    g.restore();
  };

  // ---- 3. Translucent beige masking tape with serrated torn ends ----
  const maskingTape = (g, x, y, w = 110, h = 28, rot = -0.18, seed = 1) => {
    const r = rng(seed * 313 + 7);
    g.save();
    g.translate(x, y);
    g.rotate(rot);
    const pts = [];
    const hw = w / 2, hh = h / 2;
    pts.push([-hw, -hh]);
    pts.push([hw, -hh]);
    for (let i = 1; i <= 5; i++) pts.push([hw + (r() - 0.5) * 8, lerp(-hh, hh, i / 6)]);
    pts.push([hw, hh]);
    pts.push([-hw, hh]);
    for (let i = 5; i >= 1; i--) pts.push([-hw + (r() - 0.5) * 8, lerp(-hh, hh, i / 6)]);
    const p = RS.poly(pts, true);
    g.shadowColor = 'rgba(20,15,8,0.14)';
    g.shadowOffsetY = 2;
    g.shadowBlur = 3;
    g.fillStyle = C.tape;
    g.fill(p);
    g.shadowColor = 'transparent';
    g.strokeStyle = 'rgba(255,252,240,0.34)';
    g.lineWidth = 1.2;
    g.stroke(p);
    g.restore();
  };

  // ---- 4. Textured red wax crayon strokes (multi-pass rough grain + draw-on progress) ----
  const samplePoly = (pts, frac) => {
    if (frac <= 0 || pts.length < 2) return [];
    const lens = [0];
    for (let i = 1; i < pts.length; i++) lens.push(lens[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    const target = lens[lens.length - 1] * clamp(frac, 0, 1);
    const out = [pts[0]];
    for (let i = 1; i < pts.length; i++) {
      if (lens[i] <= target) { out.push(pts[i]); continue; }
      const segLen = Math.max(1e-4, lens[i] - lens[i - 1]);
      const q = (target - lens[i - 1]) / segLen;
      out.push([lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q)]);
      break;
    }
    return out;
  };

  const crayonStroke = (g, pts, frac = 1, seed = 1, { width = 7, color = C.red, alpha = 0.88, blend = 'multiply' } = {}) => {
    const sub = samplePoly(pts, frac);
    if (sub.length < 2) return;
    g.save();
    g.lineCap = 'round';
    g.lineJoin = 'round';
    g.globalCompositeOperation = blend;
    for (let pass = 0; pass < 4; pass++) {
      const r = rng(seed * 131 + pass * 47);
      g.strokeStyle = pass === 0 ? C.redDeep : color;
      g.globalAlpha = alpha * (pass === 0 ? 0.45 : 0.34);
      g.lineWidth = Math.max(1.8, width * (0.45 + pass * 0.18));
      g.beginPath();
      sub.forEach(([x, y], i) => {
        const jx = (r() - 0.5) * width * 0.45;
        const jy = (r() - 0.5) * width * 0.55;
        if (i === 0) g.moveTo(x + jx, y + jy);
        else g.lineTo(x + jx, y + jy);
      });
      g.stroke();
    }
    // Wax crumbles along stroke
    const r2 = rng(seed * 571 + 3);
    g.fillStyle = color;
    for (let i = 0; i < sub.length - 1; i++) {
      for (let d = 0; d < 6; d++) {
        const u = r2();
        const x = lerp(sub[i][0], sub[i + 1][0], u) + (r2() - 0.5) * width * 1.1;
        const y = lerp(sub[i][1], sub[i + 1][1], u) + (r2() - 0.5) * width * 1.1;
        g.globalAlpha = 0.25 + r2() * 0.45;
        g.fillRect(x, y, 1.5 + r2() * 2, 1.5 + r2() * 2);
      }
    }
    g.restore();
  };

  const crayonUnderline = (g, x1, y1, x2, y2, frac, seed, width = 7.5) => {
    const r = rng(seed * 89 + 5), pts = [];
    for (let i = 0; i <= 18; i++) {
      const u = i / 18;
      pts.push([lerp(x1, x2, u), lerp(y1, y2, u) + Math.sin(u * Math.PI * 2.4 + seed) * 2.6 + (r() - 0.5) * 3.2]);
    }
    crayonStroke(g, pts, frac, seed, { width });
  };

  const crayonCircle = (g, cx, cy, rx, ry, frac, seed) => {
    const r = rng(seed * 73 + 9), pts = [];
    const steps = 38;
    for (let i = 0; i <= steps; i++) {
      const a = -0.4 + (i / steps) * Math.PI * 2.15;
      pts.push([
        cx + Math.cos(a) * (rx + (r() - 0.5) * 10),
        cy + Math.sin(a) * (ry + (r() - 0.5) * 9),
      ]);
    }
    crayonStroke(g, pts, frac, seed, { width: 7.5 });
  };

  const crayonArrow = (g, x1, y1, x2, y2, frac, seed) => {
    const mid = [(x1 + x2) / 2 + 12, (y1 + y2) / 2];
    const shaft = [];
    for (let i = 0; i <= 10; i++) {
      const u = i / 10, m = 1 - u;
      shaft.push([m * m * x1 + 2 * m * u * mid[0] + u * u * x2, m * m * y1 + 2 * m * u * mid[1] + u * u * y2]);
    }
    crayonStroke(g, shaft, clamp(frac / 0.72), seed, { width: 7 });
    if (frac > 0.68) {
      const hq = clamp((frac - 0.68) / 0.32);
      const a = Math.atan2(y2 - mid[1], x2 - mid[0]);
      const pL = [x2 - Math.cos(a - 0.55) * 28, y2 - Math.sin(a - 0.55) * 28];
      const pR = [x2 - Math.cos(a + 0.55) * 28, y2 - Math.sin(a + 0.55) * 28];
      crayonStroke(g, [pL, [x2, y2], pR], hq, seed + 17, { width: 7 });
    }
  };

  // ---- 5. Procedural monochrome photocopy halftone photos (cassette, overpass, payphone) ----
  const makeHalftoneCutout = (w, h, seed, drawArt) => {
    const src = RS.mk(w, h), sg = src.getContext('2d');
    sg.fillStyle = '#d6d0c4';
    sg.fillRect(0, 0, w, h);
    drawArt(sg, w, h);
    // Convert to crisp high-detail monochrome photocopy halftone
    const ht = RS.halftone(src, { cell: 4.8, angle: 0.52, ink: '#141210', base: '#ece6d8', gain: 0.92 });
    // Clip with rough torn deckle paper polygon
    const out = RS.mk(w + 34, h + 34), og = out.getContext('2d');
    const pad = 17;
    const deckle = RS.wobble([[pad, pad], [pad + w, pad], [pad + w, pad + h], [pad, pad + h]], 9, seed, true, 16);
    og.save();
    og.fillStyle = '#efe9dc';
    og.fill(RS.wobble([[pad - 5, pad - 5], [pad + w + 5, pad - 5], [pad + w + 5, pad + h + 5], [pad - 5, pad + h + 5]], 10, seed + 2, true, 18));
    og.clip(deckle);
    og.drawImage(ht, pad, pad);
    og.restore();
    return out;
  };

  // High-contrast monochrome halftone plate tuned for bold letter masking
  const makeMaskPlate = (w, h, drawArt) => {
    const src = RS.mk(w, h), sg = src.getContext('2d');
    sg.fillStyle = '#5c564e';
    sg.fillRect(0, 0, w, h);
    drawArt(sg, w, h);
    return RS.halftone(src, { cell: 4.0, angle: 0.48, ink: '#0d0c0a', base: '#9e978a', gain: 1.02 });
  };

  const drawCassetteArt = (g, w, h) => {
    g.fillStyle = '#a8a196'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#2d2a26'; g.fillRect(32, 38, w - 64, h - 86);
    g.fillStyle = '#e8e2d5'; g.fillRect(50, 56, w - 100, 68);
    g.fillStyle = '#5a554d'; g.fillRect(50, 82, w - 100, 14);
    g.fillStyle = '#1b1917'; g.fillRect(62, 64, 96, 10);
    for (const rx of [w * 0.34, w * 0.66]) {
      RS.disc(g, rx, h * 0.57, 38, '#141210');
      RS.disc(g, rx, h * 0.57, 20, '#ebe5d8');
      RS.disc(g, rx, h * 0.57, 8, '#1a1816');
    }
    g.fillStyle = '#b4ada0'; g.fillRect(w * 0.42, h * 0.49, w * 0.16, 36);
    g.strokeStyle = '#151311'; g.lineWidth = 4.5;
    for (let i = 0; i < 6; i++) {
      g.beginPath();
      g.moveTo(w * 0.30 + i * 20, h - 48);
      g.bezierCurveTo(w * 0.10 + i * 36, h + 8, w * 0.84 - i * 22, h - 10, w * 0.72 + i * 8, h - 42);
      g.stroke();
    }
  };

  const drawOverpassArt = (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#5a554c'); gr.addColorStop(0.5, '#c8c1b4'); gr.addColorStop(1, '#3e3a34');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    const vx = w * 0.52, vy = h * 0.47;
    g.fillStyle = '#f2ece0'; g.fillRect(vx - 44, vy - 88, 88, 162);
    g.strokeStyle = '#161412'; g.lineWidth = 5.5;
    for (let i = 0; i <= 7; i++) {
      const t = i / 7;
      const lx = lerp(10, vx - 44, t), rx = lerp(w - 10, vx + 44, t);
      const ty = lerp(10, vy - 88, t), by = lerp(h - 10, vy + 74, t);
      g.strokeRect(lx, ty, rx - lx, by - ty);
    }
    for (const [cx, cy] of [[0, 0], [w, 0], [0, h], [w, h], [0, h * 0.52], [w, h * 0.52]]) {
      g.beginPath(); g.moveTo(cx, cy); g.lineTo(vx, vy); g.stroke();
    }
    g.fillStyle = '#0c0b09';
    RS.disc(g, vx, vy + 10, 14, '#0c0b09');
    g.beginPath();
    g.moveTo(vx - 19, vy + 26); g.lineTo(vx + 19, vy + 26);
    g.lineTo(vx + 24, vy + 96); g.lineTo(vx + 6, vy + 96);
    g.lineTo(vx + 10, vy + 154); g.lineTo(vx + 1, vy + 154);
    g.lineTo(vx - 2, vy + 100); g.lineTo(vx - 11, vy + 154);
    g.lineTo(vx - 21, vy + 154); g.lineTo(vx - 17, vy + 96);
    g.closePath(); g.fill();
  };

  const drawPayphoneArt = (g, w, h) => {
    g.fillStyle = '#8b8479'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#dfd8ca'; g.fillRect(36, 22, w - 72, h - 44);
    g.fillStyle = '#3c3833'; g.fillRect(52, 40, w - 104, h - 80);
    g.fillStyle = '#f0eae0';
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) g.fillRect(w * 0.45 + c * 26, h * 0.33 + r * 26, 17, 17);
    g.fillStyle = '#dad3c5'; g.fillRect(w * 0.45, h * 0.17, 72, 28);
    g.fillStyle = '#141210'; g.fillRect(w * 0.47, h * 0.69, 60, 38);
    g.fillStyle = '#12100e';
    g.beginPath(); g.roundRect(66, 64, 38, 166, 15); g.fill();
    g.strokeStyle = '#ece6d8'; g.lineWidth = 4;
    g.beginPath();
    for (let y = 230; y < h - 34; y += 9) { g.lineTo(85 + (y % 18 ? 11 : -11), y); }
    g.stroke();
  };

  // ---- 6. Signature climax effect: Giant photo-masked cutout letters (e.g. "FINE") ----
  const buildMaskedLetter = (ch, plate, size, seed) => RS.cache(`zine_let_${ch}_${seed}`, (g, w, h) => {
    const tmp = RS.mk(w, h), tg = tmp.getContext('2d');
    tg.save();
    tg.translate(w / 2, h * 0.80);
    tg.scale(1.06, 1.38);
    tg.font = `900 ${size}px ${COND}`;
    tg.textAlign = 'center';
    tg.textBaseline = 'alphabetic';
    tg.fillStyle = '#000';
    tg.fillText(ch, 0, 0);
    tg.restore();

    g.drawImage(tmp, 0, 0);
    g.globalCompositeOperation = 'source-in';
    g.drawImage(plate, 0, 0, w, h);
    g.globalCompositeOperation = 'source-atop';
    // Subtle dark Xerox ink density so every letter stays punchy and legible
    g.fillStyle = 'rgba(15,13,11,0.22)';
    g.fillRect(0, 0, w, h);
  }, Math.ceil(size * 0.96), Math.ceil(size * 1.54));

  const drawMaskedWord = (g, k, word, cx, cy, size, at = 0.15) => {
    const chars = word.split('');
    const plates = [SP.platePayphone, SP.plateCassette, SP.plateOverpass, SP.plateCassette];
    const spacing = Math.min(164, (W - 76) / Math.max(1, chars.length));
    const startX = cx - ((chars.length - 1) * spacing) / 2;
    const rots = [-0.032, 0.028, -0.024, 0.034, -0.02, 0.025];
    const dys = [-4, 6, -6, 5, -3, 4];

    chars.forEach((ch, idx) => {
      const age = k.u - (at + idx * 0.085);
      if (age < 0) return;
      const sc = lerp(1.22, 1, E.out3(clamp(age / 0.12)));
      const sprite = buildMaskedLetter(ch, plates[idx % plates.length], size, idx + 1);
      const x = startX + idx * spacing;
      const y = cy + dys[idx % dys.length];
      const rot = rots[idx % rots.length];
      RS.put(g, sprite, x, y, { rot, scale: sc, shadow: ['rgba(20,14,8,0.22)', 4, 6, 6] });
      if (idx === 0) maskingTape(g, x - 6, y - size * 0.62, 54, 14, 0.04, 51);
      if (idx === 2) maskingTape(g, x + 30, y - size * 0.56, 48, 14, 0.62, 52);
    });
  };

  // ---- 7. Torn black paper strip + double red wax crayon strikethrough ----
  const tornBlackStrip = (g, k, label, cx, cy, at, strikeAt) => {
    const age = k.u - at;
    if (age < 0) return;
    const sc = lerp(1.16, 1, E.out3(clamp(age / 0.12)));
    g.save();
    g.translate(cx, cy);
    g.rotate(-0.022);
    g.scale(sc, sc);
    const sw = 440, sh = 72;
    const stripPath = RS.wobble([[-sw / 2, -sh / 2], [sw / 2, -sh / 2], [sw / 2, sh / 2], [-sw / 2, sh / 2]], 7, 77, true, 14);
    g.shadowColor = SH[0]; g.shadowOffsetX = 4; g.shadowOffsetY = 6; g.shadowBlur = 8;
    g.fillStyle = C.ink;
    g.fill(stripPath);
    g.shadowColor = 'transparent';
    text(g, label, 0, 18, { font: COND, weight: 400, size: 48, align: 'center', color: C.white, ls: 2 });
    g.restore();

    if (k.u >= strikeAt) {
      const p1 = clamp((k.u - strikeAt) / 0.22);
      const p2 = clamp((k.u - (strikeAt + 0.16)) / 0.22);
      crayonStroke(g, [[cx - 245, cy + 28], [cx - 40, cy - 2], [cx + 245, cy - 30]], p1, 91, { width: 11, color: '#d8473b', alpha: 0.94, blend: 'source-over' });
      crayonStroke(g, [[cx - 238, cy - 26], [cx + 10, cy + 4], [cx + 242, cy + 32]], p2, 92, { width: 10.5, color: '#d8473b', alpha: 0.94, blend: 'source-over' });
    }
  };

  // ---- 8. Helpers for ghosted display type & subtle paper backing ----
  const paperPatch = (g, x, y, w, h, rot = 0) => {
    g.save();
    g.translate(x, y);
    g.rotate(rot);
    g.fillStyle = 'rgba(244,238,225,0.68)';
    g.fillRect(-w / 2, -h / 2, w, h);
    g.restore();
  };

  const ghostHeadline = (g, main, ghost, x, y, size, rot, age) => {
    if (age < 0) return;
    const sc = lerp(1.14, 1, E.out3(clamp(age / 0.11)));
    g.save();
    g.translate(x, y);
    g.rotate(rot);
    g.scale(sc, sc);
    if (ghost) {
      text(g, ghost, -18, -size * 0.42, { font: COND, weight: 400, size: size * 0.96, align: 'center', color: 'rgba(21,19,17,0.16)', ls: 2 });
    }
    text(g, main, 0, 0, { font: COND, weight: 400, size, align: 'center', color: C.ink, ls: 1.5 });
    g.restore();
  };

  // ---- Pack definition ----
  RS.define({
    open: 0.35,
    step: 10,
    creep: 0.015,
    transition: 'cut',
    init() {
      SP.cassette = makeHalftoneCutout(360, 250, 11, drawCassetteArt);
      SP.overpass = makeHalftoneCutout(340, 440, 23, drawOverpassArt);
      SP.payphone = makeHalftoneCutout(300, 380, 37, drawPayphoneArt);
      SP.plateCassette = makeMaskPlate(240, 360, drawCassetteArt);
      SP.plateOverpass = makeMaskPlate(240, 360, drawOverpassArt);
      SP.platePayphone = makeMaskPlate(240, 360, drawPayphoneArt);
    },
    scenes: [
      // Beat 1: SIDE A — Tilted condensed headline + red crayon underline/arrow + taped halftone cassette
      (g, k) => {
        g.drawImage(makePaper(1, 'diag'), 0, 0);
        zineHeader(g, L.issueA);
        ghostHeadline(g, L.b1Top, null, W * 0.48, 340, 96, -0.055, k.u);
        ghostHeadline(g, L.b1Sub, L.b1Top, W * 0.54, 452, 84, 0.032, k.u - 0.35);
        crayonUnderline(g, 130, 362, 560, 346, seg(k.u, 0.25, 0.65, 'out3'), 12, 8);
        crayonArrow(g, 520, 480, 450, 610, seg(k.u, 0.75, 1.15, 'out3'), 15);
        if (k.u >= 0.55) {
          const sc = lerp(1.12, 1, E.out3(clamp((k.u - 0.55) / 0.14)));
          RS.put(g, SP.cassette, W * 0.48, 810, { rot: -0.075, scale: sc, shadow: SH });
          maskingTape(g, W * 0.30, 675, 108, 28, -0.52, 19);
          maskingTape(g, W * 0.68, 920, 96, 26, -0.45, 20);
        }
      },

      // Beat 2: Overlapping condensed lyric + faded ghost echo behind taped overpass cutout
      (g, k) => {
        g.drawImage(makePaper(2, 'diag'), 0, 0);
        zineHeader(g, 'P. 02 // SIDE A');
        if (k.u >= 0.12) {
          const sc = lerp(1.1, 1, E.out3(clamp((k.u - 0.12) / 0.14)));
          RS.put(g, SP.overpass, W * 0.52, 650, { rot: 0.045, scale: sc, shadow: SH });
          maskingTape(g, W * 0.34, 424, 110, 28, -0.36, 29);
          maskingTape(g, W * 0.71, 868, 102, 26, 0.34, 30);
        }
        ghostHeadline(g, L.b2Main, L.b2Ghost, W * 0.46, 370, 108, -0.038, k.u);
        crayonUnderline(g, 95, 965, 615, 945, seg(k.u, 0.7, 1.15, 'out3'), 26, 7);
      },

      // Beat 3: Circled red crayon phrase + red brush script + taped halftone payphone
      (g, k) => {
        g.drawImage(makePaper(3, 'diag'), 0, 0);
        zineHeader(g, L.pageTag, { align: 'left', dots: true });
        ghostHeadline(g, L.b3Main, null, W * 0.48, 345, 92, -0.025, k.u);
        crayonCircle(g, W * 0.48, 315, 245, 76, seg(k.u, 0.28, 0.82, 'out3'), 33);
        if (k.u >= 0.42) {
          const a = clamp((k.u - 0.42) / 0.25);
          text(g, L.b3Script, W * 0.62, 468, { font: HAND, style: 'italic', weight: 700, size: 58, align: 'center', color: C.red, rot: -0.09, alpha: a });
        }
        if (k.u >= 0.55) {
          const sc = lerp(1.12, 1, E.out3(clamp((k.u - 0.55) / 0.14)));
          RS.put(g, SP.payphone, W * 0.46, 760, { rot: -0.04, scale: sc, shadow: SH });
          maskingTape(g, W * 0.46, 560, 118, 28, 0.06, 39);
        }
      },

      // Beat 4: Minimal breathing frame (NOTE // 02:14 AM) + casual handwritten marker & diagonal red crayon line
      (g, k) => {
        g.drawImage(makePaper(4, 'vert'), 0, 0);
        zineHeader(g, L.noteTag, { align: 'left' });
        if (k.u >= 0.55) {
          const p1 = clamp((k.u - 0.55) / 0.35);
          text(g, L.b4Line1, W * 0.36, 540, { font: HAND, style: 'italic', weight: 700, size: 50, align: 'center', color: C.ink, rot: -0.04, alpha: p1 });
          crayonUnderline(g, 115, 566, 405, 554, seg(k.u, 0.78, 1.15, 'out3'), 44, 6.5);
        }
        if (k.u >= 1.2) {
          crayonStroke(g, [[340, 588], [430, 680], [505, 756]], seg(k.u, 1.18, 1.62, 'out3'), 45, { width: 6.5 });
          const p2 = clamp((k.u - 1.38) / 0.32);
          text(g, L.b4Line2, W * 0.62, 818, { font: HAND, style: 'italic', weight: 700, size: 52, align: 'center', color: C.ink, rot: 0.035, alpha: p2 });
        }
      },

      // Beat 5: CLIMAX HERO REVEAL — ISSUE 09 // SIDE B // FINAL CUT + giant photo-masked cutout letters ("FINE")
      (g, k) => {
        g.drawImage(makePaper(5, 'diag'), 0, 0);
        zineHeader(g, L.issueB);
        if (k.u >= 0.05) {
          paperPatch(g, W / 2, 336, 220, 64, -0.015);
          maskingTape(g, W / 2 - 42, 304, 88, 22, -0.06, 50);
          text(g, L.b5Pre, W / 2, 354, { font: COND, weight: 400, size: 52, align: 'center', color: C.ink, ls: 2 });
        }
        drawMaskedWord(g, k, L.b5Hero, W / 2, 608, 232, 0.18);
        crayonUnderline(g, 74, 804, W - 74, 808, seg(k.u, 0.62, 1.05, 'out3'), 58, 7.5);
        if (k.u >= 0.82) {
          const sc = lerp(1.08, 1, E.out3(clamp((k.u - 0.82) / 0.14)));
          g.save();
          g.translate(W / 2, 922);
          g.scale(sc, sc);
          paperPatch(g, 0, -14, 460, 66, 0.01);
          text(g, L.b5Post, 0, 6, { font: COND, weight: 400, size: 48, align: 'center', color: C.ink, ls: 1.5 });
          g.restore();
        }
      },

      // Beat 6: ENDING — Climax lockup holds with crop marks + torn black strip + double red crayon strikethrough
      (g, k) => {
        g.drawImage(makePaper(5, 'diag'), 0, 0);
        zineHeader(g, L.issueB, { bottomMarks: true });
        paperPatch(g, W / 2, 310, 220, 62, -0.015);
        text(g, L.b5Pre, W / 2, 328, { font: COND, weight: 400, size: 50, align: 'center', color: C.ink, ls: 2 });
        drawMaskedWord(g, { u: 9 }, L.b5Hero, W / 2, 574, 224, 0);
        crayonUnderline(g, 74, 766, W - 74, 770, 1, 58, 7.5);
        paperPatch(g, W / 2, 862, 460, 60, 0.01);
        text(g, L.b5Post, W / 2, 880, { font: COND, weight: 400, size: 46, align: 'center', color: C.ink, ls: 1.5 });
        tornBlackStrip(g, k, L.b6Strip, W / 2, 988, 0.25, 0.72);
      },
    ],
    // Kinetic typography IS the caption in this look; keep RS.caption silent so nothing double-draws
    caption: () => {},
    sound: { music: 'lofi', bpm: 104, ui: 'snap', cut: 'thud', hit: 'thud', open: 'thud' },
  });
})();
