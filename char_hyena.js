/* =====================================================================
   TOTEM LEGEND — RIFT CORSAIR HYENA (hero #18, the rift: no land) — 12 Tails style
   Character module. Loaded only when the hyena is played (?char=hyena); index.html calls installHyena().
   Design + numbers: HYENA_SKILLS_TH.md (skills, drafted for the 'Painted Jester' look) · look: design 13 Rift Corsair
   (HYENA_LOOK_PROMPTS_TH.md 'เลือกแล้ว: แบบ 13'; owner 2026-11-28 21:35) · built 2026-11-29 (owner 'สร้างไฮยีน่าเลย').

     Basic · Fool of the Rift — crystal stiletto stabs, SHADOW TROUPE (his shadow rises as doubles: 1 + LUK / 25, max 4;
             every hit he lands, each double strikes the same target ×0.3, from behind = ignores DEF), Cackle, Iron Stomach,
             Switcheroo (+ Shadow Confetti), Voice Mimic, Jester's Luck
     A · Laughing Assassin (ATK) — STARES 0–3 per target (A hits from the front, once a cast per target, 8 s) → 3 = Spellbound
             (root; bosses: Exposed) → 'from behind' (Spellbound / Exposed, out of Shadow Melt, Backflip landing, a target
             hitting a decoy, a lured monster's first hit) = ignores DEF + the skill's own bonus
     B · Shadow Chaser (MATK; stolen skills follow their source: physical = ATK, magic = MATK) — 5 land pockets (+ the Rift
             pocket) hold stolen skills (Mimic), pocket buttons ybP1–ybP6, Auto Shadow Spell: LAUGHS per caster (him + each
             double, own counters) → every N laughs the caster's next pocket fires by itself; 3 masks on enemies
     C · Rift Ringmaster — 12 nodes, each tied to the Basic / A / B skill of the same row

   Two-way hero: A = ATK, B = MATK, Basic branch = the higher, normal attack = ATK.
   Owner's rules: no percent effects (flat numbers, ×n powers, counters instead of chances).
   Doubles' hits = clone hits (o.dot + o._clone like the monkey's swarm copies): no runes / gems / items / pets, no crit, no miss,
   never counted by boss mechanics, KO × their share; their laughs go to their own counters only.
   ===================================================================== */

/* ---------------------------------------------------------------------
   1. BALANCE
   --------------------------------------------------------------------- */
const HY_BAL={
  troupe:{per:25,cap:4,capC:5,copy:.3,ambush:.6,flip2:.5,carn:.45,carnTmp:2,dmgMax:6,ring:58},
  stare:{life:8,lock:3},
  auto:{gapK:.25,max:6,bPts:12,dipK:5},
  mask:{T:10},
  steal:{lvMul:[.6,.7,.8,.9,1],
    shape:{single:{m:3.0,cd:6,mp:12,mpP:7},line:{m:2.2,cd:8,mp:14,mpP:8},cone:{m:2.2,cd:8,mp:14,mpP:8},
      self:{m:1.8,cd:10,mp:16,mpP:10},ground:{m:1.8,cd:10,mp:16,mpP:10},zone:{m:2.0,cd:14,mp:20,mpP:12},heal:{m:1.5,cd:10,mp:16,mpP:16}}},
  sk:{
    // ---- Basic · Fool of the Rift
    ynTwirl:{chain:[2,3,3,4],hit:1.0,fin:[1.2,1.3,1.45,1.6]},
    ynTroupe:{T:[10,14,18,22,26],cd:35,mp:25},
    ynCackle:{R:170,cut:[.3,.4,.5],T:6,flinch:.5,cd:[14,13,12],mp:12},
    ynStomach:{hp:[.6,.8,1.0],sp:[2,3,4],win:5,gap:.5},
    ynSwitch:{cd:[12,10,8],mp:10,back:160,decoy:2,R:170,inv:.4,range:320},
    ynConfetti:{dmg:[1.6,2.2],R:110,hits:3},
    ynVoice:{R:[450,600],n:[6,8],T:3,cd:20,mp:14},
    ynLuck:{luk:[2,4,6,8]},
    // ---- A · Laughing Assassin
    yaMock:{dmg:[1.0,1.15,1.3,1.45],cd:4,mp:8,range:120},
    yaEye:{sb:[1.5,2,2.5],ex:[3,3.5,4]},
    yaFlip:{dmg:[2.0,2.2,2.4,2.6],cd:8,mp:12,range:200},
    yaFeint:{decoy:2},
    yaMelt:{T:[4,5,6],boss:1.5,mv:40,cd:[18,16,14],mp:14},
    yaAmbush:{dmg:[1.5,2.2]},
    yaBite:{dmg:[2.4,2.8,3.2],sb:2.0,crack:.3,crackT:8,cd:10,mp:16,range:70},
    yaMarrow:{hp:[2,3],sp:[6,10]},
    yaJuggle:{dmg:[1.1,1.3,1.5],n:3,len:320,fan:.26,cd:9,mp:14,range:320},
    yaReturn:{dmg:[.6,.8]},
    yaExec:{dmg:[.8,.95,1.1],n:5,per:.6,cd:14,mp:20,range:220},
    yaLast:{every:[10,8]},
    yaUlt:{n:14,per:5,R:260,T:2.2,dmg:[.7,.9],fin:[4.0,5.0],cd:60,mp:50},
    yaBow:{},
    // ---- B · Shadow Chaser
    ybMimic:{stare:.6,win:4,cd:6,mp:10,range:300},
    ybAuto:{N:[6,5,5,4,4],mul:[.6,.65,.7,.75,.8],joker:1.5,healGap:2},
    ybWeep:{dmg:[1.3,1.6,1.9],R:170,cut:.5,cd:8,mp:12},
    ybAudience:{flat:[.6,1.0]},
    ybEncore:{every:[4,3]},
    ybScorn:{dmg:[1.6,1.9,2.2],R:110,cut:.3,cd:10,mp:14,range:300},
    ybSmear:{R:160,n:2},
    ybSleep:{dmg:[1.0,1.2,1.4],R:150,gap:.4,cd:12,mp:16,range:320},
    ybYawn:{slow:2},
    ybFeint:{dmg:[1.2,1.5,1.8],R:120,lure:200,T:2.5,cd:16,mp:18,range:320},
    ybClap:{laugh:2,fast:5},
    ybMirror:{T:1.5,dmg:[2.0,2.6],cd:16,mp:12},
    ybPride:{matk:[6,10,14]},
    ybUlt:{R:300,beats:12,gap:.25,pow:[.7,.9],fin:[2.5,3.2],cd:60,mp:50},
    ybStand:{},
    // ---- C · Rift Ringmaster
    yxTroupe:{},yxMock:{},yxPocket:{},
    yxSilence:{T:6,ko:3},
    yxPack:{cd:20,mp:18,range:260,boss:2},
    yxHouse:{},
    yxBody:{cd:40,inv:.8},
    yxFlip:{},
    yxDouble:{every:3},
    yxCarnival:{T:15,cd:90,mp:40},
    yxJoke:{dmg:5.0,per:1.0,delay:1.2,cdr:20,cd:50,mp:40,range:260},
    yxFaces:{dmg:2.0,R:300,T:8,cd:50,mp:40}
  }
};
const HB=HY_BAL.sk;
const yX=n=>'ATK×'+(+n).toFixed(2).replace(/0+$/,'').replace(/\.$/,'');
const yM=n=>'MATK×'+(+n).toFixed(2).replace(/0+$/,'').replace(/\.$/,'');
const yB=n=>'ATK / MATK×'+(+n).toFixed(2).replace(/0+$/,'').replace(/\.$/,'');

/* ---------------------------------------------------------------------
   2. STOLEN SKILLS (HYENA_SKILLS_TH.md 'ท่าที่ขโมยได้' — 2 per other hero, power by SHAPE, never the source's numbers)
      land: 0 Norse · 1 Greek · 2 Egypt · 3 Japan · 4 Aztec (the auto order); p = physical (ATK, can miss when pressed) else magic
   --------------------------------------------------------------------- */
const HY_LANDS=[{k:'vik',n:'นอร์ส',tro:'ลูกปัดรูนเงิน',c:'#cfe2f4'},{k:'grk',n:'กรีก',tro:'ใบลอเรลทอง',c:'#ffd56a'},{k:'egy',n:'อียิปต์',tro:'สคารับสีฟ้า',c:'#6fd0ff'},
  {k:'jpn',n:'ญี่ปุ่น',tro:'กระดิ่งทอง',c:'#ffc23a'},{k:'azt',n:'แอซเท็ก',tro:'ขนนกแดงเหลือง',c:'#ff7a3a'},{k:'rift',n:'รอยแยก',tro:'คริสตัลรอยแยก',c:'#c08aff'}];
const HY_ST=[
 {id:'wAxe',h:'หมาป่า',land:0,n:'Axe Cyclone',s:'self',p:1,el:'blood',R:140,hits:5,T:1},
 {id:'wBliz',h:'หมาป่า',land:0,n:'Blizzard',s:'zone',p:0,el:'ice',R:150,T:3,x:'slow'},
 {id:'rFist',h:'แรด',land:0,n:'Revenge Fist',s:'cone',p:1,el:'earth',R:150,x:'push'},
 {id:'rSky',h:'แรด',land:0,n:'Skybreaker Fist',s:'ground',p:1,el:'ice',R:130,W:.5,x:'slow'},
 {id:'oBolt',h:'นกฮูก',land:0,n:'Piercing Bolt',s:'line',p:1,el:'white',L:380},
 {id:'oVol',h:'นกฮูก',land:0,n:'Skyfall Volley',s:'ground',p:0,el:'ice',R:140,W:.5},
 {id:'vGung',h:'อีกา',land:0,n:'Gungnir Throw',s:'line',p:1,el:'star',L:400},
 {id:'vRune',h:'อีกา',land:0,n:'Rune Circle',s:'ground',p:0,el:'moon',R:130,W:.6,x:'slow'},
 {id:'sSun',h:'แกะทองคำ',land:1,n:'Sunbeam of Apollo',s:'self',p:0,el:'holy',R:200},
 {id:'sRam',h:'แกะทองคำ',land:1,n:'Golden Ram',s:'line',p:0,el:'gold',L:340,x:'push'},
 {id:'lSup',h:'สิงโต',land:1,n:'Olympian Suplex',s:'single',p:1,el:'white',x:'splash',R:100},
 {id:'lSky',h:'สิงโต',land:1,n:'Sky Strike',s:'ground',p:0,el:'thunder',R:120,W:.4},
 {id:'zLava',h:'มังกรเตาหลอม',land:1,n:'Lava Geyser',s:'ground',p:1,el:'fire',R:130,W:.4,x:'burn'},
 {id:'zSpike',h:'มังกรเตาหลอม',land:1,n:'Stone Spike',s:'single',p:0,el:'earth',x:'splash',R:60},
 {id:'hFlop',h:'ฮิปโป',land:2,n:'Belly Flop',s:'self',p:1,el:'water',R:160},
 {id:'hWave',h:'ฮิปโป',land:2,n:'Nile Wave',s:'cone',p:0,el:'water',R:260,wide:1,x:'push'},
 {id:'bLoc',h:'บาสเตต',land:2,n:'Plague of Locusts',s:'zone',p:0,el:'star',R:140,T:3},
 {id:'bSiph',h:'บาสเตต',land:2,n:'Soul Siphon',s:'single',p:0,el:'soul',x:'drain'},
 {id:'aAnkh',h:'อานูบิส',land:2,n:'Meteor Ankh',s:'ground',p:1,el:'dust',R:130,W:.5},
 {id:'aHook',h:'อานูบิส',land:2,n:'Soul Hook',s:'line',p:1,el:'dark',L:260,x:'pull'},
 {id:'cWind',h:'แมวโรนิน',land:3,n:'Crescent Wind',s:'line',p:1,el:'sakura',L:320},
 {id:'cDrop',h:'แมวโรนิน',land:3,n:'Sky Drop',s:'ground',p:1,el:'ember',R:150,W:.4},
 {id:'kOrb',h:'จิ้งจอก',land:3,n:'Foxfire Orb',s:'single',p:0,el:'sakura',x:'burn'},
 {id:'kBeam',h:'จิ้งจอก',land:3,n:'Moon Mirror Beam',s:'line',p:0,el:'moon',L:380},
 {id:'dWave',h:'มังกรคราม',land:3,n:'Hundred Waves',s:'cone',p:1,el:'water',R:150,hits:6},
 {id:'dPalm',h:'มังกรคราม',land:3,n:'Thunder Seal Palm',s:'single',p:0,el:'thunder',x:'chain'},
 {id:'gSplit',h:'ลิงหิมะ',land:3,n:'Mountain Splitter',s:'cone',p:1,el:'gold',R:180},
 {id:'gCave',h:'ลิงหิมะ',land:3,n:'Water Curtain Cave',s:'zone',p:1,el:'water',R:140,T:4,x:'slow'},
 {id:'jTalon',h:'จากัวร์',land:4,n:'Twin Talon Dance',s:'cone',p:1,el:'blood',R:130,hits:6},
 {id:'jHor',h:'จากัวร์',land:4,n:'Black Horizon',s:'cone',p:0,el:'dark',R:260,wide:1},
 {id:'xSweep',h:'จระเข้',land:4,n:'Crescent Sweep',s:'cone',p:1,el:'earth',R:170},
 {id:'xRoll',h:'จระเข้',land:4,n:'Death Roll',s:'single',p:1,el:'blood',hits:4,x:'slow'},
 {id:'aSaw',h:'แอกโซลอเติล',land:4,n:'Water Saw',s:'line',p:0,el:'sakura',L:360},
 {id:'aDrop',h:'แอกโซลอเติล',land:4,n:'Healing Drop',s:'heal',p:0,el:'sakura'}];
const HY_STI={};for(const t of HY_ST)HY_STI[t.id]=t;
/* the two standard pocket sets the bench uses (doc 'บาลานซ์ + เทสต์ตอนสร้าง'), one skill per land in land order */
const HY_SET={m:['wBliz','sRam','bLoc','kOrb','jHor'],p:['wAxe','lSup','aAnkh','gSplit','xRoll']};
const HY_SHAPE_TH={single:'เป้าเดียว',line:'แนวตรง',cone:'กรวยหน้า',self:'วงรอบตัว',ground:'วงที่พื้น',zone:'พื้นที่ค้าง',heal:'ฮีล'};
const HY_X_TH={slow:'สโลว์',push:'ผลัก',pull:'ดึงตัวแรก',burn:'ไฟไหม้ต่อเนื่อง',chain:'เด้งต่อ 2 ตัว',splash:'กระเด็นรอบเป้า',drain:'ดูดเลือด'};
const HY_PK=['ybP1','ybP2','ybP3','ybP4','ybP5','ybP6'];

/* ---------------------------------------------------------------------
   3. SKILL DATA
   --------------------------------------------------------------------- */
