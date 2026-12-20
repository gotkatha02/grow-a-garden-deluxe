// Sound hooks for the battle page (index.html). Nothing here changes the rules or the scene. The battle script runs inside
// its own closure, so just before boot() it calls window.SFX_BATTLE(A) with what the hooks need: A.wrap(name, make) swaps one
// of its functions (emit, playUlt, lightLamp, shieldAdd, enemyStrike, showResult, showTip) for make(original); A.BT, A.hero(),
// A.heroEl, A.ENFX, A.isBoss(). cine() calls SFXB.cine(h, slot) when an effect starts (the kits keep their own copy of cine,
// so that one line inside cine is the only way to hear every hero's wind-up). Loaded before the battle script.
window.SFX_BATTLE = function (A) {
  if (!window.SFX) return;
  const S = SFX, BT = A.BT, ENFX = A.ENFX, heroEl = A.heroEl;
  S.hookStory();                                       // js/story.js loads after js/sfx.js on this page
  const EID = { 'ไฟ': 'fire', 'ลม': 'wind', 'พิษ': 'poison', 'ดิน': 'earth', 'สายฟ้า': 'thunder', 'น้ำแข็ง': 'ice', 'น้ำ': 'water', 'แสง': 'light', 'มืด': 'dark' };
  const LAMP = { red: 0, blue: 1, green: 2, yellow: 3, pink: 4 };
  const HURT = { slime: 'hurt_slime', pebble: 'hurt_pebble', beam: 'hurt_beam', wave: 'hurt_beam', tendril: 'hurt_tendril', spore: 'hurt_spore', sound: 'hurt_sound' };
  const safe = f => { try { return f(); } catch (e) { return null; } };
  const heroPan = h => safe(() => { const i = A.hero().indexOf(h); return i < 0 ? -.4 : -.6 + i * .12; }) || -.4;
  const foePan = i => .3 + ((i | 0) % 4) * .1;
  const elOf = h => (h && EID[safe(() => heroEl(h))]) || 'phys';
  let strike = null;                                   // the last enemy attack style, for the hurt that follows it
  const wrap = A.wrap;

  // ---- battle events ----
  function on(ev, e) {
    switch (ev) {
      case 'hit': if (!(e.d > 0)) return S.play('block', { pan: foePan(e.i) });
        return S.play('hit_' + elOf(e.h), { pan: foePan(e.i), crit: !!e.crit, big: !!(e.C && e.C.k === 'u'), rand: .05 });
      case 'kill': return S.play('kill', { pan: foePan(e.i), vol: e.tick ? .75 : 1 });
      case 'break': return S.play('break', { pan: foePan(e.i) });
      case 'shard': return S.play('shard');
      case 'wound': return S.play('wound', { pan: foePan(e.i), rand: .06 });
      case 'ripe': return S.play('ripe', { pan: foePan(e.i) });
      case 'harvest': return S.play('harvest', { pan: foePan(e.i) });
      case 'heal': if (e.v > .01) S.play('heal', { pan: heroPan(e.q) }); return;
      case 'absorbed': return S.play('absorb', { pan: heroPan(e.h) });
      case 'signal': return S.play('signal');
      case 'follow': return S.play('follow');
      case 'gemsUsed': return S.play('gems');
      case 'extraStart': return S.play('extra');
      case 'grudgeSent': return S.play('grudge');
      case 'aimBig': return S.play('aim_big');
      case 'hurt': { if (e.shared || !e.h) return; const pan = heroPan(e.h), st = strike && performance.now() - strike.t < 1500 ? strike.st : null;
        if (e.d > 0) S.play(HURT[st] || 'hurt', { pan, big: e.d > .22, rand: .04 }); else if (!e.soaked) S.play('block', { pan });
        if (e.h.hp <= 0) S.play('down', { pan }); return; }
    }
  }
  wrap('emit', f => function (ev, e) { const r = f.apply(this, arguments); try { on(ev, r || e || {}); } catch (err) {} return r; });

  // ---- functions the battle calls by name ----
  wrap('playUlt', f => function () { S.play('ult'); return f.apply(this, arguments); });
  wrap('lightLamp', f => function (h) { const was = h && h.lamp; const r = f.apply(this, arguments); if (h && h.lamp && !was) S.play('lamp', { col: LAMP[h.id] | 0 }); return r; });
  wrap('shieldAdd', f => function (q) { const n = q && q.shs ? q.shs.length : 0; const r = f.apply(this, arguments); if (q && q.shs && q.shs.length > n) S.play('shield', { pan: heroPan(q) }); return r; });
  wrap('enemyStrike', f => function (i) { const p = f.apply(this, arguments);
    const E = safe(() => ENFX[ENFX.length - 1]), st = E && E.st || 'lunge'; strike = { st, t: performance.now() };
    S.play('en_' + st, { pan: foePan(i) }); return p; });
  wrap('showResult', f => function (kind) { const p = f.apply(this, arguments);
    safe(() => { const lit = document.querySelectorAll('#resv .stars .st:not(.off):not(.cr)').length;
      S.play(kind === 'lose' ? 'lose' : kind === 'boss' ? 'win_boss' : 'win', { stars: lit, force: true });
      const lv = document.querySelector('#resv .lvb'); if (lv && /▲/.test(lv.textContent)) setTimeout(() => S.play('lv_up', { force: true }), 1800); });
    return p; });
  wrap('showTip', f => function () { S.play('tip'); return f.apply(this, arguments); });

  // ---- the effect of a move starts (called from cine) ----
  window.SFXB = { cine(h, slot) { if (slot === 'ult') S.play('ult'); else if (slot === 'skill') S.play('cast', { el: elOf(h) }); else S.play('swing', { rand: .08 }); } };

  // ---- taps: what a tap did decides the sound (a move that can't be used says "no") ----
  const cmdKey = () => safe(() => BT.cmds.map(c => c.h.id + ':' + c.k).join(',')) || '';
  document.addEventListener('click', e => {
    const tg = e.target;
    if (tg.closest('#story')) return S.play(tg.closest('.ssk') ? 'tap' : 'story');
    const mk = tg.closest('#cards [data-k]');
    if (mk) { const before = cmdKey(), ph = safe(() => BT.phase);
      setTimeout(() => { if (ph === 'extra' && safe(() => BT.phase) !== 'extra') return S.play('cmd_s'); if (cmdKey() === before) return S.play('no');
        const c = safe(() => BT.cmds.find(q => q.h.id === mk.dataset.h));
        S.play(!c || c.k === 'd' ? 'cancel' : c.k === 'u' ? 'cmd_u' : c.k === 'b' ? 'cmd_b' : 'cmd_s'); }, 0); return; }
    const b = tg.closest('button'); if (!b || b.disabled) return;
    if (b.id === 'bAction') { const ph = safe(() => BT.phase); setTimeout(() => S.play(safe(() => BT.phase) !== ph ? 'action' : 'no'), 0); return; }
    if (b.id === 'bFinish') return S.play('extra');
    if (b.id === 'bHome') return S.play('back');
    if (b.id === 'bSnd') return;
    S.play(b.closest('#sideR') ? 'toggle' : 'tap');
  }, true);

  // ---- ⚙ menu: sound on / off ----
  function sndBtn() { const el = document.getElementById('bSnd'); if (!el) return; const on = !S.cfg.mute;
    el.textContent = on ? '🔊 เสียง' : '🔇 เสียงปิด'; el.classList.toggle('on', on); el.setAttribute('aria-pressed', on); }
  const bs = document.getElementById('bSnd');
  if (bs) bs.addEventListener('click', () => { S.set('mute', !S.cfg.mute); sndBtn(); S.play('toggle'); });
  sndBtn();

  // ---- music: battle or boss room (waits for the owner's files) ----
  const musicNow = () => S.music(safe(() => A.isBoss()) ? 'boss' : 'battle');
  musicNow(); setInterval(musicNow, 1500);
};
