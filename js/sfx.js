// Sound for the game (owner 2026-12-20 picked "เสียงในเกม"): sound effects are real recordings (js/sfx_smp.js, assets/audio/sfx/,
// owner 2026-12-20 "อยากได้เสียงที่สมจริง") with the synthesised recipes in R as the fallback while they load; music comes from files the owner generates (BGM below, empty until they arrive). window.SFX:
//   SFX.play(name, {pan, vol, pitch, rand, crit, big, n, col, stars, up})  one sound (names in R; SFX.BOARD = the test board)
//   SFX.music('lobby' | 'battle' | 'boss' | null)                          background music (crossfades; waits for a file)
//   SFX.cfg / SFX.set('sfx' | 'bgm' | 'mute', v)                           settings, saved in localStorage bugsquad_audio_v1
//   SFX.render(name, o) → AudioBuffer                                       offline render (tests: level, length, no clipping)
// Browsers start sound only after the first tap on each page, so a page is silent until then.
(function () {
  const KEY = 'bugsquad_audio_v1';
  const cfg = (() => { let c = null; try { c = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
    c = c && c.v === 1 ? c : {}; return { v: 1, sfx: num(c.sfx, .8), bgm: num(c.bgm, .6), mute: !!c.mute }; })();
  function num(v, d) { return typeof v === 'number' && v >= 0 && v <= 1 ? v : d; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(cfg)); } catch (e) {} }

  // ---------- notes ----------
  const NI = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  const N = s => { const m = /^([A-G])(#|b)?(-?\d)$/.exec(s); const n = NI[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0) + (+m[3] + 1) * 12; return 440 * Math.pow(2, (n - 69) / 12); };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const rnd = (a, b) => a + Math.random() * (b - a);

  // ---------- a context bundle: noise, reverb, the bus the sounds go to ----------
  function bundle(c, dest) {
    const sr = c.sampleRate, nb = c.createBuffer(1, sr * 2, sr), nd = nb.getChannelData(0);
    for (let i = 0; i < nd.length; i++) nd[i] = Math.random() * 2 - 1;
    const L = Math.floor(sr * 1.3), ir = c.createBuffer(2, L, sr);
    for (let ch = 0; ch < 2; ch++) { const d = ir.getChannelData(ch); let lp = 0; for (let i = 0; i < L; i++) { lp = lp * .55 + (Math.random() * 2 - 1) * .45; d[i] = lp * Math.pow(1 - i / L, 3.4); } }
    const rev = c.createConvolver(); rev.buffer = ir; const rg = c.createGain(); rg.gain.value = .55; rev.connect(rg); rg.connect(dest);
    return { c, noise: nb, rev, out: dest };
  }
  function compressor(c) { const k = c.createDynamicsCompressor(); k.threshold.value = -14; k.knee.value = 10; k.ratio.value = 4; k.attack.value = .002; k.release.value = .15; return k; }
  // trim (+3.5 dB) → compressor → soft clip; returns [input, output]
  function chain(c) { const tr = c.createGain(); tr.gain.value = 1.5; const k = compressor(c); const ws = c.createWaveShaper(); const n = 1024, cu = new Float32Array(n);
    for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; cu[i] = Math.tanh(x * 1.2) / Math.tanh(1.2); } ws.curve = cu; ws.oversample = '2x'; tr.connect(k); k.connect(ws); return [tr, ws]; }

  // ---------- the builder every recipe draws with ----------
  function builder(X, t0, o) {
    const c = X.c, vol = o.vol == null ? 1 : o.vol, pm = o.pitch || 1;
    const env = (G, t, a, g, d, hold) => { g = Math.max(.0002, g); G.setValueAtTime(.0001, t); G.exponentialRampToValueAtTime(g, t + a); if (hold) G.setValueAtTime(g, t + a + hold); G.exponentialRampToValueAtTime(.0001, t + d); };
    function route(node, p, t) {
      let dst = X.out; const pan = p.pan != null ? p.pan : o.pan;
      if (pan && c.createStereoPanner) { const s = c.createStereoPanner(); s.pan.setValueAtTime(clamp(pan, -1, 1), t); s.connect(X.out); dst = s; }
      node.connect(dst);
      if (p.rv && X.rev) { const s = c.createGain(); s.gain.value = p.rv; node.connect(s); s.connect(X.rev); }
    }
    const B = {
      N,
      tone(p) { const t = t0 + (p.at || 0), d = p.dur || .2, a = p.a || .004, g = (p.g || .2) * vol;
        const os = c.createOscillator(); os.type = p.type || 'sine'; const f = (p.f || 440) * pm;
        os.frequency.setValueAtTime(f, t); if (p.f1) os.frequency.exponentialRampToValueAtTime(Math.max(20, p.f1 * pm), t + (p.glide || d));
        if (p.vib) { const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = p.vib[0]; lg.gain.value = p.vib[1]; l.connect(lg); lg.connect(os.detune); l.start(t); l.stop(t + d + .05); }
        let n = os; if (p.lp) { const fl = c.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.setValueAtTime(p.lp, t); if (p.lp1) fl.frequency.exponentialRampToValueAtTime(p.lp1, t + d); fl.Q.value = p.q || .7; os.connect(fl); n = fl; }
        const e = c.createGain(); env(e.gain, t, a, g, d, p.hold); n.connect(e); route(e, p, t); os.start(t); os.stop(t + d + .05); },
      nz(p) { const t = t0 + (p.at || 0), d = p.dur || .2, a = p.a || .003, g = (p.g || .2) * vol;
        const s = c.createBufferSource(); s.buffer = X.noise; s.loop = true;
        const fl = c.createBiquadFilter(); fl.type = p.type || 'bandpass'; fl.frequency.setValueAtTime(p.f || 1000, t);
        if (p.f1) fl.frequency.exponentialRampToValueAtTime(p.f1, t + (p.glide || d)); fl.Q.value = p.q == null ? 1 : p.q;
        const e = c.createGain(); env(e.gain, t, a, g, d, p.hold); s.connect(fl); fl.connect(e); route(e, p, t); s.start(t, Math.random() * 1.5); s.stop(t + d + .05); },
      // struck metal / glass (inharmonic) and soft chimes (harmonic)
      bell(f, p = {}) { (p.parts || [[1, 1], [2.76, .42], [5.4, .2], [8.93, .08]]).filter(([m]) => f * m * pm < 16000).forEach(([m, gm], k) => B.tone(Object.assign({}, p, { f: f * m, g: (p.g || .1) * gm, dur: (p.dur || .6) / (1 + k * .5), a: p.a || .002 }))); },
      chime(f, p = {}) { B.bell(f, Object.assign({ parts: [[1, 1], [2, .38], [3, .16], [4.2, .07]] }, p)); },
      pluck(f, p = {}) { const g = p.g || .15, d = p.dur || .22;
        B.tone(Object.assign({}, p, { type: 'triangle', f, dur: d, g, a: .002 })); B.tone(Object.assign({}, p, { f: f * 2, dur: d * .5, g: g * .25, a: .002 }));
        B.nz(Object.assign({}, p, { type: 'highpass', f: 5000, dur: .012, g: g * .3, a: .001 })); },
      grains(n, span, p) { for (let k = 0; k < n; k++) B.nz(Object.assign({}, p, { at: (p.at || 0) + Math.random() * span, dur: p.dur || .012, g: (p.g || .08) * rnd(.4, 1), f: (p.f || 3000) * rnd(.7, 1.3), a: .001 })); },
      thump(g = .32, p = {}) { const f = p.f || 230, f1 = p.f1 || 70, d = p.dur || .14;
        B.tone(Object.assign({}, p, { f, f1, dur: d, g: g * .65, a: .002 })); B.tone(Object.assign({}, p, { type: 'triangle', f: 540, f1: 260, dur: .07, g: g * .9, a: .002 }));
        B.nz(Object.assign({}, p, { type: 'bandpass', f: 1100, q: .9, dur: .06, g: g * 1.1, a: .001 })); B.nz(Object.assign({}, p, { type: 'highpass', f: 1800, dur: .025, g: g * .55, a: .001 })); },
      boom(g = .3, p = {}) { B.tone(Object.assign({}, p, { f: 70, f1: 34, dur: p.dur || .45, g: g * .75, a: .004 })); B.tone(Object.assign({}, p, { type: 'sawtooth', f: 92, f1: 46, dur: p.dur || .45, g: g * .4, a: .004, lp: 800, lp1: 260 })); },
      arp(notes, step, p) { notes.forEach((n, k) => B.tone(Object.assign({}, p, { f: N(n), at: (p.at || 0) + k * step }))); },
    };
    return B;
  }

  // ---------- the sounds: [length s, recipe, min gap s] ----------
  const EL = ['fire', 'wind', 'poison', 'earth', 'thunder', 'ice', 'water', 'light', 'dark', 'phys'];
  const ELNOTE = { fire: 'E5', wind: 'A5', poison: 'D5', earth: 'C5', thunder: 'B5', ice: 'E6', water: 'G5', light: 'C6', dark: 'A4', phys: 'G5' };
  function hitLayer(B, el, o) {
    switch (el) {
      case 'fire': B.nz({ type: 'lowpass', f: 3200, f1: 700, dur: .36, a: .01, g: .24 }); B.grains(7, .3, { type: 'highpass', f: 3600, g: .1 }); break;
      case 'wind': B.nz({ type: 'bandpass', f: 2800, f1: 700, q: 1.4, dur: .3, a: .01, g: .3 }); B.nz({ type: 'highpass', f: 5200, dur: .06, g: .1 }); break;
      case 'poison': [0, .05, .1].forEach(at => B.tone({ f: rnd(480, 760), f1: rnd(900, 1250), dur: .06, g: .1, at })); B.nz({ type: 'lowpass', f: 900, dur: .16, g: .15 }); break;
      case 'earth': B.boom(.22, { dur: .26 }); B.nz({ type: 'lowpass', f: 1400, f1: 300, dur: .25, g: .16 }); B.nz({ type: 'bandpass', f: 650, q: 1, dur: .18, g: .3 }); B.grains(7, .22, { type: 'bandpass', f: 1400, q: 1, g: .2, dur: .02 }); break;
      case 'thunder': B.tone({ type: 'sawtooth', f: 1900, f1: 260, dur: .13, g: .13, lp: 4200 }); B.grains(10, .18, { type: 'highpass', f: 3000, g: .18 }); B.nz({ type: 'highpass', f: 2600, dur: .16, g: .1 }); break;
      case 'ice': B.bell(2200, { parts: [[1, 1], [2.76, .5], [5.4, .3]], dur: .42, g: .09 }); B.nz({ type: 'highpass', f: 6000, dur: .12, g: .14 }); B.bell(3300, { dur: .2, g: .035, at: .06 }); B.bell(2700, { dur: .2, g: .03, at: .11 }); break;
      case 'water': B.nz({ type: 'bandpass', f: 1300, f1: 380, q: .7, dur: .26, g: .3 }); B.tone({ f: 320, f1: 860, dur: .08, g: .12, at: .01 }); break;
      case 'light': B.bell(1760, { parts: [[1, 1], [1.5, .6], [2, .45], [3, .2]], dur: .5, g: .07, rv: .35 }); B.tone({ f: 3520, dur: .18, g: .03 }); break;
      case 'dark': B.tone({ type: 'sawtooth', f: 110, f1: 68, dur: .36, g: .2, a: .03, lp: 1100, lp1: 300 }); B.nz({ type: 'bandpass', f: 800, f1: 300, q: 1.2, dur: .32, a: .02, g: .3 }); B.tone({ f: 55, dur: .3, g: .12 }); break;
      default: B.nz({ type: 'bandpass', f: 1200, q: .8, dur: .09, g: .42 }); B.tone({ type: 'triangle', f: 700, f1: 380, dur: .06, g: .12 });
    }
  }
  function hit(el) { return [.55, (B, o) => { const g = o.big ? 1.3 : 1; B.thump(.32 * g); if (o.big) B.boom(.3, { dur: .42 }); hitLayer(B, el, o);
    if (o.crit) { B.bell(3136, { parts: [[1, 1], [2.76, .3]], dur: .32, g: .07, at: .01 }); B.nz({ type: 'highpass', f: 4500, dur: .05, g: .12 }); } }, .045]; }
  const hurtCore = (B, o) => { const g = o.big ? .38 : .3; B.tone({ f: 240, f1: 80, dur: .16, g: g * .65 }); B.tone({ type: 'triangle', f: 480, f1: 200, dur: .09, g: g * .95 }); B.nz({ type: 'lowpass', f: 1600, dur: .09, g: .14 }); B.nz({ type: 'bandpass', f: 1000, q: .8, dur: .07, g: .3 }); if (o.big) B.boom(.25, { dur: .35 }); };

  const R = {
    // menus
    tap: [.12, B => { B.tone({ f: 1150, f1: 620, dur: .075, g: .24, a: .002 }); B.nz({ type: 'highpass', f: 3500, dur: .018, g: .07 }); }, .03],
    tab: [.1, B => { B.tone({ type: 'triangle', f: 880, dur: .06, g: .2 }); B.tone({ f: 1760, dur: .05, g: .07, at: .004 }); }, .03],
    page: [.25, B => { B.nz({ type: 'bandpass', f: 500, f1: 2600, q: .9, dur: .2, a: .05, g: .15 }); B.tone({ f: 520, f1: 780, dur: .12, g: .08, at: .02 }); }, .08],
    back: [.22, B => { B.nz({ type: 'bandpass', f: 2400, f1: 600, q: .9, dur: .18, a: .03, g: .14 }); B.tone({ f: 700, f1: 420, dur: .1, g: .11 }); }, .08],
    open: [.4, B => { B.tone({ f: 520, f1: 900, dur: .12, g: .1 }); B.chime(1320, { dur: .3, g: .05, at: .05, rv: .3 }); }, .08],
    close: [.15, B => { B.tone({ f: 820, f1: 440, dur: .11, g: .16 }); }, .05],
    no: [.25, B => { [0, .11].forEach(at => B.tone({ type: 'triangle', f: 233, dur: .09, g: .2, at, lp: 1600 })); B.tone({ type: 'square', f: 116.5, dur: .18, g: .03, lp: 700 }); }, .15],
    toggle: [.16, B => { B.tone({ f: 700, dur: .05, g: .12 }); B.tone({ f: 1050, dur: .07, g: .12, at: .055 }); }, .05],
    toggleOff: [.16, B => { B.tone({ f: 1050, dur: .05, g: .12 }); B.tone({ f: 700, dur: .07, g: .12, at: .055 }); }, .05],
    select: [.25, B => { B.pluck(N('E5'), { g: .15 }); B.tone({ f: N('E6'), dur: .12, g: .035, at: .01 }); }, .04],
    tip: [.12, B => { B.tone({ f: N('E6'), f1: N('A6'), dur: .07, g: .17 }); }, .1],
    story: [.1, B => { B.tone({ f: N('A5'), dur: .05, g: .17 }); B.tone({ f: N('E6'), dur: .04, g: .07, at: .02 }); }, .05],
    gem: [.6, B => { B.bell(N('G6'), { parts: [[1, 1], [2.76, .45], [5.4, .2]], dur: .45, g: .09 }); B.bell(N('C7'), { parts: [[1, 1], [2.76, .4]], dur: .4, g: .07, at: .07, rv: .25 }); B.nz({ type: 'highpass', f: 7000, dur: .02, g: .05 }); }, .06],
    gem_off: [.3, B => { B.chime(N('C6'), { dur: .25, g: .06 }); B.tone({ f: N('C6'), f1: N('G5'), dur: .1, g: .05 }); }, .06],
    item: [.45, B => { B.nz({ type: 'bandpass', f: 3000, q: 6, dur: .12, g: .14 }); B.bell(880, { parts: [[1, 1], [2.4, .5], [4.1, .3]], dur: .38, g: .09 }); }, .06],
    node: [.45, B => { B.tone({ f: N('A5'), dur: .25, g: .08, rv: .25 }); B.tone({ f: N('E6'), dur: .35, g: .08, at: .07, rv: .3 }); }, .05],
    node_off: [.4, B => { B.tone({ f: N('E6'), dur: .2, g: .07 }); B.tone({ f: N('A5'), dur: .3, g: .07, at: .07 }); }, .05],
    coin: [.4, B => { B.tone({ type: 'square', f: N('B6'), dur: .07, g: .03, lp: 6000 }); B.tone({ f: N('B6'), dur: .07, g: .05 }); B.tone({ type: 'square', f: N('E7'), dur: .3, g: .03, lp: 6000, at: .075 }); B.tone({ f: N('E7'), dur: .3, g: .05, at: .075, rv: .2 }); }, .06],
    reward: [.7, B => { B.arp(['C6', 'E6', 'G6', 'C7'], .045, { dur: .35, g: .06, rv: .3 }); B.nz({ type: 'highpass', f: 6500, dur: .45, a: .05, g: .03, rv: .3 }); }, .1],
    exp: [.35, B => { B.tone({ f: 400, f1: 900, dur: .12, g: .2 }); B.chime(N('E7'), { dur: .25, g: .05, at: .07 }); }, .06],
    levelup: [1.3, B => { B.arp(['C5', 'E5', 'G5', 'C6', 'E6'], .06, { type: 'triangle', dur: .25, g: .07 }); B.arp(['C6', 'E6', 'G6', 'C7', 'E7'], .06, { dur: .2, g: .025 });
      ['C6', 'E6', 'G6'].forEach(n => B.tone({ type: 'triangle', f: N(n), dur: .85, g: .045, a: .01, hold: .2, at: .32, rv: .35 })); B.nz({ type: 'highpass', f: 6500, dur: .7, a: .1, g: .035, at: .3, rv: .3 }); }, .2],
    ascend: [1.7, B => { B.nz({ type: 'bandpass', f: 200, f1: 3200, q: .8, dur: .6, a: .4, g: .16 }); B.boom(.3, { dur: .6, at: .52 });
      ['C4', 'G4', 'C5', 'E5'].forEach(n => B.tone({ type: 'sawtooth', f: N(n), dur: .95, g: .035, a: .01, lp: 2400, lp1: 900, at: .5 }));
      ['C7', 'G6', 'E7', 'C7'].forEach((n, k) => B.chime(N(n), { dur: .6, g: .05, at: .55 + k * .07, rv: .35 })); }, .3],
    summon: [2.1, B => { B.nz({ type: 'bandpass', f: 300, f1: 5000, q: .9, dur: 1.05, a: .9, g: .12 }); B.tone({ f: 220, f1: 1200, dur: 1, a: .8, g: .045 });
      ['C6', 'E6', 'G6', 'A6', 'C7', 'E7'].forEach((n, k) => B.chime(N(n), { dur: .7, g: .05, at: 1 + k * .035, rv: .4 })); B.boom(.28, { dur: .5, at: 1 });
      B.nz({ type: 'highpass', f: 6000, dur: .9, a: .05, g: .04, at: 1, rv: .4 }); }, .5],
    start: [.8, B => { B.nz({ type: 'bandpass', f: 300, f1: 3000, dur: .3, a: .2, g: .1 }); B.thump(.36, { at: .22, f: 190, f1: 60, dur: .3 });
      ['G3', 'D4', 'G4'].forEach(n => B.tone({ type: 'sawtooth', f: N(n), dur: .45, g: .04, lp: 1800, lp1: 700, at: .22 })); }, .3],
    // battle: commands and moves
    cmd_b: [.2, B => { B.pluck(N('G5'), { g: .17 }); }, .03],
    cmd_s: [.3, B => { B.pluck(N('B5'), { g: .17 }); B.chime(N('B6'), { dur: .25, g: .035, at: .03 }); }, .03],
    cmd_u: [.5, B => { B.pluck(N('D6'), { g: .13 }); B.chime(N('A6'), { dur: .4, g: .05, at: .04, rv: .3 }); B.nz({ type: 'highpass', f: 6000, dur: .25, g: .03, at: .04 }); }, .03],
    cancel: [.2, B => { B.pluck(N('D5'), { g: .12, dur: .14 }); B.tone({ f: N('D5'), f1: N('A4'), dur: .1, g: .05 }); }, .03],
    action: [.6, B => { B.thump(.4, { f: 200, f1: 55, dur: .3 }); B.nz({ type: 'lowpass', f: 1600, dur: .14, g: .22 }); B.nz({ type: 'bandpass', f: 400, f1: 3000, q: .9, dur: .3, a: .12, g: .14 });
      ['G4', 'D5', 'G5'].forEach(n => B.tone({ type: 'sawtooth', f: N(n), dur: .32, g: .06, lp: 1800, lp1: 700, at: .05 })); }, .2],
    swing: [.2, B => { B.nz({ type: 'bandpass', f: 1300, f1: 4200, q: 1.1, dur: .16, a: .04, g: .22 }); }, .06],
    cast: [.5, (B, o) => { const el = ELNOTE[o.el] ? o.el : 'phys'; B.tone({ type: 'triangle', f: 300, f1: 900, dur: .28, a: .05, g: .08 });
      B.nz({ type: 'bandpass', f: 800, f1: 3200, q: 1.5, dur: .3, a: .08, g: .06 }); B.chime(N(ELNOTE[el]), { dur: .35, g: .05, at: .18, rv: .3 }); }, .08],
    ult: [1.3, B => { B.nz({ type: 'bandpass', f: 220, f1: 6000, q: .8, dur: .5, a: .25, g: .22 }); B.boom(.3, { dur: .7, at: .42 });
      B.bell(2637, { parts: [[1, 1], [2.76, .4], [5.4, .2]], dur: .9, g: .08, at: .44, rv: .4 }); B.nz({ type: 'highpass', f: 4000, dur: .5, g: .05, at: .44, rv: .4 }); }, .3],
    block: [.35, B => { B.bell(700, { parts: [[1, 1], [2.4, .5], [3.9, .3]], dur: .28, g: .1 }); B.nz({ type: 'bandpass', f: 2600, q: 3, dur: .05, g: .15 }); }, .05],
    // the six lines
    kill: [.5, B => { B.nz({ type: 'lowpass', f: 2200, f1: 260, dur: .38, a: .01, g: .26 }); B.tone({ f: 620, f1: 180, dur: .22, g: .13 }); B.chime(N('E6'), { dur: .3, g: .03, at: .12, rv: .3 }); }, .06],
    break: [.75, B => { B.nz({ type: 'highpass', f: 2200, dur: .09, g: .32, a: .001 }); B.bell(1180, { parts: [[1, 1], [1.7, .6], [2.9, .4], [4.3, .25]], dur: .6, g: .1 });
      B.grains(6, .3, { type: 'bandpass', f: 4200, q: 2, g: .07, dur: .015 }); B.thump(.25, { f: 200, f1: 70, dur: .2 }); }, .1],
    shard: [.4, B => { B.chime(N('D7'), { dur: .35, g: .09, rv: .3 }); }, .08],
    wound: [.18, B => { B.nz({ type: 'bandpass', f: 950, q: 2, dur: .1, g: .24 }); B.tone({ f: 520, f1: 260, dur: .1, g: .14 }); }, .06],
    ripe: [.35, B => { B.tone({ f: 420, f1: 760, dur: .09, g: .14 }); B.chime(N('A5'), { dur: .25, g: .04, at: .06 }); }, .08],
    harvest: [.6, B => { B.thump(.28, { f: 210, f1: 70, dur: .2 }); ['E6', 'G6', 'C7'].forEach((n, k) => B.chime(N(n), { dur: .3, g: .06, at: .04 + k * .05, rv: .25 })); B.nz({ type: 'highpass', f: 3000, dur: .12, g: .1 }); }, .08],
    heal: [.7, B => { B.arp(['C6', 'E6', 'G6'], .065, { dur: .42, g: .06, a: .01, rv: .35 }); B.nz({ type: 'highpass', f: 7000, dur: .45, a: .05, g: .02, rv: .3 }); }, .12],
    shield: [.7, B => { B.tone({ type: 'triangle', f: N('A5'), dur: .5, g: .06, a: .04, vib: [6, 14], rv: .35 }); B.tone({ type: 'triangle', f: N('E6'), dur: .45, g: .04, a: .06, vib: [6.5, 12], at: .04, rv: .35 });
      B.nz({ type: 'highpass', f: 5000, dur: .3, a: .05, g: .025 }); }, .12],
    absorb: [.3, B => { B.bell(N('A6'), { parts: [[1, 1], [2.76, .4]], dur: .26, g: .1 }); B.nz({ type: 'bandpass', f: 4200, q: 4, dur: .05, g: .12 }); }, .06],
    signal: [.25, B => { B.tone({ f: N('E6'), dur: .07, g: .08 }); B.tone({ f: N('A6'), dur: .12, g: .08, at: .075 }); }, .06],
    follow: [.2, B => { B.tone({ f: 600, f1: 2400, dur: .09, g: .14 }); B.nz({ type: 'bandpass', f: 1500, f1: 5000, q: 1.2, dur: .12, g: .14, at: .02 }); }, .06],
    gems: [.45, B => { ['G6', 'B6', 'D7'].forEach((n, k) => B.chime(N(n), { dur: .3, g: .05, at: k * .04, rv: .3 })); }, .1],
    extra: [.9, B => { ['C4', 'G4', 'C5'].forEach(n => B.tone({ type: 'sawtooth', f: N(n), dur: .65, g: .05, a: .02, lp: 2200, lp1: 900 }));
      B.nz({ type: 'bandpass', f: 300, f1: 4000, dur: .35, a: .15, g: .1 }); B.chime(N('C7'), { dur: .6, g: .05, at: .12, rv: .35 }); }, .3],
    grudge: [.8, B => { B.tone({ type: 'sawtooth', f: 73, f1: 146, dur: .45, a: .08, g: .1, lp: 500, lp1: 1500 }); B.thump(.22, { f: 180, f1: 60, dur: .3, at: .3 }); }, .2],
    lamp: [1, (B, o) => { const f = N(['C6', 'D6', 'E6', 'G6', 'A6'][(o.col | 0) % 5]); B.chime(f, { parts: [[1, 1], [2, .4], [3, .18]], dur: .8, g: .08, rv: .4 }); B.tone({ f: f * 2, dur: .2, g: .02 }); }, .05],
    aim_big: [1, B => { [0, .42].forEach(at => { B.tone({ type: 'sawtooth', f: N('D4'), dur: .38, a: .03, g: .08, lp: 1600, vib: [5, 25], at }); B.tone({ type: 'sawtooth', f: N('A4'), dur: .38, a: .03, g: .035, lp: 1600, at }); }); }, 1.5],
    round: [.12, B => { B.tone({ f: 1250, f1: 1100, dur: .05, g: .1 }); B.tone({ type: 'triangle', f: 620, dur: .07, g: .09, at: .03 }); }, .3],
    wave: [.6, B => { [0, .18].forEach(at => B.thump(.3, { f: 170, f1: 55, dur: .3, at })); B.nz({ type: 'bandpass', f: 300, f1: 2000, dur: .4, a: .2, g: .08 }); }, .5],
    // enemies: wind-up by attack style, then the hero's hurt at impact (flavoured by the same style)
    en_lunge: [.25, B => { B.nz({ type: 'bandpass', f: 700, f1: 2600, q: 1, dur: .2, a: .05, g: .22 }); }, .05],
    en_charge: [.5, B => { B.nz({ type: 'lowpass', f: 650, dur: .42, a: .1, g: .2 }); B.tone({ type: 'sawtooth', f: 58, dur: .42, a: .1, g: .07, lp: 600 }); B.nz({ type: 'bandpass', f: 500, f1: 2500, dur: .2, a: .05, g: .08, at: .25 }); }, .1],
    en_hop: [.2, B => { B.tone({ f: 320, f1: 900, dur: .16, g: .14 }); }, .05],
    en_pebble: [.35, B => { B.nz({ type: 'bandpass', f: 1500, f1: 900, q: 2, dur: .25, g: .17 }); B.tone({ f: 1300, f1: 800, dur: .3, g: .07 }); }, .05],
    en_slime: [.2, B => { B.tone({ f: 420, f1: 200, dur: .13, g: .16 }); B.nz({ type: 'bandpass', f: 900, q: 2, dur: .1, g: .16 }); }, .05],
    en_tendril: [.35, B => { B.nz({ type: 'bandpass', f: 400, f1: 3000, q: 1, dur: .3, a: .08, g: .22 }); B.tone({ type: 'sawtooth', f: 82, dur: .3, g: .06, lp: 300 }); }, .05],
    en_beam: [.55, B => { B.tone({ f: 200, f1: 1300, dur: .5, a: .1, g: .08 }); B.tone({ type: 'sawtooth', f: 100, f1: 400, dur: .5, a: .1, g: .05, lp: 1200, lp1: 3000 }); }, .1],
    en_wave: [.85, B => { B.nz({ type: 'bandpass', f: 150, f1: 2200, q: .8, dur: .75, a: .4, g: .24 }); B.tone({ type: 'sawtooth', f: 55, dur: .75, a: .3, g: .08, lp: 400 }); }, .2],
    en_sound: [.45, B => { B.tone({ type: 'sawtooth', f: 3100, dur: .4, a: .02, g: .07, lp: 6000, vib: [38, 60] }); }, .1],
    en_spore: [.35, B => { B.nz({ type: 'lowpass', f: 1400, f1: 500, dur: .3, a: .03, g: .16 }); [0, .07].forEach(at => B.tone({ f: rnd(500, 700), f1: rnd(800, 1000), dur: .05, g: .05, at })); }, .05],
    hurt: [.4, (B, o) => hurtCore(B, o), .05],
    hurt_slime: [.4, (B, o) => { hurtCore(B, o); B.nz({ type: 'bandpass', f: 700, q: 1.5, dur: .22, g: .2 }); }, .05],
    hurt_pebble: [.4, (B, o) => { hurtCore(B, o); B.nz({ type: 'highpass', f: 1500, dur: .05, g: .2 }); }, .05],
    hurt_beam: [.6, (B, o) => { hurtCore(B, o); B.nz({ type: 'lowpass', f: 3000, f1: 200, dur: .5, g: .28 }); B.boom(.28, { dur: .5 }); }, .05],
    hurt_tendril: [.4, (B, o) => { hurtCore(B, o); B.nz({ type: 'highpass', f: 3000, dur: .04, g: .25 }); }, .05],
    hurt_spore: [.4, (B, o) => { hurtCore(B, o); B.nz({ type: 'lowpass', f: 1200, f1: 300, dur: .3, g: .16 }); }, .05],
    hurt_sound: [.4, (B, o) => { hurtCore(B, o); B.tone({ type: 'sawtooth', f: 2400, dur: .15, g: .025, lp: 5000 }); }, .05],
    down: [.8, B => { B.tone({ f: 420, f1: 80, dur: .55, g: .16 }); B.nz({ type: 'lowpass', f: 700, dur: .4, g: .1 }); B.tone({ type: 'triangle', f: N('E5'), dur: .25, g: .05, at: .1 }); B.tone({ type: 'triangle', f: N('C5'), dur: .4, g: .05, at: .32 }); }, .2],
    // result screen: the stars ring as they pop in (CSS delay .25 + i × .18 s)
    win: [2.2, (B, o) => { B.arp(['G4', 'C5', 'E5', 'G5'], .07, { type: 'triangle', dur: .22, g: .08 }); B.arp(['G5', 'C6', 'E6', 'G6'], .07, { dur: .18, g: .025 });
      for (let i = 0; i < (o.stars == null ? 3 : o.stars); i++) B.chime(N(['E6', 'G6', 'C7'][i]), { dur: .55, g: .07, at: .45 + i * .18, rv: .35 });
      ['C5', 'E5', 'G5', 'C6'].forEach(n => B.tone({ type: 'triangle', f: N(n), dur: 1.1, g: .05, a: .01, hold: .35, at: 1.02, rv: .35 }));
      B.chime(N('C7'), { dur: .9, g: .05, at: 1.02, rv: .4 }); B.nz({ type: 'highpass', f: 7000, dur: 1.1, a: .3, g: .04, at: .95, rv: .3 }); }, 1],
    win_boss: [3, B => { B.boom(.28, { dur: .6 }); B.arp(['C5', 'E5', 'G5', 'C6'], .08, { type: 'triangle', dur: .25, g: .08 });
      ['F5', 'A5', 'C6'].forEach(n => B.tone({ type: 'triangle', f: N(n), dur: .55, g: .05, a: .01, hold: .2, at: .45 }));
      ['C5', 'E5', 'G5', 'C6', 'E6'].forEach(n => B.tone({ type: 'triangle', f: N(n), dur: 1.5, g: .045, a: .01, hold: .5, at: .98, rv: .4 }));
      ['C7', 'G6', 'E7', 'C7', 'G7'].forEach((n, k) => B.chime(N(n), { dur: .7, g: .045, at: 1 + k * .08, rv: .4 })); B.nz({ type: 'highpass', f: 6500, dur: 1.4, a: .35, g: .045, at: .9, rv: .35 }); }, 1],
    lose: [1.9, B => { ['A4', 'F4', 'E4', 'D4'].forEach((n, k) => B.tone({ type: 'triangle', f: N(n), dur: .45, g: .07, a: .01, at: k * .3, lp: 2500 }));
      ['D3', 'A3'].forEach(n => B.tone({ f: N(n), dur: 1.6, g: .04, a: .2, at: .1 })); }, 1],
    star: [.6, (B, o) => { B.chime(N(['E6', 'G6', 'C7'][(o.n | 0) % 3]), { dur: .55, g: .07, rv: .35 }); }, .05],
    lv_up: [.8, B => { B.arp(['C6', 'E6', 'G6', 'C7'], .045, { dur: .3, g: .06, rv: .3 }); B.nz({ type: 'highpass', f: 6500, dur: .5, a: .05, g: .03, at: .1, rv: .3 }); }, .3],
  };
  EL.forEach(e => { R['hit_' + e] = hit(e); });
  // level trims after measuring every sound as a phone speaker plays it (short-term loudness, 350 Hz–9 kHz)
  const VOL = { win: .7, win_boss: .7, levelup: .8, heal: .7, gem: .8, node: .7, node_off: .7, coin: .8, toggle: .8, toggleOff: .8 };

  // the test board in the options screen (home.html): [group, [[sound, label, options]]]
  const BOARD = [
    ['ปุ่มและเมนู', [['tap', 'แตะปุ่ม'], ['tab', 'แท็บ'], ['page', 'เปลี่ยนหน้า'], ['open', 'เปิดหน้าต่าง'], ['close', 'ปิด'], ['no', 'ทำไม่ได้'], ['toggle', 'สวิตช์'], ['select', 'เลือกฮีโร่'],
      ['gem', 'ใส่เจม'], ['item', 'ใส่ไอเทม'], ['node', 'ลงแต้มผัง'], ['exp', 'หนังสือ EXP'], ['levelup', 'เลเวลอัป'], ['ascend', 'ทะลวงขั้น'], ['coin', 'ซื้อของ'], ['reward', 'รับรางวัล'],
      ['summon', 'ซัมมอน'], ['start', 'เริ่มสู้'], ['story', 'เนื้อเรื่อง']]],
    ['สั่งท่า', [['cmd_b', 'สั่งตีธรรมดา'], ['cmd_s', 'สั่งสกิล'], ['cmd_u', 'สั่งอัลติ'], ['cancel', 'ยกเลิก'], ['action', 'ACTION'], ['swing', 'ง้างตี'], ['cast', 'ร่ายสกิล', { el: 'light' }], ['ult', 'อัลติ']]],
    ['ตีโดนตามธาตุ', [['hit_fire', 'ไฟ'], ['hit_wind', 'ลม'], ['hit_poison', 'พิษ'], ['hit_earth', 'ดิน'], ['hit_thunder', 'สายฟ้า'], ['hit_ice', 'น้ำแข็ง'], ['hit_water', 'น้ำ'],
      ['hit_light', 'แสง'], ['hit_dark', 'มืด'], ['hit_phys', 'คริ', { crit: true }], ['hit_phys', 'อัลติโดน', { big: true }], ['block', 'โดนกัน']]],
    ['สายคอมโบ', [['wound', 'ติดแผล'], ['ripe', 'แผลสุก'], ['harvest', 'เก็บเกี่ยว'], ['break', 'เกราะแตก'], ['shard', 'เศษเกราะ'], ['signal', 'สัญญาณ ♪'], ['follow', 'ตีตาม'],
      ['gems', 'มงกุฎพลอย'], ['extra', 'ลงมือเพิ่ม'], ['grudge', 'ความแค้น'], ['lamp', 'ไฟขบวนการ', { col: 2 }], ['heal', 'ฮีล'], ['shield', 'โล่'], ['absorb', 'โล่รับดาเมจ']]],
    ['ศัตรู', [['en_lunge', 'พุ่งฟัน'], ['en_charge', 'ชาร์จ'], ['en_hop', 'กระโดด'], ['en_pebble', 'ปาหิน'], ['en_slime', 'ปาเมือก'], ['en_tendril', 'หนวดรา'], ['en_beam', 'ลำแสงราชินี'],
      ['en_wave', 'ท่าใหญ่บอส'], ['en_sound', 'เสียงจักจั่น'], ['en_spore', 'สปอร์'], ['aim_big', 'ประกาศท่าใหญ่'], ['hurt', 'ฮีโร่โดนตี'], ['hurt_beam', 'โดนท่าใหญ่', { big: true }],
      ['down', 'ฮีโร่ล้ม'], ['kill', 'ศัตรูล้ม'], ['round', 'เริ่มรอบ'], ['wave', 'คลื่นใหม่']]],
    ['ผลการต่อสู้', [['win', 'ชนะ 3 ดาว', { stars: 3 }], ['win_boss', 'ชนะบอส'], ['lose', 'แพ้'], ['lv_up', 'เลเวลอัปหลังสู้']]],
  ];

  // ---------- live graph ----------
  let ctx = null, X = null, sfxBus = null, bgmBus = null, master = null;
  const last = {}, active = [];
  function ensure() {
    if (ctx) return ctx; const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null;
    try { ctx = new AC({ latencyHint: 'interactive' }); } catch (e) { try { ctx = new AC(); } catch (e2) { return null; } }
    master = ctx.createGain(); master.gain.value = cfg.mute ? 0 : 1; master.connect(ctx.destination);
    const [cin, cout] = chain(ctx); cout.connect(master);
    sfxBus = ctx.createGain(); sfxBus.gain.value = cfg.sfx; sfxBus.connect(cin);
    bgmBus = ctx.createGain(); bgmBus.gain.value = cfg.bgm; bgmBus.connect(master);
    X = bundle(ctx, sfxBus);
    return ctx;
  }
  function unlock() {
    if (!ensure()) return;
    if (ctx.state !== 'running' && !document.hidden) {
      try { const b = ctx.createBuffer(1, 1, 22050), s = ctx.createBufferSource(); s.buffer = b; s.connect(ctx.destination); s.start(0); } catch (e) {}
      ctx.resume().then(applyMusic).catch(() => {});
    }
    startSamples();
  }
  ['pointerdown', 'touchend', 'click', 'keydown'].forEach(ev => addEventListener(ev, unlock, { capture: true, passive: true }));
  document.addEventListener('visibilitychange', () => { if (!ctx) return; if (document.hidden) ctx.suspend().catch(() => {}); else ctx.resume().then(applyMusic).catch(() => {}); });

  // ---------- recorded sounds (owner 2026-12-20 "อยากได้เสียงที่สมจริง"): js/sfx_smp.js lists them, made by tools/make_sfx_samples.py ----------
  // A sound with recorded layers plays them once its files are loaded; until then (or if a file fails) the synthesised recipe plays.
  const SMP = window.SFX_SMP || null, SB = {};          // SB[key] = [AudioBuffer per variant]
  let smpOn = true, smpStarted = false;
  try { smpOn = localStorage.getItem('bugsquad_sfx_real') !== '0'; } catch (e) {}
  async function loadKey(c, k, store) {
    const n = SMP.keys[k], out = [];
    for (let i = 0; i < n; i++) { try { const r = await fetch(SMP.dir + k + '_' + i + '.m4a'); if (!r.ok) continue; out.push(await c.decodeAudioData(await r.arrayBuffer())); } catch (e) {} }
    if (out.length) store[k] = out;
  }
  async function loadSamples(c, store, only) {
    const ks = only || Object.keys(SMP.keys); let i = 0;
    const worker = async () => { while (i < ks.length) { const k = ks[i++]; if (!store[k]) await loadKey(c, k, store); } };
    await Promise.all([worker(), worker(), worker(), worker()]);
  }
  function startSamples() { if (smpStarted || !SMP || !ctx) return; smpStarted = true; loadSamples(ctx, SB); }
  const condOk = (w, o) => !w || (w === 'big' ? !!o.big : w === 'crit' ? !!o.crit : w === 'nobig' ? !o.big : true);
  function smpReady(name, o, store) { const lay = SMP && smpOn && SMP.lay[name]; if (!lay) return null;
    const use = lay.filter(l => condOk(l[2], o)); return use.length && use.every(l => store[l[0]]) ? use : null; }
  // plays the layers on context c into dest; returns the longest length
  function playLayers(c, dest, use, store, t0, o) {
    let len = 0; const vol = o.vol == null ? 1 : o.vol, pm = (o.pitch || 1) * (1 + rnd(-.035, .035) + (o.rand ? rnd(-o.rand, o.rand) : 0));
    use.forEach(([k, g, , at]) => { const v = store[k], b = v[Math.floor(Math.random() * v.length)], t = t0 + (at || 0);
      const s = c.createBufferSource(); s.buffer = b; s.playbackRate.value = pm; const G = c.createGain(); G.gain.value = g * vol * (o.big && !at ? 1.15 : 1);
      s.connect(G); let d = dest; if (o.pan && c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = clamp(o.pan, -1, 1); p.connect(dest); d = p; }
      G.connect(d); s.start(t); len = Math.max(len, (at || 0) + b.duration / pm); });
    return len;
  }
  // a recorded sound that also keeps its synth part: the win fanfare keeps the stars ringing in one by one
  function synPart(name, B, o) { if (name === 'win') { for (let i = 0; i < (o.stars == null ? 3 : o.stars); i++) B.chime(N(['E6', 'G6', 'C7'][i]), { dur: .55, g: .07, at: .45 + i * .18, rv: .35 }); }
    else R[name][1](B, o); }

  function play(name, o) {
    o = o || {}; const def = R[name]; if (!def || !ctx || cfg.mute || cfg.sfx <= 0) return false;
    const now = ctx.currentTime, gap = def[2] == null ? .03 : def[2];
    if (now - (last[name] || -9) < gap) return false; last[name] = now;
    for (let i = active.length - 1; i >= 0; i--) if (active[i] < now) active.splice(i, 1);
    if (active.length >= 16 && !o.force) return false;
    const op = Object.assign({}, o, { vol: (o.vol == null ? 1 : o.vol) * (VOL[name] || 1) }); if (o.rand) op.pitch = (o.pitch || 1) * (1 + rnd(-o.rand, o.rand));
    const use = smpReady(name, o, SB);
    try {
      if (use) { active.push(now + playLayers(ctx, X.out, use, SB, now + .005, o)); if (SMP.syn[name]) synPart(name, builder(X, now + .005, op), op); }
      else { active.push(now + def[0]); def[1](builder(X, now + .005, op), op); }
    } catch (e) { console.warn('sfx', name, e); }
    return true;
  }

  // ---------- music: files the owner generates (prompts/music.md); null = not here yet, nothing is fetched ----------
  const BGM = { lobby: null, battle: null, boss: null, story: null };   // e.g. lobby: ['assets/audio/bgm/lobby.m4a', loopStart s, loopEnd s]
  let want = null, curName = null, curSrc = null, curGain = null; const bufs = {};
  async function applyMusic() {
    if (!ctx || ctx.state !== 'running') return; const name = want; if (name === curName) return;
    if (curGain) { const g = curGain, s = curSrc, t = ctx.currentTime; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(0, t + 1.2); setTimeout(() => { try { s.stop(); } catch (e) {} }, 1400); }
    curName = name; curSrc = curGain = null;
    const def = name && BGM[name]; if (!def) return;
    let buf = bufs[def[0]];
    if (!buf) { try { const r = await fetch(def[0]); if (!r.ok) return; buf = await ctx.decodeAudioData(await r.arrayBuffer()); } catch (e) { return; }
      for (const k of Object.keys(bufs)) delete bufs[k]; bufs[def[0]] = buf; }
    if (curName !== name || curSrc) return;
    const s = ctx.createBufferSource(); s.buffer = buf; s.loop = true; if (def[2]) { s.loopStart = def[1] || 0; s.loopEnd = def[2]; }
    const g = ctx.createGain(); g.gain.value = 0; s.connect(g); g.connect(bgmBus); s.start(); g.gain.linearRampToValueAtTime(1, ctx.currentTime + 1.5);
    curSrc = s; curGain = g;
  }
  // a track without a file keeps what is playing; story scenes (js/story.js) borrow the 'story' track while they run
  function music(name) { if (name && !BGM[name]) return; want = name || null; applyMusic(); }
  function storyHook() { const ST = window.STORY; if (!ST || ST.__snd) return; const p = ST.play; ST.__snd = true;
    ST.play = function () { if (!BGM.story) return p.apply(this, arguments); const back = want; music('story'); return p.apply(this, arguments).then(r => { music(back); return r; }); }; }
  addEventListener('DOMContentLoaded', storyHook); storyHook();

  function set(k, v) {
    if (k === 'mute') cfg.mute = !!v; else if (k === 'sfx' || k === 'bgm') cfg[k] = clamp(+v || 0, 0, 1); else return;
    save(); if (!ctx) return; const t = ctx.currentTime;
    master.gain.setTargetAtTime(cfg.mute ? 0 : 1, t, .03); sfxBus.gain.setTargetAtTime(cfg.sfx, t, .03); bgmBus.gain.setTargetAtTime(cfg.bgm, t, .03);
  }

  // ---------- offline render (tests) ----------
  // o.synth = render the synthesised version even when recorded files exist
  const RB = {};
  async function render(name, o) {
    o = o || {}; const def = R[name]; if (!def) return null; const OAC = window.OfflineAudioContext || window.webkitOfflineAudioContext;
    const lay = !o.synth && SMP && smpOn && SMP.lay[name] ? SMP.lay[name].filter(l => condOk(l[2], o)) : null;
    if (lay) await loadSamples(new OAC(1, 1, 44100), RB, lay.map(l => l[0]));
    const use = lay && smpReady(name, o, RB), sr = 44100;
    const len = use ? Math.max(...use.map(l => (l[3] || 0) + Math.max(...RB[l[0]].map(b => b.duration)) * 1.04)) : def[0];
    const oc = new OAC(2, Math.ceil((Math.max(len, SMP && SMP.syn[name] ? def[0] : 0) + .8) * sr), sr), [cin, cout] = chain(oc); cout.connect(oc.destination);
    const Xo = bundle(oc, cin), op = Object.assign({}, o, { vol: (o.vol == null ? 1 : o.vol) * (VOL[name] || 1) });
    if (use) { playLayers(oc, cin, use, RB, .01, o); if (SMP.syn[name]) synPart(name, builder(Xo, .01, op), op); } else def[1](builder(Xo, .01, op), op);
    const buf = await oc.startRendering(); buf.recorded = !!use; return buf;
  }

  window.SFX = { play, music, set, render, unlock, hookStory: storyHook, track: (n, def) => { BGM[n] = def; }, get cfg() { return Object.assign({}, cfg); }, get ready() { return !!ctx && ctx.state === 'running'; }, get playing() { return curSrc ? curName : null; },
    names: () => Object.keys(R), BOARD, get real() { return smpOn; }, setReal(v) { smpOn = !!v; try { localStorage.setItem('bugsquad_sfx_real', v ? '1' : '0'); } catch (e) {} if (v) startSamples(); },
    loaded: () => Object.keys(SB).length, recorded: n => !!(SMP && SMP.lay[n]), hasMusic: n => !!(n ? BGM[n] : Object.values(BGM).some(Boolean)) };
})();