const HY_DEFS=[
 // ---------------- BASIC · FOOL OF THE RIFT ----------------
 {key:'ynTwirl',id:'HY-N01',name:'Stiletto Twirl',br:'basic',row:1,max:4,passive:1,d:'(ตีปกติ) แทงมีดสติเลตโตคริสตัลรัว จังหวะสุดท้ายหมุนมีดบนปลายนิ้วแล้วแทงหมุน (อัปสลับเลเวลกับ Shadow Troupe)',lv:i=>[`ต่อ ${HB.ynTwirl.chain[i-1]} จังหวะ · จังหวะสุดท้าย ${yX(HB.ynTwirl.fin[i-1])}`]},
 {key:'ynTroupe',id:'HY-N02',name:'Shadow Troupe',br:'basic',row:1,max:5,type:'self',d:'เงาของเราลุกขึ้นเป็นร่างเงา (1 ร่าง + 1 ทุก LUK 25 สูงสุด 4) ทุกครั้งที่เราตีโดน ทุกร่างตีตามเป้าเดียวกันจากด้านหลัง (ไม่สน DEF) · ร่างเงาโดนตีไม่ได้ · ถ้ามี Auto Shadow Spell แต่ละร่างนับฮาและออโต้ท่าขโมยของตัวเอง',lv:i=>[`ร่างตีตาม ×${HY_BAL.troupe.copy} ของการตีครั้งนั้น`,`อยู่ ${HB.ynTroupe.T[i-1]} วิ`,`Cooldown ${HB.ynTroupe.cd} วิ`]},
 {key:'ynCackle',id:'HY-N03',name:"Hyena's Cackle",br:'basic',row:2,max:3,type:'self',d:'หัวเราะคิกคักแบบไฮยีน่า ศัตรูรอบตัวชะงักและใจเสีย ตีเบาลง (ท่าขัดจังหวะท่าเดียวของสาย Basic)',lv:i=>[`รัศมี ${HB.ynCackle.R} · ศัตรู ATK / MATK −เลเวล×${HB.ynCackle.cut[i-1]} นาน ${HB.ynCackle.T} วิ`,`Cooldown ${HB.ynCackle.cd[i-1]} วิ`]},
 {key:'ynStomach',id:'HY-N04',name:'Iron Stomach',br:'basic',row:2,max:3,passive:1,d:'(Passive) ไฮยีน่ากินได้ทุกอย่าง: ศัตรูที่เราตีภายใน 5 วิตายลง ฟื้น HP และ SP (ไม่ถี่กว่าทุก 0.5 วิ)',lv:i=>[`HP + เลเวล×${HB.ynStomach.hp[i-1]} · SP +${HB.ynStomach.sp[i-1]}`]},
 {key:'ynSwitch',id:'HY-N05',name:'Switcheroo',br:'basic',row:3,max:3,type:'melee',d:'สลับที่กับร่างเงาที่ยืนหลังเป้า (โผล่หลังเป้าทันที) ร่างที่สลับไปยืนที่จุดเดิมเป็นตัวล่อ 2 วิ · ไม่มีร่าง = สลับกับเงาตัวเองถอยหลัง 160 · ล่องหน 0.4 วิ',lv:i=>[`ตัวล่อ ${HB.ynSwitch.decoy} วิ`,`Cooldown ${HB.ynSwitch.cd[i-1]} วิ`]},
 {key:'ynConfetti',id:'HY-N06',name:'Shadow Confetti',br:'basic',row:3,max:2,passive:1,enh:'ynSwitch',pre:[['ynSwitch',1]],d:'(ต่อยอด Switcheroo) ตัวล่อหมดเวลาหรือโดนตีครบ 3 ครั้ง ระเบิดเป็นพลุข้าวหลามตัดขาวดำ',lv:i=>[`${yB(HB.ynConfetti.dmg[i-1])} รัศมี ${HB.ynConfetti.R} (ใช้ค่าที่สูงกว่า)`]},
 {key:'ynVoice',id:'HY-N07',name:'Voice Mimic',br:'basic',row:4,max:2,type:'self',d:'เลียนเสียงร้องของมอน มอนรอบตัวเดินมาหาเรา 3 วิ (ไม่ดึงบอสหรือมินิบอส) · มอนที่ถูกหลอกโดนตีครั้งแรกนับเป็นแทงหลัง (สาย A)',lv:i=>[`รัศมี ${HB.ynVoice.R[i-1]} · สูงสุด ${HB.ynVoice.n[i-1]} ตัว`,`Cooldown ${HB.ynVoice.cd} วิ`]},
 {key:'ynLuck',id:'HY-N08',name:"Jester's Luck",br:'basic',row:4,max:4,passive:1,d:'(Passive) ดวงตัวตลก: LUK เพิ่ม ถึงเกณฑ์ร่างเงา 25 / 50 / 75 เร็วขึ้น',lv:i=>[`LUK +${HB.ynLuck.luk[i-1]}`]},
 // ---------------- A · LAUGHING ASSASSIN ----------------
 {key:'yaMock',id:'HY-A01',name:'Mocking Stab',br:'A',row:1,max:4,type:'melee',d:'พุ่งสั้น ๆ แทงเย้ยใส่หน้า 2 ที · จ้อง +1 (อัปสลับเลเวลกับ Backflip Stab)',lv:i=>[`${yX(HB.yaMock.dmg[i-1])} × 2`,`Cooldown ${HB.yaMock.cd} วิ`]},
 {key:'yaEye',id:'HY-A02',name:'Evil Eye',br:'A',row:2,max:3,passive:1,d:'(Passive) ท่าสาย A ที่โดนเป้าจากด้านหน้าให้จ้อง +1 (ท่าละครั้งต่อเป้า อยู่ 8 วิ) ครบ 3 จ้อง = ตะลึงงัน ขยับไม่ได้ (บอสได้ "เผยจุดตาย" แทน) · จบแล้วเป้านั้นรับจ้องไม่ได้ 3 วิ',lv:i=>[`ตะลึงงัน ${HB.yaEye.sb[i-1]} วิ · เผยจุดตาย ${HB.yaEye.ex[i-1]} วิ`]},
 {key:'yaFlip',id:'HY-A03',name:'Backflip Stab',br:'A',row:3,max:4,type:'melee',pre:[['yaMock',1]],d:'ตีลังกาข้ามหัวเป้า ลงหลังเป้าแล้วแทง = แทงหลังเสมอ (ไม่สน DEF) · ระหว่างลอยไม่โดนตี',lv:i=>[`${yX(HB.yaFlip.dmg[i-1])}`,`Cooldown ${HB.yaFlip.cd} วิ`]},
 {key:'yaFeint',id:'HY-A04',name:'Somersault Feint',br:'A',row:3,max:2,passive:1,enh:'yaFlip',pre:[['yaFlip',1]],d:'(ต่อยอด Backflip Stab) ร่างเงาโผล่ยืนตรงจุดที่เรากระโดดแล้วจ้องหน้าเป้า = จ้อง +1',lv:i=>[i>1?`จ้อง +1 · ร่างนั้นยืนล่อ ${HB.yaFeint.decoy} วิ`:'จ้อง +1']},
 {key:'yaMelt',id:'HY-A05',name:'Shadow Melt',br:'A',row:4,max:3,type:'self',d:'จมลงเป็นเงาบนพื้น มอนมองไม่เห็นและเลิกไล่ (บอสหาไม่เจอ 1.5 วิ) เดินเร็วขึ้น · ตีครั้งแรกตอนโผล่ = แทงหลังและคริแน่นอน',lv:i=>[`ซ่อน ${HB.yaMelt.T[i-1]} วิ · เดิน +${HB.yaMelt.mv}`,`Cooldown ${HB.yaMelt.cd[i-1]} วิ`]},
 {key:'yaAmbush',id:'HY-A06',name:'Ambush',br:'A',row:4,max:2,passive:1,enh:'yaMelt',pre:[['yaMelt',1]],d:'(ต่อยอด Shadow Melt) ตีครั้งแรกตอนโผล่แรงขึ้น และร่างเงาตีตามครั้งนั้นแรง ×0.6 แทน ×0.3',lv:i=>[`+${yX(HB.yaAmbush.dmg[i-1])}`]},
 {key:'yaBite',id:'HY-A07',name:'Bone-Crusher Bite',br:'A',row:5,max:3,type:'melee',d:'งับด้วยกรามไฮยีน่า · ถ้าเป้าตะลึงงันหรือเผยจุดตาย (= จากด้านหลัง): แรงขึ้นมาก กระดูกร้าว DEF ลดลง 8 วิ และใช้สถานะตะลึงงันไป',lv:i=>[`${yX(HB.yaBite.dmg[i-1])} · ตอนตะลึงงัน +${yX(HB.yaBite.sb)}`,`กระดูกร้าว DEF −เลเวล×${HB.yaBite.crack}`,`Cooldown ${HB.yaBite.cd} วิ`]},
 {key:'yaMarrow',id:'HY-A08',name:'Marrow Feast',br:'A',row:5,max:2,passive:1,enh:'yaBite',pre:[['yaBite',1]],d:'(ต่อยอด Bone-Crusher Bite) กัดตอนเป้าตะลึงงัน ดูดไขกระดูก ฟื้น HP และ SP',lv:i=>[`HP + เลเวล×${HB.yaMarrow.hp[i-1]} · SP +${HB.yaMarrow.sp[i-1]}`]},
 {key:'yaJuggle',id:'HY-A09',name:'Knife Juggle',br:'A',row:6,max:3,type:'melee',d:'โยนมีดคริสตัล 3 เล่มเป็นพัด เล่มละโดนตัวแรก · ทุกตัวที่โดนได้จ้อง +1 (สร้างจ้องจากระยะไกล)',lv:i=>[`เล่มละ ${yX(HB.yaJuggle.dmg[i-1])} ไกล ${HB.yaJuggle.len}`,`Cooldown ${HB.yaJuggle.cd} วิ`]},
 {key:'yaReturn',id:'HY-A10',name:'Returning Knives',br:'A',row:6,max:2,passive:1,enh:'yaJuggle',pre:[['yaJuggle',1]],d:'(ต่อยอด Knife Juggle) มีดบินกลับมือ ทะลุทุกตัวระหว่างทาง',lv:i=>[`เล่มละ ${yX(HB.yaReturn.dmg[i-1])}`]},
 {key:'yaExec',id:'HY-A11',name:'Laughing Execution',br:'A',row:7,max:3,type:'melee',d:'พุ่งไปหลังเป้า แทงรัว 5 ที (แทงหลังทุกที) แล้วปิดด้วยท่าที่แรงตามจำนวนจ้อง (ใช้จ้องหมด · ตะลึงงัน / เผยจุดตาย นับเป็น 3 จ้อง และท่าปิด ×2)',lv:i=>[`${yX(HB.yaExec.dmg[i-1])} × ${HB.yaExec.n} + ${yX(HB.yaExec.per)} ต่อจ้อง`,`Cooldown ${HB.yaExec.cd} วิ`]},
 {key:'yaLast',id:'HY-A12',name:'Last Laugh',br:'A',row:7,max:2,passive:1,enh:'yaExec',pre:[['yaExec',1]],d:'(ต่อยอด Laughing Execution) ถ้า Execution ฆ่าได้ คูลดาวน์รีเซ็ต และ Hyena\'s Cackle ออกเองฟรี',lv:i=>[`ได้ทุก ${HB.yaLast.every[i-1]} วิ`]},
 {key:'yaUlt',id:'HY-A13',name:'Curtain Call',br:'A',row:8,max:2,type:'self',ult:1,d:'ULTIMATE A · ปิดไฟเวที มืดรัศมี 260 นาน 2.2 วิ เรากับคณะเงาพุ่งแทงทุกตัวรวม 14 ที (ตัวละไม่เกิน 5 ที แทงหลังทุกที) → เปิดไฟ เราโผล่หลังเป้าหลัก งับและแทงปิดฉาก แล้วโค้งคำนับ',lv:i=>[`ทีละ ${yX(HB.yaUlt.dmg[i-1])} · ท่าปิด ${yX(HB.yaUlt.fin[i-1])}`,`Cooldown ${HB.yaUlt.cd} วิ`]},
 {key:'yaBow',id:'HY-A14',name:'Standing Ovation',br:'A',row:8,max:1,passive:1,enh:'yaUlt',pre:[['yaUlt',1]],d:'(ต่อยอด Curtain Call) จบอัลติ ศัตรูทุกตัวที่ยังรอดได้จ้องครบ 3 ทันที (ตะลึงงัน หรือบอสเผยจุดตาย)',lv:()=>['ครบ 3 จ้องทุกตัว']},
 // ---------------- B · SHADOW CHASER ----------------
 {key:'ybMimic',id:'HY-B01',name:'Mimic',br:'B',row:1,max:5,type:'melee',d:'จ้องเป้า 0.6 วิ ลอกท่าของมันเก็บใส่กระเป๋าดินแดนนั้น (ดินแดนละ 1 ท่า ขโมยท่าดินแดนเดิมซ้ำ = ทับ) · ยังไม่มีเงาวีรชน: มอนธรรมดาให้ "เงาท่า" ของดินแดนแมพนั้นตามลำดับ (อัปสลับเลเวลกับ Auto Shadow Spell)',lv:i=>[`ใช้กระเป๋าได้ ${i} ใบ · ท่าขโมยแรง ×${HY_BAL.steal.lvMul[i-1]} ของตาราง`,`Cooldown ${HB.ybMimic.cd} วิ`]},
 {key:'ybAuto',id:'HY-B02',name:'Auto Shadow Spell',br:'B',row:1,max:5,passive:1,d:'(Passive · ออโต้สเปล) เราและร่างเงาแต่ละร่างนับ "ฮา" จากการตีของตัวเอง (ตีปกติโดน 1 · คริ 2 · สกิลสาย B โดน +1 ต่อครั้ง) ครบ N ฮา ท่าในกระเป๋าใบถัดไปของร่างนั้นออกเอง (นอร์ส → กรีก → อียิปต์ → ญี่ปุ่น → แอซเท็ก) · ร่างเงาแรง ×0.3 · กระเป๋าว่าง = ไพ่โจ๊กเกอร์เงา',lv:i=>[`N = ${HB.ybAuto.N[i-1]} ฮา · แรง ×${HB.ybAuto.mul[i-1]} ของการกดเอง`,`ไพ่โจ๊กเกอร์ ${yM(HB.ybAuto.joker)}`]},
 {key:'ybWeep',id:'HY-B03',name:'Weeping Mask',br:'B',row:2,max:3,type:'self',d:'ปาดพู่กันสีม่วงเป็นพัดด้านหน้า ทาหน้ากากร้องไห้ ศัตรูตีเบาลง 10 วิ',lv:i=>[`${yM(HB.ybWeep.dmg[i-1])} รัศมี ${HB.ybWeep.R}`,`ศัตรู ATK / MATK −เลเวล×${HB.ybWeep.cut}`,`Cooldown ${HB.ybWeep.cd} วิ`]},
 {key:'ybAudience',id:'HY-B04',name:'Painted Audience',br:'B',row:2,max:2,passive:1,enh:'ybWeep',pre:[['ybWeep',1]],d:'(ต่อยอด Weeping Mask) ศัตรูที่ใส่หน้ากากแบบไหนก็ได้: ร่างไหนตีโดน (เราหรือร่างเงา) = 2 ฮา และโดนท่าขโมยแรงขึ้น',lv:i=>[`ท่าขโมย +เลเวล×${HB.ybAudience.flat[i-1]} ต่อครั้ง`]},
 {key:'ybEncore',id:'HY-B05',name:'Encore',br:'B',row:3,max:2,passive:1,pre:[['ybAuto',1]],d:'(Passive · ต่อยอดออโต้เงา) "ขออีก!": ออโต้ของแต่ละร่างทุกครั้งที่กำหนด (นับแยกร่าง) ออกซ้ำอีกครั้ง',lv:i=>[`ทุกครั้งที่ ${HB.ybEncore.every[i-1]}`]},
 {key:'ybScorn',id:'HY-B06',name:'Scorn Mask',br:'B',row:4,max:3,type:'melee',d:'ปาหม้อสีใส่เป้า สีกระเด็นรอบเป้า ทาหน้ากากเยาะ เกราะลด 10 วิ',lv:i=>[`${yM(HB.ybScorn.dmg[i-1])} รัศมี ${HB.ybScorn.R}`,`DEF / MDEF −เลเวล×${HB.ybScorn.cut}`,`Cooldown ${HB.ybScorn.cd} วิ`]},
 {key:'ybSmear',id:'HY-B07',name:'Smear',br:'B',row:4,max:1,passive:1,enh:'ybScorn',pre:[['ybScorn',1]],d:'(ต่อยอด Scorn Mask) ศัตรูที่ใส่หน้ากากตายลง สีกระเด็นไปทาตัวที่ใกล้ที่สุด 2 ตัว ได้หน้ากากเดิมครบทุกแบบ',lv:()=>[`รัศมี ${HB.ybSmear.R}`]},
 {key:'ybSleep',id:'HY-B08',name:'Sleepy Mask',br:'B',row:5,max:3,type:'ground',radius:()=>HB.ybSleep.R,d:'ปาระเบิดสีม่วงลงพื้น ทาหน้ากากง่วง ศัตรูช้าลงและตีห่างขึ้น 10 วิ',lv:i=>[`${yM(HB.ybSleep.dmg[i-1])} รัศมี ${HB.ybSleep.R}`,`สโลว์ · เว้นระหว่างตี +${HB.ybSleep.gap} วิ`,`Cooldown ${HB.ybSleep.cd} วิ`]},
 {key:'ybYawn',id:'HY-B09',name:'Yawning Crowd',br:'B',row:5,max:1,passive:1,enh:'ybSleep',pre:[['ybSleep',1]],d:'(ต่อยอด Sleepy Mask) ศัตรูที่ใส่หน้ากากง่วงแล้วโดนออโต้เงา ช้าลงต่ออีก 2 วิ',lv:()=>[`สโลว์ +${HB.ybYawn.slow} วิ`]},
 {key:'ybFeint',id:'HY-B10',name:'Feint Troupe',br:'B',row:6,max:3,type:'ground',radius:()=>HB.ybFeint.lure,d:'ส่งร่างเงาทุกร่างไปเต้นที่จุด 2.5 วิ มอนในรัศมี 200 หันไปตีร่างแทน (ไม่รวมบอส) แล้วร่างระเบิดทีละร่าง ทาหน้ากากเยาะ (ไม่มีคณะเงา = เรียกนักแสดงชั่วคราวตามจำนวนร่างของ LUK)',lv:i=>[`ร่างละ ${yM(HB.ybFeint.dmg[i-1])} รัศมี ${HB.ybFeint.R}`,`Cooldown ${HB.ybFeint.cd} วิ`]},
 {key:'ybClap',id:'HY-B11',name:'Applause',br:'B',row:6,max:1,passive:1,enh:'ybFeint',pre:[['ybFeint',1]],d:'(ต่อยอด Feint Troupe) ร่างที่ระเบิดได้ฮา +2 เข้าตัวนับของตัวเอง กลับมาข้างเราแล้วออโต้ได้เร็วขึ้น 5 วิ',lv:()=>['ฮา +2 · เว้นออโต้ครึ่งเดียว 5 วิ']},
 {key:'ybMirror',id:'HY-B12',name:'Mirror Mask',br:'B',row:7,max:2,type:'self',d:'ยกหน้ากากกระจกบังหน้า 1.5 วิ การโจมตีครั้งถัดไปที่โดนเราถูกกันและสะท้อนกลับ · ถ้าเป็นท่าของเงาวีรชน จะลอกท่านั้นไปด้วย',lv:i=>[`สะท้อน ${yM(HB.ybMirror.dmg[i-1])}`,`Cooldown ${HB.ybMirror.cd} วิ`]},
 {key:'ybPride',id:'HY-B13',name:"Collector's Pride",br:'B',row:7,max:3,passive:1,d:'(Passive) นักสะสม: ทุกกระเป๋าที่มีท่าให้ MATK เพิ่ม',lv:i=>[`MATK +${HB.ybPride.matk[i-1]} ต่อใบ`]},
 {key:'ybUlt',id:'HY-B14',name:'Grand Medley',br:'B',row:8,max:2,type:'self',ult:1,d:'ULTIMATE B · กางเวทีละครสัตว์รอบตัว 3 วิ ทุก 0.25 วิ ท่าในกระเป๋าออกวนทีละท่า (12 ครั้ง) ร่างเงาร่ายตาม ×0.3 ทุกจังหวะทาหน้ากากเพิ่มจนครบ 3 แบบ → ปิดด้วยพลุเงาใส่ทุกตัวในวง',lv:i=>[`ครั้งละ ×${HB.ybUlt.pow[i-1]} ของการกดเอง · พลุ ${yM(HB.ybUlt.fin[i-1])} รัศมี ${HB.ybUlt.R}`,`Cooldown ${HB.ybUlt.cd} วิ`]},
 {key:'ybStand',id:'HY-B15',name:'Standing Encore',br:'B',row:8,max:1,passive:1,enh:'ybUlt',pre:[['ybUlt',1]],d:'(ต่อยอด Grand Medley) จบเมดเลย์ ฮาเต็มทุกร่าง และคูลดาวน์ปุ่มท่าขโมยรีเซ็ตทุกปุ่ม',lv:()=>['ฮาเต็ม · รีเซ็ตปุ่มกระเป๋า']},
 // ---------------- C · RIFT RINGMASTER (12 nodes, same row) ----------------
 {key:'yxTroupe',id:'HY-C01',name:'Grand Troupe',br:'C',col:'basic',tier:1,passive:1,pre:[['ynTroupe',5]],d:'คณะเงาได้อีก 1 ร่าง (สูงสุด 5)',lv:()=>['ร่างเงา +1']},
 {key:'yxMock',id:'HY-C02',name:'Triple Mock',br:'C',col:'A',tier:1,passive:1,pre:[['yaMock',4]],d:'Mocking Stab แทง 3 ที ทีที่ 3 ได้จ้องอีก 1 (รวม 2)',lv:()=>['3 ที · จ้อง +2']},
 {key:'yxPocket',id:'HY-C03',name:'Rift Pocket',br:'C',col:'B',tier:1,passive:1,pre:[['ybMimic',5]],d:'กระเป๋าใบที่ 6 (รอยแยก) ใส่ท่าดินแดนไหนก็ได้ และอยู่ในวงออโต้ด้วย',lv:()=>['กระเป๋า +1']},
 {key:'yxSilence',id:'HY-C04',name:'Silent Dogs',br:'C',col:'basic',tier:2,passive:1,pre:[['ynCackle',3]],d:'ตำนาน "เงาไฮยีน่าแตะหมาตัวไหน หมาตัวนั้นเงียบ": Hyena\'s Cackle ทำให้มอนเงียบ 6 วิ (จังหวะตีช้าลง ใช้ท่าพิเศษไม่ได้) · บอสโดนลด KO ก้อนใหญ่',lv:()=>[`เงียบ ${HB.yxSilence.T} วิ · KO เท่าท่าสตั้น 1 ท่า`]},
 {key:'yxPack',id:'HY-C05',name:'Pack Encircle',br:'C',col:'A',tier:2,type:'melee',pre:[['yaEye',3]],d:'[New Active] คณะเงาล้อมเป้าแล้วจ้องพร้อมกัน: จ้อง +1 ต่อร่าง (บอสได้ไม่เกิน +2) · มี 3 ร่างขึ้นไป = ตะลึงงันทันที',lv:()=>['จ้อง +1 ต่อร่าง',`Cooldown ${HB.yxPack.cd} วิ`]},
 {key:'yxHouse',id:'HY-C06',name:'Full House',br:'C',col:'B',tier:2,passive:1,pre:[['ybWeep',3]],d:'"โรงแตก": ร่างไหนตีโดนศัตรูที่ใส่หน้ากากตั้งแต่ 2 แบบ = 3 ฮาเข้าตัวนับของร่างนั้น',lv:()=>['3 ฮา']},
 {key:'yxBody',id:'HY-C07',name:'Body Double',br:'C',col:'basic',tier:3,passive:1,pre:[['ynSwitch',3]],d:'"ตัวตายตัวแทน": โดนตีจนจะตาย ร่างเงา 1 ร่างรับแทนแล้วแตก เราเหลือ HP 1 และล่องหน 0.8 วิ (ต้องมีร่างเงาอยู่)',lv:()=>[`ทุก ${HB.yxBody.cd} วิ`]},
 {key:'yxFlip',id:'HY-C08',name:'Mirror Flip',br:'C',col:'A',tier:3,passive:1,pre:[['yaFlip',4]],d:'Backflip Stab ใช้ได้ 2 ครั้งติดกัน · ครั้งที่ 2 ร่างเงาทุกร่างตีลังกาตาม แทงหลังแรง ×0.5 แทน ×0.3',lv:()=>['2 ชาร์จ · ร่าง ×0.5']},
 {key:'yxDouble',id:'HY-C09',name:'Double Act',br:'C',col:'B',tier:3,passive:1,pre:[['ybEncore',2]],d:'"มุกคู่": ออโต้ครั้งที่ 3 ของแต่ละร่าง (นับแยกร่าง) ปล่อย 2 กระเป๋าพร้อมกัน',lv:()=>['2 ท่าพร้อมกัน']},
 {key:'yxCarnival',id:'HY-C10',name:'Rift Carnival',br:'C',col:'basic',tier:4,type:'self',pre:[['ynVoice',2]],d:'[New Active] Signature · 15 วิ: คณะเงาออกมาครบตามจำนวนร่างของเราทันที (ไม่ต้องกด Shadow Troupe) บวกร่างชั่วคราวอีก 2 (คิดดาเมจไม่เกิน 6 ร่าง) ร่างตีตามและออโต้ ×0.45 · ตีปกติได้จ้อง +1 (บิลด์ A เฉพาะเรา) หรือฮา +1 (บิลด์ B ทุกร่าง)',lv:()=>[`${HB.yxCarnival.T} วิ · ร่าง ×${HY_BAL.troupe.carn}`,`Cooldown ${HB.yxCarnival.cd} วิ`]},
 {key:'yxJoke',id:'HY-C11',name:'Killing Joke',br:'C',col:'A',tier:4,type:'melee',pre:[['yaMelt',3]],d:'[New Active] โผล่จากเงาข้างหูเป้า กระซิบมุก 1.2 วิต่อมาเป้าหัวเราะจนขาดใจ: ไม่พลาด ไม่สน DEF ใช้จ้องหมด (ตะลึงงัน = 3) · ฆ่าได้ (ไม่ใช่บอส) คูลดาวน์ −20 วิ',lv:()=>[`${yX(HB.yxJoke.dmg)} + ${yX(HB.yxJoke.per)} ต่อจ้อง`,`Cooldown ${HB.yxJoke.cd} วิ`]},
 {key:'yxFaces',id:'HY-C12',name:'Thousand Faces',br:'C',col:'B',tier:4,type:'self',pre:[['ybScorn',3]],d:'[New Active] "หน้ากากพันหน้า": สาดสีรอบตัว ทุกตัวได้หน้ากากครบ 3 แบบ · 8 วิต่อจากนั้น ท่าขโมยที่โดนศัตรูใส่หน้ากากกระเด้งไปโดนตัวใส่หน้ากากที่ใกล้ที่สุดอีก 1 ตัว',lv:()=>[`${yM(HB.yxFaces.dmg)} รัศมี ${HB.yxFaces.R}`,`กระเด้ง ${HB.yxFaces.T} วิ`,`Cooldown ${HB.yxFaces.cd} วิ`]}
];

