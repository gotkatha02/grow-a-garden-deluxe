// Build rules shared by home.html and skills.html: a JS copy of need_ok(), costs(), tree_energy() and key_ok() in
// tools/check_build.py, plus the talent tree walking rules of tree.html. Change them together and run
// `python3 tools/test_skills_page.py` (must say 0 mismatches).
(function () {
  const BC = (window.BC = {});
  const has = (a, xs) => xs.some(x => a.includes(x));
  BC.SLOTS = ['basic', 'skill', 'ult'];
  BC.SLOT_TH = { basic: 'ตีธรรมดา', skill: 'สกิล', ult: 'อัลติ', talent: 'พรสวรรค์' };
  BC.KIND_TH = { reshape: 'เปลี่ยนรูป', add: 'เติม', cond: 'เงื่อนไข' };
  BC.NEED_TH = {
    'ตี': 'ใส่ได้เฉพาะท่าตี', 'เป้าเดี่ยวหรือข้าง': 'ต้องเป็นท่าตีเป้าเดี่ยวหรือเป้ากับตัวข้างๆ',
    'เป้าข้างหรือทุกตัว': 'ต้องเป็นท่าตีเป้ากับตัวข้างๆ หรือทุกตัว', 'เป้าเดี่ยว': 'ต้องเป็นท่าเป้าเดี่ยว',
    'ช่วยเพื่อน': 'ต้องเป็นท่าฮีล โล่ หรือบัฟ', 'เป้าเพื่อน': 'ต้องเป็นท่าที่ใส่เพื่อน 1 ตัว', 'ฮีล': 'ต้องเป็นท่าฮีล',
    'โล่': 'ต้องเป็นท่าโล่', 'โล่หรือฮีล': 'ต้องเป็นท่าโล่หรือฮีล',
    'โล่หรือยั่ว': 'ต้องเป็นท่าโล่หรือยั่ว (หรือมีเจมล่อเป้าในท่าเดียวกัน)',
    'ฝังแผล': 'ท่านี้ต้องฝังแผล (หรือมีเจมฝังแผลในท่าเดียวกัน)', 'เก็บเกี่ยว': 'ท่านี้ต้องเก็บเกี่ยว (หรือมีเจมเก็บเกี่ยวในท่าเดียวกัน)',
    'สกิล': 'ใส่ได้เฉพาะสกิล', 'อัลติ': 'ใส่ได้เฉพาะอัลติ', 'ตีธรรมดา': 'ใส่ได้เฉพาะตีธรรมดา',
    'สกิลหรืออัลติ': 'ใส่ได้เฉพาะสกิลหรืออัลติ', 'มีเกจความแค้น': 'เฉพาะฮีโร่ที่มีเกจความแค้น', 'สมาชิกขบวนการ': 'เฉพาะสมาชิกขบวนการ'
  };
  const ITEM_SKILL = { 'เงาตามติด': 20 }, ITEM_BASIC_CAP = { 'กลองสัญญาณ': 10 };
  BC.HIT_ENERGY = 5;   // energy per hit taken (owner 2026-12-20: 10 → 5)

  BC.init = function (D) {
    BC.D = D; BC.H = {}; BC.G = {}; BC.U = {}; BC.N = {}; BC.ADJ = {}; BC.START = {};
    D.heroes.forEach(h => (BC.H[h.id] = h));
    D.gems.forEach(g => (BC.G[g.name] = g));
    D.uniques.forEach(u => (BC.U[u.name] = u));
    const T = D.talent_tree;
    T.nodes.forEach(n => { BC.N[n.id] = n; BC.ADJ[n.id] = []; });
    T.edges.forEach(([a, b]) => { BC.ADJ[a].push(b); BC.ADJ[b].push(a); });
    T.starts.forEach(s => (BC.START[s.role] = s.node));
    BC.POINTS = T.points; BC.MAX_KEYS = T.max_keys;
  };

  BC.needOk = function (need, h, slot, mv, sg) {
    const t = mv.types, tg = mv.targets, fl = mv.flags;
    switch (need) {
      case 'ตี': return t.includes('ตี');
      case 'เป้าเดี่ยวหรือข้าง': return has(tg, ['เดี่ยว', 'ข้าง']) && !has(tg, ['ทุกตัว', 'เด้ง']);
      case 'เป้าข้างหรือทุกตัว': return has(tg, ['ข้าง', 'ทุกตัว']);
      case 'เป้าเดี่ยว': return tg.includes('เดี่ยว') && !has(tg, ['ข้าง', 'ทุกตัว', 'เด้ง']);
      case 'ช่วยเพื่อน': return has(t, ['ฮีล', 'โล่', 'บัฟ']);
      case 'เป้าเพื่อน': return tg.includes('เพื่อน');
      case 'ฮีล': return t.includes('ฮีล');
      case 'โล่': return t.includes('โล่');
      case 'โล่หรือฮีล': return has(t, ['โล่', 'ฮีล']);
      case 'โล่หรือยั่ว': return has(t, ['โล่', 'ยั่ว']) || sg.includes('ล่อเป้า');
      case 'ฝังแผล': return fl.includes('ฝังแผล') || sg.includes('ฝังแผล');
      case 'เก็บเกี่ยว': return fl.includes('เก็บเกี่ยว') || sg.includes('เก็บเกี่ยว');
      case 'สกิล': return slot === 'skill';
      case 'อัลติ': return slot === 'ult';
      case 'ตีธรรมดา': return slot === 'basic';
      case 'สกิลหรืออัลติ': return slot === 'skill' || slot === 'ult';
      case 'มีเกจความแค้น': return !!h.grudge;
      case 'สมาชิกขบวนการ': return !!h.squad;
    }
    return false;
  };

  BC.statSum = function (ids, label) {
    let tot = 0;
    for (const i of ids) for (const st of (BC.N[i] && BC.N[i].stats) || []) if (st.startsWith(label + ' ')) {
      const v = st.slice(label.length + 1).replace(/%$/, '');
      tot += parseInt(v.slice(1), 10) * (/^[−-]/.test(v) ? -1 : 1);
    }
    return tot;
  };
  BC.keysOf = ids => ids.filter(i => BC.N[i] && BC.N[i].kind === 'key');
  // ids = the talent tree nodes a build has taken (null = do not count the tree)
  BC.treeEnergy = function (h, ids) {
    if (!ids) return { skill: 0, gain: 0, keys: [] };
    const keys = BC.keysOf(ids), names = keys.map(k => BC.N[k].name);
    let skill = names.includes('ตามไม่ลดละ') ? 10 : 0;
    if (has(h.moves.skill.targets, ['เพื่อน', 'ทีม'])) skill += BC.statSum(ids, 'ท่าที่ใส่เพื่อนใช้พลังงาน');
    return { skill, gain: BC.statSum(ids, 'ตีธรรมดาได้พลังงาน') + (names.includes('เก็บแรง') ? 15 : 0), keys };
  };
  BC.gemsOf = (b, slot) => (b.gems[slot] || []).filter(Boolean);
  BC.costs = function (h, b, ids) {
    const G = BC.G;
    const e = ns => ns.reduce((s, n) => s + (typeof G[n].load === 'number' ? G[n].load : 0), 0);
    const tp = ns => ns.reduce((s, n) => s + (typeof G[n].load === 'string' ? parseInt(G[n].load.slice(2), 10) : 0), 0);
    const te = BC.treeEnergy(h, ids);
    const gB = e(BC.gemsOf(b, 'basic')), gS = e(BC.gemsOf(b, 'skill')), iS = ITEM_SKILL[b.unique] || 0;
    let gain = Math.max(0, 20 - gB) + te.gain, capped = false;
    if (b.unique in ITEM_BASIC_CAP && gain > ITEM_BASIC_CAP[b.unique]) { gain = ITEM_BASIC_CAP[b.unique]; capped = true; }
    const skill = Math.max(10, 30 + gS + iS + te.skill);
    return { gain, skill, tp: 3 + tp(BC.gemsOf(b, 'ult')), ue: e(BC.gemsOf(b, 'ult')), gB, gS, iS, te, capped,
      basics: Math.ceil(skill / (gain + BC.HIT_ENERGY)) };
  };
  BC.keyWhy = function (needs, h, b) {
    if (needs === 'none') return '';
    const mv = Object.values(h.moves), gm = BC.SLOTS.flatMap(s => BC.gemsOf(b, s)), it = b.unique;
    const ally = mv.some(m => has(m.types, ['ฮีล', 'โล่', 'บัฟ']) && has(m.targets, ['เพื่อน', 'ทีม']));
    switch (needs) {
      case 'hit': return mv.some(m => m.types.includes('ตี')) ? '' : 'ไม่มีท่าที่ทำดาเมจ';
      case 'wound': if (!(mv.some(m => m.flags.includes('ฝังแผล')) || gm.includes('ฝังแผล'))) return 'ไม่มีท่าหรือเจมที่ฝังแผล';
        return it === 'แผลไม่ปิด' ? 'ถือแผลไม่ปิด แผลของตัวนี้ไม่กัดเอง' : '';
      case 'follow': return h.followup || gm.includes('รับไม้') || gm.includes('ตีรัว') || it === 'เงาตามติด' ? '' : 'ไม่มีการตีตาม ทั้งในชุดสกิล เจมรับไม้หรือตีรัว และไอเทมเงาตามติด';
      case 'single': return mv.some(m => m.types.includes('ตี') && m.targets.includes('เดี่ยว')) ? '' : 'ไม่มีท่าโจมตีเป้าเดี่ยว';
      case 'ult': return has(h.moves.ult.types, ['ตี', 'ฮีล', 'โล่', 'บัฟ']) ? '' : 'อัลติไม่มีดาเมจ ฮีล โล่ หรือบัฟให้แรงขึ้น';
      case 'basic_hit': if (!h.moves.basic.types.includes('ตี')) return 'ตีธรรมดาไม่ทำดาเมจ';
        return it === 'กลองสัญญาณ' ? 'ถือกลองสัญญาณ ตีธรรมดาได้พลังงานไม่เกิน 10 อยู่แล้ว' : '';
      case 'ally': if (!ally) return 'ไม่มีท่าที่ฮีล โล่ หรือบัฟให้เพื่อน';
        return it === 'นาฬิกาเดินกลับ' ? 'ถือนาฬิกาเดินกลับ ลงมือหลังศัตรูเสมอ จึงกันให้เพื่อนในรอบนั้นไม่ทัน' : '';
      case 'ally_any': return ally ? '' : 'ไม่มีท่าที่ฮีล โล่ หรือบัฟให้เพื่อน';
      case 'no_taunt_item': return it === 'ตราล่อเป้า' ? 'ถือตราล่อเป้า ซึ่งตั้งรับไม่ได้ จุดนี้จึงไม่ทำงาน' : '';
    }
    return '';
  };
  // b = {gems:{basic:[..],skill:[..],ult:[..]}, unique}; ids = tree nodes to count (or null); rare = skill used rarely on purpose
  BC.validate = function (h, b, ids, rare) {
    const sock = {}, list = [], seen = {};
    for (const slot of BC.SLOTS) {
      const sg = BC.gemsOf(b, slot); let reshape = 0;
      (b.gems[slot] || []).forEach((n, i) => {
        if (!n) return; const g = BC.G[n], bad = [];
        if (g.kind === 'reshape' && ++reshape > 1) bad.push('ท่านี้มีเจมเปลี่ยนรูปแล้ว ใส่ได้ท่าละ 1 เม็ด');
        if (seen[n]) bad.push(`ใส่ที่${BC.SLOT_TH[seen[n]]}แล้ว ห้ามซ้ำในตัวเดียว`); else seen[n] = slot;
        for (const need of g.needs) if (!BC.needOk(need, h, slot, h.moves[slot], sg)) bad.push(BC.NEED_TH[need]);
        if (bad.length) sock[slot + ':' + i] = bad.join(' · ');
      });
    }
    const c = BC.costs(h, b, ids);
    if (c.basics > 3 && !rare) list.push(`พลังงานไม่พอ: ต้องตีธรรมดา ${c.basics} ครั้งต่อสกิล 1 ครั้ง (ไม่ควรเกิน 3)`);
    for (const k of c.te.keys) { const why = BC.keyWhy(BC.N[k].needs, h, b); if (why) list.push(`จุดหลัก ${BC.N[k].name} ไม่ทำงาน: ${why}`); }
    return { sock, list, c };
  };
  // why a gem cannot go into this socket ('' = it can)
  BC.pickWhy = function (g, h, b, slot, i, ids) {
    const dup = BC.SLOTS.find(s => (b.gems[s] || []).some((n, j) => n === g.name && !(s === slot && j === i)));
    if (dup) return `ใส่ที่${BC.SLOT_TH[dup]}แล้ว ห้ามซ้ำในตัวเดียว`;
    const t = JSON.parse(JSON.stringify(b)); t.gems[slot][i] = g.name;
    return BC.validate(h, t, ids, true).sock[slot + ':' + i] || '';
  };

  // ---- talent tree: own role start, other starts are walls, keystones only as the goal of a walk ----
  BC.startOf = h => BC.START[h.start];
  BC.pathTo = function (h, ids, target) {
    const start = BC.startOf(h), alloc = new Set([start, ...ids]);
    if (alloc.has(target)) return [];
    const prev = new Map(), q = [];
    for (const a of alloc) { prev.set(a, null); q.push(a); }
    while (q.length) {
      const u = q.shift(); if (u === target) break;
      for (const v of BC.ADJ[u]) {
        if (prev.has(v)) continue;
        const n = BC.N[v]; if (v !== target && (n.kind === 'key' || n.kind === 'start')) continue;
        if (n.kind === 'start') continue;
        prev.set(v, u); q.push(v);
      }
    }
    if (!prev.has(target)) return null;
    const out = []; let u = target;
    while (!alloc.has(u)) { out.push(u); u = prev.get(u); }
    return out.reverse();
  };
  // remove a node and everything that no longer joins the start
  BC.refund = function (h, ids, node) {
    const start = BC.startOf(h), keep = new Set(ids.filter(i => i !== node)), seen = new Set([start]), q = [start];
    while (q.length) { const u = q.pop(); for (const v of BC.ADJ[u]) if (keep.has(v) && !seen.has(v)) { seen.add(v); q.push(v); } }
    return ids.filter(i => i !== node && seen.has(i));
  };
  // what taking this node would cost, and why not ('' = fine)
  BC.planNode = function (h, b, ids, target) {
    const n = BC.N[target];
    if (n.kind === 'start') return { path: null, why: n.id === BC.startOf(h) ? 'จุดเริ่มของตัวนี้' : 'จุดเริ่มของบทบาทอื่น เดินผ่านไม่ได้' };
    const path = BC.pathTo(h, ids, target);
    if (!path) return { path: null, why: 'ไปไม่ถึงจากทางที่ลงไว้ (ติดจุดเริ่มหรือจุดหลักอื่น)' };
    // BC.lim(h) (set by home.html from the hero's level, js/level.js) = {pts, keys, why}; without it the full 40 points / 2 keystones
    const L = BC.lim ? BC.lim(h) : { pts: BC.POINTS, keys: BC.MAX_KEYS };
    if (ids.length + path.length > L.pts) return { path, why: L.pts < BC.POINTS ? `แต้มไม่พอ ต้องใช้ ${path.length} เหลือ ${Math.max(0, L.pts - ids.length)} · ${L.why || ''}` : `แต้มไม่พอ ต้องใช้ ${path.length} เหลือ ${BC.POINTS - ids.length}` };
    const addK = path.filter(i => BC.N[i].kind === 'key').length, keys = BC.keysOf(ids).length + addK;
    if (addK && keys > L.keys) return { path, why: L.keys < BC.MAX_KEYS ? (L.keys ? `ตอนนี้ลงจุดหลักได้ ${L.keys} อัน · ทะลวงขั้น 4 เปิดอันที่สอง` : 'ยังลงจุดหลักไม่ได้ · ทะลวงขั้น 2 เปิดอันแรก') : `ลงจุดหลักได้ไม่เกิน ${BC.MAX_KEYS} อัน` };
    if (n.kind === 'key') { const w = BC.keyWhy(n.needs, h, b); if (w) return { path, why: 'จุดหลักนี้ใช้ไม่ได้กับชุดนี้: ' + w }; }
    return { path, why: '' };
  };
})();
