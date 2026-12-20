// Hero levels, ascension and battle rewards — the owner picked "ระบบเลเวลฮีโร่" (2026-12-20).
// Rules from BUILD_TH.md "การได้มา อัป และรีเซ็ต" (a tree point every 2 levels, ascension 2 / 4 open the keystones, the ult socket at
// ascension 3); the numbers are Claude's draft, written in DESIGN_TH.md "ระบบเลเวลฮีโร่". Move levels do not exist yet, so the
// basic socket and the second skill socket open by ascension (1 and 2) instead of "basic Lv 3" / "skill Lv 6".
// Used by home.html (js/home.js) and the battle (index.html); both load this file before their own script.
// localStorage bugsquad_lv_v1 = {v:1, h:{<hero id>:{lv,exp,asc}}, inbox:[reward…], max:false}
//   h      a hero that is missing = Lv 1, ascension 0
//   inbox  battle rewards (coins, EXP books, break stones) that home.html moves into its own bag on load — home owns them
//   max    test switch: every hero counts as Lv 80, ascension 6
(function () {
  const KEY = 'bugsquad_lv_v1', CAPS = [20, 30, 40, 50, 60, 70, 80], TOP = 80;
  const BOOK = { exp1: 200, exp2: 1000, exp3: 5000 };
  const ASC = [null, { stone: 3, coin: 4000 }, { stone: 6, coin: 8000 }, { stone: 10, coin: 16000 }, { stone: 15, coin: 32000 }, { stone: 20, coin: 64000 }, { stone: 30, coin: 120000 }];
  // zone: recommended level · EXP for every team hero per win · reward for the first win · reward for later wins
  const ZONE = {
    '1-1': { lv: 1, xp: 400, first: { coin: 2000, exp1: 5 }, again: { coin: 300, exp1: 1 } },
    '1-2': { lv: 5, xp: 700, first: { coin: 3000, exp2: 1, stone: 1 }, again: { coin: 400, exp1: 2 } },
    '1-3': { lv: 9, xp: 1000, first: { coin: 4000, exp2: 2, stone: 1 }, again: { coin: 500, exp1: 2 } },
    '1-4': { lv: 12, xp: 1300, first: { coin: 5000, exp2: 2, stone: 2 }, again: { coin: 600, exp1: 3 } },
    '1-5': { lv: 15, xp: 1700, first: { coin: 6000, exp2: 3, stone: 2 }, again: { coin: 700, exp1: 3, stone: 1 } },
    '1-6': { lv: 20, xp: 2200, first: { coin: 10000, exp3: 1, stone: 4 }, again: { coin: 1000, exp2: 1, stone: 1 } }
  };
  // daily stages (owner 2026-12-20 "อันไหนก็ได้ทำเลย" → ด่านประจำวัน): each kind pays out 3 times a day (local date), 3 tiers each;
  // a win after that gives the team EXP only. Enemies and maps: ZONES['d-…'] in js/foes_i1.js. The gem dust forest waits for gem levels.
  const DAILY = { exp: { name: 'ลานฝึกฮีโร่', what: 'หนังสือ EXP', tiers: ['d-exp-1', 'd-exp-2', 'd-exp-3'] },
    stone: { name: 'เหมืองหินทะลวง', what: 'หินทะลวง', tiers: ['d-stone-1', 'd-stone-2', 'd-stone-3'] } }, DPER = 3;
  Object.assign(ZONE, {
    'd-exp-1': { lv: 5, xp: 300, daily: 'exp', tier: 1, again: { exp1: 6 } },
    'd-exp-2': { lv: 12, xp: 600, daily: 'exp', tier: 2, again: { exp2: 3 } },
    'd-exp-3': { lv: 20, xp: 1000, daily: 'exp', tier: 3, again: { exp2: 4, exp3: 1 } },
    'd-stone-1': { lv: 5, xp: 300, daily: 'stone', tier: 1, again: { stone: 1, coin: 1000 } },
    'd-stone-2': { lv: 12, xp: 600, daily: 'stone', tier: 2, again: { stone: 2, coin: 2000 } },
    'd-stone-3': { lv: 20, xp: 1000, daily: 'stone', tier: 3, again: { stone: 4, coin: 3000 } }
  });
  const UNLOCK = [[1, 'ช่องเจมตีธรรมดา'], [2, 'ช่องเจมสกิลช่องที่สอง · จุดหลักอันแรก'], [3, 'ช่องเจมอัลติ'], [4, 'จุดหลักอันที่สอง'], [5, 'ค่าพลังขั้นถัดไป'], [6, 'ค่าพลังขั้นสุดท้าย']];
  let S = null;
  const fresh = () => ({ v: 1, h: {}, inbox: [], max: false });
  function load() {
    if (S) return S;
    try { const d = JSON.parse(localStorage.getItem(KEY) || 'null'); S = d && d.v === 1 ? d : fresh(); } catch (e) { S = fresh(); }
    if (!S.h || typeof S.h !== 'object') S.h = {}; if (!Array.isArray(S.inbox)) S.inbox = [];
    return S;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  const LV = { KEY, CAPS, TOP, BOOK, ASC, ZONE, UNLOCK, DAILY, DPER };
  LV.reload = () => { S = null; return load(); };
  LV.need = lv => lv >= TOP ? 0 : Math.round(40 + 20 * lv + .6 * lv * lv);     // EXP from this level to the next
  LV.cap = asc => CAPS[Math.max(0, Math.min(6, asc | 0))];
  LV.get = id => {
    const s = load(); if (s.max) return { lv: TOP, exp: 0, asc: 6, max: true };
    const r = s.h[id] || {}, asc = Math.max(0, Math.min(6, r.asc | 0));
    return { lv: Math.max(1, Math.min(LV.cap(asc), r.lv | 0 || 1)), exp: Math.max(0, r.exp | 0), asc };
  };
  // ATK and HP grow together: +2.5% a level, +4% an ascension (Lv 1 = the hero the island 1 enemy numbers were made for)
  LV.mulOf = (lv, asc) => (1 + .025 * (lv - 1)) * (1 + .04 * asc);
  LV.mul = id => { const r = LV.get(id); return LV.mulOf(r.lv, r.asc); };
  LV.pts = id => Math.floor(LV.get(id).lv / 2);
  LV.keys = id => { const a = LV.get(id).asc; return a >= 4 ? 2 : a >= 2 ? 1 : 0; };
  LV.socks = id => { const a = LV.get(id).asc; return { basic: a >= 1 ? 1 : 0, skill: a >= 2 ? 2 : 1, ult: a >= 3 ? 1 : 0 }; };
  LV.sockAsc = (slot, i) => slot === 'basic' ? 1 : slot === 'ult' ? 3 : i > 0 ? 2 : 0;   // the ascension that opens this socket
  function put(id, r) { const s = load(); s.h[id] = { lv: r.lv, exp: r.exp, asc: r.asc }; save(); }
  // add EXP: levels up to the ascension cap; at the cap the bar stays full and the rest is lost
  LV.gain = (id, x) => {
    const s = load(), r = LV.get(id), lv0 = r.lv;
    if (s.max) return { id, lv0, lv: r.lv, x: 0, lost: x, capped: true };
    const cap = LV.cap(r.asc); r.exp += Math.max(0, x | 0);
    while (r.lv < cap && r.exp >= LV.need(r.lv)) { r.exp -= LV.need(r.lv); r.lv++; }
    let lost = 0; if (r.lv >= cap) { const m = LV.need(r.lv); if (r.exp > m) { lost = r.exp - m; r.exp = m; } }
    put(id, r); return { id, lv0, lv: r.lv, x, lost, capped: r.lv >= cap };
  };
  // EXP the hero can still take before its cap
  LV.room = id => { const r = LV.get(id), cap = LV.cap(r.asc); if (r.lv >= cap) return 0; let t = LV.need(r.lv) - r.exp; for (let l = r.lv + 1; l < cap; l++) t += LV.need(l); return Math.max(0, t); };
  LV.canAscend = id => { const r = LV.get(id); return !r.max && r.asc < 6 && r.lv >= LV.cap(r.asc); };
  LV.ascend = id => { if (!LV.canAscend(id)) return false; const r = LV.get(id); r.asc++; put(id, r); LV.gain(id, 0); return true; };   // stored EXP levels up at once
  // today's date on this device (the daily count resets at local midnight)
  LV.today = () => { const t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); };
  LV.dailyLeft = kind => { const s = load(), d = s.daily && s.daily.d === LV.today() ? s.daily : null; return Math.max(0, DPER - ((d && d[kind]) | 0)); };
  // a battle win: EXP for each hero of the team, the zone reward goes to the inbox (a daily stage pays only while today's count lasts)
  LV.win = (ids, zone, first) => {
    const Z = ZONE[zone]; if (!Z) return null;
    const xp = ids.map(id => LV.gain(id, Z.xp)), s = load();
    let rw = Object.assign({}, first && !Z.daily ? Z.first : Z.again), capped = false;
    if (Z.daily) { if (LV.dailyLeft(Z.daily) > 0) { if (!s.daily || s.daily.d !== LV.today()) s.daily = { d: LV.today() }; s.daily[Z.daily] = (s.daily[Z.daily] | 0) + 1; } else { rw = {}; capped = true; } }
    if (Object.keys(rw).length) { s.inbox.push(Object.assign({ zone, first: !!first && !Z.daily }, rw)); if (s.inbox.length > 50) s.inbox.splice(0, s.inbox.length - 50); }
    save();
    return { xp, rw, first: !!first && !Z.daily, each: Z.xp, daily: Z.daily || null, left: Z.daily ? LV.dailyLeft(Z.daily) : null, capped };
  };
  LV.takeInbox = () => {
    const s = load(); if (!s.inbox.length) return null;
    const all = {}; s.inbox.forEach(r => Object.entries(r).forEach(([k, v]) => { if (typeof v === 'number') all[k] = (all[k] || 0) + v; }));
    s.inbox = []; save(); return all;
  };
  LV.setMax = on => { const s = load(); s.max = !!on; save(); };
  LV.isMax = () => !!load().max;
  LV.set = (id, lv, asc, exp) => { const a = Math.max(0, Math.min(6, asc | 0)); put(id, { lv: Math.max(1, Math.min(LV.cap(a), lv | 0)), asc: a, exp: exp | 0 }); };   // tests
  // the part of a build this level can use (needs window.BC): tree points and keystones by level / ascension, gem sockets by ascension.
  // Tree nodes are taken in the build's order, each one only once it joins the start or a node already taken.
  LV.cutTree = (H, ids, pts, keys) => {
    const BC = window.BC, on = new Set([BC.startOf(H)]), out = [], left = (ids || []).filter(i => BC.N[i] && BC.N[i].kind !== 'start');
    let k = 0;
    while (out.length < pts) {
      const j = left.findIndex(i => (BC.N[i].kind !== 'key' || k < keys) && BC.ADJ[i].some(v => on.has(v)));
      if (j < 0) break;
      const i = left.splice(j, 1)[0]; on.add(i); out.push(i); if (BC.N[i].kind === 'key') k++;
    }
    return out;
  };
  LV.active = (H, set) => {
    const id = H.id, so = LV.socks(id), g = (set && set.gems) || {};
    return { gems: { basic: (g.basic || []).slice(0, so.basic), skill: (g.skill || []).slice(0, so.skill), ult: (g.ult || []).slice(0, so.ult) },
      unique: (set && set.unique) || null, tree: LV.cutTree(H, (set && set.tree) || [], LV.pts(id), LV.keys(id)) };
  };
  window.LV = LV;
})();