/* ---------------------------------------------------------------------
   4. STATE + HELPERS
   HY holds plain data only (tools/balance_bench.js snapshots / restores it between runs)
   --------------------------------------------------------------------- */
const HY={pk:[null,null,null,null,null,null],pkT:[0,0,0,0,0,0],me:{id:'me',laugh:0,ptr:0,autos:0,last:-9,fast:0},dbl:[],tr:null,nid:0,
  castN:0,dec:[],melt:null,emergeT:-9,mirrorT:0,bodyT:-99,facesT:0,carnT:0,flip2:0,lastLaugh:-99,ateT:-9,healAutoT:-9,face:'rift'};
const YTG=new Map();   /* the last target of each caster (him 'me' / a double's id) — kept out of HY so the bench snapshot never copies monsters */
const YC={rift:'#a24bff',rift2:'#e0b8ff',mag:'#ff4fd8',ink:'#1a0a33',gold:'#ffc23a',weep:'#6fb8ff',scorn:'#ff3d6e',sleepy:'#a99cf0',heal:'#8dff7a'};
const yL=k=>{const v=LV[k]||0;if(!v)return 0;const S=window.__BENCH_SKIP;if(S)try{if(S(k))return 0;}catch(_){}return v;};   /* the bench skips the other branch's passives too */
const yLv=(arr,k)=>arr[Math.max(1,Math.min(arr.length,yL(k)))-1];
const yT=()=>(typeof ACTION_TEMPO==='number'&&ACTION_TEMPO>0)?ACTION_TEMPO:.75;
const yCol=k=>{if(!k||k==='basic')return 'basic';const d=HY_DEFS.find(x=>x.key===k);if(d)return d.br==='C'?d.col:d.br;if(HY_PK.includes(k)||k==='ybAuto')return 'B';const s=SKILLS[k];return s?(s.br==='C'?(s.col||'basic'):s.br):'basic';};
const yNear=(x,y,R)=>enemies.filter(e=>!e.dead&&Math.hypot(e.x-x,e.y-y)<=R+e.r*.5);
const yNearest=(x,y,R,skip)=>{let b=null,bd=R;for(const e of enemies){if(e.dead||e===skip||(skip&&skip.has&&skip.has(e)))continue;const d=Math.hypot(e.x-x,e.y-y);if(d<bd){bd=d;b=e;}}return b;};
const ySegD=(px,py,ax,ay,bx,by)=>{const dx=bx-ax,dy=by-ay,L=dx*dx+dy*dy||1,t=clamp(((px-ax)*dx+(py-ay)*dy)/L,0,1);return Math.hypot(px-(ax+dx*t),py-(ay+dy*t));};
const yLine=(x,y,phi,L,w=28)=>enemies.filter(e=>!e.dead&&ySegD(e.x,e.y,x,y,x+Math.cos(phi)*L,y+Math.sin(phi)*L)<w+e.r*.5);
const yCone=(x,y,phi,R,half)=>enemies.filter(e=>{if(e.dead)return false;const d=Math.hypot(e.x-x,e.y-y);if(d>R+e.r)return false;if(d<e.r+10)return true;return Math.abs(angDiff(Math.atan2(e.y-y,e.x-x),phi))<=half;});
function yFree(x,y){const c=clampPt(x,y);if(c[0]!==x||c[1]!==y)return false;return !(curMap&&mapBlockedW(x,y));}
function yPath(x0,y0,phi,L){let x=x0,y=y0;for(let d=6;d<=L;d+=6){const nx=x0+Math.cos(phi)*d,ny=y0+Math.sin(phi)*d;if(!yFree(nx,ny))break;x=nx;y=ny;}return [x,y];}
const yTgt=(c,r)=>(c&&c.target&&!c.target.dead)?c.target:nearestEnemy(player.x,player.y,r*1.15,player.phi)||nearestEnemy(player.x,player.y,r*1.15);
const yPhi=(c,t)=>t?angTo(t):(c&&c.gx!=null?Math.atan2(c.gy-player.y,c.gx-player.x):c&&c.phi!=null?c.phi:player.phi);
const yBig=e=>!!(e&&(e.boss||e.mini||e.mbPart||e.wbPart));
const yBuildB=()=>{try{return (window.ROLES?ROLES.buildBr():(D.mag>D.patk?'B':'A'))==='B';}catch(_){return D.mag>D.patk;}};
function yNo(t){if(gameTime-(yNo.t||-9)<1)return;yNo.t=gameTime;setTimeout(()=>msg(t),0);}
function yFX(id,o){try{if(window.HYV)return HYV.play(id,o);}catch(e){}return null;}
function yMk(fn,...a){try{if(window.HYV&&HYV[fn])return HYV[fn](...a);}catch(e){}return null;}
const yHero=()=>({x:player.x,y:player.y,z:player.z||0,hz:62});
/* a cast context: stares given / laughs counted once per cast */
function yC(key,o){HY.castN++;return Object.assign({id:HY.castN,key,st:new Set()},o||{});}

/* ---- the doubles (Shadow Troupe) ---- */
const yLuk=()=>(D&&D.stat&&D.stat.luk)||1;
const yCap=()=>yL('yxTroupe')?HY_BAL.troupe.capC:HY_BAL.troupe.cap;
const yCount=()=>Math.max(1,Math.min(yCap(),1+Math.floor(yLuk()/HY_BAL.troupe.per)));
const yTrOn=()=>!!(HY.tr&&HY.tr.until>gameTime);
const yCarn=()=>HY.carnT>gameTime;
const yCopyK=()=>yCarn()?HY_BAL.troupe.carn:HY_BAL.troupe.copy;
const yCarnB=()=>yCarn()&&yBuildB();
function yNewD(role,o){return Object.assign({id:++HY.nid,role,x:player.x,y:player.y,face:player.phi,laugh:0,ptr:0,autos:0,last:-9,fast:0,atkT:-9,hold:null,until:0,born:gameTime,slot:0},o||{});}
/* doubles that copy our hits and keep laugh counters: the troupe (+ the Carnival's extras), never a decoy that holds its spot */
const yCopiers=()=>HY.dbl.filter(d=>(d.role==='tr'||d.role==='carn')&&!(d.hold&&d.hold.until>gameTime)&&!(d.go&&d.go.until>gameTime));
function ySummon(T,o={}){const own=yCount(),n=o.full?yCap():own;const old=HY.dbl.filter(d=>d.role==='perf');HY.dbl=[];
  for(let i=0;i<n;i++){const a=player.phi+Math.PI+(i-(n-1)/2)*.6;HY.dbl.push(yNewD('tr',{slot:i,ptr:HY.me.ptr+i+1,x:player.x+Math.cos(a)*40,y:player.y+Math.sin(a)*30,carnOnly:i>=own?1:0}));}
  HY.dbl.push(...old);HY.tr={until:gameTime+T,n};}
function yDblEnd(){HY.tr=null;HY.carnT=0;HY.dbl=HY.dbl.filter(d=>d.role==='perf'&&d.until>gameTime);}
/* temporary performers (Feint Troupe / Pack Encircle / Somersault Feint without a troupe out): they act, never copy */
function yPerf(n,x,y,T){const L=[];for(let i=0;i<n;i++){const d=yNewD('perf',{x,y,until:gameTime+T,slot:i});HY.dbl.push(d);L.push(d);}return L;}
/* where a double stands: round the target we fight (first behind it, then left, right, front), else a fan behind us */
function ySlot(i,n){const t=player.attackTarget&&!player.attackTarget.dead?player.attackTarget:null;
  if(t&&dist(player,t)<420){const base=Math.atan2(t.y-player.y,t.x-player.x),off=[0,1.35,-1.35,2.4,-2.4,.68,-.68][i%7],r=t.r+HY_BAL.troupe.ring;return [t.x+Math.cos(base+off)*r,t.y+Math.sin(base+off)*r,base+off+Math.PI];}
  const a=player.phi+Math.PI+(i-(n-1)/2)*.55,r=46+(i%2)*14;return [player.x+Math.cos(a)*r,player.y+Math.sin(a)*r*.9,player.phi];}

/* ---- marks on monsters ---- */
const ySpell=e=>!!e&&(e._hySB||0)>gameTime;
const yExposed=e=>!!e&&(e._hyEx||0)>gameTime;
const yOpen=e=>ySpell(e)||yExposed(e);
const yMaskOn=(e,v)=>!!(e&&e._hyM&&e._hyM[v]>gameTime);
const yMaskN=e=>e&&e._hyM?e._hyM.filter(t=>t>gameTime).length:0;
const yDecoyHit=e=>!!e&&(e._hyDecT||0)>gameTime;
const yBehind=e=>yOpen(e)||yDecoyHit(e);
function yStares(e){return (e._hyST||0)>gameTime?(e._hyS||0):0;}
function yStare(e,n,C,force){if(!e||e.dead||!(n>0))return;if(!force&&(e._hyLock||0)>gameTime)return;if(yOpen(e))return;
  if(C){if(C.st.has(e))return;C.st.add(e);}
  e._hyS=Math.min(3,yStares(e)+n);e._hyST=gameTime+HY_BAL.stare.life;yMk('stare',e,e._hyS);
  if(e._hyS>=3&&(yL('yaEye')||force))ySpellbind(e);}
function ySpellbind(e){if(!e||e.dead)return;const lv=Math.max(1,yL('yaEye'));let T;
  if(yBig(e)){T=HB.yaEye.ex[lv-1];e._hyEx=gameTime+T;yMk('expose',e,T);}
  else{T=HB.yaEye.sb[lv-1];e._hySB=gameTime+T;e.st.root=Math.max(e.st.root||0,T);e.atk=0;yMk('spellbound',e,T);}
  e._hyS=0;e._hyST=0;e._hyLock=gameTime+T+HY_BAL.stare.lock;
  addFx(new DText({x:e.x,y:e.y,z:(e.boss?96:78)+(e.z||0),text:yBig(e)?'เผยจุดตาย!':'ตะลึงงัน!',color:yBig(e)?'#ffd36a':YC.rift2,size:13,life:1}));}
/* the stares a finisher uses: an open target counts as 3 (its stares were spent on opening it) */
const yStareUse=e=>yOpen(e)?3:yStares(e);
function yUnbind(e){const end=Math.max(e._hySB||0,e._hyEx||0);if(end>gameTime){e._hySB=0;e._hyEx=0;e.st.root=0;e._hyLock=gameTime+HY_BAL.stare.lock;}}
function yMask(e,v,T){if(!e||e.dead)return;T=T||HY_BAL.mask.T;e._hyM=e._hyM||[0,0,0];e._hyM[v]=Math.max(e._hyM[v],gameTime+T);yMk('masks',e,[v],{dur:T});
  if(v===2)applyCC(e,{slow:T});}
function yClearE(e){for(const k of Object.keys(e))if(k.startsWith('_hy'))delete e[k];}

/* ---- every hit of the hyena goes through here (branch = the skill's column → its coefficient) ---- */
function yHit(e,m,key,o={}){if(!e||e.dead)return 0;const br=o.br||yCol(key),C=o.C||null;let bs=!!o.bs,copyK=o.copyK,mm=m;
  /* coming out of Shadow Melt: the first physical hit is a backstab and a sure crit (+ Ambush) */
  const melt=HY.melt&&HY.melt.until>gameTime;
  if((melt||HY.emergeT>gameTime)&&!o._noEmerge&&br!=='B'&&!o.magic){HY.melt=null;HY.emergeT=-9;bs=true;o._msCrit=1;o.critOK=1;
    if(yL('yaAmbush')){mm+=yLv(HB.yaAmbush.dmg,'yaAmbush');copyK=HY_BAL.troupe.ambush;}yFX('hy.emerge',{hero:yHero(),target:e});}
  else if(melt)HY.melt=null;
  if(br==='A'&&!bs){if(yBehind(e))bs=true;else if((e._hyLureT||0)>gameTime){bs=true;e._hyLureT=0;}}
  const oo=Object.assign({skill:key,br,critOK:br!=='B'&&!o.noCrit},o);delete oo.C;if(bs)oo._hyBS=1;
  const d=hurt(e,mm,oo);
  if(d>0){e._hyHitT=gameTime;
    if(bs&&!o.quietBS)yMk('backstab',e,{s:o.big?1.15:.9,quiet:1});
    if(br==='A'&&!bs&&C&&!o.noStare)yStare(e,1,C);
    if(!o.noLaugh)yLaughMe(e,key,br,oo,C);
    if(!o.noCopy&&!o.ult)yCopy(e,mm,key,oo,C,copyK);}
  return d;}
/* our laughs: a landed normal attack 1 (crit 2, masked 2, 2+ masks with Full House 3), a B skill +1 a cast */
function yLaughFor(e,base){let g=base;const n=yMaskN(e);if(n>=2&&yL('yxHouse'))g=Math.max(g,3);else if(n>=1&&yL('ybAudience'))g=Math.max(g,2);return g;}
function yLaughMe(e,key,br,oo,C){if(!yL('ybAuto'))return;let g=0;
  if(oo.auto){g=yLaughFor(e,oo._hyCrit?2:1);if(yCarnB())g+=1;}
  else if(br==='B'&&C&&!C.laughed){C.laughed=1;g=1;}
  if(g)yGain(HY.me,g,e);}
/* the doubles strike the same target ×0.3 (Carnival ×0.45, Ambush ×0.6): clone hits — no procs, no crit, no miss; copies of normal /
   Basic / A hits come from behind (ignore DEF), B / stolen copies keep DEF / MDEF; KO drained by their share only */
function yCopy(e,m,key,oo,C,k){const L=yCopiers();if(!L.length||e.dead)return;k=k||yCopyK();const bs=oo.br!=='B',mg=!!oo.magic;
  for(let i=0;i<L.length&&i<HY_BAL.troupe.dmgMax;i++){const D2=L[i];if(e.dead)break;yStrike(D2,e);
    const o2={skill:key,br:oo.br,magic:mg,dot:1,sure:1,_clone:1,_hyCopy:1,_hySt:oo._hySt};if(bs)o2._hyBS=1;
    const d=hurt(e,m*k,o2);if(d>0){try{koHit(e,m*k,{skill:key});}catch(_){}
      let g=0;if(oo.auto){g=yLaughFor(e,1);if(yCarnB())g+=1;}else if(oo.br==='B'&&C){C.dl=C.dl||new Set();if(!C.dl.has(D2.id)){C.dl.add(D2.id);g=1;}}
      if(g)yGain(D2,g,e);}}}
/* a double's visual strike: it stands at its spot by the target and stabs */
function yStrike(d,e){YTG.set(d.id,e);d.atkT=gameTime;d.face=Math.atan2(e.y-d.y,e.x-d.x);}

/* ---- Auto Shadow Spell: every caster (him + each double) has its own laugh counter and pocket order ---- */
const yAutoN=()=>yLv(HB.ybAuto.N,'ybAuto');
function yGain(C,g,e){if(!yL('ybAuto'))return;const N=yAutoN();if(C!==HY.me&&!(C.role==='tr'||C.role==='carn'))return;
  if(C!==HY.me&&yCopiers().indexOf(C)>=HY_BAL.auto.max)return;   /* counters for 6 doubles at most (the 7th copies, no autos) */
  C.laugh=Math.min(2*N,C.laugh+g);if(e)YTG.set(C.id,e);yAutoTry(C);}
/* anti-cheat 11 (HYENA_SKILLS_TH.md): an A build that only dips into B row 1 (Mimic + Auto Shadow Spell) waits longer between autos —
   the gap N × 0.25 s stretches up to ×6 while fewer than 12 points sit in the rest of branch B (a real B build has them by Lv 22) */
function yBGapK(){let n=0;for(const d of HY_DEFS)if(d.br==='B'&&d.key!=='ybMimic'&&d.key!=='ybAuto')n+=yL(d.key);return n>=HY_BAL.auto.bPts?1:1+HY_BAL.auto.dipK*(HY_BAL.auto.bPts-n)/HY_BAL.auto.bPts;}
function yAutoTry(C){const N=yAutoN();if(C.laugh<N)return;const gap=N*HY_BAL.auto.gapK*(C.fast>gameTime?.5:1)*yBGapK();if(gameTime-C.last<gap)return;
  const me=C===HY.me,t0=YTG.get(C.id);let e=t0&&!t0.dead?t0:null;const sx=me?player.x:C.x,sy=me?player.y:C.y;if(!e)e=yNearest(sx,sy,320);if(!e)return;
  C.laugh-=N;C.last=gameTime;C.autos++;
  const two=yL('yxDouble')&&C.autos%HB.yxDouble.every===0,enc=yL('ybEncore')&&C.autos%yLv(HB.ybEncore.every,'ybEncore')===0;
  yAutoFire(C,e,two?2:1);
  if(enc)setFxTimer(.32,()=>{const e2=e.dead?yNearest(me?player.x:C.x,me?player.y:C.y,320):e;if(!e2)return;const h2=me?yHero():{x:C.x,y:C.y,z:0};addFx(new GRing({x:h2.x,y:h2.y,r0:8,r1:44,w:5,color:YC.gold,life:.35}));yAutoFire(C,e2,1);});}
/* the stolen skills a caster can fire: filled pockets in the auto order, as many as Mimic's level (+ the Rift pocket) */
function yTestMode(){try{return (typeof testMode!=='undefined'&&testMode)||(window.AFProgress&&AFProgress.mode==='test');}catch(_){return false;}}
function yRawPockets(){let raw=HY.pk;const W=window.__HY_POCKETS;
  if(W==='auto'||(W==null&&!raw.some(Boolean)&&yTestMode())){const S=(D.mag>D.patk)?HY_SET.m:HY_SET.p;raw=[null,null,null,null,null,null];for(const id of S){const T=HY_STI[id];if(T)raw[T.land]=id;}}
  else if(Array.isArray(W)){raw=[null,null,null,null,null,null];W.forEach(id=>{const T=HY_STI[id];if(T){if(!raw[T.land])raw[T.land]=id;else raw[5]=id;}});}
  return raw;}
function yPockets(){const raw=yRawPockets(),n=yL('ybMimic'),out=[];let used=0;
  for(let s=0;s<5;s++){const T=HY_STI[raw[s]];if(T&&used<n){out.push({slot:s,T});used++;}}
  if(yL('yxPocket')&&HY_STI[raw[5]]&&n>0)out.push({slot:5,T:HY_STI[raw[5]]});return out;}
function yAutoMul(){return yLv(HB.ybAuto.mul,'ybAuto');}
function yManual(T){const S=HY_BAL.steal.shape[T.s]||HY_BAL.steal.shape.single;return S.m*HY_BAL.steal.lvMul[Math.max(1,Math.min(5,yL('ybMimic')||1))-1];}
function yAutoFire(C,e,n){const P=yPockets(),me=C===HY.me,k=me?1:yCopyK(),src=me?yHero():{x:C.x,y:C.y,z:0};
  for(let j=0;j<n;j++){if(e.dead)break;
    let T=null;for(let q=0;q<P.length;q++){const c=P[(C.ptr++)%P.length].T;if(c.s==='heal'&&(!me||gameTime-HY.healAutoT<HB.ybAuto.healGap))continue;T=c;break;}
    if(!T){yJoker(C,e,me?HB.ybAuto.joker:HB.ybAuto.joker*k);continue;}
    if(me){HY.face=T.el;if(T.s==='heal')HY.healAutoT=gameTime;}
    yMk('tell',src,T.el);
    const mult=yManual(T)*yAutoMul()*(me?1:k),T2=T;
    setFxTimer(.2+j*.12,()=>{const t2=e.dead?yNearest(src.x,src.y,320):e;if(!t2&&T2.s!=='heal')return;yStExec(T2,me?yHero():{x:C.x,y:C.y,z:0},t2,mult,{auto:1,clone:!me,key:'ybAuto',mini:!me});});}}
/* the Joker card: every pocket empty (B is playable from Lv 2) */
function yJoker(C,e,m){const me=C===HY.me,src=me?yHero():{x:C.x,y:C.y,z:0};yFX('hy.joker',{hero:src,target:e});
  setFxTimer(Math.min(.5,Math.hypot(e.x-src.x,e.y-src.y)/600),()=>{if(e.dead)return;if(me)yHit(e,m,'ybAuto',{br:'B',magic:true,sure:1,noCopy:1,noLaugh:1,_noEmerge:1});
    else{const d=hurt(e,m,{skill:'ybAuto',br:'B',magic:true,dot:1,sure:1,_clone:1});if(d>0)try{koHit(e,m,{skill:'ybAuto'});}catch(_){}}});}

