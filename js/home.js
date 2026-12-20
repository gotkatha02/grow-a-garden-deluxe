// Game shell (home.html): lobby and every out-of-battle screen. The battle is index.html.
// Build rules come from js/build_core.js (window.BC). Own state: localStorage bugsquad_home_v1.
// Battle save (bugsquad_save_v1, written by index.html): we read rec/bt and set opt.team / opt.boss before a fight.
(() => {
'use strict';
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const EXT = !/(github\.io|^localhost|^127\.0\.0\.1)$/.test(location.hostname); // inside an artifact: battle and effects live on the game site
const PAGES = 'https://gotkatha02.github.io/grow-a-garden-deluxe/';
const KEY = 'bugsquad_home_v1', BKEY = 'bugsquad_save_v1';
const fmt = n => Number(n || 0).toLocaleString('en-US');
const sign = n => n > 0 ? '+' + n : n < 0 ? '−' + (-n) : '0';
const toH = id => id.replace(/_/g, '-'), fromH = s => s.replace(/-/g, '_');
const f1 = v => Math.round(v * 10) / 10;

// ---------- fixed game data ----------
const LINE_ORDER = ['ขบวนการ', 'แผล', 'ส่งไม้', 'ทุบเกราะ', 'มงกุฎ', 'รับแทน'];
const GLINES = ['ทั่วไป', ...LINE_ORDER];
const LK = { 'ทั่วไป': 'gen', 'แผล': 'wnd', 'ส่งไม้': 'rel', 'ทุบเกราะ': 'brk', 'มงกุฎ': 'crn', 'รับแทน': 'tnk', 'ขบวนการ': 'sqd' };
const LC = { gen: '#d9d0ea', wnd: '#b98aff', rel: '#52cbff', brk: '#ff7d5e', crn: '#ffcc4f', tnk: '#dbb582', sqd: '#ff6b8a' };
const EL = { 'ไฟ': '#ff6a4d', 'ลม': '#6fe0c8', 'พิษ': '#b98aff', 'ดิน': '#d9a66b', 'สายฟ้า': '#ffe066', 'น้ำแข็ง': '#9fdcff', 'น้ำ': '#4da6ff', 'แสง': '#fff0a8', 'มืด': '#9a7cff' };
const TG = { 'เดี่ยว': 'เป้าเดี่ยว', 'ข้าง': 'เป้ากับตัวข้างๆ', 'ทุกตัว': 'ศัตรูทุกตัว', 'เด้ง': 'เด้งหลายเป้า', 'เพื่อน': 'เพื่อน 1 ตัว', 'ทีม': 'ทั้งทีม', 'ตัวเอง': 'ตัวเอง' };
const LINE_INFO = {
  'ขบวนการ': 'ทีมแมลง 5 สีจุดไฟของตัวเอง ไฟครบแล้วใช้ท่ารวมพลังหรือเรียกหุ่นยนต์',
  'แผล': 'ฝังแผลให้ศัตรู แผลสุกขึ้นทุกรอบ แล้วให้ตัวหลักเก็บเกี่ยวแผลที่สุก',
  'ส่งไม้': 'ส่ง "สัญญาณ" ให้เพื่อนที่สั่งไว้ถัดไป เพื่อนได้ตีตามทันที',
  'ทุบเกราะ': 'ทุบเกราะศัตรูให้แตก ได้ "เศษเกราะ" ไปให้ตัวหลักใช้',
  'มงกุฎ': 'ทั้งทีมดันตัวหลักคนเดียว พลอยมงกุฎครบ 5 เม็ดแล้วได้ลงมือเพิ่ม',
  'รับแทน': 'แท็งก์รับดาเมจแทนเพื่อน สะสม "ความแค้น" แล้วส่งให้ตัวหลักระเบิด'
};
// island 1 (DESIGN_TH.md: แผนที่โลก · ศัตรูเกาะ 1). Every zone plays in battle since 2026-12-20 (js/foes_i1.js); a zone opens when the
// one before it is won (battle save rec.z[zone].win) — zoneOpen()
const ZONES = [
  { id: '1-1', name: 'สวนบ้าน', scene: 'สวนผักผลไม้ของขบวนการ · งานเก็บเกี่ยว', story: 'วันเก็บเกี่ยวที่สวนบ้าน แก๊งมดมาขโมยผลไม้ ขบวนการ 5 สีไล่จับ', heat: 'เบามาก สอนเล่น', meet: 'ขบวนการ 5 สี', foes: ['fruit_ant', 'scout_ant', 'cabbage_slug', 'aphid_trio'], elite: 'big_ant', play: 'normal', x: 12, y: 74 },
  { id: '1-2', name: 'ลานป่า', scene: 'ลานป่า', story: 'ตามแก๊งมดเข้าป่า เจอด้วงอันธพาลหาเรื่อง แก๊งมดสารภาพว่าผลไม้ในป่าเหี่ยวหมด', heat: 'เบา', meet: '—', foes: ['pompadour_beetle', 'turf_wasp', 'speaker_cicada', 'train_millipede', 'scout_ant'], elite: 'brokenhorn_boss', x: 29, y: 46, },
  { id: '1-3', name: 'ทุ่งเห็ด', scene: 'เห็ดยักษ์ เริ่มมีจุดม่วงเรืองแสง', story: 'สัตว์ป่าตาม่วงคลั่งเข้าทำร้าย แม่มดนกฮูกเตือนว่านี่ไม่ใช่โรคธรรมดา', heat: 'เริ่มแปลก', meet: 'แม่มดนกฮูก · นางฟ้าแมลงปอ', foes: ['spore_shroom', 'mushroom_toad', 'purple_ladybug', 'garden_snail', 'turf_wasp_mold'], elite: 'mushroom_king', x: 45, y: 70 },
  { id: '1-4', name: 'ลำธารรากไม้', scene: 'ลำธารกลายเป็นสีม่วง', story: 'ชมพูแยกไปตามแสงม่วงคนเดียวแล้วหายไป ราเงาโผล่ให้เห็นจริง', heat: 'ราเงาโผล่จริง', meet: 'หมีเบส · ด้วงคีม (ตัวเดี่ยว)', foes: ['mold_minion', 'mold_grub', 'mold_strider', 'mold_leech', 'mushroom_toad_mold'], elite: 'giant_mold_worm', x: 61, y: 40 },
  { id: '1-5', name: 'ถ้ำใยมืด', scene: 'ถ้ำใยเรืองแสง', story: 'ราเงาลามเข้าถ้ำ ศัตรูโหดขึ้นเรื่อยๆ', heat: 'หนัก', meet: 'แมงมุม · แมงป่อง · ค้างคาว', foes: ['spore_moth', 'mold_bat', 'ice_spider', 'dark_firefly', 'mold_grub'], elite: 'armored_centipede', x: 76, y: 66 },
  { id: '1-6', name: 'ต้นไม้แม่', scene: 'ต้นไม้ยักษ์ถูกรากลืน', story: 'ชมพูถูกขังในดักแด้รา ต้องชนะราชินีราเงาเพื่อพาชมพูกลับมา', heat: 'บอสโหดตัวแรก', meet: 'ชมพูกลับมา', foes: ['mold_root_guard', 'mold_soldier', 'mold_butterfly', 'mold_bat'], elite: 'mold_queen', boss: true, play: 'boss', x: 90, y: 34 }
];
const ENAME = { fruit_ant: 'มดขนผลไม้', scout_ant: 'มดสอดแนม', cabbage_slug: 'ทากหมวกกะหล่ำ', aphid_trio: 'เพลี้ยสามพี่น้อง', big_ant: 'บิ๊กแอนท์',
  pompadour_beetle: 'ด้วงอันธพาล', turf_wasp: 'ตัวต่อหวงถิ่น', speaker_cicada: 'จักจั่นลำโพง', train_millipede: 'กิ้งกือรถไฟ', brokenhorn_boss: 'หัวโจกเขาหัก',
  spore_shroom: 'เห็ดระเบิดสปอร์', mushroom_toad: 'กบหมวกเห็ด', purple_ladybug: 'ด้วงเต่าจุดม่วง', garden_snail: 'หอยทากเปลือกเห็ด', turf_wasp_mold: 'ตัวต่อตาม่วง', mushroom_king: 'เห็ดราชาพองลม',
  mold_minion: 'ลูกน้องราเงา', mold_grub: 'หนอนรา', mold_strider: 'จิงโจ้น้ำรา', mold_leech: 'ปลิงราเงา', mushroom_toad_mold: 'กบติดรา', giant_mold_worm: 'หนอนรายักษ์',
  spore_moth: 'มอดสปอร์', mold_bat: 'ค้างคาวรา', ice_spider: 'แมงมุมผลึกน้ำแข็ง', dark_firefly: 'หิ่งห้อยไฟดับ', armored_centipede: 'ตะขาบเกราะรา',
  mold_root_guard: 'รากราเงา', mold_soldier: 'ทหารราเงา', mold_butterfly: 'ผีเสื้อราม่วง', mold_queen: 'ราชินีราเงา' };
const WEEKLY = ['ศัตรูเกราะหนา 2 เท่า → บิลด์ทุบเกราะได้เปรียบ', 'แผลไม่สุกเองตอนจบรอบ → ต้องพึ่งท่าเร่งสุก', 'ตีตามแรงลดครึ่ง → บิลด์ส่งไม้ต้องหันไปพึ่งปิดเกม',
  'แต้มทีมเริ่มที่ 0 → อัลติมาช้า ทีมขบวนการได้เปรียบ', 'บอสตั้งท่าใหญ่ทุก 2 รอบ → ตัดท่า ตั้งหลัก และสถานะช้ามีค่าขึ้น'];
const MAT = { dust: ['ผงเจม', 'อัปเลเวลเจม 1–5 (ขั้นละ +10% ของตัวเลขในเจม)'], exp1: ['หนังสือ EXP เล็ก', 'อัปเลเวลฮีโร่'], exp2: ['หนังสือ EXP กลาง', 'อัปเลเวลฮีโร่'],
  exp3: ['หนังสือ EXP ใหญ่', 'อัปเลเวลฮีโร่'], stone: ['หินทะลวง', 'ทะลวงขั้น (ขั้น 2 และ 4 เปิดจุดหลักของผัง)'] };
const SHOP = [{ id: 's1', t: 'ผงเจม ×100', d: 'อัปเลเวลเจม', p: { coin: 2000 }, g: { dust: 100 } }, { id: 's2', t: 'หนังสือ EXP กลาง ×5', d: 'อัปเลเวลฮีโร่', p: { coin: 1500 }, g: { exp2: 5 } },
  { id: 's3', t: 'หินทะลวง ×3', d: 'ทะลวงขั้นฮีโร่', p: { coin: 3000 }, g: { stone: 3 } }, { id: 's4', t: 'ตั๋วซัมมอน ×1', d: 'ซัมมอนได้ 1 ครั้ง', p: { crystal: 160 }, g: { ticket: 1 } }];
const MAIL = [
  { id: 'm1', t: 'ยินดีต้อนรับสู่ภาค 1 ราเงากลืนป่า', body: 'ขอบคุณที่มาช่วยสวนบ้าน รับคริสตัลไว้ลองซัมมอนได้เลย (ของรางวัลเป็นตัวอย่าง)', r: { crystal: 1600 } },
  { id: 'm2', t: 'อัปเดต: ผังพรสวรรค์แบบใย', body: 'ผังใย 126 จุด 6 เขต ฮีโร่ได้ 1 แต้มทุก 2 เลเวล (40 แต้มที่เลเวล 80) เริ่มที่จุดของบทบาทตัวเอง ลงจุดหลักได้ 2 อัน (ทะลวงขั้น 2 และ 4) เปิดที่หน้าฮีโร่ > ผังพรสวรรค์' },
  { id: 'm3', t: 'อัปเดต: เจมปรับสกิลและไอเทมยูนีค', body: 'เจม 45 ชนิด ใส่ได้ 4 ช่อง (ตีธรรมดา 1 สกิล 2 อัลติ 1) และไอเทมยูนีค 18 ชิ้น ถือได้ตัวละ 1 ชิ้น เปิดที่หน้าฮีโร่ > สกิลและเจม' },
  { id: 'm4', t: 'ข่าวเกาะพงไพร', body: 'ศัตรูเกาะ 1 ได้รูปครบทั้ง 6 โซนแล้ว ตอนนี้เล่นได้โซน 1-1 สวนบ้าน กับห้องบอสราชินีราเงา โซนอื่นกำลังทำ' }];
const FEAT = 'white_tiger';
const COL = { fang: '#ff7d5e', poison: '#b98aff', hunt: '#52cbff', ult: '#ffcc4f', aid: '#74e2a0', rock: '#dbb582' };
const STATREG = [['ATK', 'fang'], ['ลดเกราะ', 'fang'], ['ดาเมจใส่ศัตรูที่เกราะแตก', 'fang'], ['ดาเมจใส่บอส', 'fang'], ['ดาเมจใส่ศัตรูที่เลือดต่ำ', 'fang'], ['ดาเมจตีธรรมดา', 'fang'],
  ['ดาเมจแผล', 'poison'], ['แผลที่ตัวนี้', 'poison'], ['ดาเมจเก็บเกี่ยว', 'poison'], ['ดาเมจตีตาม', 'hunt'], ['ตีตามแต่ละครั้ง', 'hunt'], ['ดาเมจท่าเป้าเดี่ยว', 'hunt'],
  ['อัลติแรง', 'ult'], ['ใช้อัลติแล้ว', 'ult'], ['พลังงานเริ่มด่าน', 'ult'], ['ตีธรรมดาได้พลังงาน', 'ult'], ['ฮีลและโล่', 'aid'], ['บัฟที่ให้เพื่อน', 'aid'], ['ท่าที่ใส่เพื่อน', 'aid'],
  ['HP', 'rock'], ['ดาเมจที่ได้รับ', 'rock'], ['โล่ที่ได้รับ', 'rock'], ['ฮีลที่ได้รับ', 'rock']];
const KICON = { fang: 'M5 4c4.2 2.3 9.8 2.3 14 0-1 6.6-3.5 12-7 17.2C8.5 16 6 10.6 5 4z', poison: 'M12 2.5c3.3 5 6.6 8.2 6.6 12.3a6.6 6.6 0 0 1-13.2 0C5.4 10.7 8.7 7.5 12 2.5z',
  hunt: 'M4 5l7 7-7 7M12.5 5l7 7-7 7', ult: 'M12 2l2.7 7.3L22 12l-7.3 2.7L12 22l-2.7-7.3L2 12l7.3-2.7z', aid: 'M9.5 3h5v6.5H21v5h-6.5V21h-5v-6.5H3v-5h6.5z', rock: 'M1.5 20.5 9 7.5l4.2 6.3 3.1-4.3 6.2 11z' };
const IC = {
  back: '<path d="M15 4 7 12l8 8"/>', next: '<path d="m9 4 8 8-8 8"/>',
  hero: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.4-4.2 4.4-6.5 8-6.5s6.6 2.3 8 6.5"/>',
  team: '<circle cx="8" cy="8.5" r="3"/><circle cx="16.5" cy="8.5" r="3"/><path d="M2.5 20c.8-3.6 2.9-5.6 5.5-5.6s4.7 2 5.5 5.6M12.2 15.6c1.1-.8 2.6-1.2 4.3-1.2 2.6 0 4.7 2 5.5 5.6"/>',
  summon: '<path d="M12 2.8l2.7 5.9 6.4.7-4.8 4.3 1.4 6.3L12 16.8 6.3 20l1.4-6.3L2.9 9.4l6.4-.7z"/>',
  bag: '<path d="M5 8h14l-1.3 12.5H6.3z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/>',
  shop: '<path d="M3.5 9.5 5 4h14l1.5 5.5"/><path d="M4.5 9.5h15V20h-15z"/><path d="M10 20v-5.5h4V20"/>',
  book: '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5z"/><path d="M5 19.5A1.5 1.5 0 0 0 6.5 21H19"/>',
  mission: '<path d="M10 6h10M10 12h10M10 18h10"/><path d="m3.5 6 1.3 1.3L7.5 4.6M3.5 12l1.3 1.3 2.7-2.7M3.5 18l1.3 1.3 2.7-2.7"/>',
  mail: '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
  gear: '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M5.5 18.5l2.1-2.1M16.4 7.6l2.1-2.1"/>',
  sword: '<path d="M14.5 3.5H20v5.5L9.5 19.5 4.5 14.5z"/><path d="m7 17-3 3M5 13l6 6"/>',
  coin: '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/>', gem: '<path d="M12 3 20 9.5 12 21 4 9.5z"/><path d="M4 9.5h16M9 9.5 12 21l3-11.5"/>',
  ticket: '<path d="M3.5 7.5h17v3a1.8 1.8 0 0 0 0 3.6v3h-17v-3a1.8 1.8 0 0 0 0-3.6z"/>', play: '<path d="M8 5.5v13l10-6.5z" fill="currentColor"/>',
  lock: '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>', x: '<path d="M6 6l12 12M18 6 6 18"/>',
  tree: '<circle cx="12" cy="5" r="2.2"/><circle cx="5.5" cy="17.5" r="2.2"/><circle cx="18.5" cy="17.5" r="2.2"/><circle cx="12" cy="13" r="2.2"/><path d="M12 7.2v3.6M10.3 14.4l-3.3 1.6M13.7 14.4l3.3 1.6"/>',
  zin: '<circle cx="11" cy="11" r="6.5"/><path d="M11 8v6M8 11h6M16 16l4.5 4.5"/>', zout: '<circle cx="11" cy="11" r="6.5"/><path d="M8 11h6M16 16l4.5 4.5"/>',
  fit: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>', home: '<path d="M3.5 11 12 4l8.5 7"/><path d="M6 9.5V20h12V9.5"/>'
};
const INK = '#2b160e';
const icon = (k, cls = 'ico') => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[k]}</svg>`;

// ---------- Seven Knights look: filled glyphs and element glyphs from the design boards (design/ui_canvas/gen_sk*.py) ----------
const GLY = {"sword":"<path d=\"M20.6 3.4 19.7 8.1 10.6 17.2 6.8 13.4 15.9 4.3z\" fill=\"{c}\"/><path d=\"M5 11.7l7.3 7.3\" stroke=\"{c}\" stroke-width=\"2.6\" stroke-linecap=\"round\"/><path d=\"M7.7 16.3 3.6 20.4\" stroke=\"{c}\" stroke-width=\"3\" stroke-linecap=\"round\"/>","snow":"<path d=\"M12 2.5v19M3.8 7.2l16.4 9.6M3.8 16.8l16.4-9.6M9.3 3.9 12 6.4l2.7-2.5M9.3 20.1 12 17.6l2.7 2.5\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","blizzard":"<path d=\"M20.5 9A8.6 8.6 0 1 0 12 20.6a5.6 5.6 0 1 0-5.3-7.3 2.9 2.9 0 1 0 5.4 2\" stroke=\"{c}\" stroke-width=\"2.4\" fill=\"none\" stroke-linecap=\"round\"/><circle cx=\"19.5\" cy=\"17.5\" r=\"1.6\" fill=\"{c}\"/><circle cx=\"4.5\" cy=\"5\" r=\"1.3\" fill=\"{c}\"/>","stance":"<path d=\"M5 19.5 17 7.5\" stroke=\"{c}\" stroke-width=\"3.2\" stroke-linecap=\"round\"/><path d=\"M15.5 4.5l4 4\" stroke=\"{c}\" stroke-width=\"2.4\" stroke-linecap=\"round\"/><path d=\"M3.5 12.5a8.5 8.5 0 0 1 8-8.5M20.5 11.5a8.5 8.5 0 0 1-8 8.5\" stroke=\"{c}\" stroke-width=\"1.8\" fill=\"none\" stroke-linecap=\"round\" stroke-dasharray=\"2.4 2.6\"/>","claw":"<path d=\"M6.5 3.5c3.2 4.6 3.2 11.8 0 17M12 2.5c3.2 5 3.2 14 0 19M17.5 3.5c3.2 4.6 3.2 11.8 0 17\" stroke=\"{c}\" stroke-width=\"2.5\" fill=\"none\" stroke-linecap=\"round\"/>","crown":"<path d=\"M2.5 19.5 4.4 6.2l5.7 5.7L12 3l1.9 8.9 5.7-5.7 1.9 13.3z\" fill=\"{c}\"/>","roar":"<circle cx=\"12\" cy=\"12\" r=\"4.4\" fill=\"{c}\"/><path d=\"M12 1.8v3.4M12 18.8v3.4M1.8 12h3.4M18.8 12h3.4M4.8 4.8l2.4 2.4M16.8 16.8l2.4 2.4M4.8 19.2l2.4-2.4M16.8 7.2l2.4-2.4\" stroke=\"{c}\" stroke-width=\"2.2\" stroke-linecap=\"round\"/>","sting":"<path d=\"M5.2 20.5C3.6 14.4 6 8.2 11.9 6.6c3.1-.8 5.3.2 6.6 2.2L21 6.2l-.6 5.7-4.9-1.8 2-1.4c-1-1.2-2.5-1.7-4.4-1.2C9.3 8.6 7.6 13.5 8.8 20z\" fill=\"{c}\"/><path d=\"M19.6 14.2c1 1.4 1.5 2.4 1.5 3.2a1.5 1.5 0 0 1-3 0c0-.8.5-1.8 1.5-3.2z\" fill=\"{c}\"/>","king":"<path d=\"M4 9.5 5.3 3.5l3.2 3.2L12 2l3.5 4.7 3.2-3.2L20 9.5z\" fill=\"{c}\"/><path d=\"M7 22c-1.2-4.6.6-9.2 5-10.4 2.3-.6 4 .2 5 1.6l1.9-1.9-.5 4.3-3.7-1.4 1.5-1c-.8-.9-1.9-1.3-3.3-.9-3.1.9-4.4 4.6-3.5 9.6z\" fill=\"{c}\"/>","shield":"<path d=\"M12 2.5 20 5.8v5.3c0 4.8-3.4 8.3-8 10.2-4.6-1.9-8-5.4-8-10.2V5.8z\" stroke=\"{c}\" stroke-width=\"2.4\" fill=\"none\" stroke-linejoin=\"round\"/>","home":"<path d=\"M3.5 11.5 12 4.2l8.5 7.3M6 9.6V20h4.6v-5.6h2.8V20H18V9.6\" stroke=\"{c}\" stroke-width=\"2.3\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","gear":"<circle cx=\"12\" cy=\"12\" r=\"7.2\" stroke=\"{c}\" stroke-width=\"3.6\" fill=\"none\" stroke-dasharray=\"2.9 2.75\"/><circle cx=\"12\" cy=\"12\" r=\"5.2\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\"/><circle cx=\"12\" cy=\"12\" r=\"1.8\" fill=\"{c}\"/>","auto":"<path d=\"M19.6 9A8.2 8.2 0 0 0 4.6 8.2M4.4 15a8.2 8.2 0 0 0 15 .8\" stroke=\"{c}\" stroke-width=\"2.3\" fill=\"none\" stroke-linecap=\"round\"/><path d=\"M19.8 3.8V9h-5.2M4.2 20.2V15h5.2\" stroke=\"{c}\" stroke-width=\"2.3\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M9.2 14.6 12 8.4l2.8 6.2M10.2 12.6h3.6\" stroke=\"{c}\" stroke-width=\"1.8\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","fast":"<path d=\"M2.5 5.5v13l8.5-6.5zM12 5.5v13l8.5-6.5z\" fill=\"{c}\"/>","chest":"<path d=\"M3.5 10.2h17v9.3h-17zM3.5 10.2C3.5 6.6 6.4 4.5 12 4.5s8.5 2.1 8.5 5.7\" stroke=\"{c}\" stroke-width=\"2.1\" fill=\"none\" stroke-linejoin=\"round\"/><path d=\"M10.4 11.6h3.2v3.6h-3.2z\" fill=\"{c}\"/>","check":"<path d=\"M5 12.5l4.5 4.5L19 7\" stroke=\"{c}\" stroke-width=\"3.2\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","turn":"<path d=\"M19.5 12a7.5 7.5 0 1 1-2.2-5.3\" stroke=\"{c}\" stroke-width=\"2.4\" fill=\"none\" stroke-linecap=\"round\"/><path d=\"M19.6 3.6v4.6H15\" stroke=\"{c}\" stroke-width=\"2.4\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","leaf":"<path d=\"M5 19.5C5 11 10 5 20 4c-.8 10-7 15.5-15 15.5zM5 19.5l8.5-8.5\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","slash3":"<path d=\"M5.5 18.5 12 5.5M10 20l6.5-13M14.5 20.5l4.5-9\" stroke=\"{c}\" stroke-width=\"2.6\" fill=\"none\" stroke-linecap=\"round\"/>","drop":"<path d=\"M12 2.9c4.8 6.2 7.2 9.8 7.2 12.7a7.2 7.2 0 0 1-14.4 0c0-2.9 2.4-6.5 7.2-12.7z\" fill=\"{c}\"/>","stripes":"<path d=\"M5 6h14M3.5 12h17M5 18h14\" stroke=\"{c}\" stroke-width=\"2.6\" stroke-linecap=\"round\"/>","clock":"<circle cx=\"12\" cy=\"12\" r=\"8.5\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\"/><path d=\"M12 7.2V12l3.4 2.2\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\" stroke-linecap=\"round\"/>","back":"<path d=\"M15 4.5 7.5 12l7.5 7.5\" stroke=\"{c}\" stroke-width=\"3\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","heroes":"<circle cx=\"12\" cy=\"7.5\" r=\"4\" fill=\"{c}\"/><path d=\"M4 21c0-4.6 3.6-7.6 8-7.6s8 3 8 7.6z\" fill=\"{c}\"/>","team":"<circle cx=\"8\" cy=\"8\" r=\"3.2\" fill=\"{c}\"/><circle cx=\"16.5\" cy=\"8\" r=\"3.2\" fill=\"{c}\"/><path d=\"M1.8 20c0-4 2.8-6.4 6.2-6.4s6.2 2.4 6.2 6.4zM10.6 20c.2-3.9 2.7-6.4 5.9-6.4 3.4 0 5.7 2.4 5.7 6.4z\" fill=\"{c}\"/>","bag":"<path d=\"M5 9h14l-1.2 11.5H6.2z\" fill=\"{c}\"/><path d=\"M8.5 9V7a3.5 3.5 0 0 1 7 0v2\" stroke=\"{c}\" stroke-width=\"2\" fill=\"none\"/>","book":"<path d=\"M4 4.5h6.5c1 0 1.5.6 1.5 1.5v14c0-.9-.6-1.5-1.5-1.5H4zM20 4.5h-6.5c-1 0-1.5.6-1.5 1.5v14c0-.9.6-1.5 1.5-1.5H20z\" fill=\"{c}\"/>","mail":"<path d=\"M3 6h18v12.5H3z\" fill=\"{c}\"/><path d=\"M3.5 6.8 12 13l8.5-6.2\" stroke=\"#2a1b47\" stroke-width=\"1.6\" fill=\"none\"/>","gem":"<path d=\"M6.5 4h11L22 9.5 12 21 2 9.5z\" fill=\"{c}\"/><path d=\"M2.4 9.5h19.2M9 4.2 12 20.5 15 4.2M6.5 4.2 9 9.5 12 4.3 15 9.5l2.5-5.3\" stroke=\"rgba(255,255,255,.6)\" stroke-width=\"1\" fill=\"none\" stroke-linejoin=\"round\"/>","tree":"<circle cx=\"12\" cy=\"4.6\" r=\"2.6\" fill=\"{c}\"/><circle cx=\"5\" cy=\"13\" r=\"2.6\" fill=\"{c}\"/><circle cx=\"19\" cy=\"13\" r=\"2.6\" fill=\"{c}\"/><circle cx=\"12\" cy=\"19.6\" r=\"2.6\" fill=\"{c}\"/><path d=\"M12 4.6 5 13l7 6.6 7-6.6z\" stroke=\"{c}\" stroke-width=\"1.8\" fill=\"none\"/>","play":"<path d=\"M7.5 4.5v15l12-7.5z\" fill=\"{c}\"/>","star":"<path d=\"M12 2.5l2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17.4l-5.9 3.3 1.3-6.6L2.5 9.5l6.6-.8z\" fill=\"{c}\"/>","filter":"<path d=\"M3.5 5h17l-6.6 8v6l-3.8 1.6V13z\" fill=\"{c}\"/>","lock":"<path d=\"M6 10.5h12v10H6z\" fill=\"{c}\"/><path d=\"M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\"/>","summon":"<path d=\"M12 1.8l2.1 6.6 6.6 2.1-6.6 2.1-2.1 6.6-2.1-6.6-6.6-2.1 6.6-2.1z\" fill=\"{c}\"/><path d=\"M19 15.5l.9 2.6 2.6.9-2.6.9-.9 2.6-.9-2.6-2.6-.9 2.6-.9z\" fill=\"{c}\"/>","shop":"<path d=\"M3 9.5 5 4h14l2 5.5c0 1.4-1.2 2.5-2.7 2.5s-2.6-1.1-2.6-2.5c0 1.4-1.2 2.5-2.7 2.5S9.3 10.9 9.3 9.5C9.3 10.9 8.2 12 6.7 12S3 10.9 3 9.5z\" fill=\"{c}\"/><path d=\"M5 13v7.5h14V13\" stroke=\"{c}\" stroke-width=\"2\" fill=\"none\"/>","mission":"<path d=\"M5 3.5h14v17H5z\" fill=\"{c}\"/><path d=\"M8 8.5l1.6 1.6L12.5 7M8 14.5l1.6 1.6 2.9-3.1M14 9h2.6M14 15h2.6\" stroke=\"#2a1b47\" stroke-width=\"1.6\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","map":"<path d=\"M2.5 5.5 8.5 3l7 2.5 6-2.5v15.5l-6 2.5-7-2.5-6 2.5z\" fill=\"{c}\"/><path d=\"M8.5 3v15.5M15.5 5.5V21\" stroke=\"#2a1b47\" stroke-width=\"1.4\"/>","swap":"<path d=\"M4 8h13l-3.5-3.5M20 16H7l3.5 3.5\" stroke=\"{c}\" stroke-width=\"2.4\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>","calendar":"<path d=\"M3.5 6h17v14.5h-17z\" fill=\"{c}\"/><path d=\"M3.5 10.5h17\" stroke=\"#2a1b47\" stroke-width=\"1.6\"/><path d=\"M8 3.5v4M16 3.5v4\" stroke=\"{c}\" stroke-width=\"2.2\" stroke-linecap=\"round\"/>","trophy":"<path d=\"M7 3.5h10v6a5 5 0 0 1-10 0z\" fill=\"{c}\"/><path d=\"M7 5.5H3.5c0 3 1.5 5 3.8 5.3M17 5.5h3.5c0 3-1.5 5-3.8 5.3\" stroke=\"{c}\" stroke-width=\"1.8\" fill=\"none\"/><path d=\"M10.5 14h3v3.5h3.5v3h-10v-3h3.5z\" fill=\"{c}\"/>","fang":"<path d=\"M5 3.5c0 7 2.5 12.5 7 17 4.5-4.5 7-10 7-17-2.2 1.6-4.5 2.4-7 2.4S7.2 5.1 5 3.5z\" fill=\"{c}\"/>","clock2":"<circle cx=\"12\" cy=\"12.5\" r=\"8.5\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\"/><path d=\"M12 7.5v5l3.2 2\" stroke=\"{c}\" stroke-width=\"2.2\" fill=\"none\" stroke-linecap=\"round\"/>","chev2":"<path d=\"M5 5l7 7-7 7M12 5l7 7-7 7\" stroke=\"{c}\" stroke-width=\"2.8\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>"};
const ELG = {"ไฟ":"<path d=\"M7 1.5c2.6 2.6 3.8 4.8 3.8 6.7a3.8 3.8 0 0 1-7.6 0c0-1.3.6-2.5 1.6-3.4.2 1.2.8 1.9 1.4 2.1C5.8 5.3 6.2 3.4 7 1.5z\" fill=\"{c}\"/>","ลม":"<path d=\"M1.7 5.3h7a2.1 2.1 0 1 0-2.1-2.1M1.7 9h9.2a2.1 2.1 0 1 1-2.1 2.1\" stroke=\"{c}\" stroke-width=\"1.7\" fill=\"none\" stroke-linecap=\"round\"/>","พิษ":"<path d=\"M2 8.5a3 3 0 1 0 6 0a3 3 0 1 0-6 0M7.3 5a2.2 2.2 0 1 0 4.4 0a2.2 2.2 0 1 0-4.4 0\" fill=\"{c}\"/>","ดิน":"<path d=\"M1.4 12 5.5 4.2l2.7 4.3 1.7-2.4L12.6 12z\" fill=\"{c}\"/>","น้ำแข็ง":"<path d=\"M7 1.5v11M2.2 4.2l9.6 5.6M2.2 9.8l9.6-5.6\" stroke=\"{c}\" stroke-width=\"1.5\" fill=\"none\" stroke-linecap=\"round\"/>","น้ำ":"<path d=\"M7 1.7c2.8 3.6 4.2 5.7 4.2 7.4a4.2 4.2 0 0 1-8.4 0c0-1.7 1.4-3.8 4.2-7.4z\" fill=\"{c}\"/>","แสง":"<path d=\"M4.4 7a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0-5.2 0M7 1v2M7 11v2M1 7h2M11 7h2M2.8 2.8l1.4 1.4M9.8 9.8l1.4 1.4M2.8 11.2l1.4-1.4M9.8 4.2l1.4-1.4\" stroke=\"{c}\" stroke-width=\"1.3\" fill=\"none\" stroke-linecap=\"round\"/>","สายฟ้า":"<path d=\"M8 1 3 8h3.5L5.5 13 11 5.5H7.5z\" fill=\"{c}\"/>","มืด":"<path d=\"M9.5 1.8a5.2 5.2 0 1 0 2.7 8.9A4.4 4.4 0 0 1 9.5 1.8z\" fill=\"{c}\"/>"};
const gl = (k, s, c = '#fff', st = '') => `<svg class="gl" width="${s}" height="${s}" viewBox="0 0 24 24" aria-hidden="true"${st ? ` style="${st}"` : ''}>${(GLY[k] || '').replace(/\{c\}/g, c)}</svg>`;
// painted UI art (owner's 15 pictures 2026-12-20, cut by tools/cut_ui_sheets.py into assets/ui/<folder>/<name>.webp)
const art = (f, n, sz, cls = '') => `<img class="ua${cls ? ' ' + cls : ''}" src="assets/ui/${f}/${n}.webp" width="${sz}" height="${sz}" alt="" decoding="async" draggable="false">`;
const ELID = { 'ไฟ': 'fire', 'ลม': 'wind', 'พิษ': 'poison', 'ดิน': 'earth', 'สายฟ้า': 'thunder', 'น้ำแข็ง': 'ice', 'น้ำ': 'water', 'แสง': 'light', 'มืด': 'dark' };
const LID = { 'แผล': 'wound', 'ส่งไม้': 'relay', 'ทุบเกราะ': 'break', 'มงกุฎ': 'crown', 'รับแทน': 'guard', 'ขบวนการ': 'squad' };
const ROLEID = { 'ตัวหลัก': 'carry', 'ซับ DPS': 'sub', 'ซัพพอร์ต': 'support', 'ฮีลเลอร์': 'healer', 'แท็งก์': 'tank' };
const MATP = { dust: 'gemdust', exp1: 'exp_s', exp2: 'exp_m', exp3: 'exp_l', stone: 'breakstone' };
const eld = (el, s = 16) => ELID[el] ? art('el', ELID[el], s, 'eld eli') : '';
const lineIco = (l, s) => LID[l] ? art('line', LID[l], s) : gl('star', s, LC[LK[l]] || '#fff');
const CRYS = s => art('cur', 'crystal', s);
const TICK = s => art('cur', 'ticket', s);
const COIN = s => art('cur', 'coin', s);
// hero picture sizes (px) and face spots (x, y, head height as parts of the picture; same numbers as the battle's FACEP)
const HSIZE = {"red":[318,560],"blue":[368,560],"green":[268,560],"yellow":[353,560],"owl_witch":[303,311],"bat":[261,560],"spider":[435,560],"scorpion":[397,520],"hyena":[405,560],"dragonfly_fairy":[472,520],"shark":[460,520],"owl_sage":[248,520],"peacock":[378,520],"octopus_captain":[404,520],"swan":[521,520],"bear_bass":[467,520],"crane_samurai":[302,520],"drill_ram":[328,520],"stag_beetle":[513,520],"rhino":[435,520],"giraffe":[425,520],"tiger":[465,520],"crow_tengu":[282,560],"kitsune":[467,560],"wolf":[554,560],"lace_lady":[372,520],"lion":[416,520],"phoenix":[412,520],"ox_samurai":[373,560],"white_tiger":[360,448],"armadillo":[387,520],"bull":[486,520],"jellyfish":[355,560],"pearl":[494,520],"betta":[457,520]};
const FACEP = { owl_witch: [.58, .44, .30], white_tiger: [.55, .27, .30], lion: [.52, .25, .31], scorpion: [.57, .29, .30], bat: [.6, .31, .3], dragonfly_fairy: [.58, .17, .24],
  hyena: [.6, .24, .3], red: [.5, .3, .3], blue: [.58, .38, .34], green: [.6, .31, .27], yellow: [.62, .33, .34], spider: [.55, .32, .3], wolf: [.49, .27, .3], jellyfish: [.6, .33, .38], kitsune: [.59, .3, .3], crow_tengu: [.64, .34, .32], ox_samurai: [.47, .28, .3] };
function faceBg(id, W, H = W) {
  const [w, h] = HSIZE[id] || [400, 520], [fx, fy, hs] = FACEP[id] || [.5, .24, .3], Hr = 1.05 * Math.min(W, H) / hs, Wr = Hr * w / h;
  return `background-image:url(${heroSrc(id)});background-repeat:no-repeat;background-size:${Wr.toFixed(1)}px ${Hr.toFixed(1)}px;background-position:${(W / 2 - fx * Wr).toFixed(1)}px ${(H / 2 - fy * Hr).toFixed(1)}px`;
}
function magicSVG(c = '#ffe8ff') {
  let t = ''; for (let a = 0; a < 36; a++) { const q = a * Math.PI / 18; t += `M${(100 + 82.6 * Math.cos(q)).toFixed(1)} ${(100 + 82.6 * Math.sin(q)).toFixed(1)}L${(100 + 91.2 * Math.cos(q)).toFixed(1)} ${(100 + 91.2 * Math.sin(q)).toFixed(1)}`; }
  return `<svg viewBox="0 0 200 200" aria-hidden="true"><g stroke="${c}" fill="none"><circle cx="100" cy="100" r="96" stroke-width="1.6"/><circle cx="100" cy="100" r="77" stroke-width="1" stroke-dasharray="4 6"/><circle cx="100" cy="100" r="43" stroke-width="1.2"/><path d="${t}" stroke-width="1.2"/><path d="M100 23.2 166.2 138.4H33.8zM100 176.8 166.2 61.6H33.8z" stroke-width="1"/></g></svg>`;
}
const mcirc = (x, y, size, op = .22, c) => `<div class="mc" style="left:${x};top:${y};width:${size};opacity:${op}">${magicSVG(c)}</div>`;
const sparks = (pts, c = '#fff') => pts.map(([x, y, s, o, d]) => `<span class="spk" style="left:${x};top:${y};opacity:${o};animation-delay:${d || 0}s">${gl('summon', s, c)}</span>`).join('');
const HELP = {
  home: ['แตะฮีโร่ที่ยืนในสวนเพื่อดูข้อมูลฮีโร่', 'ป้ายในสวน: ร้านค้า · ภารกิจ · ซัมมอน', 'ปุ่มเพชรซ้ายล่าง: ฮีโร่ · จัดทีม · กระเป๋า · คู่มือ', 'ปุ่มทองขวาล่าง: ออกรบ'],
  hero: ['แตะเลเวลใต้ชื่อ: ใช้หนังสือ EXP อัปเลเวล ถึงเพดานแล้วทะลวงขั้นด้วยหินทะลวง · ชนะด่านได้ EXP ทุกตัวในทีม', 'แตะไอคอนท่าเพื่อดูชื่อท่า ค่าพลังงาน และดูท่า', 'แท็บ เจม: แตะช่องเพื่อใส่เจม · แท็บ ผัง: ลงแต้มผังพรสวรรค์', 'แถบล่าง: แตะเพื่อเปลี่ยนฮีโร่ · ปุ่มกรวย: เลือกสาย', 'ปุ่มซ้าย: ดูท่า · ใส่หรือเอาออกจากทีม · สลับชุดบิลด์ 1–3'],
  team: ['แตะฮีโร่หรือช่องว่างเพื่อเลือกช่อง แล้วกด เปลี่ยนฮีโร่', 'แตะดาวเพื่อเลือกตัวหลัก (★ ทอง)', 'ซ้ายไปขวา = ลำดับยืนในฉากต่อสู้', 'ปุ่มทองขวาล่าง: เริ่มสู้ด่านที่เลือกไว้'],
  stages: ['ปุ่มหนังสือในแผ่นโซน = ดูเนื้อเรื่องของโซนนั้น (ตอนจบดูได้หลังชนะ)', 'แตะโซนบนแผนที่เพื่อดูศัตรูและเริ่มสู้', 'โซนสีเทามีกุญแจ = ยังไม่เปิด แตะเพื่อดูเหตุผล', 'ขวา: ด่านประจำวัน · ด่านท้าทายรายสัปดาห์'],
  summon: ['ซัมมอนยังเป็นตัวอย่าง อัตราและราคายังไม่ได้ตัดสิน', 'x1 ใช้ตั๋ว 1 ใบหรือคริสตัล 160 · x10 ใช้ตั๋ว 10 ใบหรือคริสตัล 1,600', 'ครบ 90 ครั้งได้ตัวเพิ่มเรทแน่นอน'],
  bag: ['แท็บซ้าย: เจม · ไอเทมยูนีค · วัตถุดิบ', 'แตะของเพื่อดูรายละเอียดทางขวา', 'ปุ่มทอง: ไปใส่ให้ฮีโร่']
};
function modal(h) { $('#hlpB').innerHTML = h; $('#hlp').hidden = false; }
function showHelp(k) { modal(`<h3>วิธีใช้หน้านี้</h3><ul>${(HELP[k] || []).map(x => `<li>${esc(x)}</li>`).join('')}</ul><button class="gbtn" data-act="hlpClose">เข้าใจแล้ว</button>`); }
const shadeHex = (hex, k) => { const n = parseInt(hex.slice(1), 16), f = x => Math.round(Math.max(0, Math.min(255, x * k))); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };
const curPills = (items = ['coin', 'crystal']) => `<div class="cps">${items.map(k => `<button class="cp" data-go="shop" aria-label="${k === 'coin' ? 'เหรียญ' : k === 'crystal' ? 'คริสตัล' : 'ตั๋วซัมมอน'} · เติมที่ร้านค้า">${k === 'coin' ? COIN(22) : k === 'crystal' ? CRYS(22) : TICK(22)}<b>${fmt(k === 'ticket' ? S.player.ticket : S.player[k])}</b><span class="pl">+</span></button>`).join('')}</div>`;
const heroSrc = id => id === 'owl_witch' ? 'assets/owl_witch.webp' : ['red', 'blue', 'green', 'yellow', 'pink'].includes(id) ? `assets/${id}.webp` : `assets/heroes/${id}.webp`;

let D, FX = {}, ORDER = [], REGNAME = {}, S, ui = { heroLine: 'ทั้งหมด', heroTab: 'over', bagTab: 'gem', misTab: 'day', stTab: 'story', zone: '1-1', teamLine: 'ทั้งหมด' }, view = { name: 'home', arg: null }, post = null;

// ---------- state ----------
const defaults = () => ({ v: 1, player: { name: 'ผู้พิทักษ์ป่า', lv: 12, coin: 24800, crystal: 3200, ticket: 5 }, team: null, builds: {},
  stats: { gemPut: 0, treePts: 0, pulls: 0 }, claimed: {}, mailRead: {}, mailGot: {}, pity: 0, mat: { dust: 1240, exp1: 40, exp2: 12, exp3: 3, stone: 15 } });
function bsave() { try { const d = JSON.parse(localStorage.getItem(BKEY) || 'null'); return d && d.v === 1 ? d : null; } catch (e) { return null; } }
function bwrite(d) { try { localStorage.setItem(BKEY, JSON.stringify(d)); } catch (e) {} }
const emptySet = () => ({ gems: { basic: [null], skill: [null, null], ult: [null] }, unique: null, tree: [] });
function recSet(hid) {
  const r = D.builds[hid] || { gems: {} }, gems = {};
  for (const s of BC.SLOTS) { const a = (r.gems[s] || []).slice(0, D.sockets[s]); while (a.length < D.sockets[s]) a.push(null); gems[s] = a; }
  return { gems, unique: r.unique || null, tree: [...((r.tree || {}).nodes || [])] };
}
function cleanSet(hid, x) {
  const e = emptySet(); if (!x || !x.gems) return e;
  for (const s of BC.SLOTS) { const a = (x.gems[s] || []).slice(0, D.sockets[s]).map(n => BC.G[n] ? n : null); while (a.length < D.sockets[s]) a.push(null); e.gems[s] = a; }
  e.unique = BC.U[x.unique] ? x.unique : null;
  const ids = [...new Set((x.tree || []).filter(i => BC.N[i] && BC.N[i].kind !== 'start'))];
  e.tree = BC.refund(BC.H[hid], ids, '').slice(0, BC.POINTS);
  return e;
}
function sanitize(s) {
  const d = defaults(); s = s && s.v === 1 ? s : {};
  const o = Object.assign(d, s);
  o.player = Object.assign(defaults().player, s.player || {}); o.stats = Object.assign(defaults().stats, s.stats || {}); o.mat = Object.assign(defaults().mat, s.mat || {});
  for (const k of ['claimed', 'mailRead', 'mailGot']) o[k] = s[k] && typeof s[k] === 'object' ? s[k] : {};
  const bt = bsave(), t = Array.isArray(s.team) ? s.team : bt && bt.opt && Array.isArray(bt.opt.team) ? bt.opt.team : ['owl_witch', 'white_tiger'];
  o.team = t.filter((id, i, a) => BC.H[id] && a.indexOf(id) === i).slice(0, 4);
  const B = {};
  for (const [hid, b] of Object.entries(s.builds || {})) {
    if (!BC.H[hid] || !b || !Array.isArray(b.sets)) continue;
    const sets = b.sets.slice(0, 3).map(x => cleanSet(hid, x)); while (sets.length < 3) sets.push(emptySet());
    B[hid] = { cur: Math.min(2, Math.max(0, b.cur | 0)), sets };
  }
  o.builds = B; o.pity = o.pity | 0; o.main = typeof s.main === 'string' && BC.H[s.main] ? s.main : (bt && bt.opt && BC.H[bt.opt.main] ? bt.opt.main : null);
  return o;
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
const bk = hid => S.builds[hid] || (S.builds[hid] = { cur: 0, sets: [recSet(hid), emptySet(), emptySet()] });
const cur = hid => bk(hid).sets[bk(hid).cur];
// ★ main hero (KITS_TH: the crown starts on this hero; shards, grudge and signals go to it). Default: the first team member
const mainOf = () => (S.main && S.team.includes(S.main)) ? S.main : S.team[0] || null;
// ---------- hero levels (js/level.js, owner 2026-12-20 "ระบบเลเวลฮีโร่"): EXP books, ascension at the level cap ----------
// The build set is the plan; the level decides how much of it works (lvSet = what the battle uses): tree points = level / 2,
// keystones at ascension 2 / 4, gem sockets at ascension 1 (basic) / 2 (second skill) / 3 (ult).
const lvSet = id => LV.active(BC.H[id], cur(id));
const lvCosts = id => { const a = lvSet(id); return BC.validate(BC.H[id], a, a.tree, (D.builds[id] || {}).skill_rare).c; };
const lvLim = h => { const r = LV.get(h.id), pts = LV.pts(h.id), plan = cur(h.id).tree.length;
  return { pts, keys: LV.keys(h.id), why: `เลเวล ${r.lv} ได้ ${pts} แต้ม (ทุก 2 เลเวลได้ 1 แต้ม)${plan > pts ? ' · ทางที่วางไว้ใช้แต้มครบแล้ว กดล้างแต้มเพื่อเลือกเอง' : ''}` }; };
const lvPct = r => r.max || r.lv >= LV.cap(r.asc) ? 100 : Math.min(100, Math.round(r.exp / Math.max(1, LV.need(r.lv)) * 100));
function lvSheet(id) {
  const h = BC.H[id], r = LV.get(id), cap = LV.cap(r.asc), atCap = r.lv >= cap, next = r.asc < 6 ? LV.ASC[r.asc + 1] : null;
  const books = ['exp1', 'exp2', 'exp3'].map(k => `<button class="lvbk" data-act="lvBook" data-v="${id}|${k}"${!(S.mat[k] > 0) || atCap || r.max ? ' disabled' : ''} aria-label="ใช้${MAT[k][0]}">${art('cur', MATP[k], 34)}<b>+${fmt(LV.BOOK[k])}</b><small>มี ${fmt(S.mat[k] | 0)}</small></button>`).join('');
  const nu = LV.UNLOCK.find(([a]) => a > r.asc);
  let low = '';
  if (r.max) low = `<p class="hint">โหมดทดสอบ: ทุกตัวเลเวล 80 ทะลวงขั้น 6 · ปิดได้ที่ตั้งค่า</p>`;
  else if (atCap && next) low = `<div class="lvasc"><p>ถึงเพดาน Lv ${cap} · ทะลวงขั้น ${r.asc + 1} แล้วเพดานเป็น Lv ${LV.cap(r.asc + 1)}${nu ? ' · ปลด' + esc(nu[1]) : ''}</p>
    <div class="row"><span class="cost${(S.mat.stone | 0) < next.stone ? ' no' : ''}">${art('cur', 'breakstone', 24)}${S.mat.stone | 0}/${next.stone}</span><span class="cost${S.player.coin < next.coin ? ' no' : ''}">${art('cur', 'coin', 24)}${fmt(next.coin)}</span><button class="gbtn" data-act="lvAsc" data-v="${id}">ทะลวงขั้น ${r.asc + 1}</button></div></div>`;
  else if (atCap) low = '<p class="hint">เลเวลสูงสุดแล้ว</p>';
  else if (nu) low = `<p class="hint">ทะลวงขั้น ${nu[0]} (ที่ Lv ${LV.cap(nu[0] - 1)}): ${esc(nu[1])}</p>`;
  return `<div class="lvs"><div class="hd"><span class="f" style="${faceBg(id, 50)}"></span><div><h3>${esc(h.name)}</h3><p>Lv <b>${r.lv}</b>/${cap} · ทะลวงขั้น ${r.asc} · ATK/HP ×${LV.mul(id).toFixed(2)} · แต้มผัง ${LV.pts(id)}</p></div><button class="dia" data-act="hlpClose" aria-label="ปิด">${icon('x')}</button></div>
  <div class="xpb2"><i style="width:${lvPct(r)}%"></i><span>${r.lv >= LV.TOP ? 'MAX' : atCap ? 'เต็มเพดาน · ทะลวงขั้นเพื่อไปต่อ' : `EXP ${fmt(r.exp)}/${fmt(LV.need(r.lv))}`}</span></div>
  <div class="lvbks">${books}<button class="wpill" data-act="lvFill" data-v="${id}"${atCap || r.max ? ' disabled' : ''}>ใช้จนเต็มเพดาน</button></div>${low}
  ${atCap && next && !r.max ? '' : '<p class="lvul">ปลดตามทะลวงขั้น · 1 ช่องเจมตีธรรมดา · 2 ช่องเจมสกิลช่องที่ 2 และจุดหลักอันแรก · 3 ช่องเจมอัลติ · 4 จุดหลักอันที่ 2 · ชนะด่านได้ EXP ทุกตัวในทีม</p>'}</div>`;
}
const lvShow = id => { ui.lvId = id; render(true); modal(lvSheet(id)); };
const zrec = id => ((bsave() || {}).rec || {}).z && bsave().rec.z[id] || {};
const zoneOpen = q => { const i = ZONES.indexOf(q); return i <= 0 || (zrec(ZONES[i - 1].id).win | 0) > 0 || (ZONES[i - 1].id === '1-1' && ((bsave() || {}).rec || {}).win > 0); };
const winCount = () => { const b = bsave(), r = b && b.rec; if (!r) return 0; const z = r.z ? Object.values(r.z).reduce((a, x) => a + (x.win | 0), 0) : 0; return Math.max(z, (r.win | 0) + (r.boss | 0)); };
const bossCount = () => { const b = bsave(); return b && b.rec ? b.rec.boss | 0 : 0; };
const fullBuilds = () => Object.values(S.builds).filter(b => b.sets.some(x => BC.SLOTS.every(s => x.gems[s].every(Boolean)))).length;
function pay(p) { for (const [k, v] of Object.entries(p)) if ((k === 'ticket' ? S.player.ticket : S.player[k]) < v) return false; for (const [k, v] of Object.entries(p)) S.player[k] -= v; return true; }
function give(g) { for (const [k, v] of Object.entries(g)) { if (k in S.player) S.player[k] += v; else S.mat[k] = (S.mat[k] || 0) + v; } }
const rewardTxt = r => Object.entries(r).map(([k, v]) => (k === 'coin' ? 'เหรียญ ' : k === 'crystal' ? 'คริสตัล ' : k === 'ticket' ? 'ตั๋ว ' : (MAT[k] || [k])[0] + ' ') + fmt(v)).join(' · ');

// ---------- small pieces ----------
function toast(t, ms = 1800) { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(() => e.classList.remove('on'), ms); }
const curChips = () => `<div class="cur"><span>${icon('coin', 'ico c1')}${fmt(S.player.coin)}</span><span>${icon('gem', 'ico c2')}${fmt(S.player.crystal)}</span></div>`;
function topbar(title, parent, extra = '', showCur = true, sub = '', help = '', cur = ['coin', 'crystal']) {
  return `<header class="skh"><button class="dia" data-go="${parent[0]}"${parent[1] ? ` data-arg="${parent[1]}"` : ''} aria-label="กลับ">${gl('back', 22)}</button><b class="ttl">${esc(title)}</b>${sub ? `<span class="sub">${sub}</span>` : ''}${help ? `<button class="help" data-act="help" data-v="${help}"><i>?</i>ช่วย</button>` : ''}<span class="gap"></span>${extra}${showCur ? curPills(cur) : ''}<button class="dia" data-go="home" aria-label="หน้าหลัก">${gl('home', 22)}</button></header>`;
}
function gemDefs() {
  const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16), f = x => Math.round(Math.max(0, Math.min(255, x * k))); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };
  $('#gdefs').innerHTML = Object.entries(LC).map(([k, c]) => `<linearGradient id="g-${k}" x1="0" y1="0" x2="1" y2="1">${k === 'sqd'
    ? ['#ff4d5e', '#4da3ff', '#ffd84d', '#6be07a', '#ff7ad1'].map((x, i) => `<stop offset="${i * 25}%" stop-color="${x}"/>`).join('')
    : `<stop offset="0" stop-color="${shade(c, 1.25)}"/><stop offset=".55" stop-color="${c}"/><stop offset="1" stop-color="${shade(c, .55)}"/>`}</linearGradient>`).join('');
}
// painted icons (owner's sheets 2026-12-20, cut by tools/cut_icon_sheets.py): NN = order in data/build_th.json, from 1
const ICO = {};
const icoN = (list, key, name) => { if (!ICO[key]) ICO[key] = Object.fromEntries(list.map((x, i) => [x.name, String(i + 1).padStart(2, '0')])); return ICO[key][name]; };
function itemIcon(u, size) {
  const n = u && icoN(D.uniques, 'u', u.name);
  return n ? `<img class="gi pi" src="assets/icons/items/${n}.webp" width="${size}" height="${size}" alt="" decoding="async">` : gl('trophy', size, '#ffd27a');
}
function gemIcon(g, size) {
  const n = g && g.name && icoN(D.gems, 'g', g.name);
  if (n) return `<img class="gi pi" src="assets/icons/gems/${n}.webp" width="${size}" height="${size}" alt="" decoding="async" style="--lc:${LC[LK[g.line]] || '#e8c27a'}">`;
  const k = LK[g.line] || 'gen', shape = g.kind === 'reshape' ? '<path d="M12 2.4 20.4 7.2v9.6L12 21.6 3.6 16.8V7.2z"/>' : g.kind === 'cond' ? '<path d="M12 2 21.6 12 12 22 2.4 12z"/>' : '<circle cx="12" cy="12" r="9"/>';
  return `<svg class="gi" viewBox="0 0 24 24" width="${size}" height="${size}" aria-hidden="true"><g fill="url(#g-${k})" stroke="#ffffffb0" stroke-width="1">${shape}</g><path d="M7.6 9.2c1.1-1.7 3-2.6 4.9-2.3" stroke="#fff" stroke-width="1.7" fill="none" stroke-linecap="round" opacity=".8"/></svg>`;
}
const headParts = g => { const p = g.head.split(' · '); return { cost: p[1] || '', fit: p.slice(2).filter(x => !x.startsWith('★')).join(' · '), star: (p.find(x => x.startsWith('★')) || '').replace(/^★\s*/, '') }; };
const starOn = (g, h) => !!headParts(g).star && h.lines.includes(g.line);
const fxOf = (hid, slot) => (FX[hid] && FX[hid].effects.find(m => m.slot === slot)) || null;
function seeBtn(hid, slot) {
  if (!fxOf(hid, slot)) return '';
  return EXT ? `<a class="stk dark see" href="${PAGES}effects/${hid}/${slot}.html" target="_blank" rel="noopener">${icon('play')}ดูท่า</a>` : `<button class="stk dark see" data-act="fx" data-v="${hid}|${slot}">${icon('play')}ดูท่า</button>`;
}
const issues = v => { const sock = Object.values(v.sock), all = [...sock, ...v.list]; return all.length ? all.map(x => `<p class="bad">✗ ${esc(x)}</p>`).join('') : '<p class="ok">✓ ใส่ได้ตามกติกาทุกช่อง</p>'; };

// ---------- router ----------
const ROUTES = { home: vHome, heroes: vHeroes, hero: vHero, tree: vTree, team: vTeam, stages: vStages, summon: vSummon, bag: vBag, missions: vMissions, shop: vShop, mail: vMail, options: vOptions, guide: vGuide };
function parse() {
  const m = decodeURIComponent(location.hash.slice(1)).match(/^([a-z]+)(?:-(.+))?$/);
  let name = m && ROUTES[m[1]] ? m[1] : 'home', arg = m && m[2] ? fromH(m[2]) : null;
  if ((name === 'hero' || name === 'tree') && !BC.H[arg]) name = 'heroes';
  return { name, arg };
}
function go(name, arg) { const h = '#' + name + (arg ? '-' + toH(arg) : ''); if (location.hash === h) render(); else location.hash = h; }
function render(keep) {
  const nv = parse(), same = nv.name === view.name && nv.arg === view.arg, ks = {};
  if (same || keep) document.querySelectorAll('[data-ks]').forEach(e => (ks[e.dataset.ks] = e.scrollTop));
  view = nv; post = null; closeDw(); if (!same) $('#hlp').hidden = true; $('#app').innerHTML = ROUTES[view.name](view.arg);
  document.querySelectorAll('[data-ks]').forEach(e => { if (ks[e.dataset.ks]) e.scrollTop = ks[e.dataset.ks]; });
  if (post) post(); save();
}

// ---------- lobby: the iso garden built from the battle stage's own pieces (assets/maps/garden_iso), the team stands in it ----------
// piece: name, x, y, height (picture px of base.webp 1672×941), sway degrees, pivot (% of the piece), half-swing seconds, front of heroes
const GW = 1672, GH = 941;
const GPIECE = [['back', 260, -95, 370, .2, '52.7% 98.6%', 6, 0], ['corner_tl', -60, -80, 520, .7, '23.4% 96.2%', 5, 0],
  ['corner_bl', -70, 500, 470, 1.1, '14.3% 93.8%', 4.2, 1], ['front', 500, 726, 250, 1.4, '49.7% 86%', 3.6, 1], ['corner_br', 1202, 541, 420, .7, '94.9% 95.2%', 5.4, 1]];
const GPW = { back: 2000 / 629, corner_tl: 900 / 911, corner_bl: 900 / 865, front: 1100 / 414, corner_br: 900 / 763 };
const LSPOT = [[825, 622], [560, 548], [1075, 548], [1300, 458]]; // feet points: main hero front centre, then the rest
// buildings on the garden (b1): [go, label, picture, feet x, feet y, height] in world px; depth = feet y like the heroes
const PLACES = [['shop', 'ร้านค้า', 'shop', 330, 462, 250], ['missions', 'ภารกิจ', 'missions', 885, 290, 228], ['summon', 'ซัมมอน', 'summon', 1195, 305, 246], ['stages', 'ออกผจญภัย', 'gate', 1458, 445, 212]];
const BLDW = { shop: 463 / 480, missions: 422 / 480, summon: 464 / 480, gate: 480 / 458 };
const pc = (v, of) => (v / of * 100).toFixed(2) + '%';
function fitWorld() {
  const el = $('#world'); if (!el) return;
  const W = innerWidth, H = innerHeight, s = Math.max(W / GW, H / GH), ww = GW * s, wh = GH * s;
  Object.assign(el.style, { width: ww + 'px', height: wh + 'px', left: (W - ww) / 2 + 'px', top: (H - wh) * .25 + 'px' });
}
addEventListener('resize', () => { if (view.name === 'home') fitWorld(); });
function vHome() {
  const lead = mainOf() || 'owl_witch', bt = !EXT && bsave(), resume = bt && bt.bt;
  const claim = MIS.day.concat(MIS.week).some(m => !S.claimed[m.id] && m.prog() >= m.goal), mail = MAIL.some(m => !S.mailRead[m.id]);
  const piece = ([n, x, y, h, a, pv, sp], i) => `<img class="sway" src="assets/maps/garden_iso/${n}.webp" alt="" style="left:${pc(x, GW)};top:${pc(y, GH)};height:${pc(h, GH)};width:${pc(h * GPW[n], GW)};transform-origin:${pv};--a:${a}deg;--sp:${sp}s;--dl:${-i * 1.3}s">`;
  const team = [lead, ...S.team.filter(id => id !== lead)].slice(0, 4);
  const heroes = team.map((id, i) => {
    const [x, y] = LSPOT[i], k = (.72 + .28 * (y - 400) / 215) * (id === 'owl_witch' ? .8 : 1), hh = 300 * k, [w, h] = HSIZE[id] || [400, 520], ww = hh * w / h;
    return `<span class="lsh" style="left:${pc(x, GW)};top:${pc(y, GH)};width:${pc(ww * .85, GW)};height:${pc(hh * .1, GH)}"></span>
      <button class="lh" data-go="hero" data-arg="${id}" aria-label="${esc(BC.H[id].name)}" style="left:${pc(x, GW)};top:${pc(y, GH)};width:${pc(ww, GW)};height:${pc(hh, GH)};--dl:${-i * .8}s;z-index:${y}"><img src="${heroSrc(id)}" alt=""></button>`;
  }).join('');
  const motes = [[560, 640, 7, 0, 14], [760, 520, 8, 2.5, -10], [980, 600, 6.5, 1.2, 18], [1240, 470, 9, 4, -16], [420, 470, 7.5, 3.1, 12], [1120, 700, 8.5, 5.2, -8]]
    .map(([x, y, d, dl, dx]) => `<i class="mote" style="left:${pc(x, GW)};top:${pc(y, GH)};--d:${d}s;--dl:${dl}s;--dx:${dx}px"></i>`).join('');
  const places = PLACES.map(([g, t, i, x, y, h]) => `<button class="bld" data-go="${g}" aria-label="${t}" style="left:${pc(x, GW)};top:${pc(y, GH)};width:${pc(h * BLDW[i], GW)};height:${pc(h, GH)};z-index:${Math.round(y)}"><img src="assets/ui/lobby/${i}.webp" alt=""><b>${t}${g === 'missions' && claim ? '<i class="rdot" style="right:-6px;top:-6px"></i>' : ''}</b></button>`).join('');
  const m = MIS.day.find(q => !S.claimed[q.id]), z = ZONES.find(q => q.id === ui.zone) || ZONES[0];
  const goal = m ? `<button class="goal" data-go="missions">${art('menu', 'missions', 24)}<em>วันนี้</em><span class="t">${esc(m.t)}</span><b>${Math.min(m.prog(), m.goal)}/${m.goal}</b><span class="gt">${gl('chev2', 13)}</span>${m.prog() >= m.goal ? '<i class="rdot"></i>' : ''}</button>`
    : `<button class="goal" data-go="missions">${art('menu', 'missions', 24)}<span class="t">ภารกิจวันนี้รับครบแล้ว</span><span class="gt">${gl('chev2', 13)}</span></button>`;
  post = fitWorld;
  return `<section class="sk lob">
  <div class="world" id="world"><img class="base" src="assets/maps/garden_iso/base.webp" alt="">${GPIECE.filter(p => !p[7]).map(piece).join('')}${heroes}${places}${GPIECE.filter(p => p[7]).map(piece).join('')}${motes}</div>
  <button class="me" data-go="options" aria-label="ผู้เล่น ${esc(S.player.name)} เลเวล ${S.player.lv}"><span class="av" style="${faceBg(lead, 46)}"><span class="lv">${S.player.lv}</span></span><span class="nm">${esc(S.player.name)}</span></button>
  <div class="tr">${curPills()}</div>
  <div class="rcol"><button class="rb" data-go="mail" aria-label="จดหมาย">${art('menu', 'mail', 32)}${mail ? '<i class="rdot"></i>' : ''}<span class="lb">จดหมาย</span></button><button class="rb" data-go="options" aria-label="ตั้งค่า">${art('menu', 'options', 32)}<span class="lb">ตั้งค่า</span></button></div>
  <nav class="dias" aria-label="เมนู">${[['heroes', 'heroes', 'ฮีโร่'], ['team', 'team', 'จัดทีม'], ['bag', 'bag', 'กระเป๋า'], ['guide', 'guide', 'คู่มือ']].map(([g, i, t]) => `<button class="dia big" data-go="${g}" aria-label="${t}">${art('menu', i, 40, 'dmi')}<span class="lb">${t}</span></button>`).join('')}</nav>
  ${resume ? `<a class="wpill resume" href="index.html">${gl('play', 16, '#2b2340')}สู้ต่อจากเซฟ</a>` : ''}
  ${goal}
  <button class="gbtn gogo" data-go="stages"><span>ออกรบ<small>${z.id} ${esc(z.name)}</small></span>${gl('chev2', 22, '#6b4300')}</button>
</section>`;
}

// ---------- heroes (board SK_Hero): left buttons · name plate · hero on a ring · numbers + tabs · every hero along the bottom ----------
const LGLY = { 'แผล': 'drop', 'ส่งไม้': 'slash3', 'ทุบเกราะ': 'claw', 'มงกุฎ': 'crown', 'รับแทน': 'shield', 'ขบวนการ': 'sword', 'ทั่วไป': 'star' };
const SKG = { owl_witch: ['snow', 'blizzard'], white_tiger: ['stance', 'claw'], scorpion: ['sting', 'king'], lion: ['crown', 'roar'] };
function mvGlyph(id, slot) {
  if (slot === 'basic') return 'sword'; if (slot === 'talent') return 'fang';
  if (SKG[id]) return slot === 'skill' ? SKG[id][0] : SKG[id][1];
  if (slot === 'ult') return 'roar';
  const mv = (BC.H[id].moves || {}).skill, t = mv ? mv.types.join(' ') : '';
  return /ฮีล/.test(t) ? 'leaf' : /โล่/.test(t) ? 'shield' : LGLY[BC.H[id].lines[0]] || 'star';
}
function mvBg(id, slot) {
  if (slot === 'basic') return 'linear-gradient(150deg,#8a97b2,#4a5570)'; if (slot === 'ult') return 'linear-gradient(150deg,#ffe9a8,#c98a12)'; if (slot === 'talent') return 'linear-gradient(150deg,#8fd6c8,#2a7a6a)';
  const c = EL[(FX[id] || {}).element] || LC[LK[BC.H[id].lines[0]]] || '#8a7cff'; return `linear-gradient(150deg,${c},${shadeHex(c, .45)})`;
}
const mvTile = (id, slot, s) => `<span class="mtile" style="--tb:${mvBg(id, slot)}">${gl(mvGlyph(id, slot), s, slot === 'ult' ? '#3b1f00' : '#fff')}</span>`;
const lineChips = (cur, act) => `<div class="chips scroll" role="group">${['ทั้งหมด', ...LINE_ORDER].map(l => `<button class="chip${cur === l ? ' on' : ''}" data-act="${act}" data-v="${l}" aria-pressed="${cur === l}">${l === 'ทั้งหมด' ? 'ทั้งหมด' : 'สาย' + l}</button>`).join('')}</div>`;
const hcard = (x, on, attrs) => { const h = BC.H[x];
  return `<button class="hcd${on ? ' on' : ''}" ${attrs} style="--lc:${LC[LK[h.lines[0]]]}" aria-label="${esc(h.name)}"><span class="f" style="${faceBg(x, 56, 44)}"></span>${eld((FX[x] || {}).element, 15)}${S.team.includes(x) ? '<i class="tmk" title="ในทีม"></i>' : ''}<i class="lvn">${LV.get(x).lv}</i><b>${esc(h.name)}</b></button>`; };
function heroStrip(curId) {
  const f = ui.heroLine, list = ORDER.filter(x => f === 'ทั้งหมด' || BC.H[x].lines.includes(f));
  return `<div class="hstrip"><button class="rb" data-act="heroFilter" aria-label="เลือกสาย">${gl('filter', 20)}<span class="lb">${f === 'ทั้งหมด' ? list.length : esc(f)}</span></button><div class="cards" data-ks="strip">${list.map(x => hcard(x, x === curId, `data-go="hero" data-arg="${x}"`)).join('')}</div></div>`;
}
function vHeroes() { return vHero(ui.lastHero && BC.H[ui.lastHero] ? ui.lastHero : mainOf() || ORDER[0]); }
function vHero(id) {
  ui.lastHero = id;
  const h = BC.H[id], el = (FX[id] || {}).element, b = bk(id), inT = S.team.includes(id), tab = ui.heroTab, isMain = mainOf() === id;
  const c = cur(id), v = BC.validate(h, c, c.tree, (D.builds[id] || {}).skill_rare), k = lvCosts(id), l0 = h.lines[0], lc = LC[LK[l0]] || '#b98aff';
  const act = lvSet(id), gems = BC.SLOTS.reduce((n, s) => n + BC.gemsOf(act, s).length, 0), so = LV.socks(id), lr = LV.get(id), lcap = LV.cap(lr.asc);
  const stats = [[eld(el, 22) || gl('star', 17), 'ธาตุ', esc(el || '—')], [lineIco(l0, 22), 'สาย', esc(h.lines.join(' + '))], [art('line', 'energy', 22), 'สกิลใช้พลังงาน', k.skill],
    [art('line', 'teampt', 22), 'อัลติใช้แต้มทีม', k.tp + (k.ue ? ` · พลังงาน ${k.ue}` : '')], [gl('gem', 17, '#c79cff'), 'เจม', `${gems}/${so.basic + so.skill + so.ult}${c.unique ? ' · ไอเทม 1' : ''}`]];
  const body = tab === 'gems' ? heroGems(id, v, k) : tab === 'tree' ? heroTree(id) : heroMoves(id);
  post = () => { const e = document.querySelector('.hstrip .hcd.on'); if (e) e.scrollIntoView({ block: 'nearest', inline: 'center' }); };
  return `<section class="sk pur hpg pic">
  ${sparks([['36%', '16%', 10, .6, .7], ['57%', '12%', 14, .5, 1.4], ['30%', '40%', 9, .4, 2]])}
  ${topbar('ฮีโร่', ['home'], '', true, '', 'hero')}
  <div class="hp-main">
    <div class="hp-l"><button class="rb" data-act="heroFx" data-v="${id}" aria-label="ดูท่า">${gl('play', 22)}<span class="lb">ดูท่า</span></button>
      <button class="rb${inT ? ' on' : ''}" data-act="teamToggle" data-v="${id}" aria-label="${inT ? 'เอาออกจากทีม' : 'ใส่ในทีม'}">${gl('team', 22, inT ? INK : '#fff')}<span class="lb">${inT ? 'ในทีม' : 'ใส่ทีม'}</span></button>
      <button class="rb" data-act="setNext" data-v="${id}" aria-label="สลับชุดบิลด์">${gl('gem', 22)}<span class="lb">ชุด ${b.cur + 1}/3</span></button></div>
    <div class="hp-id"><span class="lnp" style="--c1:${lc};--c2:${shadeHex(lc, .55)}">${eld(el, 16)}สาย${esc(l0)}${el ? ' · ' + esc(el) : ''}</span>
      <div class="npl"><i class="a"></i><b>${esc(h.name)}</b><i class="z"></i></div>
      <span class="role">${ROLEID[h.start] ? art('role', ROLEID[h.start], 22) : ''}${esc(h.role || '')}</span>${isMain ? '<span class="mainb">★ ตัวหลักของทีม</span>' : ''}
      <span class="stars">${gl('star', 16, '#ffd24a').repeat(6)}</span><button class="lvbtn" data-act="lvOpen" data-v="${id}" aria-label="อัปเลเวล"><span class="lvt">Lv. ${lr.lv}/${lcap}${lr.asc ? ` · ทะลวง ${lr.asc}` : ''}</span><span class="xpb"><i style="width:${lvPct(lr)}%"></i></span><span class="lvup">${LV.canAscend(id) ? 'ทะลวงขั้นได้' : lr.max ? 'ทดสอบ Lv 80' : 'อัปเลเวล'}</span></button></div>
    <div class="hp-fig"><span class="ring" style="--rc:#d9b8ff"></span><div class="fig"><img src="${heroSrc(id)}" alt="${esc(h.name)}"></div></div>
    <aside class="hp-r">${tab === 'over' ? `<div class="stats">${stats.map(([g, t, x]) => `<div>${g}<span>${t}</span><b>${x}</b></div>`).join('')}</div>` : ''}
      <div class="tabs3" role="tablist">${[['over', 'ท่า'], ['gems', 'เจม'], ['tree', 'ผัง']].map(([q, t]) => `<button role="tab" class="ctab${tab === q ? ' on' : ''}" aria-selected="${tab === q}" data-act="heroTab" data-v="${q}">${t}</button>`).join('')}</div>
      <div class="hd-body" data-ks="hero-${tab}">${body}</div></aside>
  </div>${heroStrip(id)}</section>`;
}
function moveCost(slot, k) {
  if (slot === 'basic') return k.gain === 20 ? 'ตีแล้วได้พลังงาน <b>+20</b>' : `ตีแล้วได้พลังงาน <s>+20</s><b>+${k.gain}</b>`;
  if (slot === 'skill') return k.skill === 30 ? 'ใช้พลังงาน <b>30</b>' : `ใช้พลังงาน <s>30</s><b>${k.skill}</b>`;
  if (slot === 'ult') return (k.tp === 3 ? 'ใช้แต้มทีม <b>3</b>' : `ใช้แต้มทีม <s>3</s><b>${k.tp}</b>`) + (k.ue ? ` · จ่ายพลังงาน <b>${k.ue}</b>` : '');
  return 'ทำงานเองตามเงื่อนไขในชุดสกิล';
}
function heroMoves(id) {
  return `<div class="mvrow">${['basic', 'skill', 'ult', 'talent'].map(s => { const m = fxOf(id, s);
    return `<button class="mvt${ui.heroMove === s ? ' on' : ''}" data-act="heroMove" data-v="${id}|${s}" aria-label="${BC.SLOT_TH[s]} ${esc(m ? m.name : '')}">${BC.SLOT_TH[s]}${mvTile(id, s, 32)}</button>`; }).join('')}</div>`;
}
function showMove(id, slot) {
  const h = BC.H[id], c = cur(id), k = BC.validate(h, c, c.tree, (D.builds[id] || {}).skill_rare).c, m = fxOf(id, slot), mv = (h.moves || {})[slot];
  const tags = mv ? [...mv.types, ...mv.targets.map(x => TG[x] || x), ...mv.flags] : [], gm = slot !== 'talent' ? (c.gems[slot] || []).filter(Boolean) : [];
  const see = !m ? '' : EXT ? `<a class="gbtn" href="${PAGES}effects/${id}/${slot}.html" target="_blank" rel="noopener">${gl('play', 18, '#3b2400')}ดูท่า</a>` : `<button class="gbtn" data-act="fxm" data-v="${id}|${slot}">${gl('play', 18, '#3b2400')}ดูท่า</button>`;
  modal(`<div class="mvp"><div class="hd">${mvTile(id, slot, 30)}<div><span class="k">${BC.SLOT_TH[slot]} · ${esc(h.name)}</span><h3>${esc(m ? m.name : BC.SLOT_TH[slot])}</h3></div></div>
    <p class="cost">${moveCost(slot, k)}</p>${tags.length ? `<div class="tags">${tags.map(x => `<span>${esc(x)}</span>`).join(' ')}</div>` : ''}
    ${slot !== 'talent' ? `<p class="cost">เจมในท่านี้: ${gm.length ? gm.map(esc).join(' · ') : 'ยังไม่ใส่'}</p>` : ''}<div class="row">${see}<button class="wpill" data-act="hlpClose">ปิด</button></div></div>`);
}
function heroGems(id, v, k) {
  const h = BC.H[id], c = cur(id), it = c.unique && BC.U[c.unique], errs = [], so = LV.socks(id), asc = LV.get(id).asc; k = k || v.c;
  const row = slot => `<div class="gsl"><span class="mtile mt2" title="${BC.SLOT_TH[slot]}">${art('role', slot === 'basic' ? 'basic' : slot === 'skill' ? 'skill' : 'ult', 40)}</span><div class="ss">${c.gems[slot].map((n, i) => {
      const bad = v.sock[slot + ':' + i]; if (bad && n) errs.push(`${n}: ${bad}`);
      const la = i >= so[slot] ? LV.sockAsc(slot, i) : 0;
      if (la && !n) return `<button class="sk2 e lk" data-act="whyToast" data-v="ช่องนี้เปิดเมื่อทะลวงขั้น ${la} (ตอนนี้ขั้น ${asc})">${gl('lock', 15, '#ffd27a')}ทะลวงขั้น ${la}</button>`;
      if (la) { const g = BC.G[n]; return `<button class="sk2 lk" data-act="gemPick" data-v="${id}|${slot}|${i}">${gemIcon(g, 32)}<span>${esc(n)}<i class="lkn">${gl('lock', 11, '#ffd27a')}ทะลวงขั้น ${la}</i></span></button>`; }
      if (!n) return `<button class="sk2 e" data-act="gemPick" data-v="${id}|${slot}|${i}" aria-label="ใส่เจม${BC.SLOT_TH[slot]} ช่อง ${i + 1}">＋ เจม</button>`;
      const g = BC.G[n]; return `<button class="sk2${bad ? ' bad' : ''}" data-act="gemPick" data-v="${id}|${slot}|${i}">${gemIcon(g, 32)}<span>${esc(n)}${starOn(g, h) ? '<i class="star">★</i>' : ''}</span></button>`; }).join('')}</div></div>`;
  const rows = BC.SLOTS.map(row).join(''), all = [...errs, ...v.list];
  return `<div class="gtop"><button class="wpill" data-act="gemRec" data-v="${id}">ชุดแนะนำ</button><button class="wpill" data-act="gemClear" data-v="${id}">ถอดหมด</button><span class="chkl ${all.length ? 'bad' : 'ok'}">${all.length ? '✗ ผิดกติกา ' + all.length + ' ข้อ' : '✓ ใส่ได้ตามกติกา'}</span></div>${rows}
  <div class="gsl"><span class="mtile" style="--tb:linear-gradient(150deg,#c9a7ff,#5a3a8a)">${gl('trophy', 22)}</span><div class="ss"><button class="sk2${it ? '' : ' e'}" data-act="itemPick" data-v="${id}">${it ? `${itemIcon(it, 32)}<span>${esc(it.name)}</span>` : '＋ ไอเทมยูนีค'}</button></div></div>
  <div class="enl"><span>สกิลใช้ <b>${k.skill}</b></span><span>ตีได้ <b>+${k.gain}</b></span><span>อัลติ <b>${k.tp}</b>${k.ue ? ` +พลังงาน ${k.ue}` : ''}</span><span>สกิลทุก <b>${k.basics + 1}</b> รอบ</span></div>
  ${all.length ? `<div class="errs">${all.map(x => `<p>✗ ${esc(x)}</p>`).join('')}</div>` : ''}`;
}
function heroTree(id) {
  const h = BC.H[id], c = cur(id), act = lvSet(id).tree, keys = BC.keysOf(act), plan = c.tree.filter(i => !act.includes(i));
  return `<div class="tmini"><svg viewBox="-650 -650 1300 1300" data-go="tree" data-arg="${id}" role="button" aria-label="เปิดผังพรสวรรค์">${treeSVG(h, act, null, plan)}</svg>
    <div class="tx"><p>ใช้ <b>${act.length}</b>/${LV.pts(id)} แต้ม</p><p>จุดหลัก <b>${keys.length}</b>/${LV.keys(id)}</p>${plan.length ? `<p style="font-size:12px;color:#ffd27a">วางไว้อีก ${plan.length} จุด (เส้นประ)</p>` : ''}${keys.map(q => `<p style="color:${COL[BC.N[q].region]}">${esc(BC.N[q].name)}</p>`).join('')}<p style="font-size:12px;color:#d9cdee">เริ่มที่จุด${esc(h.start)}</p></div></div>
  <div class="tbtns"><button class="gbtn" data-go="tree" data-arg="${id}">${gl('tree', 18, '#3b2400')}เปิดผัง</button><button class="wpill" data-act="treeRec" data-v="${id}">ทางแนะนำ</button></div>`;
}

// ---------- talent tree ----------
const statReg = st => { for (const [p, r] of STATREG) if (st.startsWith(p)) return r; return 'fang'; };
const colOf = n => n.kind === 'start' ? '#e8c27a' : n.kind === 'key' ? COL[n.region] : COL[statReg(n.stats[0])];
const col2 = n => n.kind === 'notable' && n.stats[1] ? COL[statReg(n.stats[1])] : colOf(n);
const hexPts = (x, y, r) => [0, 1, 2, 3, 4, 5].map(j => { const a = (-90 + 60 * j) * Math.PI / 180; return f1(x + r * Math.cos(a)) + ',' + f1(y + r * Math.sin(a)); }).join(' ');
function treeSVG(h, ids, sel, preview) {
  const T = D.talent_tree, st = BC.startOf(h), A = new Set(ids), on = i => i === st || A.has(i), pv = new Set(preview);
  if (preview.length) pv.add(sel);
  let s = '<defs><filter id="kdim"><feColorMatrix type="saturate" values=".25"/></filter></defs>' + T.regions.map(r => { const a = r.angle * Math.PI / 180; return `<text class="rg" x="${f1(610 * Math.cos(a))}" y="${f1(610 * Math.sin(a))}" fill="${COL[r.id]}">${esc(r.name)}</text>`; }).join('');
  let lit = '', dim = '', pl = '';
  for (const [a, b] of T.edges) {
    const P = BC.N[a], Q = BC.N[b], l = `<line x1="${P.x}" y1="${P.y}" x2="${Q.x}" y2="${Q.y}"/>`;
    if (on(a) && on(b)) lit += l; else if ((pv.has(a) && (pv.has(b) || on(b))) || (pv.has(b) && on(a))) pl += l; else dim += l;
  }
  s += `<g stroke="#fff" stroke-opacity=".14" stroke-width="3" stroke-linecap="round">${dim}</g><g stroke="#e8c27a" stroke-width="6" stroke-linecap="round">${lit}</g><g stroke="#e8c27a" stroke-width="4" stroke-dasharray="9 8" stroke-linecap="round">${pl}</g>`;
  const c0 = cur(h.id);
  for (const n of T.nodes) {
    const c = colOf(n), o = on(n.id), x = n.x, y = n.y, isSel = n.id === sel;
    if (n.kind === 'small') {
      if (o) s += `<circle cx="${x}" cy="${y}" r="20" fill="${c}" opacity=".22"/>`;
      s += `<circle cx="${x}" cy="${y}" r="12" fill="${o ? c : '#2b1f3c'}" stroke="${c}" stroke-opacity="${o ? 1 : .6}" stroke-width="3"/>`;
      if (isSel) s += `<circle cx="${x}" cy="${y}" r="20" fill="none" stroke="#fff" stroke-width="4"/>`;
    } else if (n.kind === 'notable') {
      const k2 = col2(n);
      if (o) s += `<circle cx="${x}" cy="${y}" r="30" fill="${c}" opacity=".22"/>`;
      s += `<circle cx="${x}" cy="${y}" r="20" fill="${o ? c : '#2b1f3c'}" stroke="${c}" stroke-width="4"/><circle cx="${x}" cy="${y}" r="9" fill="${o ? '#170f22' : k2}" stroke="${k2}" stroke-width="3"/>`;
      if (isSel) s += `<circle cx="${x}" cy="${y}" r="29" fill="none" stroke="#fff" stroke-width="4"/>`;
      s += `<text class="nm" x="${x}" y="${y + 38}">${esc(n.name)}</text>`;
    } else if (n.kind === 'key') {
      const why = BC.keyWhy(n.needs, h, c0);
      if (o) s += `<circle cx="${x}" cy="${y}" r="46" fill="${c}" opacity=".3"/>`;
      s += `<image href="assets/ui/key/${n.id.replace('.', '_')}.webp" x="${x - 33}" y="${y - 33}" width="66" height="66" opacity="${why ? .35 : o ? 1 : .72}"${o ? '' : ' filter="url(#kdim)"'}/>`;
      if (why) s += `<circle cx="${x}" cy="${y}" r="35" fill="none" stroke="${c}" stroke-width="3" stroke-dasharray="6 5" stroke-opacity=".6"/>`;
      if (isSel) s += `<circle cx="${x}" cy="${y}" r="40" fill="none" stroke="#fff" stroke-width="4"/>`;
      s += `<text class="kn" x="${x}" y="${y + 50}" fill="${c}">${esc(n.name)}</text>`;
    } else {
      const mine = n.id === st;
      if (mine) s += `<circle cx="${x}" cy="${y}" r="36" fill="#e8c27a" opacity=".3"/>`;
      s += `<image href="assets/ui/role/${n.id.split('.')[1]}.webp" x="${x - 27}" y="${y - 27}" width="54" height="54" opacity="${mine ? 1 : .38}"${mine ? '' : ' filter="url(#kdim)"'}/>`;
      if (isSel) s += `<circle cx="${x}" cy="${y}" r="33" fill="none" stroke="#fff" stroke-width="4"/>`;
    }
  }
  return s + `<text class="cn" x="0" y="-12">${esc(h.start)}</text><text class="cs" x="0" y="20">${ids.length}/${LV.pts(h.id)}</text>`;
}
function vTree(id) {
  const h = BC.H[id];
  if (!ui.tree || ui.tree.id !== id) ui.tree = { id, sel: null, vb: null };
  post = () => { bindTree(); drawTree(); if (!ui.tree.vb) fitTree(); else tSetVB(); };
  return `<section class="scr">${topbar('ผังพรสวรรค์ · ' + h.name, ['hero', id], '<span class="pts" id="tpts"></span>', false)}
  <div class="tw"><div class="tmap"><svg id="tmap" role="img" aria-label="ผังพรสวรรค์"></svg>
  <div class="zbtn"><button class="stk dark" data-act="tz" data-v="in" aria-label="ซูมเข้า">${icon('zin')}</button><button class="stk dark" data-act="tz" data-v="out" aria-label="ซูมออก">${icon('zout')}</button><button class="stk dark" data-act="tz" data-v="fit" aria-label="ดูทั้งผัง">${icon('fit')}</button></div></div>
  <aside class="tpanel" id="tpanel" data-ks="tpanel"></aside></div></section>`;
}
function drawTree() {
  const t = ui.tree, h = BC.H[t.id], c = cur(t.id), svg = $('#tmap'); if (!svg) return;
  let pre = [];
  if (t.sel && !c.tree.includes(t.sel) && t.sel !== BC.startOf(h)) { const p = BC.planNode(h, c, c.tree, t.sel); if (p.path) pre = p.path.filter(i => i !== t.sel); }
  const act = lvSet(t.id).tree, plan = c.tree.filter(i => !act.includes(i));
  svg.innerHTML = treeSVG(h, act, t.sel, [...plan, ...pre]);
  const keys = BC.keysOf(act).length;
  $('#tpts').innerHTML = `Lv ${LV.get(t.id).lv} · ใช้ <b>${act.length}</b>/${LV.pts(t.id)} · จุดหลัก <b>${keys}</b>/${LV.keys(t.id)}${plan.length ? ` · วางไว้อีก ${plan.length}` : ''}`;
  const T = D.talent_tree, n = t.sel && BC.N[t.sel];
  let card = '<div class="card"><p>แตะจุดบนผังเพื่อดูว่าได้อะไร แล้วกดปุ่มลงแต้ม ระบบเดินทางที่สั้นที่สุดจากทางที่ลงไว้ให้</p><p class="hint">ลากเพื่อเลื่อน · ถ่างสองนิ้วหรือปุ่มแว่นขยายเพื่อซูม</p></div>';
  if (n) {
    const place = n.region ? 'เขต' + REGNAME[n.region] : n.between ? 'ทางเชื่อม ' + n.between.map(r => REGNAME[r]).join('–') : 'วงใน';
    const kind = { small: 'จุดเล็ก', notable: 'จุดเด่น', key: 'จุดหลัก', start: 'จุดเริ่ม' }[n.kind];
    const title = n.name || (n.stats || []).join(' · ');
    let info = '';
    if (n.kind === 'key') info = `<p><b>ได้:</b> ${esc(n.effect)}</p><p><b>ราคา:</b> ${esc(n.cost)}</p><p class="hint">${esc(n.play)}</p><p class="hint">ใช้ได้กับ: ${esc(T.needs_th[n.needs])}</p>`;
    else if (n.stats) info = `<ul>${n.stats.map(x => `<li>${esc(x)}</li>`).join('')}</ul>`;
    else info = `<p>${n.id === BC.startOf(h) ? 'จุดเริ่มของ' + esc(h.name) + ' (บทบาท' + esc(h.start) + ')' : 'จุดเริ่มของบทบาท' + esc(n.role) + ' เดินผ่านไม่ได้'}</p>`;
    let btn = '';
    if (c.tree.includes(n.id)) { const back = c.tree.length - BC.refund(h, c.tree, n.id).length, on = act.includes(n.id);
      btn = `${on ? '' : `<p class="hint" style="color:#ffd27a">อยู่ในทางที่วางไว้ ยังไม่ทำงาน · ${n.kind === 'key' && !LV.keys(t.id) ? 'จุดหลักเปิดที่ทะลวงขั้น 2' : n.kind === 'key' && BC.keysOf(act).length >= LV.keys(t.id) ? 'จุดหลักอันที่สองเปิดที่ทะลวงขั้น 4' : 'แต้มยังไม่พอ ได้เพิ่มทุก 2 เลเวล'}</p>`}<button class="stk dark act" data-act="tBack">${on ? 'เอาแต้มคืน' : 'เอาออกจากทาง'} ${back} ${on ? 'แต้ม' : 'จุด'}</button>${back > 1 ? '<p class="hint">รวมจุดที่ต่อจากจุดนี้</p>' : ''}`; }
    else if (n.kind !== 'start') { const p = BC.planNode(h, c, c.tree, n.id); btn = p.why ? `<button class="stk act" disabled>ลงแต้มไม่ได้</button><p class="bad" style="margin-top:6px;font-size:14px">${esc(p.why)}</p>` : `<button class="stk gold act" data-act="tTake">ลงแต้ม ${p.path.length} แต้ม</button>`; }
    card = `<div class="card nd"><h3 style="color:${colOf(n)}">${esc(title)}</h3><p class="kind">${kind} · ${esc(place)}</p>${info}${btn}</div>`;
  }
  const iss = BC.validate(h, c, c.tree, (D.builds[t.id] || {}).skill_rare).list.filter(x => x.startsWith('จุดหลัก'));
  $('#tpanel').innerHTML = `<div class="row" style="margin-top:0"><button class="stk vio" data-act="tRec">ทางแนะนำ</button><button class="stk dark" data-act="tClear">ล้างแต้ม</button></div>
    <p class="hint">ชุดบิลด์ ${bk(t.id).cur + 1} · เริ่มที่จุด${esc(h.start)}</p>${card}${iss.map(x => `<p class="bad" style="font-size:14px;margin-top:6px">✗ ${esc(x)}</p>`).join('')}
    <div class="legend">${T.regions.map(r => `<span><i class="dot" style="color:${COL[r.id]}"></i>${esc(r.name)}</span>`).join('')}</div>`;
}
function tSetVB() {
  const svg = $('#tmap'); if (!svg || !ui.tree.vb) return;
  const r = svg.getBoundingClientRect(), v = ui.tree.vb, ar = r.height / Math.max(1, r.width), cy = v[1] + v[3] / 2;
  v[3] = v[2] * ar; v[1] = cy - v[3] / 2;
  svg.setAttribute('viewBox', v.map(f1).join(' ')); svg.classList.toggle('z', r.width / v[2] > .62);
}
function fitTree(all) {
  const h = BC.H[ui.tree.id], c = cur(ui.tree.id), ids = all || !c.tree.length ? null : [BC.startOf(h), ...c.tree];
  const svg = $('#tmap'), r = svg.getBoundingClientRect(), ar = r.height / Math.max(1, r.width);
  let x0 = -650, y0 = -650, x1 = 650, y1 = 650;
  if (ids) { x0 = y0 = 1e9; x1 = y1 = -1e9; for (const i of ids) { const n = BC.N[i]; x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x); y1 = Math.max(y1, n.y); } x0 -= 90; x1 += 90; y0 -= 90; y1 += 90; }
  const w = Math.min(1500, Math.max(480, x1 - x0, (y1 - y0) / ar));
  ui.tree.vb = [(x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - w * ar / 2, w, w * ar]; tSetVB();
}
function zoomAt(f, cx, cy) { const v = ui.tree.vb, w = Math.min(1600, Math.max(220, v[2] * f)), k = w / v[2]; ui.tree.vb = [cx - (cx - v[0]) * k, cy - (cy - v[1]) * k, w, v[3] * k]; tSetVB(); }
function bindTree() {
  const svg = $('#tmap'), pts = new Map(); let moved = 0, t0 = 0, pinch = null;
  const world = e => { const r = svg.getBoundingClientRect(), v = ui.tree.vb; return [v[0] + (e.clientX - r.left) / r.width * v[2], v[1] + (e.clientY - r.top) / r.height * v[3]]; };
  const nearest = e => {
    const [x, y] = world(e), tol = 30 * ui.tree.vb[2] / svg.getBoundingClientRect().width; let best = null, bd = tol;
    for (const n of D.talent_tree.nodes) { const rr = n.kind === 'key' ? 28 : n.kind === 'notable' ? 20 : n.kind === 'start' ? 22 : 12, d = Math.hypot(n.x - x, n.y - y) - rr; if (d < bd) { bd = d; best = n.id; } }
    return best;
  };
  svg.addEventListener('pointerdown', e => { svg.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); if (pts.size === 1) { moved = 0; t0 = Date.now(); } pinch = null; });
  svg.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; const p = pts.get(e.pointerId), r = svg.getBoundingClientRect(), v = ui.tree.vb;
    if (pts.size === 1) { const dx = e.clientX - p[0], dy = e.clientY - p[1]; moved += Math.abs(dx) + Math.abs(dy); v[0] -= dx / r.width * v[2]; v[1] -= dy / r.height * v[3]; tSetVB(); }
    else if (pts.size === 2) {
      pts.set(e.pointerId, [e.clientX, e.clientY]); const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      if (pinch) { const [wx, wy] = world({ clientX: (a[0] + b[0]) / 2, clientY: (a[1] + b[1]) / 2 }); zoomAt(pinch / d, wx, wy); } pinch = d; moved = 99; return;
    }
    pts.set(e.pointerId, [e.clientX, e.clientY]);
  });
  const up = e => { if (!pts.has(e.pointerId)) return; pts.delete(e.pointerId); if (!pts.size && moved < 8 && Date.now() - t0 < 600) { const id = nearest(e); if (id) { ui.tree.sel = id; drawTree(); } } if (pts.size < 2) pinch = null; };
  svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', e => { pts.delete(e.pointerId); pinch = null; });
  svg.addEventListener('wheel', e => { e.preventDefault(); const [wx, wy] = world(e); zoomAt(e.deltaY > 0 ? 1.15 : 1 / 1.15, wx, wy); }, { passive: false });
  if (bindTree.ro) bindTree.ro.disconnect(); bindTree.ro = new ResizeObserver(() => tSetVB()); bindTree.ro.observe(svg);
}

// ---------- team (board SK_Team): heroes on glowing rings in the battle's zig-zag, enemies on top, start bottom-right ----------
// island 1 enemy elements (DESIGN_TH.md · ศัตรูเกาะ 1)
const EEL = { fruit_ant: 'ดิน', scout_ant: 'ลม', cabbage_slug: 'น้ำ', aphid_trio: 'ลม', big_ant: 'ดิน', pompadour_beetle: 'ดิน', turf_wasp: 'ลม', speaker_cicada: 'สายฟ้า', train_millipede: 'ดิน', brokenhorn_boss: 'ดิน',
  spore_shroom: 'พิษ', mushroom_toad: 'น้ำ', purple_ladybug: 'มืด', garden_snail: 'ดิน', turf_wasp_mold: 'ลม', mushroom_king: 'พิษ', mold_minion: 'มืด', mold_grub: 'พิษ', mold_strider: 'น้ำ', mold_leech: 'มืด',
  mushroom_toad_mold: 'น้ำ', giant_mold_worm: 'พิษ', spore_moth: 'พิษ', mold_bat: 'มืด', ice_spider: 'น้ำแข็ง', dark_firefly: 'มืด', armored_centipede: 'มืด', mold_root_guard: 'มืด', mold_soldier: 'มืด', mold_butterfly: 'ลม', mold_queen: 'มืด' };
const foeFaces = z => `${z.foes.slice(0, 5).map(f => `<span class="fface" style="background-image:url(assets/enemies/${f}.webp)" title="${esc(ENAME[f] || f)}">${eld(EEL[f], 14)}</span>`).join('')}<span class="fface el" style="background-image:url(assets/enemies/${z.elite}.webp)" title="${esc(ENAME[z.elite] || z.elite)}">${eld(EEL[z.elite], 15)}</span>`;
// ---------- daily stages (js/level.js DAILY; enemies ZONES['d-…'] in js/foes_i1.js): open after the first win in 1-1, each kind pays 3 times a day ----------
const rwIcons = r => Object.entries(r).map(([k, v]) => `<i>${art('cur', k === 'coin' ? 'coin' : MATP[k], 16)}${k === 'coin' ? fmt(v) : '×' + v}</i>`).join('');
function dailyPanel(close) {
  const open = zoneOpen(ZONES[1]), sel = ui.daily && LV.ZONE[ui.daily] ? ui.daily : 'd-exp-1', Z = LV.ZONE[sel], ch = gl('chev2', 20, '#6b4300');
  const card = kind => { const K = LV.DAILY[kind], left = LV.dailyLeft(kind);
    return `<div class="dcard"><div class="dt">${art('cur', kind === 'exp' ? 'exp_m' : 'breakstone', 24)}<div class="tx">${K.name}</div><span class="dleft">วันนี้เหลือ <b class="${left ? '' : 'no'}">${left}/${LV.DPER}</b></span></div>
      <div class="dtiers">${K.tiers.map(id => { const z = LV.ZONE[id], r = zrec(id);
        return `<button class="dtier${id === sel ? ' on' : ''}" data-act="dpick" data-v="${id}" aria-pressed="${id === sel}"><b>ขั้น ${z.tier}${r.win ? ' ' + '★'.repeat(r.stars | 0) : ''}</b><small>Lv ${z.lv}</small><span class="drw">${rwIcons(z.again)}</span></button>`; }).join('')}</div></div>`; };
  const why = !open ? 'ชนะโซน 1-1 ก่อน แล้วด่านประจำวันจะเปิด' : !S.team.length ? 'ใส่ฮีโร่ในทีมก่อน' : '', left = LV.dailyLeft(Z.daily), label = `เริ่มสู้ ขั้น ${Z.tier}`;
  const go = why ? `<button class="gbtn zgo off" data-act="whyToast" data-v="${esc(why)}">${label}${ch}</button>`
    : EXT ? `<a class="gbtn zgo" href="${battleURL({ id: sel })}" target="_blank" rel="noopener">${label}${ch}</a>` : `<button class="gbtn zgo" data-act="dfight" data-v="${sel}">${label}${ch}</button>`;
  return `<aside class="zsheet dsheet" data-ks="ds"><div class="zh"><b>ด่านประจำวัน</b>${close}</div>
    <p class="sub">ได้ของวันละ ${LV.DPER} ครั้งต่อด่าน ครบแล้วได้แค่ EXP · ทีม Lv ${S.team.map(id => LV.get(id).lv).join('/') || '—'} · ป่าผงเจมรอระบบเลเวลเจม</p>
    ${card('exp')}${card('stone')}${go}</aside>`;
}
function fightBtn(z, cls, label) {
  const why = !S.team.length ? 'ใส่ฮีโร่ในทีมก่อน' : !zoneOpen(z) ? `ผ่านโซน ${ZONES[ZONES.indexOf(z) - 1].id} ก่อน แล้วโซน ${z.id} จะเปิด` : '';
  const ch = gl('chev2', 20, '#6b4300');
  if (why) return `<button class="gbtn ${cls} off" data-act="whyToast" data-v="${esc(why)}">${label}${ch}</button>`;
  return EXT ? `<a class="gbtn ${cls}" href="${battleURL(z)}" target="_blank" rel="noopener">${label}${ch}</a>` : `<button class="gbtn ${cls}" data-act="fight" data-v="${z.id}">${label}${ch}</button>`;
}
function vTeam() {
  if (ui.teamSel == null || ui.teamSel > S.team.length || ui.teamSel > 3) ui.teamSel = Math.min(S.team.length, 3);
  const z = ZONES.find(q => q.id === ui.zone) || ZONES[0], main = mainOf(), o = (bsave() || {}).opt || {}, H = 'clamp(100px,36vh,156px)';
  const stands = [[14, 'b'], [31, 'f'], [48, 'b'], [65, 'f']].map(([x, row], i) => {
    const id = S.team[i], sel = ui.teamSel === i, top = row === 'f' ? 76 : 62;
    if (!id) return `<button class="slot2 e${sel ? ' sel' : ''}" data-act="slot" data-v="${i}" style="left:${x}%;top:${top}%" aria-label="ช่อง ${i + 1} ว่าง"><span class="ring" style="--rc:#ffffff66"></span><span class="plus">＋</span></button>`;
    const h = BC.H[id];
    return `<div class="slot2 f${sel ? ' sel' : ''}" role="button" tabindex="0" data-act="slot" data-v="${i}" style="left:${x}%;top:${top}%;--hk:${id === 'owl_witch' ? .8 : 1}" aria-label="ช่อง ${i + 1} ${esc(h.name)}"><span class="ring" style="--rc:${row === 'f' ? '#7fc8ff' : '#ff9ad5'}"></span><div class="fig"><img src="${heroSrc(id)}" alt=""></div>
      <span class="ttag">${eld((FX[id] || {}).element, 15)}<span style="color:${LC[LK[h.lines[0]]]}">${esc(h.lines[0])}</span><b>Lv.${LV.get(id).lv}</b></span>
      ${main === id ? `<span class="mrib" style="top:calc(-1 * ${H} * var(--hk) + 10px)" title="ตัวหลัก"><span>★</span></span>` : `<button class="mstar" data-act="setMain" data-v="${id}" style="top:calc(-1 * ${H} * var(--hk) + 10px)" aria-label="ตั้ง${esc(h.name)}เป็นตัวหลัก"><span>☆</span></button>`}</div>`;
  }).join('');
  const cnt = {}; S.team.forEach(id => BC.H[id].lines.forEach(l => (cnt[l] = (cnt[l] || 0) + 1)));
  const squad = ['red', 'blue', 'green', 'yellow'].every(id => S.team.includes(id));
  const lines = Object.entries(cnt).sort((a, b) => b[1] - a[1]).map(([l, n]) => `<p>${lineIco(l, 20)}${esc(l)}<b style="color:${LC[LK[l]]}">${n}</b></p>`).join('') || '<p style="font-size:12px">ยังไม่มีฮีโร่</p>';
  const list = ORDER.filter(x => ui.teamLine === 'ทั้งหมด' || BC.H[x].lines.includes(ui.teamLine));
  const sheet = ui.teamPick ? `<div class="sheet" role="dialog" aria-label="เลือกฮีโร่"><div class="sh"><b>เลือกฮีโร่ใส่ช่อง ${ui.teamSel + 1}</b>${S.team[ui.teamSel] ? `<button class="wpill" data-act="slotRm" data-v="${ui.teamSel}">เอาออก</button>` : ''}<button class="dia" data-act="teamPick" aria-label="ปิด">${icon('x')}</button></div>${lineChips(ui.teamLine, 'teamLine')}<div class="pk" data-ks="tpick">${list.map(x => hcard(x, S.team.includes(x), `data-act="pick" data-v="${x}"`)).join('')}</div></div>` : '';
  return `<section class="sk pur tm pic">
  ${topbar('ทีม', ['home'], '', true, `${z.id} ${esc(z.name)}`, 'team')}
  <div class="tfoes">ศัตรู${foeFaces(z)}</div>
  <div class="tstage">${stands}</div>
  <aside class="tside"><div class="lcard"><span>สายในทีม</span>${lines}${squad ? '<p class="sq">ขบวนการครบ 4 สี จุดไฟครบใช้ท่ารวมพลังได้</p>' : ''}</div>
    <button class="tsw" data-act="optAuto" aria-pressed="${!!o.auto}"${EXT ? ' disabled' : ''}>ออโต้<i></i></button><button class="tsw" data-act="optSpd" aria-pressed="${o.spd === 2}"${EXT ? ' disabled' : ''}>x2<i></i></button></aside>
  <button class="wpill tswap" data-act="teamPick">${gl('swap', 18, '#2b2340')}เปลี่ยนฮีโร่</button>
  ${fightBtn(z, 'tgo', 'เริ่มสู้')}${sheet}</section>`;
}

// ---------- stages: world map (board SK_Map) — parchment on a desk, zone pictures, a sheet with the zone and the start button ----------
function battleURL(z) { return (EXT ? PAGES : '') + `index.html?team=${S.team.join(',')}&main=${mainOf() || ''}&zone=${z && z.id || '1-1'}&new=1`; }
// landmark points on the painted island map (b2, assets/ui/bg/map.webp), % of the picture: garden, clearing, mushrooms, root stream, cave, mother tree
const MAPXY = { '1-1': [16, 66], '1-2': [28, 39], '1-3': [46, 65], '1-4': [58, 45], '1-5': [76.5, 71], '1-6': [84, 39] };
function vStages() {
  const rec = (bsave() || {}).rec || {}, side = ui.mapSide, z = ZONES.find(q => q.id === ui.zone) || ZONES[0];
  const zones = ZONES.map(q => {
    const [x, y] = MAPXY[q.id], open = zoneOpen(q), sel = q.id === ui.zone, zr = zrec(q.id);
    const r = zr.win ? `${'★'.repeat(zr.stars | 0)} ชนะ ${zr.win}${zr.best ? ' · ดีสุด ' + zr.best + ' รอบ' : ''}` : q.boss ? (rec.boss ? `ชนะ ${rec.boss}` : '') : q.id === '1-1' && rec.win ? `ชนะ ${rec.win}${rec.best ? ' · ดีสุด ' + rec.best + ' รอบ' : ''}` : '';
    return `<button class="zn2${open ? '' : ' lock'}${q.boss ? ' boss' : ''}${sel ? ' sel' : ''}" data-act="zone" data-v="${q.id}" style="left:${x}%;top:${y}%" aria-label="โซน ${q.id} ${esc(q.name)}${open ? '' : ' ยังไม่เปิด'}"><span class="mk">${open ? (q.boss ? art('result', 'crown', 26) : `<i>${q.id.split('-')[1]}</i>`) : ''}</span><span class="nm">${q.id} ${esc(q.name)}</span><span class="zrc">${r ? gl('trophy', 12, '#ffd27a') + esc(r) : ''}</span></button>`;
  }).join('');
  const [px, py] = MAPXY[z.id], nz = ZONES.find(q => zoneOpen(q) && !(zrec(q.id).win | 0)) || ZONES[ZONES.length - 1];
  const close = `<button class="dia" data-act="mapSide" data-v="" aria-label="ปิด">${icon('x')}</button>`;
  let panel = '';
  if (side === 'zone') panel = `<aside class="zsheet" data-ks="zs"><div class="zh"><b>${z.id} ${esc(z.name)}</b>${window.STORY && STORY.has(z.id, 'pre') ? `<button class="dia" data-act="storyPlay" data-v="${z.id}" aria-label="ดูเนื้อเรื่อง">${art('menu', 'guide', 30)}</button>` : ''}${close}</div>
    <p class="sub">เกาะ 1 · เกาะพงไพร · ${esc(z.scene)} · ความเข้ม ${esc(z.heat)}</p><p>${esc(z.story)} <span class="sample2">เรื่องร่าง</span></p>
    <div class="zfoes">${foeFaces(z)}</div><p class="sub">หัวหน้า: ${esc(ENAME[z.elite] || '')} · พบฮีโร่: ${esc(z.meet)}</p>
    ${LV.ZONE[z.id] ? `<p class="sub">เลเวลแนะนำ <b class="zlv${S.team.length && S.team.reduce((a, id) => a + LV.get(id).lv, 0) / S.team.length < LV.ZONE[z.id].lv ? ' low' : ''}">Lv ${LV.ZONE[z.id].lv}</b> · ทีม Lv ${S.team.map(id => LV.get(id).lv).join('/') || '—'} · ชนะได้ EXP ${fmt(LV.ZONE[z.id].xp)} ทุกตัว · ${(zrec(z.id).win | 0) ? 'ได้อีก' : 'ครั้งแรก'}: ${esc(rewardTxt((zrec(z.id).win | 0) ? LV.ZONE[z.id].again : LV.ZONE[z.id].first))}</p>` : ''}
    <div class="zteam">${S.team.map(id => `<span class="fc" style="${faceBg(id, 36)}" title="${esc(BC.H[id].name)}"></span>`).join('') || '<span class="sub">ยังไม่มีทีม</span>'}<button class="wpill" data-go="team">${gl('swap', 16, '#2b2340')}จัดทีม</button></div>
    ${fightBtn(z, 'zgo', 'เริ่มสู้')}</aside>`;
  else if (side === 'daily') panel = dailyPanel(close);
  else if (side === 'weekly') { const wk = Math.floor((Date.now() / 864e5 + 3) / 7) % WEEKLY.length;
    panel = `<aside class="zsheet"><div class="zh"><b>ด่านท้าทายรายสัปดาห์</b>${close}</div><p>กฎหมุนทุกสัปดาห์ ผ่านแล้วเลือกไอเทมยูนีคเองสัปดาห์ละ 1 ชิ้น</p><p class="sub"><span class="sample2">ยังไม่เปิด</span></p>
    <div class="dlist">${WEEKLY.map((r, i) => `<div class="li2${i === wk ? ' now' : ''}">${gl(i === wk ? 'star' : 'calendar', 18, i === wk ? '#ffd27a' : '#d9cdee')}<div class="tx">${i === wk ? 'สัปดาห์นี้' : 'กฎหมุนเวียน'}<small>${esc(r)}</small></div></div>`).join('')}</div></aside>`; }
  return `<section class="sk wood mapg">${topbar('แผนที่', ['home'], '', true, '', 'stages')}
  <div class="parch" data-act="mapSide" data-v=""><div class="pmap">${zones}<span class="pin" style="left:${px}%;top:calc(${py}% - 26px)">${art('kit', 'pin', 34)}</span></div></div>
  <button class="story" data-act="zone" data-v="${nz.id}">${gl('chev2', 16, '#3b2a14')}<em>เนื้อเรื่อง</em>ไป ${nz.id}</button>
  <div class="mapl"><button class="rb on" data-act="whyToast" data-v="เกาะ 1 · เกาะพงไพร" aria-label="เกาะ 1">${gl('map', 21, INK)}<span class="lb">เกาะ 1</span></button><button class="rb off" data-act="whyToast" data-v="เกาะ 2 ยังไม่เปิด" aria-label="เกาะ 2 ยังไม่เปิด">${gl('lock', 20)}<span class="lb">เกาะ 2</span></button></div>
  <div class="mapr"><button class="rb${side === 'daily' ? ' on' : ''}" data-act="mapSide" data-v="daily" aria-label="ด่านประจำวัน">${gl('calendar', 21, side === 'daily' ? INK : '#fff')}<span class="lb">ประจำวัน</span></button><button class="rb${side === 'weekly' ? ' on' : ''}" data-act="mapSide" data-v="weekly" aria-label="ด่านท้าทาย">${gl('trophy', 21, side === 'weekly' ? INK : '#fff')}<span class="lb">ท้าทาย</span></button></div>
  ${panel}</section>`;
}

// ---------- summon (board SK_Summon; still a sample system: rates and prices not decided) ----------
function vSummon() {
  const f = BC.H[FEAT], bn = ui.banner || 'feat', others = ['spider', 'dragonfly_fairy', 'wolf'].filter(x => x !== FEAT && BC.H[x]);
  const art = bn === 'feat'
    ? `<span class="rib">เพิ่มเรท</span><img src="${heroSrc(others[0])}" alt="" style="left:3%;height:84%;opacity:.92"><img src="${heroSrc(others[1])}" alt="" style="right:22%;height:62%;bottom:24%;opacity:.85"><img src="${heroSrc(others[2])}" alt="" style="right:2%;height:86%;opacity:.92"><img class="f0" src="${heroSrc(FEAT)}" alt="${esc(f.name)}"><span class="tag">${eld((FX[FEAT] || {}).element, 20)}${esc(f.name)}</span>`
    : `${ORDER.slice(0, 5).map((x, i) => `<img src="${heroSrc(x)}" alt="" style="left:${2 + i * 19}%;height:${78 + (i % 2) * 14}%">`).join('')}<span class="tag">ฮีโร่ทุกตัว</span>`;
  const cost = n => S.player.ticket >= n ? TICK(16) + n : CRYS(16) + fmt(160 * n);
  return `<section class="sk sum2"><img class="bgp" src="assets/ui/bg/summon.webp" alt=""><div class="bgs"></div>${mcirc('calc(150px + var(--sl))', '86%', 'min(60vh,270px)', .45, '#d6b8ff')}
  <div class="keeper"><img src="${heroSrc('owl_witch')}" alt="แม่มดนกฮูก ผู้เฝ้าซัมมอน"></div>
  ${topbar('ซัมมอน', ['home'], '', true, 'ตัวอย่าง', 'summon', ['ticket', 'crystal'])}
  <div class="stabs2"><button class="ctab on">${gl('heroes', 18, INK)}ฮีโร่</button><button class="ctab" data-act="whyToast" data-v="ซัมมอนเจมยังไม่เปิด">${gl('gem', 18, '#e9e0f5')}เจม${gl('lock', 14, '#bdb3cf')}</button></div>
  <div class="bnl"><button class="bnb${bn === 'feat' ? ' on' : ''}" data-act="banner" data-v="feat"><span class="fc" style="${faceBg(FEAT, 34)}"></span>เพิ่มเรท · ${esc(f.name)}</button><button class="bnb${bn === 'norm' ? ' on' : ''}" data-act="banner" data-v="norm" style="justify-content:center">ซัมมอนปกติ</button></div>
  <div class="pity">${bn === 'feat' ? `การันตี${esc(f.name)} อีก <b>${90 - S.pity}</b> ครั้ง` : 'ซัมมอนปกติไม่นับการันตี'}<div class="bar3"><i style="width:${bn === 'feat' ? Math.round(S.pity / 90 * 100) : 0}%"></i></div></div>
  <div class="bcard">${art}</div>
  <div class="binfo"><ul>${bn === 'feat' ? `<li>ครั้งที่ 90 ได้${esc(f.name)}แน่นอน</li><li>${esc(f.name)}ออกบ่อยขึ้นในแบนเนอร์นี้</li>` : '<li>ได้ฮีโร่ทุกตัวเท่ากัน</li><li>10 ครั้งได้ฮีโร่อย่างน้อย 1 ตัว</li>'}</ul><button class="wpill" data-act="rates">อัตรา</button></div>
  <div class="pullb"><button class="wpill" data-act="pull" data-v="1"><small>${cost(1)}</small>x1</button><button class="gbtn" data-act="pull" data-v="10"><small>${cost(10)}</small>x10</button></div></section>`;
}
function pull(n) {
  const useT = S.player.ticket >= n, bn = ui.banner || 'feat';
  if (!useT && S.player.crystal < 160 * n) return toast('คริสตัลไม่พอ ลองรับจากจดหมายหรือภารกิจ');
  if (useT) S.player.ticket -= n; else S.player.crystal -= 160 * n;
  const out = []; let hero = false;
  for (let i = 0; i < n; i++) {
    if (bn === 'feat') S.pity++;
    if (bn === 'feat' && (S.pity >= 90 || Math.random() < .03)) { out.push({ h: FEAT, feat: true }); S.pity = 0; hero = true; }
    else if (Math.random() < (bn === 'feat' ? .06 : .09)) { out.push({ h: ORDER[Math.floor(Math.random() * ORDER.length)] }); hero = true; }
    else { const m = [['dust', 20], ['exp1', 3], ['coin', 1000]][Math.floor(Math.random() * 3)]; out.push({ m }); }
  }
  if (n >= 10 && !hero) out[n - 1] = { h: ORDER[Math.floor(Math.random() * ORDER.length)] };
  out.forEach(o => o.m && give({ [o.m[0]]: o.m[1] }));
  S.stats.pulls += n; save();
  const card = o => o.h ? `<div class="rc hero${o.feat ? ' feat' : ''}"><img src="${heroSrc(o.h)}" alt="">${esc(BC.H[o.h].name)}${o.feat ? '<b style="color:#ff9ad6">เพิ่มเรท</b>' : ''}</div>` : `<div class="rc">${o.m[0] === 'coin' ? '<span class="coin" style="width:30px;height:30px"></span>' : gl(o.m[0] === 'dust' ? 'gem' : 'book', 30, o.m[0] === 'dust' ? '#c79cff' : '#ffd27a')}<span>${esc(rewardTxt({ [o.m[0]]: o.m[1] }))}</span></div>`;
  const d = document.createElement('div'); d.className = 'res';
  d.innerHTML = `<h2>ได้รับ</h2><div class="cards">${out.map(card).join('')}</div><span class="sample">ตัวอย่าง: ฮีโร่ทุกตัวมีอยู่แล้วในต้นแบบ ได้ซ้ำนับเป็นดาวซ้ำ</span><button class="gbtn" data-act="resClose" style="min-width:180px;font-size:18px">ตกลง</button>`;
  document.body.appendChild(d); render(true);
}

// ---------- bag (board SK_Bag: cream tabs left, grid, light detail card, gold button bottom-right) ----------
const usersOf = test => ORDER.filter(id => test(S.builds[id] ? cur(id) : recSet(id)));
const faceRow = u => `<div class="faces">${u.slice(0, 10).map(id => `<span class="fc" style="${faceBg(id, 36)}" title="${esc(BC.H[id].name)}"></span>`).join('')}${u.length > 10 ? `<span class="m">+${u.length - 10}</span>` : ''}</div>`;
const vtabs = (cur0, act, items, extra = '') => `<nav class="vtabs">${items.map(([k, g, t, dot]) => `<button class="ctab${cur0 === k ? ' on' : ''}" data-act="${act}" data-v="${k}" aria-pressed="${cur0 === k}" style="position:relative">${gl(g, 18, cur0 === k ? INK : '#e9e0f5')}${t}${dot ? '<i class="rdot"></i>' : ''}</button>`).join('')}${extra}</nav>`;
const MATG = { dust: ['gem', '#c79cff'], exp1: ['book', '#9fdcff'], exp2: ['book', '#7fc8ff'], exp3: ['book', '#ffd27a'], stone: ['shield', '#ffb36b'] };
function vBag() {
  const tab = ui.bagTab, vt = vtabs(tab, 'bagTab', [['gem', 'gem', 'เจม'], ['item', 'trophy', 'ไอเทม'], ['mat', 'bag', 'วัตถุดิบ']]), ch = gl('chev2', 20, '#6b4300');
  let grid = '', det = '', btn = '';
  if (tab === 'gem') {
    const sel = BC.G[ui.bagSel] || D.gems[0], hp = headParts(sel), u = usersOf(c => BC.SLOTS.some(s => (c.gems[s] || []).includes(sel.name)));
    grid = D.gems.map(g => `<button class="ft${g === sel ? ' on' : ''}" data-act="bagSel" data-v="${esc(g.name)}" style="--lc:${LC[LK[g.line]]}">${gemIcon(g, 44)}<span>${esc(g.name)}</span><i class="ln"></i></button>`).join('');
    det = `<div class="dh"><span class="dico">${gemIcon(sel, 60)}</span><div><h2>${esc(sel.name)}</h2><div class="chips3"><span style="background:${LC[LK[sel.line]]};color:#1b1226">สาย${esc(sel.line)}</span><span>${BC.KIND_TH[sel.kind]}</span><span>ราคา ${esc(hp.cost)}</span></div></div></div>
      <p>${esc(sel.effect)}</p>${sel.play ? `<p class="m">เปลี่ยนการเล่น: ${esc(sel.play)}</p>` : ''}<p class="m">ใส่ได้: ${esc(hp.fit || 'ท่าใดก็ได้')}</p>${hp.star ? `<p class="m">★ ตรงสาย${esc(sel.line)}: ${esc(hp.star)}</p>` : ''}
      <p class="m">ใส่อยู่ที่ (${u.length} ตัว)</p>${faceRow(u)}<p class="m">เลเวลเจม 1/5 · อัปด้วยผงเจม (ตัวอย่าง)</p>`;
    btn = `<button class="gbtn fgo" data-act="bagUse">ใส่ให้ฮีโร่${ch}</button>`;
  } else if (tab === 'item') {
    const sel = BC.U[ui.bagItem] || D.uniques[0], u = usersOf(c => c.unique === sel.name);
    grid = D.uniques.map(x => `<button class="ft${x === sel ? ' on' : ''}" data-act="bagItem" data-v="${esc(x.name)}">${itemIcon(x, 44)}<span>${esc(x.name)}</span></button>`).join('');
    det = `<div class="dh"><span class="dico">${itemIcon(sel, 60)}</span><div><h2>${esc(sel.name)}</h2><div class="chips3"><span>${sel.team ? 'ทั้งทีมใส่ได้ 1 ชิ้น' : 'ถือได้ตัวละ 1 ชิ้น'}</span><span>อัปเลเวลไม่ได้</span></div></div></div>
      <p><b>กฎใหม่:</b> ${esc(sel.rule)}</p><p><b>ราคา:</b> ${esc(sel.cost)}</p><p class="m">เข้ากับ: ${esc(sel.fits)}</p><p class="m">ถืออยู่ (${u.length} ตัว)</p>${faceRow(u)}<p class="m">ได้จากด่านท้าทายรายสัปดาห์ เลือกเองสัปดาห์ละ 1 ชิ้น</p>`;
    btn = `<button class="gbtn fgo" data-act="bagUse">ให้ฮีโร่ถือ${ch}</button>`;
  } else {
    const mats = [...Object.entries(MAT).map(([k, [t, d]]) => [k, t, d, S.mat[k]]), ['ticket', 'ตั๋วซัมมอน', 'ซัมมอนได้ 1 ครั้งต่อใบ', S.player.ticket]];
    const sel = mats.find(m => m[0] === ui.bagMat) || mats[0], mi = (k, z = 40) => k === 'ticket' ? TICK(z) : art('cur', MATP[k], z);
    grid = mats.map(([k, t, d, n]) => `<button class="ft${k === sel[0] ? ' on' : ''}" data-act="bagMat" data-v="${k}">${mi(k)}<span>${esc(t)}</span><span class="cnt">×${fmt(n)}</span></button>`).join('');
    det = `<div class="dh"><span class="dico">${mi(sel[0], 58)}</span><div><h2>${esc(sel[1])}</h2><div class="chips3"><span>มี ${fmt(sel[3])}</span></div></div></div><p>${esc(sel[2])}</p><p class="m"><span class="sample2" style="color:#7a4a00;border-color:#7a4a0099">ตัวอย่าง</span> จำนวนและที่มายังไม่ได้ตัดสิน · ได้จากด่านประจำวัน ร้านค้า ภารกิจ</p>`;
    btn = `<button class="gbtn fgo" data-go="${sel[0] === 'ticket' ? 'summon' : 'shop'}">${sel[0] === 'ticket' ? 'ไปซัมมอน' : 'ไปร้านค้า'}${ch}</button>`;
  }
  return `<section class="sk navy pic bagg">${topbar('กระเป๋า', ['home'], '', true, '', 'bag')}<div class="frame">${vt}<div class="fl2" data-ks="bag-${tab}"><div class="fgrid">${grid}</div></div><div class="fdet">${det}</div></div>${btn}</section>`;
}

// ---------- missions ----------
const MIS = {
  day: [{ id: 'd-team', t: 'จัดทีมให้ครบ 4 ตัว', goal: 1, prog: () => S.team.length >= 4 ? 1 : 0, r: { crystal: 60 }, go: 'team' },
    { id: 'd-gem', t: 'ใส่เจมให้ฮีโร่ 1 ครั้ง', goal: 1, prog: () => Math.min(1, S.stats.gemPut), r: { coin: 2000 }, go: 'heroes' },
    { id: 'd-tree', t: 'ลงแต้มผังพรสวรรค์ 5 แต้ม', goal: 5, prog: () => Math.min(5, S.stats.treePts), r: { coin: 2000 }, go: 'heroes' },
    { id: 'd-pull', t: 'ซัมมอน 1 ครั้ง', goal: 1, prog: () => Math.min(1, S.stats.pulls), r: { coin: 1000 }, go: 'summon' },
    { id: 'd-win', t: 'ชนะด่านในฉากต่อสู้ 1 ครั้ง', goal: 1, prog: () => Math.min(1, winCount()), r: { crystal: 60 }, go: 'stages' }],
  week: [{ id: 'w-win', t: 'ชนะด่าน 10 ครั้ง', goal: 10, prog: () => Math.min(10, winCount()), r: { crystal: 300 }, go: 'stages' },
    { id: 'w-boss', t: 'ชนะบอสราชินีราเงา 1 ครั้ง', goal: 1, prog: () => Math.min(1, bossCount()), r: { crystal: 300 }, go: 'stages' },
    { id: 'w-build', t: 'ใส่เจมครบ 4 ช่องให้ฮีโร่ 3 ตัว', goal: 3, prog: () => Math.min(3, fullBuilds()), r: { coin: 10000 }, go: 'heroes' }]
};
function vMissions() {
  const tab = ui.misTab, list = MIS[tab], hot = k => MIS[k].some(m => !S.claimed[m.id] && m.prog() >= m.goal);
  const vt = vtabs(tab, 'misTab', [['day', 'calendar', 'รายวัน', hot('day')], ['week', 'trophy', 'รายสัปดาห์', hot('week')]], '<p style="font-size:12px;color:#d9cdee;margin-top:4px"><span class="sample2">ตัวอย่าง</span> ยังไม่รีเซ็ตตามวัน ของรางวัลเป็นตัวอย่าง</p>');
  const rows = list.map(m => { const p = Math.min(m.prog(), m.goal), done = p >= m.goal, got = S.claimed[m.id];
    return `<div class="mrow"><div class="tx"><b>${esc(m.t)}</b><small>รางวัล ${esc(rewardTxt(m.r))}</small><div class="bar2"><i style="width:${Math.round(p / m.goal * 100)}%"></i></div></div><span class="pg">${p}/${m.goal}</span>${got ? '<span class="okk">✓ รับแล้ว</span>' : done ? `<button class="gbtn" data-act="claim" data-v="${m.id}">รับ</button>` : `<button class="wpill" data-go="${m.go}">ไปทำ</button>`}</div>`; }).join('');
  return `<section class="sk navy pic">${topbar('ภารกิจ', ['home'])}<div class="frame two">${vt}<div class="fl2" data-ks="mis">${rows}</div></div></section>`;
}
// ---------- shop ----------
function vShop() {
  const sel = SHOP.find(s => s.id === ui.shopSel) || SHOP[0], ic = (s, z = 40) => s.g.ticket ? TICK(z) : art('cur', MATP[Object.keys(s.g)[0]] || 'chest', z);
  const price = s => `${s.p.coin ? COIN(17) : CRYS(17)}${fmt(s.p.coin || s.p.crystal)}`;
  const grid = SHOP.map(s => `<button class="ft${s === sel ? ' on' : ''}" data-act="shopSel" data-v="${s.id}">${ic(s)}<span>${esc(s.t)}</span><span style="display:flex;gap:3px;align-items:center;font-size:12px;font-weight:600">${price(s)}</span></button>`).join('');
  const det = `<div class="dh"><span class="dico">${ic(sel)}</span><div><h2>${esc(sel.t)}</h2><div class="chips3"><span>${esc(sel.d)}</span></div></div></div><p style="display:flex;gap:4px;align-items:center">ราคา ${price(sel)}</p><p class="m"><span class="sample2" style="color:#7a4a00;border-color:#7a4a0099">ตัวอย่าง</span> ราคายังไม่ได้ตัดสิน · ไม่มีเติมเงินจริงในต้นแบบ · เกมไม่ขายเจมหรือไอเทมยูนีคด้วยเงินจริง</p>`;
  return `<section class="sk navy pic">${topbar('ร้านค้า', ['home'], '', true, 'ตัวอย่าง', '', ['ticket', 'coin', 'crystal'])}<div class="frame lr"><div class="fl2"><div class="fgrid" style="grid-template-columns:repeat(auto-fill,minmax(112px,1fr))">${grid}</div></div><div class="fdet">${det}</div></div><button class="gbtn fgo" data-act="buy" data-v="${sel.id}">ซื้อ${gl('chev2', 20, '#6b4300')}</button></section>`;
}
// ---------- mail ----------
function vMail() {
  const sel = MAIL.find(m => m.id === ui.mail) || MAIL[0];
  if (!S.mailRead[sel.id]) { S.mailRead[sel.id] = 1; }
  const rows = MAIL.map(m => `<button class="mrow${m === sel ? ' unread' : ''}" data-act="mail" data-v="${m.id}" style="width:100%;text-align:left;color:#fff">${gl('mail', 22, S.mailRead[m.id] ? '#9a8fb5' : '#ffd27a')}<span class="tx"><b>${esc(m.t)}</b><small>${m.r ? (S.mailGot[m.id] ? 'รับของแล้ว' : 'มีของแนบ') : 'ข่าว'} · 19 ธ.ค. 2569</small></span>${S.mailRead[m.id] ? '' : '<i class="rdot"></i>'}</button>`).join('');
  const got = S.mailGot[sel.id], det = `<h2>${esc(sel.t)}</h2><p>${esc(sel.body)}</p>${sel.r ? `<p class="m">${got ? 'รับแล้ว' : 'ของแนบ'}: ${esc(rewardTxt(sel.r))}</p>` : ''}`;
  return `<section class="sk navy pic">${topbar('จดหมาย', ['home'])}<div class="frame lr"><div class="fl2">${rows}</div><div class="fdet">${det}</div></div>${sel.r && !got ? `<button class="gbtn fgo" data-act="mailGet" data-v="${sel.id}">รับของ${gl('chev2', 20, '#6b4300')}</button>` : ''}</section>`;
}
// ---------- options ----------
function vOptions() {
  const bt = bsave(), o = (bt && bt.opt) || {}, fx = o.fx !== false, fast = o.spd === 2;
  const tg = (act, on, dis) => `<button class="tg" data-act="${act}" aria-pressed="${on}"${dis ? ' disabled' : ''} aria-label="สลับ"></button>`;
  return `<section class="sk navy pic">${topbar('ตั้งค่า', ['home'], '', false)}<div class="pbody">
  <div class="opt"><div class="tx">ชื่อผู้เล่น<small>แสดงที่หน้าหลัก</small></div><input id="pname" maxlength="16" value="${esc(S.player.name)}" aria-label="ชื่อผู้เล่น"></div>
  ${sndRows(tg)}
  <div class="opt"><div class="tx">เอฟเฟกต์อนุภาคในฉากต่อสู้<small>ปิดถ้าเครื่องร้อนหรือกระตุก${EXT ? ' · ตั้งได้ในเกมบนเว็บ' : ''}</small></div>${tg('optFx', fx, EXT)}</div>
  <div class="opt"><div class="tx">ความเร็วการต่อสู้ x2<small>ท่าและศัตรูเล่นเร็วขึ้น${EXT ? ' · ตั้งได้ในเกมบนเว็บ' : ''}</small></div>${tg('optSpd', fast, EXT)}</div>
  <div class="opt"><div class="tx">จอสั่น<small>ปิดถาวรตามที่เจ้าของเกมสั่ง</small></div>${tg('', false, true)}</div>
  <div class="opt"><div class="tx">หน้าดูข้อมูลแยก<small>ผังพรสวรรค์และหน้าปรับแต่งสกิลแบบหน้าเว็บ</small></div><a class="stk dark" href="${EXT ? PAGES : ''}tree.html" ${EXT ? 'target="_blank" rel="noopener"' : ''}>ผัง</a><a class="stk dark" href="${EXT ? PAGES : ''}skills.html" ${EXT ? 'target="_blank" rel="noopener"' : ''}>เจม</a></div>
  ${window.STORY ? `<div class="opt"><div class="tx">เนื้อเรื่องก่อนสู้<small>เล่นครั้งแรกของแต่ละโซน · ดูซ้ำได้ที่แผนที่ (ปุ่มหนังสือในแผ่นโซน)</small></div>${tg('storyOff', !STORY.isOff())}</div>` : ''}
  <div class="opt"><div class="tx">ทดสอบ: ฮีโร่ทุกตัวเลเวล 80<small>ทะลวงขั้น 6 ใช้ผังและเจมครบ ไว้ลองชุดสกิล · ปิดแล้วกลับเป็นเลเวลจริง</small></div>${tg('lvMax', LV.isMax())}</div>
  <div class="opt"><div class="tx">เริ่มหน้าหลักใหม่<small>ล้างบิลด์ ทีม ภารกิจ และของตัวอย่างในหน้านี้</small></div><button class="stk dark" data-act="resetHome">ล้าง</button></div>
  ${EXT ? '' : `<div class="opt"><div class="tx">ลบเซฟการต่อสู้<small>ล้างด่านที่เล่นค้างและสถิติชนะแพ้</small></div><button class="stk dark" data-act="resetBattle">ลบ</button></div>`}
  <p class="hint">ต้นแบบ 2026-12-19 · ภาค 1 ราเงากลืนป่า</p></div></section>`;
}

// ---------- guide ----------
function vGuide() {
  const cyc = ['ไฟ', 'ลม', 'พิษ', 'ดิน', 'สายฟ้า', 'น้ำแข็ง', 'น้ำ', 'ไฟ'];
  return `<section class="sk navy pic">${topbar('คู่มือ', ['home'], '', false)}<div class="pbody gd">
  <h3 style="margin-top:0">การต่อสู้ 1 รอบ</h3><ul><li>วางแผน: สั่งฮีโร่ทีละตัว ตีธรรมดา สกิล อัลติ หรือตั้งรับ</li><li>กด ACTION: ฮีโร่ลงมือตามลำดับที่สั่ง ลำดับจึงสำคัญมาก</li><li>ช่วงศัตรู แล้วจบรอบ · บอสประกาศท่าใหญ่ล่วงหน้า</li><li>ตัวที่ไม่ได้สั่งจะตั้งรับเอง ตั้งรับรับดาเมจครึ่งเดียว</li></ul>
  <h3>พลังงานและแต้มทีม</h3><ul><li>ตีธรรมดาได้พลังงาน 20 · สกิลใช้พลังงานของตัวเอง 30</li><li>ความเร็วให้พลังงานตอนเริ่มด่าน</li><li>อัลติใช้แต้มทีม 3 แต้ม แต้มทีมเริ่ม 3 ได้ +1 ทุกรอบ เก็บได้สูงสุด 5</li></ul>
  <h3>ธาตุ</h3><div class="cyc">${cyc.map((e, i) => `<span style="border-color:${EL[e]};color:${EL[e]}">${e}</span>${i < cyc.length - 1 ? '→' : ''}`).join('')}</div><p class="hint">ลูกศรชี้ไปตัวที่แพ้ · แสง ⇄ มืด ชนะกันและกัน · ได้เปรียบ ×1.25 เสียเปรียบ ×0.8 · ไม่มีปฏิกิริยาธาตุ</p>
  <h3>สายคอมโบ 6 สาย</h3><ul>${LINE_ORDER.map(l => `<li><b style="color:${LC[LK[l]]}">สาย${l}</b> ${esc(LINE_INFO[l])}</li>`).join('')}</ul>
  <h3>ทำให้ฮีโร่เก่งขึ้น</h3><ul><li><b>เจมปรับสกิล</b> 4 ช่อง (ตีธรรมดา 1 · สกิล 2 · อัลติ 1) เปลี่ยนวิธีทำงานของท่า ทุกเม็ดมีราคา</li><li><b>ไอเทมยูนีค</b> ตัวละ 1 ชิ้น แหกกติกาให้ 1 ข้อแลกกับราคาที่เห็นชัด</li><li><b>ผังพรสวรรค์</b> ผังใย 126 จุด ฮีโร่ได้ 40 แต้ม ลงจุดหลักได้ 2 อัน</li><li>บันทึกบิลด์ได้ 3 ชุดต่อฮีโร่ เปลี่ยนได้ฟรีนอกด่าน</li></ul></div></section>`;
}

// ---------- drawer: gems and items ----------
function openDw(w) { ui.dw = w; $('#drawer').hidden = false; drawDw(); }
function closeDw() { ui.dw = null; $('#drawer').hidden = true; }
function drawDw() {
  const w = ui.dw; if (!w) return; const h = BC.H[w.id], c = cur(w.id), body = $('#dwB');
  if (w.kind === 'item') {
    $('#dwT').textContent = 'เลือกไอเทมยูนีค';
    const rec = (D.builds[w.id] || {}).unique;
    body.innerHTML = `<div class="lst"><button class="stk dark" data-act="iPut" data-v="">ไม่ถือไอเทม</button>${D.uniques.map(u => { const on = c.unique === u.name, open = w.open === u.name;
      return `<div class="gr${on ? ' now' : ''}${open ? ' open' : ''}"><button class="gh" data-act="dwOpen" data-v="${esc(u.name)}" aria-expanded="${open}">${itemIcon(u, 44)}<span><b>${esc(u.name)}</b>${u.name === rec ? '<span class="rec">แนะนำ</span>' : ''}${u.team ? ' <small>· ทั้งทีมใส่ได้ 1 ชิ้น</small>' : ''}</span><span></span><span class="gx">${esc(u.rule)}</span></button>
      <div class="gdet"><p><b>กฎใหม่:</b> ${esc(u.rule)}</p><p><b>ราคา:</b> ${esc(u.cost)}</p><p><i>เข้ากับ:</i> ${esc(u.fits)}</p><button class="stk gold" data-act="iPut" data-v="${esc(u.name)}"${on ? ' disabled' : ''}>${on ? 'ถืออยู่' : 'ถือไอเทมนี้'}</button></div></div>`; }).join('')}</div>`;
    return;
  }
  const { slot, i } = w, curN = c.gems[slot][i], recG = ((D.builds[w.id] || {}).gems || {})[slot] || [];
  $('#dwT').textContent = `เจมสำหรับ${BC.SLOT_TH[slot]} ช่อง ${i + 1}`;
  const rows = D.gems.map((g, k) => ({ g, k, why: BC.pickWhy(g, h, c, slot, i, c.tree), star: starOn(g, h) }));
  rows.sort((a, z) => (a.g.name === curN ? -1 : z.g.name === curN ? 1 : 0) || (!!a.why - !!z.why) || (z.star - a.star) || (GLINES.indexOf(a.g.line) - GLINES.indexOf(z.g.line)) || (a.k - z.k));
  const okN = rows.filter(r => !r.why).length, fl = ['ใส่ได้', 'ทั้งหมด', ...GLINES];
  const shown = rows.filter(r => w.line === 'ใส่ได้' ? !r.why || r.g.name === curN : w.line === 'ทั้งหมด' || r.g.line === w.line);
  body.innerHTML = `<div class="chips scroll fl" role="group">${fl.map(x => `<button class="chip${w.line === x ? ' on' : ''}" data-act="dwLine" data-v="${x}" aria-pressed="${w.line === x}">${x === 'ใส่ได้' ? `ใส่ได้ (${okN})` : x}</button>`).join('')}</div>
  <div class="lst">${curN ? `<button class="stk dark" data-act="gTake">ถอด ${esc(curN)} ออก</button>` : ''}${shown.map(({ g, why, star }) => { const hp = headParts(g), open = w.open === g.name, isCur = g.name === curN;
    return `<div class="gr${why && !isCur ? ' no' : ''}${isCur ? ' now' : ''}${open ? ' open' : ''}"><button class="gh" data-act="dwOpen" data-v="${esc(g.name)}" aria-expanded="${open}">${gemIcon(g, 44)}<span><b>${esc(g.name)}</b>${star ? '<i class="star">★</i>' : ''}${recG.includes(g.name) ? '<span class="rec">แนะนำ</span>' : ''}</span><small>${BC.KIND_TH[g.kind]} · ${esc(hp.cost)} · สาย${esc(g.line)}</small>${why && !isCur ? `<span class="why">${esc(why)}</span>` : `<span class="gx">${esc(g.effect)}</span>`}</button>
    <div class="gdet"><p>${esc(g.effect)}</p>${g.play ? `<p><i>เปลี่ยนการเล่น:</i> ${esc(g.play)}</p>` : ''}${g.worth ? `<p><i>คุ้มเมื่อ:</i> ${esc(g.worth)}</p>` : ''}<p><i>ใส่ได้:</i> ${esc(hp.fit || 'ท่าใดก็ได้')}</p>${hp.star ? `<p><i>★ ตรงสาย${esc(g.line)}:</i> ${esc(hp.star)}${star ? ' (ตัวนี้ได้)' : ' (ตัวนี้ไม่ได้)'}</p>` : ''}
    ${isCur ? '<p class="mute">ใส่อยู่ช่องนี้</p>' : why ? `<p class="bad">${esc(why)}</p>` : `<button class="stk gold" data-act="gPut" data-v="${esc(g.name)}">ใส่ช่องนี้</button>`}</div></div>`; }).join('') || '<p class="mute">ไม่มีเจมในกลุ่มนี้</p>'}</div>`;
}

// ---------- confirm dialog and effect viewer ----------
let dlgYes = null;
function confirmDo(text, yes, ok = 'ตกลง') { $('#dlgT').textContent = text; $('#dlgY').textContent = ok; dlgYes = yes; $('#dlg').hidden = false; $('#dlgY').focus(); }
function openFx(hid, slot) { const m = fxOf(hid, slot); if (!m) return; $('#fxT').textContent = `${BC.H[hid].name} · ${BC.SLOT_TH[slot]} · ${m.name}`; $('#fxF').src = `effects/${hid}/${slot}.html`; $('#fx').hidden = false; }
function closeFx() { $('#fx').hidden = true; $('#fxF').src = 'about:blank'; }

// ---------- actions ----------
const ACT = {
  heroLine: v => { ui.heroLine = v; render(); }, teamLine: v => { ui.teamLine = v; render(true); }, heroTab: v => { ui.heroTab = v; render(); },
  setPick: v => { const [id, k] = v.split('|'); bk(id).cur = +k; ui.tree = null; render(true); toast(`ใช้ชุดบิลด์ ${+k + 1}`); },
  teamToggle: v => { const i = S.team.indexOf(v); if (i >= 0) S.team.splice(i, 1); else if (S.team.length >= 4) return toast('ทีมเต็มแล้ว (4 ตัว) ไปที่จัดทีมเพื่อสลับ'); else S.team.push(v); render(true); toast(i >= 0 ? 'เอาออกจากทีมแล้ว' : 'ใส่ในทีมแล้ว'); },
  gemPick: v => { const [id, slot, i] = v.split('|'); openDw({ kind: 'gem', id, slot, i: +i, line: 'ใส่ได้', open: cur(id).gems[slot][+i] }); },
  itemPick: v => openDw({ kind: 'item', id: v, open: cur(v).unique }),
  dwLine: v => { ui.dw.line = v; drawDw(); }, dwOpen: v => { ui.dw.open = ui.dw.open === v ? null : v; drawDw(); },
  gPut: v => { const w = ui.dw; cur(w.id).gems[w.slot][w.i] = v; S.stats.gemPut++; render(true); toast('ใส่ ' + v + ' แล้ว'); },
  gTake: () => { const w = ui.dw; cur(w.id).gems[w.slot][w.i] = null; render(true); },
  iPut: v => { cur(ui.dw.id).unique = v || null; render(true); },
  dclose: () => closeDw(),
  gemRec: v => { const r = recSet(v), c = cur(v); c.gems = r.gems; c.unique = r.unique; render(true); toast('ใส่เจมตามชุดแนะนำแล้ว'); },
  gemClear: v => { const c = cur(v); c.gems = emptySet().gems; c.unique = null; render(true); },
  fx: v => { const [id, slot] = v.split('|'); openFx(id, slot); }, fxClose: () => closeFx(),
  tz: v => { const t = ui.tree.vb; if (v === 'fit') fitTree(true); else zoomAt(v === 'in' ? 1 / 1.4 : 1.4, t[0] + t[2] / 2, t[1] + t[3] / 2); },
  tTake: () => { const t = ui.tree, h = BC.H[t.id], c = cur(t.id), p = BC.planNode(h, c, c.tree, t.sel); if (p.why || !p.path) return toast(p.why || 'ไปไม่ถึง'); c.tree.push(...p.path); S.stats.treePts += p.path.length; save(); drawTree(); },
  tBack: () => { const t = ui.tree, c = cur(t.id); c.tree = BC.refund(BC.H[t.id], c.tree, t.sel); save(); drawTree(); },
  tRec: () => { cur(ui.tree.id).tree = recSet(ui.tree.id).tree; ui.tree.sel = null; save(); drawTree(); fitTree(); toast('ลงแต้มตามทางแนะนำแล้ว'); },
  tClear: () => confirmDo('ล้างแต้มผังพรสวรรค์ของชุดนี้ทั้งหมด?', () => { cur(ui.tree.id).tree = []; ui.tree.sel = null; save(); drawTree(); fitTree(); }, 'ล้างแต้ม'),
  slot: v => { const i = Math.min(+v, S.team.length); if (ui.teamSel === i || i >= S.team.length) ui.teamPick = true; ui.teamSel = i; render(true); },
  teamPick: () => { ui.teamPick = !ui.teamPick; render(true); }, whyToast: v => toast(v, 2600),
  optAuto: () => { const d = bsave() || { v: 1, opt: {} }; d.opt = d.opt || {}; d.opt.auto = !d.opt.auto; bwrite(d); render(true); },
  setMain: v => { if (!S.team.includes(v)) return; S.main = v; render(true); toast(BC.H[v].name + ' เป็นตัวหลักแล้ว'); },
  slotRm: v => { S.team.splice(+v, 1); ui.teamSel = Math.min(S.team.length, 3); render(true); },
  pick: v => {
    let sel = ui.teamSel == null ? S.team.length : ui.teamSel; const j = S.team.indexOf(v);
    if (j >= 0) { if (sel < S.team.length && sel !== j) [S.team[sel], S.team[j]] = [S.team[j], S.team[sel]]; else return toast('อยู่ในทีมแล้ว'); }
    else if (sel < S.team.length) S.team[sel] = v; else if (S.team.length < 4) S.team.push(v); else return toast('ทีมเต็มแล้ว แตะช่องที่อยากเปลี่ยนก่อน');
    ui.teamSel = S.team.length < 4 ? S.team.length : sel; render(true);
  },
  stTab: v => { ui.stTab = v; render(); }, zone: v => { ui.zone = v; ui.mapSide = 'zone'; render(true); }, mapSide: v => { ui.mapSide = v && ui.mapSide !== v ? v : null; render(true); },
  fight: v => {
    const z = ZONES.find(q => q.id === v); if (!z || !zoneOpen(z) || !S.team.length) return;
    const d = bsave() || { v: 1 }; d.opt = Object.assign({}, d.opt || {}, { team: S.team.slice(), main: mainOf(), boss: false, zone: z.id, bossDirect: false }); delete d.bt; bwrite(d); save();
    goFight(battleURL(z));
  },
  dpick: v => { ui.daily = v; render(true); },
  dfight: v => { const z = LV.ZONE[v]; if (!z || !z.daily || !zoneOpen(ZONES[1]) || !S.team.length) return;
    const d = bsave() || { v: 1 }; d.opt = Object.assign({}, d.opt || {}, { team: S.team.slice(), main: mainOf(), boss: false, zone: v, bossDirect: false }); delete d.bt; bwrite(d); save();
    goFight(battleURL({ id: v })); },
  pull: v => pull(+v), banner: v => { ui.banner = v; render(true); },
  rates: () => modal(`<h3>อัตรา (ตัวอย่าง)</h3><ul><li>แบนเนอร์เพิ่มเรท: ตัวเพิ่มเรท 3% · ฮีโร่ตัวอื่น 6% · ของอื่น 91% (ผงเจม หนังสือ EXP เหรียญ)</li><li>ครั้งที่ 90 ของแบนเนอร์เพิ่มเรทได้ตัวเพิ่มเรทแน่นอน</li><li>ซัมมอนปกติ: ฮีโร่ 9% ไม่นับการันตี</li><li>10 ครั้งได้ฮีโร่อย่างน้อย 1 ตัว</li></ul><p style="font-size:13px;color:#d9cdee;margin-bottom:10px">อัตราและราคายังไม่ได้ตัดสิน</p><button class="gbtn" data-act="hlpClose">ปิด</button>`),
  bagMat: v => { ui.bagMat = v; render(true); }, shopSel: v => { ui.shopSel = v; render(true); },
  bagUse: () => modal(`<h3>เลือกฮีโร่</h3><div class="faces" style="gap:10px;margin:8px 0 12px">${S.team.map(id => hcard(id, false, `data-act="bagGo" data-v="${id}"`)).join('')}</div><div class="row"><button class="wpill" data-act="bagGo" data-v="">ฮีโร่ทั้งหมด</button><button class="wpill" data-act="hlpClose">ปิด</button></div>`),
  bagGo: v => { $('#hlp').hidden = true; ui.heroTab = 'gems'; if (v) go('hero', v); else go('heroes'); }, resClose: () => { const r = document.querySelector('.res'); if (r) r.remove(); },
  bagTab: v => { ui.bagTab = v; render(); }, bagSel: v => { ui.bagSel = v; render(true); }, bagItem: v => { ui.bagItem = v; render(true); },
  misTab: v => { ui.misTab = v; render(); },
  claim: v => { const m = MIS.day.concat(MIS.week).find(q => q.id === v); if (!m || S.claimed[v] || m.prog() < m.goal) return; S.claimed[v] = 1; give(m.r); render(true); toast('ได้รับ ' + rewardTxt(m.r)); },
  buy: v => { const s = SHOP.find(q => q.id === v); if (!pay(s.p)) return toast(s.p.coin ? 'เหรียญไม่พอ' : 'คริสตัลไม่พอ'); give(s.g); render(true); toast('ซื้อ ' + s.t + ' แล้ว'); },
  mail: v => { ui.mail = v; render(true); },
  mailGet: v => { const m = MAIL.find(q => q.id === v); if (!m || !m.r || S.mailGot[v]) return; S.mailGot[v] = 1; give(m.r); render(true); toast('ได้รับ ' + rewardTxt(m.r)); },
  optFx: () => { const d = bsave() || { v: 1, opt: {} }; d.opt = d.opt || {}; d.opt.fx = d.opt.fx === false; bwrite(d); render(true); },
  optSpd: () => { const d = bsave() || { v: 1, opt: {} }; d.opt = d.opt || {}; d.opt.spd = d.opt.spd === 2 ? 1 : 2; bwrite(d); render(true); },
  resetHome: () => confirmDo('ล้างบิลด์ ทีม ภารกิจ และของตัวอย่างทั้งหมดในหน้าหลัก?', () => { S = sanitize(null); render(); toast('เริ่มใหม่แล้ว'); }, 'ล้าง'),
  resetBattle: () => confirmDo('ลบเซฟการต่อสู้ (ด่านที่เล่นค้างและสถิติ)?', () => { try { localStorage.removeItem(BKEY); } catch (e) {} render(); toast('ลบแล้ว'); }, 'ลบ'),
  help: v => showHelp(v), hlpClose: () => { $('#hlp').hidden = true; },
  heroMove: v => { const [id, s] = v.split('|'); ui.heroMove = s; render(true); showMove(id, s); },
  fxm: v => { $('#hlp').hidden = true; const [id, s] = v.split('|'); openFx(id, s); },
  heroFx: v => { const s = ui.heroMove || 'ult', m = fxOf(v, s) ? s : ['ult', 'skill', 'basic'].find(q => fxOf(v, q)); if (!m) return toast('ฮีโร่ตัวนี้ยังไม่มีเอฟเฟกต์ท่า'); if (EXT) open(`${PAGES}effects/${v}/${m}.html`, '_blank', 'noopener'); else openFx(v, m); },
  setNext: v => { const b = bk(v); b.cur = (b.cur + 1) % 3; ui.tree = null; render(true); toast(`ใช้ชุดบิลด์ ${b.cur + 1}`); },
  heroFilter: () => modal(`<h3>เลือกสาย</h3><div class="lchips">${['ทั้งหมด', ...LINE_ORDER].map(l => `<button class="ctab${ui.heroLine === l ? ' on' : ''}" data-act="heroLineSet" data-v="${l}">${l === 'ทั้งหมด' ? 'ทั้งหมด' : 'สาย' + l}</button>`).join('')}</div>`),
  heroLineSet: v => { ui.heroLine = v; $('#hlp').hidden = true; render(true); },
  treeRec: v => { cur(v).tree = recSet(v).tree; save(); render(true); toast('ลงแต้มตามทางแนะนำแล้ว'); },
  // story scenes (js/story.js): replay a zone's scenes; the ending only after a win (no spoilers)
  storyPlay: v => { if (!window.STORY) return; STORY.playAll(v, STORY.parts(v, (zrec(v).win | 0) > 0)); },
  storyOff: () => { STORY.setOff(!STORY.isOff()); render(true); toast(STORY.isOff() ? 'ปิดเนื้อเรื่องก่อนสู้แล้ว · ดูซ้ำได้ที่แผนที่' : 'เปิดเนื้อเรื่องก่อนสู้แล้ว'); },
  lvOpen: v => lvShow(v),
  lvBook: v => { const [id, k] = v.split('|'); if (!(S.mat[k] > 0)) return toast('ไม่มี' + MAT[k][0]); if (!LV.room(id)) return toast('ถึงเพดานเลเวลแล้ว ทะลวงขั้นก่อน');
    S.mat[k]--; const g = LV.gain(id, LV.BOOK[k]); lvShow(id); toast(g.lv > g.lv0 ? `เลเวลอัปเป็น ${g.lv}!` : `EXP +${fmt(LV.BOOK[k])}`) ; },
  lvFill: id => { let used = 0, g0 = LV.get(id).lv;
    for (let n = 0; n < 999; n++) { const room = LV.room(id); if (room <= 0) break;
      const k = ['exp3', 'exp2', 'exp1'].find(q => S.mat[q] > 0 && LV.BOOK[q] <= room) || ['exp1', 'exp2', 'exp3'].find(q => S.mat[q] > 0); if (!k) break;
      S.mat[k]--; LV.gain(id, LV.BOOK[k]); used++; }
    lvShow(id); toast(used ? `ใช้หนังสือ ${used} เล่ม · Lv ${g0} → ${LV.get(id).lv}` : 'ไม่มีหนังสือ EXP'); },
  lvAsc: id => { const r = LV.get(id), c = LV.ASC[r.asc + 1]; if (!LV.canAscend(id) || !c) return;
    if ((S.mat.stone | 0) < c.stone) return toast(`หินทะลวงไม่พอ (มี ${S.mat.stone | 0} ต้องใช้ ${c.stone})`); if (S.player.coin < c.coin) return toast('เหรียญไม่พอ');
    S.mat.stone -= c.stone; S.player.coin -= c.coin; LV.ascend(id); const u = LV.UNLOCK.find(([a]) => a === r.asc + 1); lvShow(id); toast(`ทะลวงขั้น ${r.asc + 1} แล้ว${u ? ' · ปลด' + u[1] : ''}`, 2600); },
  lvMax: () => { LV.setMax(!LV.isMax()); render(true); toast(LV.isMax() ? 'ทุกตัวเลเวล 80 (ทดสอบ)' : 'กลับเป็นเลเวลจริง'); },
  sndMute: () => { SND.set('mute', !SND.cfg.mute); render(true); SND.play('toggle'); },
  sndBoard: () => modal(sndBoard()),
  sndReal: () => { SND.setReal(!SND.real); render(true); SND.play('toggle'); },
  sndPlay: v => { const [g, i] = v.split('.').map(Number), x = SND.BOARD[g] && SND.BOARD[g][1][i]; if (x) SND.play(x[0], Object.assign({ force: true }, x[2] || {})); },
  dlgNo: () => { $('#dlg').hidden = true; dlgYes = null; }, dlgYes: () => { $('#dlg').hidden = true; const f = dlgYes; dlgYes = null; if (f) f(); }
};
document.addEventListener('click', e => {
  if (e.target.id === 'hlp') { $('#hlp').hidden = true; return; }
  const t = e.target.closest('[data-go],[data-act]'); if (!t || t.disabled) return;
  if (t.dataset.go) { e.preventDefault(); go(t.dataset.go, t.dataset.arg || null); return; }
  const f = ACT[t.dataset.act]; if (f) { e.preventDefault(); f(t.dataset.v ?? ''); }
});
document.addEventListener('change', e => { if (e.target.id === 'pname') { S.player.name = e.target.value.trim().slice(0, 16) || 'ผู้พิทักษ์ป่า'; save(); toast('บันทึกชื่อแล้ว'); } });
addEventListener('keydown', e => { const rb = e.target.closest && e.target.closest('[role=button][data-act]'); if (rb && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); rb.click(); return; } if (e.key !== 'Escape') return; if (!$('#hlp').hidden) $('#hlp').hidden = true; else if (!$('#fx').hidden) closeFx(); else if (!$('#dlg').hidden) ACT.dlgNo(); else if (document.querySelector('.res')) ACT.resClose(); else if (ui.dw) closeDw(); });
addEventListener('hashchange', () => render());
window.__home = () => ({ view: view.name, arg: view.arg, team: S.team.slice(), player: Object.assign({}, S.player), builds: Object.keys(S.builds).length, tree: ui.tree && cur(ui.tree.id).tree.length, mat: Object.assign({}, S.mat) });

// ---------- sound (js/sfx.js; owner 2026-12-20 picked "เสียงในเกม") ----------
// A tap plays the sound of what it did. Actions in SND_OUT compare the state before and after the tap, so a refused tap
// (not enough stones, a tree node out of reach…) says "no" instead. Music waits for the owner's files (js/sfx.js BGM).
const SND = window.SFX || { play() { return false; }, set() {}, music() {}, cfg: { mute: true, sfx: 0, bgm: 0 }, BOARD: [], hasMusic: () => false };
const SND_ACT = { gPut: 'gem', gemRec: 'gem', gTake: 'gem_off', gemClear: 'gem_off', iPut: 'item', tBack: 'node_off', tRec: 'node', treeRec: 'node', pull: 'summon',
  teamToggle: 'select', pick: 'select', slot: 'select', setMain: 'select', zone: 'select', slotRm: 'close', teamPick: 'tab',
  heroTab: 'tab', stTab: 'tab', bagTab: 'tab', misTab: 'tab', heroLine: 'tab', teamLine: 'tab', dwLine: 'tab', dwOpen: 'tab', setPick: 'tab', setNext: 'tab',
  heroLineSet: 'tab', banner: 'tab', mapSide: 'tab', dpick: 'tab', heroMove: 'tab', tz: 'tab', bagMat: 'tab', bagSel: 'tab', bagItem: 'tab', shopSel: 'tab', mail: 'tab',
  help: 'open', rates: 'open', bagUse: 'open', heroFilter: 'open', lvOpen: 'open', fx: 'open', heroFx: 'open', fxm: 'open', gemPick: 'open', itemPick: 'open',
  storyPlay: 'open', sndBoard: 'open', whyToast: 'no', bagGo: 'page',
  hlpClose: 'close', dclose: 'close', fxClose: 'close', dlgNo: 'close', resClose: 'close',
  optFx: 'toggle', optSpd: 'toggle', optAuto: 'toggle', storyOff: 'toggle', lvMax: 'toggle', sndPlay: null, sndMute: null, sndReal: null, fight: null, dfight: null };
const sndLv = id => { const g = LV.get(id), lv = g.lv, xp = g.exp; return () => { const n = LV.get(id); return n.lv > lv ? 'levelup' : n.exp !== xp ? 'exp' : 'no'; }; };
const sndGot = ok => { const k = () => JSON.stringify([S.player, S.mat, S.claimed, S.mailGot]), k0 = k(); return () => k() !== k0 ? ok : 'no'; };
const SND_OUT = {
  tTake: () => { const n = ui.tree ? cur(ui.tree.id).tree.length : 0; return () => ui.tree && cur(ui.tree.id).tree.length > n ? 'node' : 'no'; },
  lvBook: v => sndLv(v.split('|')[0]), lvFill: v => sndLv(v), lvAsc: v => { const a = LV.get(v).asc; return () => LV.get(v).asc > a ? 'ascend' : 'no'; },
  claim: () => sndGot('reward'), mailGet: () => sndGot('reward'), buy: () => sndGot('coin') };
document.addEventListener('click', e => {
  const tg = e.target;
  if (tg.closest('#story')) { SND.play(tg.closest('.ssk') ? 'tap' : 'story'); return; }
  if (tg.id === 'hlp') { SND.play('close'); return; }
  const t = tg.closest('[data-go],[data-act],button,a[href]'); if (!t || t.disabled) return;
  if (t.dataset.go) { SND.play(t.dataset.go === 'home' ? 'back' : 'page'); return; }
  const a = t.dataset.act, v = t.dataset.v ?? '';
  if (a && SND_OUT[a]) { const after = SND_OUT[a](v); setTimeout(() => SND.play(after()), 0); return; }
  if (a && a in SND_ACT) { if (SND_ACT[a]) SND.play(SND_ACT[a]); return; }
  SND.play('tap');
}, true);
document.addEventListener('input', e => { const id = e.target.id; if (id !== 'vSfx' && id !== 'vBgm') return;
  const v = +e.target.value / 100; SND.set(id === 'vSfx' ? 'sfx' : 'bgm', v); const o = e.target.nextElementSibling; if (o) o.textContent = Math.round(v * 100); });
document.addEventListener('change', e => { if (e.target.id === 'vSfx') SND.play('select', { force: true }); });
function goFight(u) { if (SND.play('start', { force: true })) setTimeout(() => { location.href = u; }, 260); else location.href = u; }
function sndRows(tg) {
  if (!window.SFX) return ''; const c = SND.cfg, pc = x => Math.round(x * 100), ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1);
  const vol = (id, v, lab) => `<input type="range" class="vol" id="${id}" min="0" max="100" step="5" value="${pc(v)}" aria-label="${lab}"><b class="vv">${pc(v)}</b>`;
  return `<div class="opt"><div class="tx">เสียง<small>ปิดแล้วเงียบทั้งเกม${ios ? ' · iPhone ที่เปิดโหมดเงียบอยู่จะไม่มีเสียง' : ''}</small></div>${tg('sndMute', !c.mute)}</div>
  <div class="opt"><div class="tx">เสียงเอฟเฟกต์<small>ปุ่ม สั่งท่า ตีโดน ชนะ แพ้</small></div>${vol('vSfx', c.sfx, 'ระดับเสียงเอฟเฟกต์')}</div>
  ${'real' in SND ? `<div class="opt"><div class="tx">เสียงจริง<small>${SND.real ? 'เสียงอัดจริง (ตีโดน เวทธาตุ ดาบ เหรียญ ฯลฯ)' : 'ปิดอยู่: ใช้เสียงสังเคราะห์แบบเดิม'}</small></div>${tg('sndReal', SND.real)}</div>` : ''}
  <div class="opt"><div class="tx">เพลง<small>${SND.hasMusic() ? 'หน้าหลัก ฉากสู้ ห้องบอส' : 'ยังไม่มีเพลง รอไฟล์เพลงที่เจนจากพรอมต์'}</small></div>${vol('vBgm', c.bgm, 'ระดับเพลง')}</div>
  <div class="opt"><div class="tx">ฟังเสียงทั้งหมด<small>แตะฟังทีละเสียง เสียงไหนแปลกบอกชื่อปุ่มได้เลย</small></div><button class="stk dark" data-act="sndBoard">ฟัง</button></div>`;
}
function sndBoard() {
  return `<h3>เสียงในเกม</h3><div class="sbw">${SND.BOARD.map(([g, L], gi) => `<h4>${esc(g)}</h4><div class="sbd">${L.map((x, i) =>
    `<button class="sbb" data-act="sndPlay" data-v="${gi}.${i}">${esc(x[1])}</button>`).join('')}</div>`).join('')}<p class="sndcr">เสียงจริงจากชุดเสียงฟรี CC0 (Kenney, OpenGameArt) และ "Oculus Audio Pack 01" by Oculus VR, LLC, CC BY 4.0 · รายละเอียดใน CREDITS_AUDIO.md</p></div><button class="gbtn" data-act="hlpClose">ปิด</button>`;
}

// ---------- start ----------
function start(saved) {
  let st = saved && saved.v === 1 ? saved : null;
  if (!st) try { st = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  S = sanitize(st);
  const hot = window.claude && window.claude.hot; if (hot && hot.snapshot) hot.snapshot(() => S);
  const got = LV.takeInbox(); if (got) { give(got); save(); setTimeout(() => toast('ได้ของจากการต่อสู้: ' + rewardTxt(got), 3600), 300); }   // battle rewards (js/level.js inbox)
  render(); SND.music('lobby');
}
Promise.all([fetch('data/build_th.json').then(r => r.json()), fetch('effects/effects.json').then(r => r.json()).catch(() => [])]).then(([d, fx]) => {
  D = d; window.__D = d; BC.init(D); BC.lim = lvLim; fx.forEach(e => (FX[e.id] = e));
  ORDER = LINE_ORDER.flatMap(l => D.heroes.filter(h => h.lines[0] === l).map(h => h.id)); D.heroes.forEach(h => { if (!ORDER.includes(h.id)) ORDER.push(h.id); });
  D.talent_tree.regions.forEach(r => (REGNAME[r.id] = r.name));
  gemDefs();
  const hot = window.claude && window.claude.hot;
  if (hot && hot.ready) hot.ready(start); else start((hot && hot.data) || null);
}).catch(err => { $('#app').innerHTML = '<section class="scr"><div class="body"><p class="bad">โหลดข้อมูลเกมไม่ได้</p></div></section>'; console.error(err); });
})();
