// Island 1 story scenes (owner 2026-12-20 "อันไหนก็ได้ทำเลย" → ฉากเล่าเรื่องเกาะ 1). The outline is DESIGN_TH.md "เกาะ 1 · เกาะพงไพร"
// (start light and funny, then darker); the lines are Claude's draft, copied in DESIGN_TH.md "ฉากเล่าเรื่องเกาะ 1".
// Used by the battle (index.html: the zone's opening before its first fight, boss moments, the ending after the first win) and by
// home.html (replay from the zone sheet). STORY.play(zone, part) → Promise. Parts: pre · boss (1-6, when the queen arrives) ·
// ph2 / free / ph3 (1-6 boss phases) · post. localStorage bugsquad_story_v1 = {v:1, seen:{'1-3:pre':1}, off:false, force:false};
// off = the options switch; automated browsers (tests) skip scenes unless force is set or the page was opened with ?story=1.
(function () {
  const KEY = 'bugsquad_story_v1', H = n => 'assets/heroes/' + n + '.webp', E = n => 'assets/enemies/' + n + '.webp';
  // a pink butterfly stands in for ชมพู until she has her own picture
  const PINK = 'data:image/svg+xml;utf8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 220"><g stroke="#6a2348" stroke-width="5" stroke-linejoin="round"><path d="M100 104C70 30 8 22 14 78c4 34 40 46 86 34z" fill="#ff9ccf"/><path d="M100 104c30-74 92-82 86-26-4 34-40 46-86 34z" fill="#ff9ccf"/><path d="M100 112c-34 6-66 30-52 62 12 26 44 10 52-34z" fill="#ffc2e2"/><path d="M100 112c34 6 66 30 52 62-12 26-44 10-52-34z" fill="#ffc2e2"/></g><rect x="92" y="62" width="16" height="104" rx="8" fill="#5a2140"/><path d="M96 64c-6-22-18-34-30-38M104 64c6-22 18-34 30-38" stroke="#5a2140" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="58" cy="70" r="9" fill="#fff" opacity=".75"/><circle cx="142" cy="70" r="9" fill="#fff" opacity=".75"/></svg>');
  // speaker: [name, colour, picture, side] — heroes stand left (they face right), enemies right (they face left)
  const WHO = {
    red: ['แดง', '#ff7a6a', 'assets/red.webp', 'L'], blue: ['น้ำเงิน', '#7cb8ff', 'assets/blue.webp', 'L'], green: ['เขียว', '#86e07e', 'assets/green.webp', 'L'],
    yellow: ['เหลือง', '#ffd24a', 'assets/yellow.webp', 'L'], pink: ['ชมพู', '#ff9ccf', PINK, 'L'],
    owl: ['แม่มดนกฮูก', '#c9d8ff', 'assets/owl_witch.webp', 'L'], fairy: ['นางฟ้าแมลงปอ', '#8fe8d0', H('dragonfly_fairy'), 'L'],
    bear: ['หมีเบส', '#f0b070', H('bear_bass'), 'L'], stag: ['ด้วงคีม', '#8fbcff', H('stag_beetle'), 'L'],
    spider: ['แมงมุม', '#d2b0ff', H('spider'), 'L'], scorpion: ['แมงป่อง', '#ff8f6e', H('scorpion'), 'L'], bat: ['ค้างคาว', '#c3b4e0', H('bat'), 'L'],
    bigant: ['บิ๊กแอนท์', '#e0a868', E('big_ant'), 'R'], scout: ['มดสอดแนม', '#e0bc8a', E('scout_ant'), 'R'], horn: ['หัวโจกเขาหัก', '#d69a6a', E('brokenhorn_boss'), 'R'],
    toad: ['กบหมวกเห็ด', '#d08aff', E('mushroom_toad'), 'R'], worm: ['หนอนรายักษ์', '#c27aff', E('giant_mold_worm'), 'R'],
    cent: ['ตะขาบเกราะรา', '#ad8ce0', E('armored_centipede'), 'R'], queen: ['ราชินีราเงา', '#e09bff', E('mold_queen'), 'R'],
    bloom: ['ราชินีราเงา', '#ff8ae0', E('mold_queen_bloom'), 'R'], cocoon: ['ดักแด้ชมพู', '#ff9ccf', E('pink_cocoon'), 'R'],
    tip: ['คำแนะนำ', '#ffd27a', null, '']
  };
  const SC = {
    '1-1': { title: 'บทที่ 1 · วันเก็บเกี่ยว', pre: [
      ['yellow', 'วันนี้วันเก็บเกี่ยว! สตรอว์เบอร์รีในสวนสุกแดงเต็มต้นเลย'],
      ['green', 'ฉันขอลูกที่ใหญ่ที่สุดนะ... เอ๊ะ ลูกที่ใหญ่ที่สุดหายไปไหน?'],
      ['blue', 'มีรอยเท้าเล็กๆ เรียงกันเป็นแถวยาว... มด'],
      ['bigant', 'เข็นเร็วเข้า! ขนให้หมดก่อนพวกขบวนการตื่น!'],
      ['red', 'ขบวนการ 5 สี ออกปฏิบัติการ! คืนผลไม้ของสวนมาเดี๋ยวนี้!'],
      ['pink', 'ฉันจะบินไปดักทางรถเข็นไว้นะ!'],
      ['tip', 'แตะท่าของฮีโร่ทีละตัว แล้วกด ACTION · ทุบเกราะบิ๊กแอนท์ให้แตกก่อนเขาเข็นรถหนี รถจะคว่ำ']],
      post: [
      ['bigant', 'โอ๊ยๆ พอแล้ว! ถอย! ถอยเข้าป่า!'],
      ['yellow', 'แปลกจัง ปกติแก๊งมดไม่เคยกล้าเข้ามาในสวนเราเลยนะ'],
      ['red', 'ตามไปเอาผลไม้คืน แล้วถามให้รู้เรื่องกัน!']] },
    '1-2': { title: 'บทที่ 2 · ลานป่า', pre: [
      ['green', 'รอยมดหายเข้าไปในลานป่านี่แหละ'],
      ['horn', 'หยุด! ลานนี้เป็นของแก๊งด้วงเขาหัก ใครจะผ่านต้องจ่ายค่าผ่านทาง!'],
      ['blue', 'พวกมันรังแกแก๊งมดอยู่ด้วย ดูสิ มดตัวเล็กนิดเดียว'],
      ['red', 'งั้นเคลียร์ทางก่อน แล้วค่อยคุยกับมด!'],
      ['tip', 'ศัตรูตัวใหญ่จะประกาศท่าใหญ่ก่อนเสมอ · ฮีโร่ที่ไม่ได้สั่งจะตั้งรับ โดนแค่ครึ่งเดียว']],
      post: [
      ['scout', 'ขอโทษครับ... พวกเราไม่ได้อยากขโมยเลย'],
      ['scout', 'ผลไม้ในป่าเหี่ยวหมด บางต้นขึ้นจุดม่วงๆ กินไม่ได้สักลูก'],
      ['yellow', 'จุดม่วงเหรอ? ไปดูกันดีกว่า'],
      ['pink', 'ทางโน้นมีแสงม่วงวิบวับด้วย... สวยจัง']] },
    '1-3': { title: 'บทที่ 3 · ทุ่งเห็ด', pre: [
      ['green', 'ว้าว เห็ดยักษ์เรืองแสงทั้งทุ่งเลย'],
      ['toad', 'ก๊าบ... ก๊าบบบ!'],
      ['blue', 'ตาของพวกมันเป็นสีม่วง... เรียกยังไงก็ไม่ได้ยิน'],
      ['owl', 'หยุดก่อน! อย่าสูดสปอร์สีม่วงนั่นเข้าไป'],
      ['owl', 'ข้าคือแม่มดนกฮูกแห่งป่านี้ ช่วยกันไล่พวกที่คลั่งออกไปก่อน แล้วข้าจะเล่าให้ฟัง']],
      post: [
      ['owl', 'นี่ไม่ใช่โรคธรรมดา มีบางอย่างกำลังปล่อยสปอร์ราเงาออกมา'],
      ['fairy', 'ราเงาไหลมากับน้ำค่ะ ลำธารรากไม้ที่ต้นน้ำเริ่มเป็นสีม่วงแล้ว'],
      ['red', 'งั้นไปต้นน้ำกัน!'],
      ['pink', '...แสงนั่นอีกแล้ว มันเรียกฉันอยู่หรือเปล่านะ']] },
    '1-4': { title: 'บทที่ 4 · ลำธารรากไม้', pre: [
      ['yellow', 'ชมพู? ชมพูไปไหน?'],
      ['green', 'เมื่อกี้ยังบินอยู่ข้างหลังเลยนะ!'],
      ['blue', 'มีผงปีกผีเสื้อตกเป็นทาง... ตามแสงม่วงไปตามลำธาร'],
      ['bear', 'ระวัง! น้ำตรงนี้มีราเงา ตัวอะไรก็ไม่รู้โผล่ขึ้นมาไม่หยุด'],
      ['stag', 'ข้าเห็นผีเสื้อสีชมพูบินผ่านไป แล้วราก็ตามไปเป็นฝูง'],
      ['red', 'ขบวนการเหลือ 4 สี... ไม่เป็นไร เราจะพาชมพูกลับมาให้ได้!']],
      post: [
      ['worm', 'ราชินี... จะ... บาน... ทั้งป่า...'],
      ['bear', 'ราชินี? ต้นตอของเรื่องนี้อยู่ไหนกันแน่'],
      ['stag', 'รอยราไหลเข้าถ้ำใยมืดทางโน้น ข้าจะไปด้วย']] },
    '1-5': { title: 'บทที่ 5 · ถ้ำใยมืด', pre: [
      ['yellow', 'มืดจัง... แสงของฉันส่องได้แค่นิดเดียวเอง'],
      ['spider', 'ถ้ำนี้ของข้า ใยพวกนี้ก็ของข้า แต่ราพวกนั้นยึดไปหมดแล้ว'],
      ['scorpion', 'ข้าล่ามันมาสามคืน มันไม่ยอมตายสักที'],
      ['bat', 'ชู่ว... มีอะไรไต่ลงมาจากเพดาน'],
      ['cent', 'แกรก... แกรก... แกรก...']],
      post: [
      ['scorpion', 'เกราะมันแข็งกว่าที่คิด แต่สุดท้ายก็แตก'],
      ['spider', 'ทางออกถ้ำพาไปถึงต้นไม้แม่ รากราที่นั่นหนาที่สุด'],
      ['bat', 'ข้าได้ยินเสียงใครร้องเรียกอยู่ข้างในนั้น... เสียงเด็กผู้หญิง'],
      ['red', 'ชมพู! ไปกันเถอะ!']] },
    '1-6': { title: 'บทที่ 6 · ต้นไม้แม่', pre: [
      ['green', 'ต้นไม้แม่... โดนรากม่วงกลืนไปทั้งต้นเลย'],
      ['yellow', 'ได้ยินไหม เสียงเต้นตุบๆ อยู่ในราก เหมือนหัวใจ'],
      ['red', 'ชมพูต้องอยู่ข้างในแน่ๆ บุกเข้าไป!']],
      boss: [
      ['queen', 'ยินดีต้อนรับ แมลงตัวน้อยทั้งหลาย'],
      ['queen', 'อีกไม่นาน ป่านี้จะบานด้วยราของข้า ทุกต้น ทุกตัว'],
      ['red', 'คืนชมพูมา! แล้วออกไปจากป่าของเราซะ!'],
      ['queen', 'ผีเสื้อตัวนั้นน่ะเหรอ... เธอกำลังหลับฝันดีอยู่ในอ้อมกอดของข้า']],
      ph2: [
      ['queen', 'เข้ามาใกล้อีกนิดสิ แล้วดูให้ดีว่าใครอยู่ในดักแด้นี่'],
      ['yellow', 'ชมพู! ชมพูอยู่ในดักแด้นั่น!'],
      ['red', 'ทุบดักแด้ให้แตก! เร็วเข้า!']],
      free: [
      ['pink', 'ทุกคน...! ขอโทษนะ ฉันตามแสงนั่นไปคนเดียวเอง'],
      ['red', 'กลับมาก็ดีแล้ว! ขบวนการครบ 5 สีอีกครั้ง!']],
      ph3: [
      ['bloom', 'พอกันที! ราเงา จงบานเต็มป่า!'],
      ['blue', 'มันจะใช้ท่าใหญ่ทุก 2 รอบ ตั้งรับให้ทัน!']],
      post: [
      ['bloom', 'ข้า... ยังไม่จบ... สปอร์ของข้า... จะลอยไปตามสายน้ำ...'],
      ['owl', 'สปอร์พวกนั้นลอยออกทะเลไปแล้ว...'],
      ['pink', 'ทะเลเหรอ? ข้ามทะเลไปมีเกาะอีกนะ'],
      ['red', 'ป่าของเราปลอดภัยแล้ว ต่อไป... ทะเล!'],
      ['tip', 'จบภาค 1 ราเงากลืนป่า · เกาะ 2 เกาะคลื่นมุก กำลังมา']] }
  };
  const ORDER = ['pre', 'boss', 'ph2', 'free', 'ph3', 'post'];
  const FORCE0 = /[?&]story=1\b/.test(location.search);
  let S = null;
  function load() { if (S) return S; try { const d = JSON.parse(localStorage.getItem(KEY) || 'null'); S = d && d.v === 1 ? d : null; } catch (e) {} S = S || { v: 1, seen: {} }; S.seen = S.seen || {}; return S; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  const ST = { SC, WHO, ORDER };
  ST.has = (z, p) => !!(SC[z] && SC[z][p] && SC[z][p].length);
  ST.seen = (z, p) => !!load().seen[z + ':' + p];
  ST.isOff = () => !!load().off;
  ST.setOff = on => { load().off = !!on; save(); };
  ST.auto = () => !(navigator.webdriver && !FORCE0 && !load().force);   // tests run without scenes unless they ask for them
  ST.need = (z, p) => ST.has(z, p) && !ST.seen(z, p) && !ST.isOff() && ST.auto();
  ST.parts = (z, won) => ORDER.filter(p => ST.has(z, p) && (won || p === 'pre'));
  ST.reset = () => { load().seen = {}; save(); };

  // ---------- the scene player: pictures left / right, a name plate, the text box (letters run in), tap = next, skip ----------
  let css = false;
  function addCss() {
    if (css) return; css = true;
    const s = document.createElement('style'); s.id = 'storycss';
    s.textContent = `
#story{position:fixed;inset:0;z-index:95;font-family:Mitr,"Noto Sans Thai",system-ui,sans-serif;color:#fff;user-select:none;-webkit-user-select:none;touch-action:manipulation;cursor:pointer;overflow:hidden}
#story[hidden]{display:none}
#story .sd{position:absolute;inset:0;background:linear-gradient(rgba(10,6,20,.25),rgba(10,6,20,.5) 50%,rgba(8,4,16,.86));animation:stIn .3s both}
#story .sp{position:absolute;bottom:0;height:min(80vh,560px);max-width:44vw;object-fit:contain;object-position:bottom;opacity:0;transition:opacity .25s,filter .25s,transform .25s;filter:drop-shadow(0 6px 14px rgba(0,0,0,.6));pointer-events:none}
#story .sp.L{left:max(1vw,6px);transform-origin:bottom left}#story .sp.R{right:max(1vw,6px);transform-origin:bottom right}
#story .sp.on{opacity:1}#story .sp.dim{filter:brightness(.4) saturate(.7) drop-shadow(0 6px 14px rgba(0,0,0,.6));transform:scale(.95)}
#story .sp.pk{height:min(46vh,300px);bottom:min(18vh,110px)}
#story .sb{position:absolute;left:50%;bottom:max(12px,env(safe-area-inset-bottom));transform:translateX(-50%);width:min(780px,calc(100vw - 24px));min-height:92px;box-sizing:border-box;padding:22px 20px 14px;border-radius:16px;background:linear-gradient(rgba(38,25,64,.95),rgba(20,12,34,.97));border:2px solid #e8c27a;box-shadow:0 0 0 2px #1a0f08,0 8px 24px rgba(0,0,0,.6)}
#story .sn{position:absolute;left:16px;top:-16px;padding:1px 14px;border-radius:12px;font-weight:600;font-size:16px;line-height:26px;color:#2b1607;background:var(--c,#ffd27a);border:2px solid #fff3d0;box-shadow:0 0 0 2px #1a0f08}
#story .sb.R .sn{left:auto;right:16px}
#story .stx{font-size:17px;line-height:1.55;min-height:3.1em;white-space:pre-wrap}
#story .sb.tip{border-color:#ffd27a;background:linear-gradient(rgba(60,40,10,.95),rgba(30,18,6,.97))}#story .sb.tip .stx{color:#ffe6a8;font-size:16px}
#story .snx{position:absolute;right:14px;bottom:6px;font-size:13px;color:#ffd27a;opacity:0;transition:opacity .2s}#story .snx.on{opacity:1;animation:stB 1s infinite}
#story .ssk{position:absolute;top:max(10px,env(safe-area-inset-top));right:max(10px,env(safe-area-inset-right));min-height:44px;padding:0 18px;border-radius:22px;background:rgba(20,12,34,.85);border:2px solid #e8c27a;color:#ffd27a;font:500 15px Mitr,system-ui;cursor:pointer}
#story .stt{position:absolute;left:50%;top:max(12px,env(safe-area-inset-top));transform:translateX(-50%);padding:4px 18px;border-radius:14px;background:rgba(20,12,34,.75);border:1px solid rgba(232,194,122,.6);color:#ffd27a;font-size:15px;font-weight:600;white-space:nowrap;animation:stIn .5s both}
#story .sdot{position:absolute;left:20px;bottom:6px;display:flex;gap:4px}#story .sdot i{width:6px;height:6px;border-radius:3px;background:rgba(255,255,255,.25)}#story .sdot i.on{background:#ffd27a}
@keyframes stIn{from{opacity:0}}@keyframes stB{50%{transform:translateY(3px)}}
@media (max-height:430px){#story .stx{font-size:16px}#story .sb{min-height:84px;padding-top:20px}}`;
    document.head.appendChild(s);
  }
  const graph = t => { try { return [...new Intl.Segmenter('th', { granularity: 'grapheme' }).segment(t)].map(x => x.segment); } catch (e) { return Array.from(t); } };
  ST.play = (z, p, title) => new Promise(done => {
    const lines = SC[z] && SC[z][p]; if (!lines || !lines.length) return done(false);
    addCss();
    let el = document.getElementById('story');
    if (!el) { el = document.createElement('div'); el.id = 'story'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'เนื้อเรื่อง'); document.body.appendChild(el); }
    el.innerHTML = `<div class="sd"></div><img class="sp L" alt=""><img class="sp R" alt=""><div class="stt"></div>
      <div class="sb"><span class="sn"></span><div class="stx" aria-live="polite"></div><span class="snx">แตะเพื่อไปต่อ ▼</span><div class="sdot">${lines.map(() => '<i></i>').join('')}</div></div>
      <button class="ssk" type="button">ข้าม ▶▶</button>`;
    el.hidden = false;
    const L = el.querySelector('.sp.L'), R = el.querySelector('.sp.R'), box = el.querySelector('.sb'), nm = el.querySelector('.sn'), tx = el.querySelector('.stx'), nx = el.querySelector('.snx'), dots = [...el.querySelectorAll('.sdot i')];
    const tt = el.querySelector('.stt'); tt.textContent = title || (SC[z].title || z);
    let i = -1, typing = null, full = '', ended = false;
    const finish = () => { if (ended) return; ended = true; clearInterval(typing); el.hidden = true; el.innerHTML = ''; removeEventListener('keydown', key); load().seen[z + ':' + p] = 1; save(); done(true); };
    function show() {
      i++; if (i >= lines.length) return finish();
      const [k, t] = lines[i], w = WHO[k] || ['', '#ffd27a', null, ''], side = w[3];
      dots.forEach((d, j) => d.classList.toggle('on', j <= i));
      if (side === 'L' || side === 'R') { const im = side === 'L' ? L : R; if (im.dataset.k !== k) { im.src = w[2]; im.dataset.k = k; } im.classList.add('on'); im.classList.toggle('pk', w[2] === PINK); }
      L.classList.toggle('dim', side !== 'L'); R.classList.toggle('dim', side !== 'R');
      box.className = 'sb' + (side === 'R' ? ' R' : '') + (k === 'tip' ? ' tip' : '');
      nm.textContent = w[0]; nm.style.setProperty('--c', w[1]); nm.hidden = !w[0];
      full = t; const g = graph(t); let n = 0; tx.textContent = ''; nx.classList.remove('on'); clearInterval(typing);
      typing = setInterval(() => { n += 2; tx.textContent = g.slice(0, n).join(''); if (n >= g.length) { clearInterval(typing); typing = null; nx.classList.add('on'); } }, 30);
    }
    function next() { if (ended) return; if (typing) { clearInterval(typing); typing = null; tx.textContent = full; nx.classList.add('on'); return; } show(); }
    function key(e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); next(); } else if (e.key === 'Escape') finish(); }
    el.querySelector('.ssk').onclick = e => { e.stopPropagation(); finish(); };
    el.onclick = next; addEventListener('keydown', key);
    show();
  });
  // several parts in a row (home.html's replay)
  ST.playAll = async (z, parts) => { for (const p of parts) { if (!(await ST.play(z, p))) continue; } };
  window.STORY = ST;
})();