/* ---- the stolen-skill templates (the shape decides the area; extra = the source's one special effect; stun / knock-up → slow) ---- */
function yStExec(T,src,e,mult,o){if(!T)return;o=o||{};const key=o.key||'ybAuto',auto=!!o.auto,clone=!!o.clone;
  const phi=e?Math.atan2(e.y-src.y,e.x-src.x):(o.phi!=null?o.phi:player.phi);
  const hit=(t,mm,x)=>{if(!t||t.dead)return 0;x=x||{};let d;
    if(clone){d=hurt(t,mm,Object.assign({skill:key,br:'B',magic:!T.p,dot:1,sure:1,_clone:1,_hySt:1},x.k||{}));if(d>0)try{koHit(t,mm,{skill:key});}catch(_){}}
    else d=yHit(t,mm,key,Object.assign({br:'B',magic:!T.p,_hySt:1,C:o.C,noCrit:1,_noEmerge:1},auto?{sure:1,noCopy:1,noLaugh:1}:{},x.k||{}));
    if(d>0){if(T.x==='slow')applyCC(t,{slow:2});if(auto&&yL('ybYawn')&&yMaskOn(t,2))applyCC(t,{slow:(t.st.slow||0)+HB.ybYawn.slow});
      /* Thousand Faces: a stolen hit on a masked enemy bounces to the nearest other masked one */
      if(HY.facesT>gameTime&&!x.bounce&&yMaskN(t)){let b=null,bd=260;for(const q of enemies){if(q.dead||q===t||!yMaskN(q))continue;const dd=Math.hypot(q.x-t.x,q.y-t.y);if(dd<bd){bd=dd;b=q;}}
        if(b)setFxTimer(.12,()=>{yMk('stabHit',b,{el:'jest',n:1});hit(b,mm,{bounce:1});});}}
    return d;};
  const nH=T.hits||1,ex=T.x,el=T.el,mini=!!o.mini,tg=enemies.filter(q=>!q.dead);
  const extra=(t,mm)=>{if(!t||t.dead)return;
    if(ex==='burn'){for(let i=1;i<=3;i++)setFxTimer(.5*i,()=>{if(!t.dead)hurt(t,mm*.12,{skill:key,br:'B',magic:!T.p,dot:1,sure:1,_hySt:1});});}
    else if(ex==='chain'){const used=new Set([t]);let p=t;for(let i=0;i<2;i++){const q=yNearest(p.x,p.y,160,used);if(!q)break;used.add(q);const pp=p;setFxTimer(.1*(i+1),()=>{try{addFx(new Bolt({a:[pp.x,pp.y,30],b:[q.x,q.y,30],life:.2,w:1.6,glow:'#7a3cf0',mid:'#ffd84a'}));}catch(_){}hit(q,mm*.5);});p=q;}}
    else if(ex==='splash'){for(const q of yNear(t.x,t.y,T.R||80))if(q!==t)hit(q,mm*.5);}
    else if(ex==='drain'&&!clone){const v=Math.round(D.mag*.5*(auto?yAutoMul():1));player.hp=Math.min(player.maxHp,player.hp+v);dmgNum(player.x,player.y,74,'+'+v,'heal');}};
  const fx=o2=>yFX('hy.st.'+T.s,Object.assign({hero:src,target:e,targets:tg,el,mini,phi},o2||{}));
  if(T.s==='heal'){if(clone)return;const v=Math.round(D.mag*mult);player.hp=Math.min(player.maxHp,player.hp+v);dmgNum(player.x,player.y,74,'+'+v,'heal');fx({hero:yHero()});return;}
  if(T.s==='single'){if(!e)return;fx();const t0=Math.min(.45,Math.hypot(e.x-src.x,e.y-src.y)/520);
    for(let i=0;i<nH;i++)setFxTimer(t0+i*.12,()=>{if(e.dead)return;hit(e,mult/nH,i===0&&ex==='push'?{k:{knock:[phi,60]}}:null);if(i===nH-1)extra(e,mult);});return;}
  if(T.s==='line'){fx();const L=(T.L||340)*(mini?.75:1),lst=yLine(src.x,src.y,phi,L,30);
    if(ex==='pull'&&lst.length){lst.sort((a,b)=>Math.hypot(a.x-src.x,a.y-src.y)-Math.hypot(b.x-src.x,b.y-src.y));const f=lst[0];if(!yBig(f)){const d0=Math.hypot(f.x-src.x,f.y-src.y),nd=Math.max(40,d0-140),nx=src.x+Math.cos(phi)*nd,ny=src.y+Math.sin(phi)*nd;if(yFree(nx,ny)){f.x=nx;f.y=ny;}}}
    for(const t of lst){const dd=Math.hypot(t.x-src.x,t.y-src.y);setFxTimer(Math.min(.4,dd/900),()=>{hit(t,mult,ex==='push'?{k:{knock:[phi,70]}}:null);});}return;}
  if(T.s==='cone'){fx();const R=(T.R||150)*(mini?.8:1),lst=yCone(src.x,src.y,phi,R,T.wide?1.25:.95);
    for(let i=0;i<nH;i++)setFxTimer(.1+i*.1,()=>{for(const t of lst)if(!t.dead)hit(t,mult/nH,i===0&&ex==='push'?{k:{knock:[Math.atan2(t.y-src.y,t.x-src.x),70]}}:null);});return;}
  if(T.s==='self'){fx();const R=(T.R||160)*(mini?.8:1),Tt=T.T||0;
    for(let i=0;i<nH;i++)setFxTimer(.08+(nH>1?i*Tt/nH:0),()=>{for(const t of yNear(src.x,src.y,R))hit(t,mult/nH);});return;}
  if(T.s==='ground'){const c={x:e?e.x:src.x+Math.cos(phi)*140,y:e?e.y:src.y+Math.sin(phi)*140},W=(T.W||.5)*(mini?.5:1);fx({target:e||null,x2:c.x,y2:c.y,x:c.x,y:c.y});
    setFxTimer(W,()=>{for(const t of yNear(c.x,c.y,(T.R||130)*(mini?.8:1))){hit(t,mult);if(ex==='burn')extra(t,mult);}});return;}
  if(T.s==='zone'){const c={x:e?e.x:src.x,y:e?e.y:src.y},Tt=(T.T||3)*(mini?.67:1),n=Math.max(2,Math.round(Tt/.5)),R=(T.R||140)*(mini?.8:1);fx({target:{x:c.x,y:c.y,z:0},r:R,dur:Tt});
    for(let i=1;i<=n;i++)setFxTimer(i*.5,()=>{for(const t of yNear(c.x,c.y,R))hit(t,mult/n);});return;}}

/* ---- decoys (Switcheroo, Somersault Feint Lv 2, Feint Troupe): monsters near them walk over and hit them instead of us (never bosses) ---- */
function yDecoy(x,y,T,kind,R,o){const q=Object.assign({id:++HY.nid,x,y,until:gameTime+T,kind,R:R||170,hits:0},o||{});HY.dec.push(q);return q;}
function yDecoyEnd(q,why){HY.dec=HY.dec.filter(z=>z!==q);
  if(q.kind==='switch'&&yL('ynConfetti')){const R=HB.ynConfetti.R,m=yLv(HB.ynConfetti.dmg,'ynConfetti'),C=yC('ynConfetti');yFX('hy.confetti',{hero:{x:q.x,y:q.y,z:0},x:q.x,y:q.y,r:R});
    for(const e of yNear(q.x,q.y,R))yHit(e,m,'ynConfetti',{C,big:1,noStare:1});shake(1.6);}
  for(const d of HY.dbl)if(d.hold&&d.decoy===q.id){d.hold=null;d.decoy=0;if(d.role==='perf')d.until=Math.min(d.until,gameTime+.15);}}
function yLureTick(e,dt){if(yBig(e)||!HY.dec.length)return false;let best=null;
  for(const q of HY.dec){if(q.until<=gameTime)continue;const d=Math.hypot(e.x-q.x,e.y-q.y);if(d<=q.R+e.r&&(!best||d<best.d))best={q,d};}
  if(!best||e.st.stun>0||e.st.frozen>0||e.st.stagger>0||(e.z||0)>0)return false;
  const q=best.q,dx=q.x-e.x,dy=q.y-e.y,L=Math.hypot(dx,dy)||1,stopD=e.r+20;e._hyDecT=gameTime+.4;e.aggro=Math.max(e.aggro||0,4);
  if(L>stopD){const sp=58*((e.m&&e.m.spd)||1)*(e.st.slow>0?.4:1)*(e.st.root>0?0:1);e.x+=dx/L*sp*dt;e.y+=dy/L*sp*dt;e.face=dx>0?1:-1;e.atk=0;}
  else{e.face=dx>0?1:-1;e.acd=Math.max(0,(e.acd||0)-dt);if(!(e.atk>0)&&e.acd<=0)e.atk=.6;else if(e.atk>0){e.atk-=dt;if(e.atk<=0){e._hitT=gameTime;e.acd=1.6;q.hits++;
      addFx(new DText({x:q.x,y:q.y,z:60,text:'MISS',color:YC.rift2,size:11,life:.5}));if(q.kind==='switch'&&q.hits>=HB.ynConfetti.hits)q.until=gameTime;}}}
  return true;}

/* ---------------------------------------------------------------------
   5. DRAWING — the doubles are his own atlas frames drawn as see-through violet shadow ink (HYV.drawInk)
   --------------------------------------------------------------------- */
const YFR=new Map();
/* one frame of the atlas cut so its pivot (the feet) is the bottom centre of the canvas (HYV.drawInk stands pictures on their bottom centre) */
function yFrameCv(fr){const sd=srcDir(fr.d),key=fr.st+'|'+sd+'|'+fr.f;let c=YFR.get(key);if(c!==undefined)return c;
  const im=SPRITE.img[fr.st],r=SPR_META.states[fr.st]&&SPR_META.states[fr.st].dirs[sd]&&SPR_META.states[fr.st].dirs[sd].f[fr.f];
  if(!im||!im.complete||!im.naturalWidth||!r)return null;const [ax,ay,aw,ah,bx,by,bw,bh]=r,pv=SPR_META.pivot,half=Math.ceil(Math.max(pv.x-bx,bx+bw-pv.x))+2,H=Math.max(8,Math.ceil(pv.y-by));
  c=document.createElement('canvas');c.width=half*2;c.height=H;const g=c.getContext('2d');g.drawImage(im,ax,ay,aw,ah,half-(pv.x-bx),0,bw,bh);
  if(YFR.size>260)YFR.clear();YFR.set(key,c);return c;}
function yDblFrame(d){const dir=dirOf(d.face),mv=d.mv>.05;
  if(gameTime-d.atkT<.24){const ad=atkDir(dir),n=durs('attack',ad).length,ct=CT(ad),k=clamp((gameTime-d.atkT)/.24,0,1);return {st:'attack',d:ad,f:clamp(ct-2+Math.floor(k*4),0,n-1)};}
  const st=mv?'walk':'idle',D2=durs(st,dir),T=D2.reduce((a,b)=>a+b,0)||1;let ms=((gameTime+d.id*.37)*1000)%T,f=0;while(f<D2.length-1&&ms>=D2[f]){ms-=D2[f];f++;}return {st,d:dir,f};}
class YDblV{constructor(id){this.id=id;this.layer='sorted';this.t=0;this.__gt='-';this._sk=null;}
  get d(){return HY.dbl.find(q=>q.id===this.id);}
  get sy(){const d=this.d;return d?d.y-.4:-1e9;}
  update(dt){this.t+=dt;return CHAR==='hyena'&&!!this.d;}
  draw(){const d=this.d;if(!d||!window.HYV)return;const fr=yDblFrame(d),cv=yFrameCv(fr);if(!cv)return;
    const rise=clamp((gameTime-d.born)/.3,0,1),end=d.role==='perf'?clamp((d.until-gameTime)/.25,0,1):1,trEnd=d.role!=='perf'&&HY.tr?clamp((HY.tr.until-gameTime)/.3,0,1):1,a=(d.role==='carn'?.68:.78)*Math.min(end,trEnd);
    const sc=SPR*CHAR_SCALE,[x,y]=P(d.x,d.y,0);ctx.save();ctx.globalAlpha=.32*a;ctx.fillStyle='#12061f';ctx.beginPath();ctx.ellipse(x,y,15*CHAR_SCALE,4.5*CHAR_SCALE,0,0,TAU);ctx.fill();ctx.restore();
    try{HYV.drawInk(cv,d.x,d.y,0,cv.height*sc,{rise,a,flip:isMir(fr.d)});}catch(_){}
    /* B: its own laugh counter as small diamonds above its head */
    if(yL('ybAuto')&&(d.role==='tr'||d.role==='carn')){const N=yAutoN(),n=Math.min(N,Math.floor(d.laugh)),[hx,hy]=P(d.x,d.y,(70+8)*CHAR_SCALE);ctx.save();ctx.globalAlpha=.85*a;
      for(let i=0;i<N;i++){const px=hx+(i-(N-1)/2)*7;ctx.fillStyle=i<n?(i%2?'#ffffff':'#ff4fd8'):'rgba(30,14,50,.55)';ctx.beginPath();ctx.moveTo(px,hy-3.2);ctx.lineTo(px+2.6,hy);ctx.lineTo(px,hy+3.2);ctx.lineTo(px-2.6,hy);ctx.closePath();ctx.fill();}ctx.restore();}}}
/* ground: the thin shadow thread from his feet to each double's feet, decoy marks */
class YGround{constructor(){this.layer='ground';this.t=0;this.__gt='-';this._sk=null;}
  update(dt){this.t+=dt;return CHAR==='hyena';}
  draw(){if(!HY.dbl.length&&!HY.dec.length)return;const [px,py]=P(player.x,player.y,0);ctx.save();ctx.lineCap='round';
    for(const d of HY.dbl){if(d.role==='perf'&&!d.hold)continue;const [x,y]=P(d.x,d.y,0),a=.5*clamp((gameTime-d.born)/.3,0,1);if(a<=0)continue;
      ctx.globalAlpha=a;ctx.strokeStyle='rgba(18,6,31,.5)';ctx.lineWidth=3.2;ctx.beginPath();ctx.moveTo(px,py);ctx.quadraticCurveTo((px+x)/2,(py+y)/2+6,x,y);ctx.stroke();
      ctx.strokeStyle='#8a4be0';ctx.lineWidth=1.1;ctx.stroke();}
    for(const q of HY.dec){if(q.until<=gameTime)continue;const [x,y]=P(q.x,q.y,0),k=clamp((q.until-gameTime)/.3,0,1);ctx.globalAlpha=.35*k;ctx.strokeStyle='#ff4fd8';ctx.lineWidth=1.4;ctx.setLineDash([6,6]);ctx.lineDashOffset=-this.t*30;
      ctx.beginPath();ctx.ellipse(x,y,32,32*K,0,0,TAU);ctx.stroke();ctx.setLineDash([]);}
    ctx.restore();}}

/* ---------------------------------------------------------------------
   6. HUD — troupe bar above the hot bar (phones: the bottom strip like the monkey's #wkBar): doubles n / cap + time,
      B: the pockets in auto order (next one pulses) + his laugh diamonds
   --------------------------------------------------------------------- */
function yIconOf(T){return yStIcon(T);}
function hyBar(){let el=document.getElementById('hyBar');const P=yL('ybMimic')||yL('ybAuto')?yPockets():[],tr=yTrOn(),showB=yL('ybAuto')>0;
  if(!(curMap||window.__HY_BAR)||(!tr&&!showB)){if(el)el.style.display='none';return;}
  if(!el){el=document.createElement('div');el.id='hyBar';document.body.appendChild(el);const st=document.createElement('style');st.textContent=
    '#hyBar{position:fixed;z-index:12;display:flex;align-items:center;gap:6px;pointer-events:none;padding:3px 8px;border-radius:12px;background:rgba(20,8,34,.42);font:700 10px/1 Sarabun,sans-serif;color:#f3e6ff}'+
    '#hyBar .tr{display:flex;align-items:center;gap:3px;padding-right:4px}#hyBar .tr i{width:9px;height:13px;border-radius:5px 5px 2px 2px;background:#3b1a6e;box-shadow:0 0 0 1px #8a63c8 inset}#hyBar .tr i.on{background:linear-gradient(#c08aff,#5a1fa8)}'+
    '#hyBar .tr b{margin-left:3px;text-shadow:0 1px 2px #000}#hyBar .pk{position:relative;width:28px;height:28px;border-radius:7px;border:2px solid var(--c,#8a63c8);background:#1a0a33;overflow:hidden}'+
    '#hyBar .pk img{width:100%;height:100%;display:block}#hyBar .pk.nx{animation:hyNx .9s ease-in-out infinite}#hyBar .pk.off{opacity:.3}'+
    '#hyBar .la{display:flex;gap:2px;margin-left:2px}#hyBar .la i{width:7px;height:7px;transform:rotate(45deg);background:rgba(40,18,60,.8);box-shadow:0 0 0 1px #8a63c8}#hyBar .la i.on{background:#ff4fd8}#hyBar .la i.on:nth-child(2n){background:#fff}'+
    '@keyframes hyNx{0%,100%{box-shadow:0 0 0 0 transparent}50%{box-shadow:0 0 10px 2px #ff4fd8}}';document.head.appendChild(st);}
  el.style.display='flex';const N=yAutoN(),me=HY.me,cnt=tr?HY.tr.n:yCount(),cap=yCap(),nx=P.length?me.ptr%P.length:-1;
  const sig=[tr?1:0,cnt,cap,showB?1:0,P.map(p=>p.T.id).join(','),N].join('|');
  if(el._sig!==sig){el._sig=sig;let h=`<div class="tr" title="คณะเงา (Shadow Troupe)">${Array.from({length:cap},(_,i)=>`<i class="${tr&&i<cnt?'on':''}"></i>`).join('')}<b></b></div>`;
    if(showB){h+=P.length?P.map((p,i)=>`<div class="pk" data-i="${i}" style="--c:${HY_LANDS[p.slot].c}" title="${p.T.n} (${p.T.h}) · ${HY_LANDS[p.slot].n}"><img src="${yIconOf(p.T)}" alt=""></div>`).join(''):`<div class="pk" style="--c:#c08aff" title="ไพ่โจ๊กเกอร์เงา"><img src="${yJokerIcon()}" alt=""></div>`;
      h+=`<div class="la">${Array.from({length:N},()=>'<i></i>').join('')}</div>`;}el.innerHTML=h;}
  const b=el.querySelector('.tr b');if(b){const tx=tr?`${cnt}/${cap} · ${Math.ceil(HY.tr.until-gameTime)}s`:`${cnt}/${cap}`;if(b.textContent!==tx)b.textContent=tx;}
  el.querySelectorAll('.pk[data-i]').forEach((q,i)=>q.classList.toggle('nx',i===nx));
  el.querySelectorAll('.la i').forEach((q,i)=>q.classList.toggle('on',i<Math.floor(me.laugh)));
  const mob=document.body.classList.contains('mob');
  if(mob){if(!(el._pt>performance.now()-500)){el._pt=performance.now();const H=innerHeight,band=H-84;let lo=6,hi=innerWidth-6;
      for(const q of document.querySelectorAll('#mobJoy,#mobChat,#mobAuto,#mobSit')){const r=q.getBoundingClientRect();if(r.width&&r.bottom>band&&r.left<innerWidth*.45)lo=Math.max(lo,r.right+8);}
      for(const q of document.querySelectorAll('#mobSkW .mobSk,#mobSkSet,#mobTab,#mobAtk,#mobRot,#mobTgt')){const r=q.getBoundingClientRect();if(r.width&&r.bottom>band&&r.left>innerWidth*.3)hi=Math.min(hi,r.left-8);}
      const w=el.offsetWidth||200,sc=Math.max(.6,Math.min(1,(hi-lo)/w));el.style.transformOrigin='50% 100%';el.style.transform=sc<1?`scale(${sc.toFixed(3)})`:'';
      el.style.left=Math.round((lo+hi)/2-w/2)+'px';el.style.top='';el.style.bottom='14px';}}
  else{const ref=document.getElementById('hotbar'),r=ref&&ref.getBoundingClientRect();
    if(r&&r.width){const w=el.offsetWidth||200;el.style.left=Math.round(r.left+r.width/2-w/2)+'px';el.style.top=Math.round(r.top-40)+'px';el.style.bottom='';el.style.transform='';}
    else{el.style.left='50%';el.style.top='';el.style.bottom='96px';el.style.transform='translateX(-50%)';}}}

/* buff bar: laughs n/N while Auto Shadow Spell is learned */
function yStatusIcons(){const b=player.buffs;if(!b)return;
  if(yL('ybAuto')){b.hyLaugh=b.hyLaugh||{t:1e9,total:1e9};b.hyLaugh.t=1e9;b.hyLaugh.lbl=Math.floor(HY.me.laugh)+'/'+yAutoN();}else delete b.hyLaugh;
  if(yTrOn()&&b.ynTroupe)b.ynTroupe.lbl=HY.tr.n+'·'+Math.ceil(HY.tr.until-gameTime)+'s';}

/* ---------------------------------------------------------------------
   7. CORE (per frame: doubles follow / hold, decoys, troupe end, Iron Stomach, Smear, HUD)
   --------------------------------------------------------------------- */
class YCore{constructor(){this.t=0;this.layer='none';this.ui=0;this.__gt='-';this._sk=null;}draw(){}
  update(dt){this.t+=dt;yEnsureVis();
    if(this.map!==curMap){if(this.map!==undefined){yDblEnd();HY.dec=[];HY.melt=null;}this.map=curMap;}
    if(HY.tr&&HY.tr.until<=gameTime)yDblEnd();
    if(!yCarn()&&HY.dbl.some(d=>d.role==='carn'||d.carnOnly)){HY.dbl=HY.dbl.filter(d=>d.role!=='carn'&&!d.carnOnly);if(HY.tr)HY.tr.n=HY.dbl.filter(d=>d.role==='tr').length;}
    if(HY.dbl.some(d=>d.role==='perf'&&d.until<=gameTime))HY.dbl=HY.dbl.filter(d=>!(d.role==='perf'&&d.until<=gameTime));
    /* doubles: hold a decoy spot / go to a point / stand round the target */
    const F=HY.dbl.filter(d=>(d.role==='tr'||d.role==='carn')&&!d.hold&&!d.go);
    for(const d of HY.dbl){const ox=d.x,oy=d.y;let tx,ty,ff=null;
      if(d.hold&&d.hold.until>gameTime){tx=d.hold.x;ty=d.hold.y;if(d.hold.until<=gameTime)d.hold=null;}
      else if(d.go){tx=d.go.x;ty=d.go.y;if(d.go.until<=gameTime)d.go=null;}
      else if(d.role==='perf'){tx=d.x;ty=d.y;}
      else{const i=F.indexOf(d),s=ySlot(i,F.length);tx=s[0];ty=s[1];ff=s[2];}
      if(d.hold&&d.hold.until<=gameTime)d.hold=null;
      const dd=Math.hypot(tx-d.x,ty-d.y);if(dd>420){d.x=tx;d.y=ty;}else{const f=Math.min(1,dt*(d.go?6:9));d.x+=(tx-d.x)*f;d.y+=(ty-d.y)*f;}
      d.mv=dt>0?Math.hypot(d.x-ox,d.y-oy)/dt/100:0;if(gameTime-d.atkT>.3){if(ff!=null&&player.attackTarget)d.face=ff;else if(d.mv>.2)d.face=Math.atan2(d.y-oy,d.x-ox);}}
    /* decoys run out (Shadow Confetti) */
    for(const q of HY.dec.slice())if(q.until<=gameTime)yDecoyEnd(q);
    if(HY.melt&&HY.melt.until<=gameTime){HY.melt=null;HY.emergeT=gameTime+1;yFX('hy.emerge',{hero:yHero()});}
    /* deaths: Iron Stomach eats, Smear spreads the masks */
    for(const e of enemies){if(!e.dead||e._hyDone)continue;e._hyDone=1;
      if(yL('ynStomach')&&gameTime-(e._hyHitT||-99)<HB.ynStomach.win&&gameTime-HY.ateT>=HB.ynStomach.gap){HY.ateT=gameTime;const hp=Math.round(PS.lv*yLv(HB.ynStomach.hp,'ynStomach')),sp=yLv(HB.ynStomach.sp,'ynStomach');
        player.hp=Math.min(player.maxHp,player.hp+hp);player.mp=Math.min(player.maxMp,player.mp+sp);dmgNum(player.x,player.y,74,'+'+hp,'heal');yFX('hy.feast',{hero:yHero(),target:{x:e.x,y:e.y,z:0}});}
      if(yL('ybSmear')&&yMaskN(e)){const ms=[0,1,2].filter(v=>yMaskOn(e,v)),L=yNear(e.x,e.y,HB.ybSmear.R).filter(q=>q!==e).sort((a,b)=>Math.hypot(a.x-e.x,a.y-e.y)-Math.hypot(b.x-e.x,b.y-e.y)).slice(0,HB.ybSmear.n);
        if(L.length){yFX('hy.smear',{from:{x:e.x,y:e.y,z:0},targets:L,target:{x:e.x,y:e.y,z:0}});for(const q of L)for(const v of ms)yMask(q,v);}}}
    yStatusIcons();
    if((this.ui-=dt)<=0){this.ui=.12;try{hyBar();}catch(_){}}
    return CHAR==='hyena';}}
let hyCore=null;
function yEnsureVis(){const V=HY._v||(HY._v={});if(!V.g||!fx.includes(V.g)){const o=new YGround();V.g=addFx(o)||o;}
  const have=new Set(fx.filter(f=>f instanceof YDblV).map(f=>f.id));for(const d of HY.dbl)if(!have.has(d.id))addFx(new YDblV(d.id));}
function yEnsure(){if(CHAR!=='hyena')return;try{if(HY._pkSig!==yPkSig())yPocketRefresh();}catch(_){}if(!hyCore||!fx.includes(hyCore)){const o=fx.find(f=>f instanceof YCore);if(o)hyCore=o;else{const c=new YCore();hyCore=addFx(c)||c;}}yEnsureVis();}
window.hyEnsure=yEnsure;

/* =====================================================================
   8. SKILL ACTIONS (hyena_pose.js swaps the frames for his pose sheets; timings stay these)
   ===================================================================== */
/* stabs on the attack clip: n strikes, each lands on its measured contact frame */
function yStabs(o){faceTo(o.phi);const d=atkDir(player.dir),ct=CT(d),sp=(o.speed||1)*aspd();let s=[];const n=o.n||1;
  for(let i=0;i<n;i++){const last=i===n-1;s=s.concat(last?seq('attack',d,Math.max(0,ct-(i>0&&o.lastFrom!=null?o.lastFrom:3)),null,(o.lastSpeed||1.3)*sp):seq('attack',d,ct-2,ct+1,(o.midSpeed||3)*sp));}
  const ks=[];for(let i=0;i<n;i++)ks.push(seqIndex(s,'attack',ct,i));const ev=ks.map((kC,i)=>({t:seqTimeAt(s,kC),f:a=>o.f(a,i,i===n-1)}));
  const kL=ks[ks.length-1];return act({key:o.key,name:o.name,seq:s,windup:seqTimeAt(s,ks[0]),dur:seqTimeAt(s,kL+2),hitList:[],
    update:(a,dt)=>{player.glow={color:o.glow||YC.rift,k:a.t<seqTimeAt(s,kL)?.5:Math.max(0,1-(a.t-seqTimeAt(s,kL))/.3)};o.update&&o.update(a,dt);},events:ev.concat(o.events||[])});}
/* a cast on the buff clip: f at the release (buff peak) */
function yBurst(o){return buffAct({key:o.key,name:o.name,phi:o.phi,speed:o.speed||2,glow:o.glow||YC.rift,events:tP=>[{t:tP,f:a=>o.f(a,tP)}]});}
/* a long cast (ultimates, Mimic): the buff clip stretched over T real seconds; f at `at` real seconds (else early) */
function yLong(o){if(o.phi!=null)faceTo(o.phi);const d=player.dir,Tt=o.T*yT(),s0=seq('buff',d,0,null,1),s=seq('buff',d,0,null,seqTotal(s0)/Tt),tP=o.at!=null?o.at*yT():Math.min(seqTimeAt(s,bPeak(d)),.22*yT());
  return act({key:o.key,name:o.name,seq:s,windup:tP,dur:seqTotal(s),hitList:[],update:(a,dt)=>{player.glow={color:o.glow||YC.rift,k:.45};o.update&&o.update(a,dt);},events:[{t:tP,f:a=>o.f(a)}]});}
const yLead=a=>Math.max(.02,(a.windup||0)/yT());

/* ---------- normal attack: crystal stiletto stabs, the last of the chain is the Twirl ---------- */
function mkHyBasic(tgt){yEnsure();const lv=Math.max(1,yL('ynTwirl')),chain=HB.ynTwirl.chain[lv-1];if(gameTime-player.basicLast>1.2||player.basicIdx>=chain)player.basicIdx=0;
  const idx=player.basicIdx,last=idx===chain-1&&chain>1,phi=angTo(tgt);
  const a=yStabs({key:'basic',name:last?'Stiletto Twirl':'Stiletto '+(idx+1),phi,n:1,lastSpeed:last?1.1:1.9,glow:last?YC.mag:YC.rift,f:a=>{player.basicIdx=idx+1;player.basicLast=gameTime;
    if(tgt.dead||dist(player,tgt)>BASIC_RANGE+40+tgt.r)return;
    const d=yHit(tgt,last?HB.ynTwirl.fin[lv-1]:HB.ynTwirl.hit,'basic',{auto:true,knock:[phi,last?24:12],big:last});
    if(d>0&&yCarn()&&!yBuildB())yStare(tgt,1,null);   /* Rift Carnival: normal hits stare +1 (A build, him only) */
    a.hitList.push(tgt);a.hitConfirmed=true;shake(last?1:.45);stop(last?30:14);}});
  yFX(last?'hy.twirl':'hy.stab',{hero:yHero(),target:tgt,lead:yLead(a)});return a;}

/* ---------- BASIC ---------- */
function mkYnTroupe(c){const T=yLv(HB.ynTroupe.T,'ynTroupe');return yBurst({key:'ynTroupe',name:'Shadow Troupe',speed:2.2,glow:YC.rift,f:()=>{
  const carn=yCarn();ySummon(Math.max(T,carn?HY.carnT-gameTime:0));if(carn)yCarnExtras();addBuff('ynTroupe',HY.tr.until-gameTime);
  const t=player.attackTarget&&!player.attackTarget.dead?player.attackTarget:null;yFX('hy.troupe',{hero:player,target:t,n:Math.min(4,HY.tr.n),dur:1.2});shake(.8);}});}
function yCackle(){const R=HB.ynCackle.R,T=HB.ynCackle.T,cut=yLv(HB.ynCackle.cut,'ynCackle')*PS.lv,L=yNear(player.x,player.y,R),sil=yL('yxSilence');
  for(const e of L){let cc=(typeof SK_CC!=='undefined'&&SK_CC.ynCackle)||null;if(cc&&window.ROLES)cc=ROLES.ccGate(e,cc,{skill:'ynCackle'});if(cc)applyCC(e,cc);
    e._hyDis=gameTime+T;e._hyDisV=cut;yMk('dismay',e,T);e._hyHitT=gameTime;
    if(sil){if(yBig(e))koHit(e,6,{skill:'ynCackle',koMul:HB.yxSilence.ko});else{e._hySil=gameTime+HB.yxSilence.T;yMk('silence',e,HB.yxSilence.T);}}}
  yFX('hy.cackle',{hero:player,r:R,targets:L,phi:player.phi});if(sil)yFX('hy.silence',{hero:yHero(),targets:L});shake(1);}
function mkYnCackle(c){return yBurst({key:'ynCackle',name:"Hyena's Cackle",speed:2.2,glow:YC.mag,f:()=>yCackle()});}
function mkYnSwitch(c){const t=yTgt(c,HB.ynSwitch.range),sx=player.x,sy=player.y,L=yCopiers();let dx,dy,D2=null;
  if(t&&L.length){const base=Math.atan2(t.y-sy,t.x-sx),r=t.r+30;dx=t.x+Math.cos(base)*r;dy=t.y+Math.sin(base)*r;if(!yFree(dx,dy)){dx=t.x;dy=t.y;}
    D2=L.reduce((b,d)=>Math.hypot(d.x-dx,d.y-dy)<Math.hypot(b.x-dx,b.y-dy)?d:b,L[0]);}
  else[dx,dy]=yPath(sx,sy,(t?angTo(t):player.phi)+Math.PI,HB.ynSwitch.back);
  const phi=t?Math.atan2(t.y-dy,t.x-dx):player.phi;
  return yBurst({key:'ynSwitch',name:'Switcheroo',speed:3.2,glow:YC.rift,f:()=>{yFX('hy.swap',{hero:{x:sx,y:sy,z:0},target:t||{x:dx,y:dy,z:0},to2:{x:dx,y:dy}});
    player.x=dx;player.y=dy;faceTo(phi);player.iframes=Math.max(player.iframes||0,HB.ynSwitch.inv);
    const q=yDecoy(sx,sy,HB.ynSwitch.decoy,'switch',HB.ynSwitch.R);
    if(D2){D2.x=sx;D2.y=sy;D2.hold={x:sx,y:sy,until:q.until};D2.decoy=q.id;D2.face=phi+Math.PI;}
    else{const P2=yPerf(1,sx,sy,HB.ynSwitch.decoy+.2)[0];P2.face=phi+Math.PI;P2.hold={x:sx,y:sy,until:q.until};P2.decoy=q.id;}
    for(const e of enemies)if(!e.dead&&e.atk>0&&Math.hypot(e.x-sx,e.y-sy)<120)e.atk=0;   /* swings at the old spot miss */
    if(t)player.attackTarget=t;}});}
function mkYnVoice(c){return yBurst({key:'ynVoice',name:'Voice Mimic',speed:2.2,glow:YC.mag,f:()=>{const R=yLv(HB.ynVoice.R,'ynVoice'),n=yLv(HB.ynVoice.n,'ynVoice');
  const L=yNear(player.x,player.y,R).filter(e=>!yBig(e)).sort((a,b)=>dist(player,a)-dist(player,b)).slice(0,n);
  for(const e of L){e.aggro=Math.max(e.aggro||0,8);e.wait=0;e._hyLureT=gameTime+6;yMk('lure',e,HB.ynVoice.T);}
  yFX('hy.voice',{hero:player,r:R,targets:L});}});}

/* ---------- A · Laughing Assassin ---------- */
function mkYaMock(c){const t=yTgt(c,HB.yaMock.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t),sx=player.x,sy=player.y,L=Math.max(0,dist(player,t)-t.r-24),[dx,dy]=yPath(sx,sy,phi,L);
  const n=yL('yxMock')?3:2,m=yLv(HB.yaMock.dmg,'yaMock'),C=yC('yaMock');
  const a=yStabs({key:'yaMock',name:'Mocking Stab',phi,n,midSpeed:3.4,lastSpeed:1.8,lastFrom:1,glow:YC.rift,f:(a,i,last)=>{if(t.dead||dist(player,t)>HB.yaMock.range+t.r+40)return;
    const d=yHit(t,m,'yaMock',{C,big:last});if(d>0&&i===2)yStare(t,1,null);a.hitList.push(t);a.hitConfirmed=true;shake(.8);stop(22);}});
  if(L>6){const T0=Math.max(.04,a.windup*.55),up=a.update;a.update=(a2,dt)=>{dashUpd(a2,dt,0,T0,sx,sy,dx,dy,YC.rift,0);up&&up(a2,dt);};}
  yFX('hy.mock',{hero:player,target:t,lead:yLead(a)});return a;}
function mkYaFlip(c){const t=yTgt(c,HB.yaFlip.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t),sx=player.x,sy=player.y,bd=t.r+30;
  let dx=t.x+Math.cos(phi)*bd,dy=t.y+Math.sin(phi)*bd;if(!yFree(dx,dy)){dx=t.x;dy=t.y;}
  const m=yLv(HB.yaFlip.dmg,'yaFlip'),second=yL('yxFlip')&&HY.flip2>gameTime,C=yC('yaFlip');
  const a=yStabs({key:'yaFlip',name:'Backflip Stab',phi,n:1,lastSpeed:1.0,glow:YC.mag,f:a=>{if(t.dead)return;faceTo(Math.atan2(t.y-player.y,t.x-player.x));
      yHit(t,m,'yaFlip',{C,bs:1,big:1,copyK:second?HY_BAL.troupe.flip2:undefined});if(second)for(const d of yCopiers())d.born=gameTime-.15;
      a.hitList.push(t);a.hitConfirmed=true;shake(1.8);stop(50);}});
  const tC=a.windup,up=a.update;player.iframes=Math.max(player.iframes||0,tC/yT()+.05);a.update=(a2,dt)=>{dashUpd(a2,dt,0,tC*.92,sx,sy,dx,dy,YC.rift,64);up&&up(a2,dt);};
  /* Mirror Flip: the second press comes at once (two charges), the doubles flip along */
  if(yL('yxFlip')){if(!second){HY.flip2=gameTime+4;a.events.push({t:0,f:()=>{player.cd.yaFlip=.35;}});}else HY.flip2=0;}
  /* Somersault Feint: a double stands where he jumped and stares the target down */
  if(yL('yaFeint')){const lv2=yL('yaFeint')>1,P2=yPerf(1,sx,sy,lv2?HB.yaFeint.decoy+.2:1)[0];P2.face=phi;P2.hold={x:sx,y:sy,until:P2.until};
    setFxTimer(.2,()=>{if(!t.dead)yStare(t,1,null);});if(lv2){const q=yDecoy(sx,sy,HB.yaFeint.decoy,'flip',150);P2.decoy=q.id;}}
  yFX('hy.flip',{hero:{x:sx,y:sy,z:0},target:t,lead:yLead(a)});return a;}
function mkYaMelt(c){const T=yLv(HB.yaMelt.T,'yaMelt');return yBurst({key:'yaMelt',name:'Shadow Melt',speed:2.6,glow:'#5a1fa8',f:()=>{HY.melt={until:gameTime+T,t0:gameTime};HY.emergeT=-9;addBuff('yaMelt',T);
  for(const e of enemies)if(!e.dead&&!yBig(e)&&Math.hypot(e.x-player.x,e.y-player.y)<600){e.aggro=0;e.atk=0;}yFX('hy.melt',{hero:player,dur:T});}});}
function mkYaBite(c){const t=yTgt(c,HB.yaBite.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t),m0=yLv(HB.yaBite.dmg,'yaBite'),C=yC('yaBite');
  const a=yStabs({key:'yaBite',name:'Bone-Crusher Bite',phi,n:1,lastSpeed:1.1,glow:YC.mag,f:a=>{if(t.dead)return;const open=yOpen(t);
    const d=yHit(t,m0+(open?HB.yaBite.sb:0),'yaBite',{C,big:1,bs:open});a.hitList.push(t);a.hitConfirmed=true;shake(open?2.2:1.4);stop(open?70:40);
    if(open&&d>0){t._hyBone=gameTime+HB.yaBite.crackT;yUnbind(t);
      if(yL('yaMarrow')){const hp=Math.round(PS.lv*yLv(HB.yaMarrow.hp,'yaMarrow')),sp=yLv(HB.yaMarrow.sp,'yaMarrow');player.hp=Math.min(player.maxHp,player.hp+hp);player.mp=Math.min(player.maxMp,player.mp+sp);
        dmgNum(player.x,player.y,74,'+'+hp,'heal');yFX('hy.feast',{hero:yHero(),target:t,big:1});}}}});
  yFX('hy.bite',{hero:yHero(),target:t,lead:yLead(a),big:yOpen(t)?1:0});return a;}
function mkYaJuggle(c){const t=yTgt(c,HB.yaJuggle.range),phi=yPhi(c,t),m=yLv(HB.yaJuggle.dmg,'yaJuggle'),C=yC('yaJuggle'),B=HB.yaJuggle;
  const a=yStabs({key:'yaJuggle',name:'Knife Juggle',phi,n:1,lastSpeed:1.4,glow:YC.rift,f:a=>{const sx=player.x,sy=player.y;
    for(let i=0;i<B.n;i++){const ph=phi+(i-1)*B.fan,L=yLine(sx,sy,ph,B.len,22).sort((p,q)=>Math.hypot(p.x-sx,p.y-sy)-Math.hypot(q.x-sx,q.y-sy)),f=L[0];let endD=B.len;
      if(f){endD=Math.hypot(f.x-sx,f.y-sy);setFxTimer(Math.min(.4,endD/700),()=>{if(!f.dead&&yHit(f,m,'yaJuggle',{C})>0)a.hitConfirmed=true;});}
      if(yL('yaReturn')){const r=yLv(HB.yaReturn.dmg,'yaReturn'),ex=sx+Math.cos(ph)*endD,ey=sy+Math.sin(ph)*endD;
        setFxTimer(Math.min(.4,endD/700)+.28,()=>{const L2=Math.hypot(player.x-ex,player.y-ey);for(const q of yLine(ex,ey,Math.atan2(player.y-ey,player.x-ex),L2,22))yHit(q,r,'yaReturn',{noStare:1});});}}
    shake(.8);}});
  yFX('hy.juggle',{hero:yHero(),target:t,targets:enemies.filter(e=>!e.dead),phi,r:B.len,lead:yLead(a),ret:yL('yaReturn')?1:0});return a;}
function mkYaExec(c){const t=yTgt(c,HB.yaExec.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const sx=player.x,sy=player.y,base=Math.atan2(t.y-sy,t.x-sx),r=t.r+26;
  let bx=t.x+Math.cos(base)*r,by=t.y+Math.sin(base)*r;if(!yFree(bx,by)){bx=t.x;by=t.y;}
  const m=yLv(HB.yaExec.dmg,'yaExec'),n=HB.yaExec.n,C=yC('yaExec');
  const a=yStabs({key:'yaExec',name:'Laughing Execution',phi:base,n:n+1,midSpeed:3.6,lastSpeed:1.3,lastFrom:2,glow:YC.mag,f:(a,i,last)=>{if(i===0){player.x=bx;player.y=by;}
    if(t.dead)return;
    if(!last)yHit(t,m,'yaExec',{C,bs:1,quietBS:i>0});
    else{const open=yOpen(t),st=yStareUse(t),fin=HB.yaExec.per*st*(open?2:1);t._hyS=0;t._hyST=0;yMk('stare',t,0);if(fin>0)yHit(t,fin,'yaExec',{C,bs:1,big:1});if(open)yUnbind(t);shake(2);stop(60);
      if(t.dead&&yL('yaLast')&&gameTime-HY.lastLaugh>=yLv(HB.yaLast.every,'yaLast')){HY.lastLaugh=gameTime;player.cd.yaExec=0;yCackle();addFx(new DText({x:player.x,y:player.y,z:96,text:'Last Laugh!',color:YC.mag,size:13,life:1}));}}
    a.hitList.push(t);a.hitConfirmed=true;}});
  const T0=Math.max(.04,a.windup*.7),up=a.update;a.update=(a2,dt)=>{dashUpd(a2,dt,0,T0,sx,sy,bx,by,YC.rift,0);up&&up(a2,dt);};
  yFX('hy.exec',{hero:yHero(),target:t,lead:yLead(a)});return a;}
function mkYaUlt(c){const B=HB.yaUlt,t=yTgt(c,B.R),cx=t?t.x:player.x,cy=t?t.y:player.y,m=yLv(B.dmg,'yaUlt'),fin=yLv(B.fin,'yaUlt'),C=yC('yaUlt');
  return yLong({key:'yaUlt',name:'Curtain Call',phi:t?angTo(t):player.phi,T:B.T+.6,glow:'#5a1fa8',f:()=>{const L=yNear(cx,cy,B.R),main=t||L[0];
    yFX('hy.curtain',{hero:player,target:main||{x:cx,y:cy,z:0},targets:yL('yaBow')?L:(main?[main]:[]),cx,cy,r:B.R});player.iframes=Math.max(player.iframes||0,B.T+.4);shake(1.2);
    const cnt=new Map();for(let i=0;i<B.n;i++)setFxTimer(.18+i*(B.T-.4)/B.n+.08,()=>{const L2=yNear(cx,cy,B.R).filter(e=>(cnt.get(e)||0)<B.per);if(!L2.length)return;const e=L2[i%L2.length];cnt.set(e,(cnt.get(e)||0)+1);yHit(e,m,'yaUlt',{C,bs:1,ult:1,quietBS:1,noStare:1});});
    setFxTimer(B.T,()=>{const tt=main&&!main.dead?main:yNearest(cx,cy,B.R);if(tt){const ba=Math.atan2(tt.y-player.y,tt.x-player.x),bx=tt.x+Math.cos(ba)*(tt.r+24),by=tt.y+Math.sin(ba)*(tt.r+24);if(yFree(bx,by)){player.x=bx;player.y=by;}faceTo(ba+Math.PI);
        setFxTimer(.16,()=>{if(!tt.dead){yHit(tt,fin,'yaUlt',{C,bs:1,big:1,ult:1,noStare:1});shake(3);stop(90);}});}
      if(yL('yaBow'))setFxTimer(.55,()=>{for(const e of yNear(cx,cy,B.R)){e._hyLock=0;yStare(e,3,null,true);}});});}});}

/* ---------- B · Shadow Chaser ---------- */
function yLandOfMap(){const id=curMap||'',r=id==='frostheim'||id==='snowpine'?'vik':/^(capT|c[A-Z]|cata|rift)/.test(id)?'cap':id.slice(0,3);return ['vik','grk','egy','jpn','azt'].indexOf(r);}
/* what Mimic takes: a hero echo's own move (e._hyEcho, none in the world yet) — else the rift's 'echo' of the map's land in table order
   (the capital / the test arena: a land whose pocket is still empty first) */
function yStealPick(e){if(e&&e._hyEcho&&HY_STI[e._hyEcho])return HY_STI[e._hyEcho];let land=yLandOfMap();
  if(land<0){land=[0,1,2,3,4].find(l=>!HY.pk[l]);if(land==null)land=((HY.lastLand==null?-1:HY.lastLand)+1)%5;}
  const L=HY_ST.filter(T=>T.land===land),cur=HY.pk[land],i=cur?L.findIndex(T=>T.id===cur):-1;return L[(i+1)%L.length];}
function ySteal(e){const T=yStealPick(e);if(!T)return null;const lv=Math.max(1,yL('ybMimic'));let slot=T.land;
  if(HY.pk[slot]&&HY.pk[slot]!==T.id&&yL('yxPocket')&&!HY.pk[5])slot=5;   /* the Rift pocket keeps a second skill of that land */
  else if(!HY.pk[slot]){const other=[0,1,2,3,4].filter(s=>HY.pk[s]&&s!==slot);if(other.length>=lv){const old=other.sort((a,b)=>HY.pkT[a]-HY.pkT[b])[0];HY.pk[old]=null;}}
  HY.pk[slot]=T.id;HY.pkT[slot]=Date.now();HY.lastLand=T.land;HY.face=T.el;ySave();yPocketRefresh();try{applyStats();}catch(_){}
  msg(`ขโมย ${T.n} (${T.h} · ${T.p?'กายภาพ':'เวท'}) → กระเป๋า${HY_LANDS[slot].n}`);return T;}
function mkYbMimic(c){const t=yTgt(c,HB.ybMimic.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t),T0=yStealPick(t);
  yFX('hy.mimic',{hero:yHero(),target:t,el:T0?T0.el:'sakura',lead:HB.ybMimic.stare,tro:T0?[0,1,2,3,4][T0.land]:3});
  return yLong({key:'ybMimic',name:'Mimic',phi,T:1.0,at:HB.ybMimic.stare,glow:YC.mag,f:a=>{if(t.dead)return;ySteal(t);a.hitConfirmed=true;}});}
function mkYbWeep(c){const t=yTgt(c,HB.ybWeep.R+60),phi=yPhi(c,t),m=yLv(HB.ybWeep.dmg,'ybWeep'),C=yC('ybWeep');
  return yBurst({key:'ybWeep',name:'Weeping Mask',phi,speed:2.4,glow:YC.weep,f:a=>{const L=yCone(player.x,player.y,phi,HB.ybWeep.R,1.0);yFX('hy.weep',{hero:yHero(),phi,r:HB.ybWeep.R,targets:L,lead:.02});
    for(const e of L){if(yHit(e,m,'ybWeep',{C})>0){yMask(e,0);a.hitConfirmed=true;}}}});}
function mkYbScorn(c){const t=yTgt(c,HB.ybScorn.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t),m=yLv(HB.ybScorn.dmg,'ybScorn'),C=yC('ybScorn'),R=HB.ybScorn.R;
  return yBurst({key:'ybScorn',name:'Scorn Mask',phi,speed:2.4,glow:YC.scorn,f:a=>{const cx=t.x,cy=t.y,fl=Math.min(.8,Math.hypot(cx-player.x,cy-player.y)/420);
    yFX('hy.scorn',{hero:yHero(),target:{x:cx,y:cy,z:0},targets:yNear(cx,cy,R+40),r:R});
    setFxTimer(fl,()=>{for(const e of yNear(cx,cy,R))if(yHit(e,m,'ybScorn',{C})>0)yMask(e,1);});a.hitConfirmed=true;}});}
function mkYbSleep(c){const R=HB.ybSleep.R,t=c&&c.gx!=null?null:yTgt(c,HB.ybSleep.range),gx=c&&c.gx!=null?c.gx:(t?t.x:player.x+Math.cos(player.phi)*160),gy=c&&c.gy!=null?c.gy:(t?t.y:player.y+Math.sin(player.phi)*160);
  const m=yLv(HB.ybSleep.dmg,'ybSleep'),C=yC('ybSleep');
  return yBurst({key:'ybSleep',name:'Sleepy Mask',phi:Math.atan2(gy-player.y,gx-player.x),speed:2.4,glow:YC.sleepy,f:a=>{const fl=Math.min(.8,Math.hypot(gx-player.x,gy-player.y)/400);
    yFX('hy.sleep',{hero:yHero(),x2:gx,y2:gy,r:R});setFxTimer(fl,()=>{for(const e of yNear(gx,gy,R))if(yHit(e,m,'ybSleep',{C})>0)yMask(e,2);});a.hitConfirmed=true;}});}
function mkYbFeint(c){const B=HB.ybFeint,t=c&&c.gx!=null?null:yTgt(c,B.range),gx=c&&c.gx!=null?c.gx:(t?t.x:player.x+Math.cos(player.phi)*180),gy=c&&c.gy!=null?c.gy:(t?t.y:player.y+Math.sin(player.phi)*180);
  const m=yLv(B.dmg,'ybFeint'),C=yC('ybFeint');
  return yBurst({key:'ybFeint',name:'Feint Troupe',phi:Math.atan2(gy-player.y,gx-player.x),speed:2.4,glow:YC.mag,f:a=>{let L=yCopiers(),temp=false;
    if(!L.length){L=yPerf(yCount(),player.x,player.y,B.T+1.2);temp=true;}const until=gameTime+B.T;
    L.forEach((d,i)=>{const an=i/L.length*TAU;d.go={x:gx+Math.cos(an)*44,y:gy+Math.sin(an)*32,until:until+.1};});
    yDecoy(gx,gy,B.T,'feint',B.lure);yFX('hy.feint',{hero:yHero(),x2:gx,y2:gy,n:L.length,dur:B.T,targets:yNear(gx,gy,B.lure+20)});
    L.forEach((d,i)=>setFxTimer(B.T-.05+i*.16,()=>{const x=d.x,y=d.y;for(const e of yNear(x,y,B.R))if(yHit(e,m,'ybFeint',{C,noCopy:1})>0)yMask(e,1);shake(.8);
      if(!temp&&yL('ybClap')){d.fast=gameTime+HB.ybClap.fast;yGain(d,HB.ybClap.laugh,null);}d.go=null;if(temp)d.until=gameTime+.05;}));a.hitConfirmed=true;}});}
function mkYbMirror(c){return yBurst({key:'ybMirror',name:'Mirror Mask',speed:2.6,glow:'#e0d0ff',f:()=>{const T=HB.ybMirror.T;HY.mirrorT=gameTime+T;addBuff('ybMirror',T);
  const e=player.attackTarget&&!player.attackTarget.dead?player.attackTarget:yNearest(player.x,player.y,300);yFX('hy.mirror',{hero:player,target:e||{x:player.x+Math.cos(player.phi)*80,y:player.y+Math.sin(player.phi)*80,z:0},dur:T,block:99});}});}
function mkYbUlt(c){const B=HB.ybUlt,pw=yLv(B.pow,'ybUlt'),fin=yLv(B.fin,'ybUlt'),C=yC('ybUlt'),cx=player.x,cy=player.y;
  return yLong({key:'ybUlt',name:'Grand Medley',phi:player.phi,T:B.beats*B.gap+.75,glow:YC.mag,f:()=>{yMk('stage',cx,cy,B.R,B.beats*B.gap+.8);for(let i=0;i<4;i++){const a0=i*TAU/4;yMk('spot',{life:B.beats*B.gap+.2,a:.4,r:50,col:['#fff0b0','#ffb0ef','#c8e6ff','#ffe0a0'][i],at:t=>({x:cx+Math.cos(a0+t*1.6)*B.R*.55,y:cy+Math.sin(a0+t*1.6)*B.R*.45})});}
    let ptr=HY.me.ptr;const D2=yCopiers().slice(0,HY_BAL.troupe.dmgMax);
    for(let i=0;i<B.beats;i++)setFxTimer(.2+i*B.gap,()=>{const L=yNear(cx,cy,B.R);if(!L.length)return;const e=L[i%L.length],P=yPockets();
      const T=P.length?P[(ptr++)%P.length].T:null;
      if(T&&T.s!=='heal')yStExec(T,{x:cx+Math.cos(i*2.4)*60,y:cy+Math.sin(i*2.4)*44,z:0},e,yManual(T)*pw,{key:'ybUlt',C,mini:1,auto:1});
      else{yJokerU(e,HB.ybAuto.joker*pw,C);}
      D2.forEach((d,j)=>{const e2=L[(i+j+1)%L.length];if(!e2||e2.dead)return;const T2=P.length?P[(ptr+j)%P.length].T:null;yStrike(d,e2);if(T2&&T2.s!=='heal')yStExec(T2,{x:d.x,y:d.y,z:0},e2,yManual(T2)*pw*yCopyK(),{key:'ybUlt',clone:1,mini:1});});
      for(const q of L)yMask(q,i%3,Math.max(4,HY_BAL.mask.T-i*B.gap));});
    setFxTimer(.2+B.beats*B.gap+.1,()=>{for(let i=0;i<5;i++)setFxTimer(i*.09,()=>{const a=Math.random()*TAU,d=Math.random()*.7*B.R;yMk('firework',cx+Math.cos(a)*d,cy+Math.sin(a)*d*.8,110,{s:1});});
      for(const e of yNear(cx,cy,B.R))yHit(e,fin,'ybUlt',{C,ult:1,big:1});shake(3);
      if(yL('ybStand')){const N=yAutoN();HY.me.laugh=N;for(const d of yCopiers())d.laugh=N;for(const k of HY_PK)player.cd[k]=0;}});}});}
function yJokerU(e,m,C){yFX('hy.joker',{hero:yHero(),target:e});setFxTimer(.25,()=>{if(!e.dead)yHit(e,m,'ybUlt',{br:'B',magic:true,sure:1,ult:1,C});});}
/* pocket buttons: the stolen skill pressed by hand (physical ones can miss) */
function mkPocket(i){return function(c){const P=yPockets(),p=P[i];if(!p){yNo('กระเป๋าว่าง — ใช้ Mimic ขโมยท่าก่อน');return null;}const T=p.T,key=HY_PK[i],t=yTgt(c,320),phi=yPhi(c,t),m=yManual(T),C=yC(key);
  if(!t&&(T.s==='single'||T.s==='ground'||T.s==='zone')){yNo('ไม่มีเป้าหมาย');return null;}HY.face=T.el;
  return yBurst({key,name:T.n,phi,speed:2.4,glow:'#c08aff',f:a=>{yStExec(T,yHero(),t&&!t.dead?t:null,m,{key,C,phi});a.hitConfirmed=true;}});};}

/* ---------- C · Rift Ringmaster ---------- */
function mkYxPack(c){const t=yTgt(c,HB.yxPack.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const phi=angTo(t);
  return yBurst({key:'yxPack',name:'Pack Encircle',phi,speed:2.2,glow:YC.mag,f:()=>{let L=yCopiers();if(!L.length)L=yPerf(yCount(),player.x,player.y,1.4);const n=L.length;
    L.forEach((d,i)=>{const a=i/n*TAU+.4;d.go={x:t.x+Math.cos(a)*(t.r+46),y:t.y+Math.sin(a)*(t.r+36),until:gameTime+1.1};d.face=a+Math.PI;});
    yFX('hy.encircle',{hero:yHero(),target:t,n});
    setFxTimer(.45,()=>{if(t.dead)return;if(n>=3&&!yOpen(t)){t._hyLock=0;ySpellbind(t);}else yStare(t,yBig(t)?Math.min(HB.yxPack.boss,n):n,null,true);});}});}
function yCarnExtras(){HY.dbl=HY.dbl.filter(d=>d.role!=='carn');for(let i=0;i<HY_BAL.troupe.carnTmp;i++)HY.dbl.push(yNewD('carn',{slot:10+i,ptr:HY.me.ptr+7+i,x:player.x+(i?60:-60),y:player.y+16}));}
function mkYxCarnival(c){const T=HB.yxCarnival.T;return yBurst({key:'yxCarnival',name:'Rift Carnival',speed:2,glow:YC.mag,f:()=>{HY.carnT=gameTime+T;
  if(!yTrOn()||HY.tr.until<gameTime+T)ySummon(Math.max(T,yTrOn()?HY.tr.until-gameTime:0));yCarnExtras();
  addBuff('yxCarnival',T);addBuff('ynTroupe',HY.tr.until-gameTime);yFX('hy.carnival',{hero:player,dur:3.5});shake(1.4);}});}
function mkYxJoke(c){const t=yTgt(c,HB.yxJoke.range);if(!t){yNo('ไม่มีเป้าหมาย');return null;}const B=HB.yxJoke,base=Math.atan2(t.y-player.y,t.x-player.x),sd=base+Math.PI/2;
  let px=t.x-Math.cos(base)*(t.r+20)+Math.cos(sd)*18,py=t.y-Math.sin(base)*(t.r+20)+Math.sin(sd)*18;if(!yFree(px,py)){px=player.x;py=player.y;}const C=yC('yxJoke');
  return yBurst({key:'yxJoke',name:'Killing Joke',phi:base,speed:2.4,glow:YC.mag,f:()=>{yFX('hy.joke',{hero:{x:px,y:py,z:0},target:t});player.x=px;player.y=py;faceTo(Math.atan2(t.y-py,t.x-px));
    setFxTimer(B.delay,()=>{if(t.dead)return;const st=yStareUse(t),m=B.dmg+B.per*st;t._hyS=0;t._hyST=0;yMk('stare',t,0);yUnbind(t);
      yHit(t,m,'yxJoke',{C,bs:1,sure:1,big:1,noStare:1});shake(2.6);stop(80);if(t.dead&&!yBig(t))player.cd.yxJoke=Math.max(0,(player.cd.yxJoke||0)-B.cdr);});}});}
function mkYxFaces(c){const B=HB.yxFaces,C=yC('yxFaces');return yBurst({key:'yxFaces',name:'Thousand Faces',speed:2.2,glow:YC.mag,f:()=>{const L=yNear(player.x,player.y,B.R);yFX('hy.faces',{hero:yHero(),r:B.R,targets:L});
  setFxTimer(.15,()=>{for(const e of L){if(yHit(e,B.dmg,'yxFaces',{C})>0){yMask(e,0);yMask(e,1);yMask(e,2);}}});HY.facesT=gameTime+B.T;addBuff('yxFaces',B.T);shake(1.6);}});}

const HY_MAKE={ynTroupe:mkYnTroupe,ynCackle:mkYnCackle,ynSwitch:mkYnSwitch,ynVoice:mkYnVoice,
  yaMock:mkYaMock,yaFlip:mkYaFlip,yaMelt:mkYaMelt,yaBite:mkYaBite,yaJuggle:mkYaJuggle,yaExec:mkYaExec,yaUlt:mkYaUlt,
  ybMimic:mkYbMimic,ybWeep:mkYbWeep,ybScorn:mkYbScorn,ybSleep:mkYbSleep,ybFeint:mkYbFeint,ybMirror:mkYbMirror,ybUlt:mkYbUlt,
  yxPack:mkYxPack,yxCarnival:mkYxCarnival,yxJoke:mkYxJoke,yxFaces:mkYxFaces};
const HY_ZIGZAG=[['ynTwirl','ynTroupe'],['yaMock','yaFlip'],['ybMimic','ybAuto']];

/* =====================================================================
   9. POCKETS — saved per mode (test / play), buttons ybP1–ybP6 follow what the pockets hold
   ===================================================================== */
const yKey=()=>'tl_hy_pockets_v1'+((window.AFProgress&&AFProgress.mode==='test')?'_test':'');
function ySave(){try{localStorage.setItem(yKey(),JSON.stringify({pk:HY.pk,pkT:HY.pkT,last:HY.lastLand}));}catch(_){}}
function yLoad(){try{const o=JSON.parse(localStorage.getItem(yKey())||'null');for(let i=0;i<6;i++){HY.pk[i]=o&&o.pk&&HY_STI[o.pk[i]]?o.pk[i]:null;HY.pkT[i]=+(o&&o.pkT&&o.pkT[i])||0;}HY.lastLand=o?o.last:null;}catch(_){}}
window.hyPocketSet=ids=>{HY.pk=[null,null,null,null,null,null];(ids||[]).forEach((id,i)=>{const T=HY_STI[id];if(!T)return;const s=HY.pk[T.land]?5:T.land;HY.pk[s]=id;HY.pkT[s]=Date.now()+i;});ySave();yPocketRefresh();try{applyStats();}catch(_){}};
function yPocketRefresh(){const P=yPockets();let ch=false;
  HY_PK.forEach((k,i)=>{const S=SKILLS[k];if(!S)return;const p=P[i];
    if(p){const T=p.T,sh=HY_BAL.steal.shape[T.s],nm=T.n;if(S.name!==nm){S.name=nm;ch=true;}S.mp=T.p?sh.mpP:sh.mp;S.cd=sh.cd;S.icon=['star',HY_LANDS[p.slot].c,'#1a0a33'];S.th=`ท่าขโมย · ${T.h}`;S.radius=T.s==='ground'||T.s==='zone'?()=>T.R||130:undefined;if(typeof SK_DT!=='undefined'&&window.SP_RULE)SK_DT[k]=T.s==='heal'?'h':T.p?'p':'m';   /* after sp_rules.js ran: its −40 % never touches a pocket (its SP is the shape's own, physical already cheaper) */
      try{if(typeof SKILL_ICON_ART!=='undefined')SKILL_ICON_ART[nm]=yStIcon(T);}catch(_){}
      const pw=yManual(T),am=yL('ybAuto')?yAutoMul():0;JG_DESC[k]={d:`ท่าขโมยจาก${T.h} (${HY_LANDS[p.slot].n}) · ${T.p?'กายภาพ ใช้ ATK โดน DEF กดเองพลาดได้':'เวท ใช้ MATK โดน MDEF ไม่พลาด'} · รูปแบบ${HY_SHAPE_TH[T.s]}${T.x?' + '+HY_X_TH[T.x]:''}`,
        lv:{1:[T.s==='heal'?`ฟื้น HP = MATK×${pw.toFixed(2)}`:`${T.p?'ATK':'MATK'}×${pw.toFixed(2)}${T.s==='zone'?' รวมทุกจังหวะ':T.s==='single'?'':' ทุกตัวที่โดน'}`,am?`ออโต้เงา ×${am} · ร่างเงา ×${HY_BAL.troupe.copy}`:'',`Cooldown ${sh.cd} วิ`].filter(Boolean)}};
}
    else{const nm='Rift Pocket '+(i+1);if(S.name!==nm){S.name=nm;ch=true;}S.icon=['star','#5a3a8a','#1a0a33'];JG_DESC[k]={d:'กระเป๋าว่าง — ใช้ Mimic ขโมยท่า (กระเป๋าที่ใช้ได้ = เลเวล Mimic)',lv:{1:[]}};if(typeof SK_DT!=='undefined')delete SK_DT[k];}});
  HY._pkSig=yPkSig();if(ch&&typeof buildHotbar==='function')try{buildHotbar();}catch(_){}}
const yPkSig=()=>yPockets().map(p=>p.T.id).join(',')+'|'+yL('ybAuto')+'|'+yL('ybMimic');

/* =====================================================================
   10. AUTO · HOOKS · INSTALL
   ===================================================================== */
function hyenaAutoTick(){if(busy()||player.casting||targeting||player.pending)return false;
  const ready=k=>yL(k)>0&&SKILLS[k]&&SKILLS[k].make&&!(player.cd[k]>0)&&player.mp>=(SKILLS[k].mp||0);
  const t=(player.attackTarget&&!player.attackTarget.dead)?player.attackTarget:nearestEnemy(player.x,player.y,460);
  const hp=player.hp/player.maxHp,cast=(k,c)=>{if(t)player.attackTarget=t;castSkill(k,c||(t?{target:t,phi:angTo(t),gx:t.x,gy:t.y}:{}));return true;};
  if(!t)return false;const d=dist(player,t),near=yNear(player.x,player.y,240),B=yBuildB();
  if(!yTrOn()&&ready('ynTroupe'))return cast('ynTroupe');
  if((t.boss||near.length>=3)&&ready('yxCarnival'))return cast('yxCarnival');
  if(B){if(hp<.45&&ready('ybMirror'))return cast('ybMirror');
    if((t.boss||near.length>=3)&&ready('ybUlt'))return cast('ybUlt');
    if(near.length>=3&&ready('yxFaces'))return cast('yxFaces');
    if(ready('ybWeep')&&d<HB.ybWeep.R)return cast('ybWeep');
    if(ready('ybScorn')&&!yMaskOn(t,1))return cast('ybScorn');
    if(ready('ybSleep')&&!yMaskOn(t,2))return cast('ybSleep');
    if(near.length>=4&&ready('ybFeint'))return cast('ybFeint');
    for(const k of HY_PK)if(ready(k))return cast(k);
    if(ready('ybMimic')&&t._hyEcho){const T=HY_STI[t._hyEcho];if(T&&!HY.pk[T.land])return cast('ybMimic');}
    return false;}
  if(hp<.35&&ready('yaMelt')&&!HY.melt)return cast('yaMelt');
  if((t.boss||near.length>=3)&&ready('yaUlt'))return cast('yaUlt');
  if(yOpen(t)){for(const k of ['yaBite','yaExec','yxJoke'])if(ready(k))return cast(k);if(ready('yaFlip'))return cast('yaFlip');}
  if(ready('yxPack')&&!yOpen(t)&&!((t._hyLock||0)>gameTime))return cast('yxPack');
  for(const k of ['yaMock','yaJuggle','yaFlip'])if(ready(k)&&!((t._hyLock||0)>gameTime&&k!=='yaFlip'))return cast(k);
  if(yStareUse(t)>=2&&ready('yaExec'))return cast('yaExec');
  const P=yPockets();for(let i=0;i<P.length;i++){const k=HY_PK[i];if(P[i].T.p&&ready(k))return cast(k);}   /* A STR + B row 1: physical pockets while the stares build */
  return false;}
/* monsters: lose him in Shadow Melt, slower swings when sleepy / silenced, walk to decoys */
function yEnemyTick(e,dt){if(e._hyDone)yClearE(e);
  if(HY.melt&&HY.melt.until>gameTime&&(!yBig(e)||gameTime<HY.melt.t0+HB.yaMelt.boss)){e.aggro=0;e.atk=0;}
  const sl=yMaskOn(e,2),si=(e._hySil||0)>gameTime;if((sl||si)&&(e.acd||0)>(e._hyAcd||0)+.3)e.acd+=(sl?HB.ybSleep.gap:0)+(si?.6:0);e._hyAcd=e.acd||0;
  return yLureTick(e,dt);}

function installHyena(){
  for(const k in SKILLS)delete SKILLS[k];for(const k in LV)delete LV[k];for(const k in CSK)delete CSK[k];
  setTimeout(()=>{try{CTIER_LV[1]=LVC.g(55);CTIER_LV[2]=LVC.g(60);CTIER_LV[3]=LVC.g(70);CTIER_LV[4]=LVC.g(80);}catch(_){}},0);
  for(const d of HY_DEFS){const b=HB[d.key]||{};const sk={id:d.id,name:d.name,br:d.br,row:d.row||d.tier,max:d.br==='C'?1:d.max,type:d.type,icon:yIconSpec(d),th:d.d.replace(/^\([^)]*\)\s*/,'').replace(/^\[[^\]]*\]\s*/,'').slice(0,40),characterId:'rift_corsair'};
    if(b.mp!=null)sk.mp=b.mp;const cd=Array.isArray(b.cd)?b.cd[b.cd.length-1]:b.cd;if(cd)sk.cd=cd;if(b.range)sk.range=b.range;if(d.passive)sk.passive=1;if(d.ult)sk.ult=1;if(d.enh)sk.enh=d.enh;if(d.pre&&d.br!=='C')sk.pre=d.pre;if(d.radius)sk.radius=d.radius;if(d.col)sk.col=d.col;
    if(HY_MAKE[d.key])sk.make=HY_MAKE[d.key];
    if(d.br==='C'){sk.tier=d.tier;const pre=d.pre||[];sk.creq=()=>pre.every(([q,l])=>(LV[q]||0)>=l);sk.rq=pre.map(([q,l])=>`${HY_DEFS.find(x=>x.key===q).name} Lv.${l}`).join(' + ');CSK[d.key]=sk;}
    SKILLS[d.key]=sk;
    JG_DESC[d.key]={d:(d.br==='C'?(d.passive?'[Enhancement] ':''):'')+d.d,lv:(()=>{const o={};for(let i=1;i<=(d.br==='C'?1:d.max);i++)o[i]=d.lv(i).filter(Boolean);return o;})()};}
  /* cooldowns that shrink with the level (Cackle, Switcheroo, Shadow Melt): the level's own value */
  for(const k of ['ynCackle','ynSwitch','yaMelt']){const S=SKILLS[k];Object.defineProperty(S,'cd',{get:()=>yLv(HB[k].cd,k)+(S._cdd||0),set:v=>{S._cdd=(+v||0)-yLv(HB[k].cd,k);},enumerable:true,configurable:true});}
  /* the pocket buttons (not in the tree): what each holds decides name, power, SP and cooldown (yPocketRefresh) */
  HY_PK.forEach((k,i)=>{SKILLS[k]={id:'HY-P0'+(i+1),name:'Rift Pocket '+(i+1),br:'B',row:1,max:1,type:'melee',range:300,mp:12,cd:6,icon:['star','#5a3a8a','#1a0a33'],th:'ท่าที่ขโมยมา',characterId:'rift_corsair',make:mkPocket(i),pocket:1,enh:'ybMimic'};
    JG_DESC[k]={d:'กระเป๋าว่าง',lv:{1:[]}};});
  for(const k in SKILLS)LV[k]=SKILLS[k].max;
  /* a pocket button is 'learned' exactly while its pocket holds a usable skill (saves, the bench's branch skip and Mimic's level follow at once) */
  HY_PK.forEach((k,i)=>{delete LV[k];Object.defineProperty(LV,k,{get:()=>{try{return yPockets()[i]?1:0;}catch(_){return 0;}},set:()=>{},enumerable:true,configurable:true});});
  if(typeof jgBuildReq==='function'){const _b=jgBuildReq;jgBuildReq=function(){_b();for(const [a,b] of HY_ZIGZAG){const A=SKREQ[a],B=SKREQ[b];if(!A||!B)continue;
    B.forEach((r,i)=>{if(i>0)r.need.push([a,Math.min(SKILLS[a].max,i+1)]);});A.forEach((r,i)=>{if(i>0&&i<=B.length)r.need.push([b,i]);});}};}
  /* the tree / skill points never show or count the pocket buttons */
  if(typeof skMainRows==='function'&&!skMainRows._hy){const _r=skMainRows;skMainRows=function(br){const R=_r(br);return R&&R.map(r=>r.filter(k=>!(SKILLS[k]&&SKILLS[k].pocket))).filter(r=>r.length);};skMainRows._hy=1;}
  if(typeof spUsed==='function'&&!spUsed._hy){const _s=spUsed;spUsed=function(br){let n=_s(br);if(!br||br==='B')for(const k of HY_PK)n-=LV[k]||0;return n;};spUsed._hy=1;}
  /* damage type: Basic column = the higher of ATK / MATK, A = ATK, B = MATK; stolen skills pass their own type on every hit */
  Object.assign(SK_DT,{ynConfetti:'b',ybAuto:'m',ybMirror:'m',yaReturn:'p',yxJoke:'p',yxFaces:'m'});
  Object.assign(SK_CC,{ynCackle:{flinch:.5},ynConfetti:{flinch:.3},yaMock:{flinch:.25},yaFlip:{flinch:.4},yaBite:{flinch:.5},yaJuggle:{flinch:.2},yaExec:{flinch:.35},yaUlt:{flinch:.3},
    yxJoke:{air:1},ybWeep:{slow:2},ybScorn:{flinch:.3},ybSleep:{slow:3},ybFeint:{flinch:.3},ybUlt:{flinch:.3},ybMirror:{flinch:.5},yxFaces:{slow:2}});
  Object.assign(SK_KO,{basic:1,ynCackle:.5,ynConfetti:1.6,yaMock:1.2,yaFlip:2.2,yaBite:2.6,yaJuggle:1,yaReturn:.6,yaExec:1.4,yaUlt:1.4,yxJoke:4,ybWeep:1.2,ybScorn:1.6,ybSleep:1.2,ybFeint:1.4,
    ybMirror:2,ybUlt:1.4,ybAuto:.8,ybP1:1.2,ybP2:1.2,ybP3:1.2,ybP4:1.2,ybP5:1.2,ybP6:1.2,yxFaces:1.6});
  TABS.length=0;TABS.push({n:'Assassin',keys:['yaMock','yaFlip','yaBite','yaJuggle','yaExec','yaUlt','yaMelt','ynSwitch','ynTroupe','ynCackle']},
    {n:'Chaser',keys:['ybWeep','ybScorn','ybSleep','ybFeint','ybMirror','ybUlt','ybMimic','ynTroupe','ynCackle','ynSwitch']},
    {n:'Pockets',keys:['ybP1','ybP2','ybP3','ybP4','ybP5','ybP6','ybMimic','ynTroupe','ynVoice','ynSwitch']},
    {n:'Ringmaster',keys:['yxPack','yxJoke','yxFaces','yxCarnival','ynVoice','ynCackle','ynTroupe','yaMelt','ybMirror','ynSwitch']});
  Object.assign(BUFFDEF,{ynTroupe:{n:'คณะเงา (Shadow Troupe)',c:YC.rift,i:'TRP'},yaMelt:{n:'Shadow Melt',c:'#5a1fa8',i:'MELT'},ybMirror:{n:'Mirror Mask',c:'#e0d0ff',i:'MIR'},
    yxCarnival:{n:'Rift Carnival',c:YC.mag,i:'CARN'},yxFaces:{n:'Thousand Faces',c:YC.scorn,i:'FACE'},hyLaugh:{n:'ฮา (Auto Shadow Spell)',c:YC.mag,i:'HA'}});
  {const P=HY_ICONS_PAINTED?k=>'assets/icons/hyena/'+k+'.webp':k=>HY_ICON[k];window.BUFF_ART=Object.assign(window.BUFF_ART||{},{ynTroupe:P('ynTroupe'),yaMelt:P('yaMelt'),ybMirror:P('ybMirror'),yxCarnival:P('yxCarnival'),yxFaces:P('yxFaces'),hyLaugh:HY_ICONS_PAINTED?'assets/icons/hyena/buff/hyLaugh.webp':yJokerIcon()});}
  JOB.name='Fool of the Rift';JOB.hpA=1.5;JOB.hpB=5;JOB.spB=3.2;
  ITEMS.riftStiletto={n:'Rift Stiletto',slot:'rhand',two:1,kind:'Stiletto',atk:130,matk:130,wlv:3,aspd:174,ref:6,cards:2,w:60,b:{luk:2},size:{small:1,medium:1,large:1},d:'มีดสติเลตโตคริสตัลม่วง การ์ดเปลือกหอยทอง (ATK + MATK) LUK +2'};
  ITEMS.corsairFang={n:"Corsair's Rift Fang",slot:'rhand',two:1,kind:'Stiletto',atk:145,matk:150,wlv:4,aspd:172,ref:4,cards:1,w:70,b:{dex:3},size:{small:1,medium:1,large:1},d:'เขี้ยวรอยแยกของโจรสลัด DEX +3'};
  EQ.rhand='riftStiletto';INV.length=0;INV.push('corsairFang','vikinghelm','ringPrec','clipLuck');
  /* Jester's Luck (LUK) and Collector's Pride (MATK per filled pocket) as flat bonuses on the status */
  if(typeof gearCalc==='function'&&!gearCalc._hy){const _g=gearCalc;gearCalc=function(){_g.apply(this,arguments);try{if(yL('ynLuck'))BON.luk=(BON.luk||0)+yLv(HB.ynLuck.luk,'ynLuck');
      if(yL('ybPride')&&typeof D!=='undefined'&&D){const n=yPockets().length;if(n)BON.matk=(BON.matk||0)+n*yLv(HB.ybPride.matk,'ybPride');}}catch(_){}};gearCalc._hy=1;}
  window.jgHit=()=>0;window.jgCrit=()=>0;window.jgCritDmg=()=>0;window.jgDmgTaken=()=>1;
  /* backstab = ignores DEF; Scorn Mask / Bone crack cut DEF; Painted Audience: stolen hits on masked enemies + Lv × n (≤ the hit's own power) */
  window.jgDmgMul=(e,o)=>{if(!o)return 1;let cut=0;if(o._hyBS)cut+=9999;
    if(e){if(yMaskOn(e,1))cut+=PS.lv*HB.ybScorn.cut;if(!o.magic&&(e._hyBone||0)>gameTime)cut+=PS.lv*HB.yaBite.crack;}if(cut)o._defCut=(o._defCut||0)+cut;
    let fl=0;if(o._hySt&&e&&yMaskN(e)&&yL('ybAudience'))fl+=PS.lv*yLv(HB.ybAudience.flat,'ybAudience');if(!fl)return 1;
    const base=Math.max(1,o.magic?D.mag:D.patk);return (base+Math.min(fl,base))/base;};
  window.jgPreHit=()=>1;
  window.jgAbsorb=(d,e)=>{
    /* Mirror Mask: the next blow is caught and reflected (a hero echo's move is copied too) */
    if(HY.mirrorT>gameTime&&e&&!e.dead){HY.mirrorT=0;delete player.buffs.ybMirror;yHit(e,yLv(HB.ybMirror.dmg,'ybMirror'),'ybMirror',{big:1,C:yC('ybMirror')});
      yFX('hy.mirror',{hero:player,target:e,dur:.5,block:.02,steal:e._hyEcho?1:0,el:HY.face});if(e._hyEcho)ySteal(e);addFx(new DText({x:player.x,y:player.y,z:90,text:'REFLECT',color:'#e0d0ff',size:13,life:.8}));return 0;}
    let r=0;if(e){if(yMaskOn(e,0))r+=PS.lv*HB.ybWeep.cut;if((e._hyDis||0)>gameTime)r+=e._hyDisV||0;}d=Math.max(1,Math.round(d-r));
    /* Body Double: a double takes the killing blow */
    if(d>=player.hp&&yL('yxBody')&&gameTime>=HY.bodyT){const L=yCopiers();if(L.length){const v=L[L.length-1];HY.bodyT=gameTime+HB.yxBody.cd;HY.dbl=HY.dbl.filter(q=>q!==v);if(HY.tr)HY.tr.n=Math.max(0,HY.tr.n-1);
      player.iframes=Math.max(player.iframes||0,HB.yxBody.inv);yFX('hy.bodydouble',{hero:yHero(),target:e});addFx(new DText({x:player.x,y:player.y,z:96,text:'Body Double!',color:YC.rift2,size:13,life:1}));return Math.max(0,player.hp-1);}}
    return d;};
  window.jgPostHit=()=>{};
  window.jgMove=()=>(HY.melt&&HY.melt.until>gameTime&&player.speed>0)?(player.speed+HB.yaMelt.mv)/player.speed:1;
  window.jgDetect=()=>(HY.melt&&HY.melt.until>gameTime)?0:1;window.jgAspd=()=>1;window.jgRecover=()=>1;window.jgBleedMul=()=>1;window.jgOnSkillHit=()=>{};
  window.jgPlayerAlpha=()=>(HY.melt&&HY.melt.until>gameTime)?.3:1;
  window.jgAfterHurt=(e,dmg,crit,o)=>{if(o)o._hyCrit=crit;};
  window.jgEnemyTick=(e,dt)=>yEnemyTick(e,dt);
  window.hyenaAutoTick=hyenaAutoTick;
  /* his own 2.5D atlas (assets_hyena25.js): the sprite is drawn CHAR_SCALE× about the feet, the engine's live socket carries only
     the hero-size part (SOCK_K) → scaled by the atlas part (HYN_K) here, so the dagger socket (trails, glows) sits on the drawn blade */
  if(window.HYN_ART&&typeof liveSocket==='function'&&!liveSocket._hy){const LS0=liveSocket,k=window.HYN_K||1;
    liveSocket=function(){const s=LS0.apply(this,arguments);if(!s||Math.abs(k-1)<1e-6)return s;
      const [x,y]=P(player.x,player.y,player.z||0),f=q=>[x+(q[0]-x)*k,y+(q[1]-y)*k],head=f(s.head),grip=f(s.grip);return {head,grip,w:r2w(head),inner:[(head[0]+grip[0])/2,(head[1]+grip[1])/2]};};
    liveSocket._hy=1;}
  mkBasic=mkHyBasic;yEnsure();
  for(const k in SKILLS){const sk=SKILLS[k];if(sk.make&&!sk.make._yE){const mk=sk.make;sk.make=function(){yEnsure();return mk.apply(this,arguments);};sk.make._yE=1;}}
  SKILLS.ybMimic.noBench=1;   /* the bench uses the standard pocket sets (window.__HY_POCKETS), a steal would change them */
  yLoad();yPocketRefresh();
  try{document.title='Totem Legend — Rift Corsair';const nm=document.querySelector('.nm b'),cl=document.querySelector('.nm .cls');if(nm)nm.textContent='Rift Corsair';if(cl)cl.textContent='Fool of the Rift';}catch(e){}
  window.HY=HY;window.HY_DEFS=HY_DEFS;window.HY_BAL=HY_BAL;window.HY_ST=HY_ST;window.yCol=yCol;window.hyPockets=yPockets;
  /* dev tools (tools/skill_shapes_probe.js): forget what earlier casts left behind */
  window.heroShapeReset=()=>{Object.assign(HY,{dbl:[],tr:null,dec:[],melt:null,emergeT:-9,mirrorT:0,facesT:0,carnT:0,flip2:0});HY.me.laugh=0;};}
/* the pocket buttons follow the pockets (a steal, a new Mimic level, the bench's branch skip, test mode) */
{const _u=YCore.prototype.update;YCore.prototype.update=function(dt){if(!HY._ld){HY._ld=1;yLoad();HY._pkSig=null;}this.pk=(this.pk||0)-dt;if(this.pk<=0){this.pk=.5;try{if(HY._pkSig!==yPkSig())yPocketRefresh();}catch(_){}}return _u.call(this,dt);};}

/* =====================================================================
   11. ICONS (code SVG until painted ones exist in assets/icons/hyena)
   ===================================================================== */
const HY_ICONS_PAINTED=true,HY_ICON={};
if(!HY_ICONS_PAINTED)window.EX_ICON_SKIP=Object.assign(window.EX_ICON_SKIP||{},{hyena:1});
const ySvg=(g,bg,col,frame)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><defs><radialGradient id="g" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="${col}" stop-opacity=".24"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></radialGradient></defs><rect width="44" height="44" rx="7" fill="${bg}"/><rect width="44" height="44" rx="7" fill="url(#g)"/>${g}${frame||''}</svg>`;
const yUrl=s=>'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s);
const YG=(()=>{const ink='#12061f',gold='#ffc23a',vio='#b07aff',mag='#ff4fd8',L=(a,b,c,e,cl,w=2.4)=>`<path d="M${a} ${b} L${c} ${e}" stroke="${cl}" stroke-width="${w}" stroke-linecap="round" fill="none"/>`;
  const dag=(x1,y1,x2,y2,c='#c79bff')=>{const a=Math.atan2(y2-y1,x2-x1),ux=Math.cos(a),uy=Math.sin(a),nx=-uy,ny=ux,gx=x1+ux*7,gy=y1+uy*7;
    return L(x1,y1,gx,gy,'#6a3a1a',3)+`<path d="M${(gx+nx*4.5).toFixed(1)} ${(gy+ny*4.5).toFixed(1)} L${(gx-nx*4.5).toFixed(1)} ${(gy-ny*4.5).toFixed(1)}" stroke="${gold}" stroke-width="2.6" stroke-linecap="round"/><path d="M${(gx+nx*2.6).toFixed(1)} ${(gy+ny*2.6).toFixed(1)} L${x2} ${y2} L${(gx-nx*2.6).toFixed(1)} ${(gy-ny*2.6).toFixed(1)} Z" fill="${c}" stroke="${ink}" stroke-width="1"/>`;};
  const eye=(cx=22,cy=22,s=1)=>`<path d="M${cx-13*s} ${cy} Q${cx} ${cy-12*s} ${cx+13*s} ${cy} Q${cx} ${cy+12*s} ${cx-13*s} ${cy} Z" fill="#fbe8ff" stroke="${ink}" stroke-width="1.2"/><circle cx="${cx}" cy="${cy}" r="${5*s}" fill="${vio}"/><ellipse cx="${cx}" cy="${cy}" rx="${1.6*s}" ry="${4*s}" fill="${ink}"/>`;
  const mask=(c,mood,cx=22,cy=22,s=1)=>`<path d="M${cx-13*s} ${cy-7*s} Q${cx} ${cy-12*s} ${cx+13*s} ${cy-7*s} Q${cx+12*s} ${cy+9*s} ${cx} ${cy+12*s} Q${cx-12*s} ${cy+9*s} ${cx-13*s} ${cy-7*s} Z" fill="#f6eefa" stroke="${c}" stroke-width="2"/>`+
    (mood==='weep'?`<path d="M${cx-8*s} ${cy-3*s} Q${cx-5*s} ${cy-6*s} ${cx-2*s} ${cy-3*s} M${cx+2*s} ${cy-3*s} Q${cx+5*s} ${cy-6*s} ${cx+8*s} ${cy-3*s}" stroke="${ink}" stroke-width="1.6" fill="none"/><path d="M${cx-5*s} ${cy} q-1.5 4 0 6 q1.5 -2 0 -6" fill="${c}"/><path d="M${cx-5*s} ${cy+7*s} Q${cx} ${cy+3*s} ${cx+5*s} ${cy+7*s}" stroke="${ink}" stroke-width="1.6" fill="none"/>`
    :mood==='scorn'?`<path d="M${cx-8*s} ${cy-5*s} L${cx-2*s} ${cy-2*s} M${cx+8*s} ${cy-5*s} L${cx+2*s} ${cy-2*s}" stroke="${ink}" stroke-width="1.8"/><path d="M${cx-6*s} ${cy+4*s} Q${cx} ${cy+9*s} ${cx+7*s} ${cy+2*s}" stroke="${ink}" stroke-width="1.6" fill="none"/>`
    :`<path d="M${cx-8*s} ${cy-2*s} L${cx-2*s} ${cy-2*s} M${cx+2*s} ${cy-2*s} L${cx+8*s} ${cy-2*s}" stroke="${ink}" stroke-width="1.8"/><ellipse cx="${cx}" cy="${cy+6*s}" rx="${3*s}" ry="${2*s}" fill="${ink}"/>`);
  const card=(x,y,ang=0,c=vio)=>`<g transform="translate(${x} ${y}) rotate(${ang})"><rect x="-7" y="-10" width="14" height="20" rx="2" fill="#fbf2ff" stroke="${ink}" stroke-width="1.2"/><path d="M0 -6 L4 0 L0 6 L-4 0 Z" fill="${c}"/></g>`;
  const dia=(x,y,r,c)=>`<path d="M${x} ${y-r} L${x+r*.7} ${y} L${x} ${y+r} L${x-r*.7} ${y} Z" fill="${c}"/>`;
  const fig=(x,y,s,c='#3b1a6e',rim=vio)=>`<g transform="translate(${x} ${y}) scale(${s})"><circle cx="-5" cy="-15" r="3.4" fill="${c}" stroke="${rim}" stroke-width="1"/><circle cx="5" cy="-15" r="3.4" fill="${c}" stroke="${rim}" stroke-width="1"/><circle cx="0" cy="-9" r="7" fill="${c}" stroke="${rim}" stroke-width="1.2"/><path d="M-8 12 L-6 -2 Q0 -4 6 -2 L8 12 Z" fill="${c}" stroke="${rim}" stroke-width="1.2"/></g>`;
  const jaw=(c='#f6eefa')=>`<path d="M6 16 Q22 2 38 16 L34 18 L31 14 L28 18 L25 14 L22 18 L19 14 L16 18 L13 14 L10 18 Z" fill="#3b1a6e" stroke="${c}" stroke-width="1.2"/><path d="M6 28 Q22 42 38 28 L34 26 L31 30 L28 26 L25 30 L22 26 L19 30 L16 26 L13 30 L10 26 Z" fill="#3b1a6e" stroke="${c}" stroke-width="1.2"/>`;
  const star=(cx,cy,r,c='#fff')=>`<path d="M${cx} ${cy-r} L${cx+r*.25} ${cy-r*.25} L${cx+r} ${cy} L${cx+r*.25} ${cy+r*.25} L${cx} ${cy+r} L${cx-r*.25} ${cy+r*.25} L${cx-r} ${cy} L${cx-r*.25} ${cy-r*.25} Z" fill="${c}"/>`;
  const ring=(r,c,w=2.2,x='')=>`<circle cx="22" cy="22" r="${r}" fill="none" stroke="${c}" stroke-width="${w}" ${x}/>`;
  const pot=c=>`<path d="M15 18 Q12 34 22 36 Q32 34 29 18 Z" fill="${c}" stroke="${ink}" stroke-width="1.2"/><rect x="16" y="13" width="12" height="5" rx="2" fill="#8a5a2a" stroke="${ink}" stroke-width="1"/>`;
  const mirror=`<ellipse cx="22" cy="17" rx="9" ry="11" fill="#e8f0ff" stroke="${gold}" stroke-width="2.4"/><path d="M22 28 L22 39" stroke="${gold}" stroke-width="3" stroke-linecap="round"/><path d="M17 12 L21 9" stroke="#fff" stroke-width="1.6"/>`;
  const bell=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-6 4 Q-6 -7 0 -7 Q6 -7 6 4 Z" fill="${gold}" stroke="${ink}" stroke-width="1"/><circle cx="0" cy="5" r="1.6" fill="${ink}"/></g>`;
  const zz=(x,y)=>`<path d="M${x} ${y} h5 l-5 5 h5" stroke="#e0daff" stroke-width="1.6" fill="none"/>`;
  return {L,dag,eye,mask,card,dia,fig,jaw,star,ring,pot,mirror,bell,zz,ink,gold,vio,mag};})();
function yIconSpec(d){const k=d.key,br=d.br,col=br==='A'?'#d0a8ff':br==='B'?'#ffb0ef':br==='C'?'#ffe9a8':'#e8dcff',bg=br==='A'?'#1c0b30':br==='B'?'#2a0a26':br==='C'?'#2a1c10':'#1a1426';
  const {L,dag,eye,mask,card,dia,fig,jaw,star,ring,pot,mirror,bell,zz,gold,vio,mag}=YG;
  const G={
    ynTwirl:dag(10,34,34,10)+`<path d="M30 30 a7 7 0 1 1 -2 -9" stroke="${mag}" stroke-width="2" fill="none"/>`,
    ynTroupe:fig(14,30,.9)+fig(30,30,.9)+fig(22,28,1.05,'#5a2fa8'),
    ynCackle:`<path d="M10 30 Q8 14 22 12 Q36 14 34 30 Z" fill="#c9a06a" stroke="#3a2410" stroke-width="1.2"/><path d="M14 24 Q22 34 30 24 Z" fill="#3a0a20"/>`+L(6,10,10,14,mag,1.8)+L(38,10,34,14,mag,1.8)+L(4,20,9,20,mag,1.8),
    ynStomach:`<path d="M10 30 L34 14" stroke="#f6eadc" stroke-width="5" stroke-linecap="round"/><circle cx="9" cy="31" r="3.5" fill="#f6eadc"/><circle cx="35" cy="13" r="3.5" fill="#f6eadc"/>`+L(20,18,26,26,'#3a2410',1.6),
    ynSwitch:fig(13,30,.8)+fig(31,30,.8,'#5a2fa8')+`<path d="M12 12 Q22 4 32 12" stroke="${col}" stroke-width="2" fill="none"/><path d="M29 9 L32 12 L28 14" stroke="${col}" stroke-width="2" fill="none"/>`,
    ynConfetti:dia(22,14,6,'#fff')+dia(13,24,5,vio)+dia(31,24,5,'#111')+dia(22,32,5,gold)+star(32,12,4,mag),
    ynVoice:`<path d="M10 26 L16 26 L22 32 L22 12 L16 18 L10 18 Z" fill="${col}"/>`+`<path d="M27 15 Q31 22 27 29 M31 11 Q37 22 31 33" stroke="${col}" stroke-width="2" fill="none"/>`,
    ynLuck:card(16,22,-14,mag)+card(28,22,14)+star(22,9,4,gold),
    yaMock:dag(8,32,34,16)+`<path d="M28 30 Q33 34 38 30" stroke="${mag}" stroke-width="2" fill="none"/>`+eye(14,12,.45),
    yaEye:eye(),
    yaFlip:`<path d="M8 34 Q22 0 36 34" stroke="${col}" stroke-width="2" stroke-dasharray="3 2" fill="none"/>`+dag(30,14,36,32)+fig(10,34,.55),
    yaFeint:fig(12,32,.7,'#5a2fa8')+eye(30,14,.55)+`<path d="M16 22 Q24 8 34 22" stroke="${col}" stroke-width="1.6" fill="none"/>`,
    yaMelt:`<ellipse cx="22" cy="30" rx="15" ry="6" fill="#12061f" stroke="${vio}" stroke-width="1.6"/>`+`<circle cx="17" cy="28" r="1.6" fill="${mag}"/><circle cx="27" cy="28" r="1.6" fill="${mag}"/>`+fig(22,22,.55,'#3b1a6e'),
    yaAmbush:`<ellipse cx="22" cy="32" rx="14" ry="5" fill="#12061f"/>`+dag(14,34,30,10)+star(31,11,5,mag),
    yaBite:jaw(),
    yaMarrow:jaw('#ffd0e0')+`<path d="M14 22 L30 22" stroke="#f6eadc" stroke-width="4" stroke-linecap="round"/>`,
    yaJuggle:dag(22,36,12,8)+dag(22,36,22,6)+dag(22,36,32,8),
    yaReturn:dag(8,30,30,14)+`<path d="M34 22 Q30 36 12 34" stroke="${col}" stroke-width="2" fill="none"/><path d="M16 30 L11 34 L16 38" stroke="${col}" stroke-width="2" fill="none"/>`,
    yaExec:dag(6,36,26,16)+dag(16,38,36,18)+`<path d="M12 12 Q22 18 32 12" stroke="${mag}" stroke-width="2" fill="none"/>`,
    yaLast:`<path d="M10 30 Q8 14 22 12 Q36 14 34 30 Z" fill="#c9a06a" stroke="#3a2410" stroke-width="1.2"/><path d="M14 24 Q22 34 30 24 Z" fill="#3a0a20"/>`+`<path d="M30 10 a6 6 0 1 1 -6 6" stroke="${gold}" stroke-width="2" fill="none"/>`,
    yaUlt:`<rect x="4" y="6" width="36" height="5" fill="#8a1a2a"/><path d="M4 11 Q10 30 6 40 L4 40 Z M40 11 Q34 30 38 40 L40 40 Z" fill="#8a1a2a"/>`+dag(14,34,30,14)+eye(22,22,.4),
    yaBow:`<path d="M14 34 Q14 20 24 16" stroke="${col}" stroke-width="3" fill="none"/><path d="M10 14 L22 10 L18 6 Z" fill="${mag}"/>`+star(32,12,5,gold)+star(34,28,3,'#fff'),
    ybMimic:eye(16,16,.6)+card(30,28,12)+`<path d="M18 22 L26 26" stroke="${col}" stroke-width="1.6" stroke-dasharray="2 2"/>`,
    ybAuto:card(18,22,-10)+card(26,22,10,mag)+`<path d="M8 36 Q22 30 36 36" stroke="${col}" stroke-width="1.6" fill="none"/>`,
    ybWeep:mask('#6fb8ff','weep'),
    ybAudience:mask('#6fb8ff','weep',14,20,.55)+mask('#ff3d6e','scorn',30,20,.55)+mask('#a99cf0','sleepy',22,32,.55),
    ybEncore:`<path d="M30 14 A10 10 0 1 0 32 26" stroke="${gold}" stroke-width="2.4" fill="none"/><path d="M28 8 L31 14 L25 16" stroke="${gold}" stroke-width="2.2" fill="none"/>`+bell(22,22),
    ybScorn:pot('#ff3d6e')+mask('#ff3d6e','scorn',31,13,.4),
    ybSmear:`<circle cx="22" cy="22" r="6" fill="#ff3d6e"/><circle cx="10" cy="14" r="3" fill="#ff3d6e"/><circle cx="34" cy="30" r="3.5" fill="#6fb8ff"/><circle cx="33" cy="12" r="2.5" fill="#a99cf0"/>`,
    ybSleep:`<circle cx="20" cy="26" r="9" fill="#5b4bb8" stroke="#12061f" stroke-width="1.2"/><path d="M20 17 Q24 10 28 12" stroke="#c9a06a" stroke-width="1.6" fill="none"/>`+zz(28,8)+zz(33,16),
    ybYawn:mask('#a99cf0','sleepy')+zz(30,6),
    ybFeint:fig(14,32,.6)+fig(30,32,.6)+fig(22,28,.7,'#5a2fa8')+star(22,10,6,mag),
    ybClap:`<path d="M12 30 L18 14 L22 16 L18 30 Z M32 30 L26 14 L22 16 L26 30 Z" fill="#f6eadc" stroke="#3a2410" stroke-width="1"/>`+star(22,8,4,gold),
    ybMirror:mirror,
    ybPride:bell(10,14,.8)+dia(20,14,4,'#cfe2f4')+`<circle cx="30" cy="14" r="3" fill="#6fd0ff"/>`+`<path d="M8 28 Q22 36 36 28" stroke="${gold}" stroke-width="2" fill="none"/>`+star(22,22,4,gold),
    ybUlt:`<ellipse cx="22" cy="30" rx="17" ry="7" fill="#3a1450" stroke="${gold}" stroke-width="2"/>`+star(22,30,5,gold)+card(14,14,-16,mag)+card(30,14,16),
    ybStand:star(22,22,10,gold)+`<path d="M8 34 Q22 26 36 34" stroke="${mag}" stroke-width="2" fill="none"/>`,
    yxTroupe:fig(10,32,.6)+fig(19,32,.6)+fig(28,32,.6)+fig(36,32,.6,'#5a2fa8')+star(22,9,4,gold),
    yxMock:dag(6,30,30,14)+dag(10,36,34,22)+dag(4,24,28,8),
    yxPocket:`<path d="M10 14 L34 14 L32 34 Q22 38 12 34 Z" fill="#3b1a6e" stroke="${vio}" stroke-width="1.8"/>`+dia(22,24,6,'#c08aff'),
    yxSilence:`<path d="M10 30 Q8 14 22 12 Q36 14 34 30 Z" fill="#c9a06a" stroke="#3a2410" stroke-width="1.2"/>`+L(12,12,32,32,'#ff3d6e',3),
    yxPack:eye(22,22,.5)+fig(8,36,.45)+fig(36,36,.45)+fig(8,12,.45)+fig(36,12,.45),
    yxHouse:mask('#6fb8ff','weep',12,18,.5)+mask('#ff3d6e','scorn',32,18,.5)+mask('#a99cf0','sleepy',22,30,.5)+star(22,8,4,gold),
    yxBody:fig(16,32,.85)+fig(28,32,.85,'#5a2fa8')+L(24,14,34,26,'#fff',1.4),
    yxFlip:`<path d="M6 34 Q16 6 26 34 M18 34 Q28 6 38 34" stroke="${col}" stroke-width="1.8" stroke-dasharray="3 2" fill="none"/>`,
    yxDouble:card(14,22,-12)+card(22,20,0,mag)+card(30,22,12),
    yxCarnival:`<path d="M8 20 Q22 8 36 20" stroke="${mag}" stroke-width="3" fill="none"/>`+fig(14,34,.6)+fig(30,34,.6)+bell(22,22),
    yxJoke:`<path d="M10 22 Q22 36 34 22 Q22 30 10 22 Z" fill="${mag}" stroke="#12061f" stroke-width="1.2"/>`+`<circle cx="32" cy="12" r="5" fill="#fbf2ff" stroke="#12061f"/><path d="M29 12 h6" stroke="#12061f" stroke-width="1.4" stroke-dasharray="1.5 1.5"/>`,
    yxFaces:mask('#ff3d6e','scorn',22,22,.7)+mask('#6fb8ff','weep',9,12,.35)+mask('#a99cf0','sleepy',35,12,.35)+mask('#ffc23a','sleepy',9,34,.35)+mask('#ff4fd8','scorn',35,34,.35)};
  const g=G[k]||dag(8,36,36,8);const ult=d.ult?'<rect x="1.5" y="1.5" width="41" height="41" rx="6" fill="none" stroke="#ffd36a" stroke-width="2"/>':'';
  const url=yUrl(ySvg(g,bg,col,ult));HY_ICON[k]=url;
  if(typeof SKILL_ICON_ART!=='undefined'){SKILL_ICON_ART[d.name]=url;if(HY_ICONS_PAINTED){const src='assets/icons/hyena/'+d.key+'.webp',im=new Image();im.onload=()=>{SKILL_ICON_ART[d.name]=src;};im.src=src;}}
  return ['star',col,bg];}
/* a stolen skill's button: its shape glyph in the source colour inside a violet frame, the land's trophy in the corner, P / M badge */
const YSTI={},YPAL={fire:'#ff6a1f',ember:'#ffa63a',ice:'#6fc8ff',water:'#3fb4f0',volt:'#8fb2ff',thunder:'#ffd84a',earth:'#d49a4a',holy:'#ffd75a',dark:'#a070f0',blood:'#ff4a5a',moon:'#a9b8ff',star:'#ffd86a',soul:'#5ff0d0',sakura:'#ff5c9a',gold:'#ffc23a',white:'#e0eaff',dust:'#c8ae84'};
function yStIcon(T){if(YSTI[T.id])return YSTI[T.id];const {dia,star,ring,card}=YG,c=YPAL[T.el]||'#c08aff',lc=HY_LANDS[T.land].c;
  const sh={single:`<circle cx="22" cy="22" r="7" fill="${c}"/><path d="M8 30 L17 24" stroke="${c}" stroke-width="3" stroke-linecap="round" opacity=".6"/>`,
    line:`<path d="M6 30 L36 14" stroke="${c}" stroke-width="5" stroke-linecap="round"/><path d="M30 10 L37 14 L32 20" stroke="${c}" stroke-width="2.4" fill="none"/>`,
    cone:`<path d="M10 30 L34 14 A20 20 0 0 1 36 32 Z" fill="${c}" opacity=".85"/>`,
    self:ring(13,c,3)+ring(7,c,2)+star(22,22,4,'#fff'),
    ground:`<ellipse cx="22" cy="28" rx="15" ry="6" fill="none" stroke="${c}" stroke-width="2.6"/><path d="M22 6 L22 26" stroke="${c}" stroke-width="3" stroke-linecap="round"/>`,
    zone:`<ellipse cx="22" cy="28" rx="15" ry="6" fill="${c}" opacity=".45"/><path d="M14 26 Q12 18 16 12 M22 26 Q20 16 24 8 M30 26 Q28 18 32 14" stroke="${c}" stroke-width="2" fill="none"/>`,
    heal:`<path d="M18 10 h8 v8 h8 v8 h-8 v8 h-8 v-8 h-8 v-8 h8 Z" fill="${c}"/>`}[T.s]||'';
  const badge=`<rect x="28" y="30" width="13" height="11" rx="3" fill="${T.p?'#c86a2a':'#2a6ad0'}"/><text x="34.5" y="38.6" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="8" fill="#fff">${T.p?'P':'M'}</text>`;
  const tro=dia(7,7,4.5,lc);const fr=`<rect x="1.5" y="1.5" width="41" height="41" rx="6" fill="none" stroke="#b07aff" stroke-width="2.4"/>`;
  return YSTI[T.id]=yUrl(ySvg(sh+tro+badge,'#1a0a2e','#c08aff',fr));}
function yJokerIcon(){return YSTI._joker||(YSTI._joker=yUrl(ySvg(YG.card(17,22,-12,'#ff4fd8')+YG.card(27,22,12,'#a24bff'),'#1a0a2e','#c08aff')));}
