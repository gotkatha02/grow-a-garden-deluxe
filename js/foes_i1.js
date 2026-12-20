// Island 1 enemies for zones 1-2 to 1-6 (owner 2026-12-20 "เกาะ 1 ครบ 6 โซน"): numbers and skills from DESIGN_TH.md
// (ศัตรูเกาะ 1 ทั้งหมด · อีลิทและบอสเกาะ 1 · ตัวเลขศัตรูเกาะ 1). window.FOES_MAKE(F) → {EN, ZONES, AI}; F = the enemy API in index.html.
// An intent from AI[kind].intent(f, i) is run by foeDo(): kind one / multi / lane / row / summon / self, mul = % of the enemy ATK,
// n = hits, big = announced big move (red bubble, defend / slow / bell work on it), fx = attack effect, on(hero) = after each hit,
// pre / post = before / after the action. Passives: onHit, onBreak (true = the armour layer grows back at once), onDeath, roundEnd,
// atkMul, hitMul(hero), prio (acts first). Zone 1-1 keeps its own code in index.html (ants, slime, aphids, big ant).
window.FOES_MAKE=function(F){
const EN={
  scout_ant_2:{name:'มดสอดแนม',img:'scout_ant',el:'ลม',hp:480,atk:60,gd:60,h:1,ant:1,mark:1,tip:'ชี้เป้าให้พวกมด'},
  pompadour_beetle:{name:'ด้วงอันธพาล',img:'pompadour_beetle',el:'ดิน',hp:540,atk:100,gd:60,h:1,tip:'แค้น: โดนตีแล้ว ครั้งถัดไปตีแรง +20%'},
  turf_wasp:{name:'ตัวต่อหวงถิ่น',img:'turf_wasp',el:'ลม',hp:540,atk:100,gd:60,h:.95,tip:'แผลเข็ม: ฮีโร่ที่โดนเสียเลือด 2 รอบ'},
  speaker_cicada:{name:'จักจั่นลำโพง',img:'speaker_cicada',el:'สายฟ้า',hp:480,atk:60,gd:60,h:1,tip:'คลื่นเสียงทั้งแถว · ฮีโร่ที่โดนอาจติดช้า'},
  train_millipede:{name:'กิ้งกือรถไฟ',img:'train_millipede',el:'ดิน',hp:900,atk:50,gd:90,h:.9,tip:'เกราะหนา · ชนทั้งเลน'},
  brokenhorn_boss:{name:'หัวโจกเขาหัก',img:'brokenhorn_boss',el:'ดิน',hp:2400,atk:100,gd:120,h:1.2,elite:1,tip:'อย่าแตะเขา: เกราะแตกแล้วโกรธ ATK +30% แต่เชียร์ไม่ได้'},
  spore_shroom:{name:'เห็ดระเบิดสปอร์',img:'spore_shroom',el:'พิษ',hp:360,atk:50,gd:60,h:.75,tip:'ตายแล้วระเบิด ฮีโร่เลนเดียวกันติดแผลพิษ'},
  mushroom_toad:{name:'กบหมวกเห็ด',img:'mushroom_toad',el:'น้ำ',hp:650,atk:120,gd:60,h:.9,tip:'จบรอบกระโดดสลับเลน'},
  purple_ladybug:{name:'ด้วงเต่าจุดม่วง',img:'purple_ladybug',el:'มืด',hp:650,atk:120,gd:60,h:.85,tip:'โกรธ: โดนตีครั้งละ ATK +10% (สูงสุด 3)'},
  garden_snail:{name:'หอยทากเปลือกเห็ด',img:'garden_snail',el:'ดิน',hp:650,atk:50,gd:60,h:.9,tip:'จบรอบฮีลพวกที่เลือดน้อยที่สุด 10%'},
  turf_wasp_mold:{name:'ตัวต่อตาม่วง',img:'turf_wasp_mold',el:'ลม',hp:650,atk:120,gd:60,h:.95,tip:'แผลเข็ม: ฮีโร่ที่โดนเสียเลือด 2 รอบ'},
  mushroom_king:{name:'เห็ดราชาพองลม',img:'mushroom_king',el:'พิษ',hp:2880,atk:130,gd:120,h:1.25,elite:1,tip:'พองลม: จบรอบเกราะ +30 ครบ 3 ขั้นระเบิด · ทุบเกราะแตกก่อน = แฟบ'},
  mold_grub:{name:'หนอนรา',img:'mold_grub',el:'พิษ',hp:400,atk:60,gd:60,h:.8,tip:'ตายแล้วแตกเป็นหนอนจิ๋ว 2 ตัว'},
  mold_grub_s:{name:'หนอนราจิ๋ว',img:'mold_grub',el:'พิษ',hp:160,atk:40,gd:40,h:.55},
  mold_strider:{name:'จิงโจ้น้ำรา',img:'mold_strider',el:'น้ำ',hp:720,atk:130,gd:60,h:1,tip:'ไว: ลงมือก่อนเสมอ เตะ 2 ครั้ง'},
  mold_leech:{name:'ปลิงราเงา',img:'mold_leech',el:'มืด',hp:640,atk:80,gd:60,h:.85,tip:'ดูดเลือด: ฮีลตัวเองครึ่งหนึ่งของดาเมจ'},
  mushroom_toad_mold:{name:'กบติดรา',img:'mushroom_toad_mold',el:'น้ำ',hp:720,atk:130,gd:60,h:.9,tip:'จบรอบกระโดดสลับเลน'},
  giant_mold_worm:{name:'หนอนรายักษ์',img:'giant_mold_worm',el:'พิษ',hp:3200,atk:140,gd:120,h:1.3,elite:1,tip:'ตีฮีโร่ที่มีแผลแรง +25% · เลือดครึ่งหนึ่งเรียกหนอนรา'},
  spore_moth:{name:'มอดสปอร์',img:'spore_moth',el:'พิษ',hp:740,atk:90,gd:60,h:1,tip:'ผงง่วง: ทั้งเลน พลังงาน −10'},
  mold_bat:{name:'ค้างคาวรา',img:'mold_bat',el:'มืด',hp:830,atk:150,gd:60,h:.95,tip:'ขโมยพลังงาน −10'},
  ice_spider:{name:'แมงมุมผลึกน้ำแข็ง',img:'ice_spider',el:'น้ำแข็ง',hp:740,atk:90,gd:60,h:.9,tip:'ใยแช่แข็ง: ฮีโร่ที่โดนติดช้า'},
  dark_firefly:{name:'หิ่งห้อยไฟดับ',img:'dark_firefly',el:'มืด',hp:740,atk:90,gd:60,h:.9,tip:'ไฟดับ: ตีโดนแล้วดับไฟขบวนการ 1 ดวง'},
  mold_grub_5:{name:'หนอนรา',img:'mold_grub',el:'พิษ',hp:460,atk:70,gd:60,h:.8,tip:'ตายแล้วแตกเป็นหนอนจิ๋ว 2 ตัว'},
  armored_centipede:{name:'ตะขาบเกราะรา',img:'armored_centipede',el:'มืด',hp:3680,atk:160,gd:120,h:1.3,elite:1,tip:'เกราะ 3 ปล้อง: แตกทีละชั้น ชั้นละ ATK −15% และเศษเกราะ'},
  mold_root_guard:{name:'รากราเงา',img:'mold_root_guard',el:'มืด',hp:2080,atk:60,gd:90,h:1.1,tip:'รับแทน: ตีราชินี รากรับไว้ครึ่งหนึ่ง'},
  mold_soldier:{name:'ทหารราเงา',img:'mold_soldier',el:'มืด',hp:940,atk:170,gd:60,h:1,tip:'ราชินีตีใคร ทหารแทงตาม'},
  mold_butterfly:{name:'ผีเสื้อราม่วง',img:'mold_butterfly',el:'ลม',hp:940,atk:80,gd:60,h:1,tip:'จบรอบให้โล่ราชินี 10%'},
  mold_bat_6:{name:'ค้างคาวรา',img:'mold_bat',el:'มืด',hp:940,atk:170,gd:60,h:.95,tip:'ขโมยพลังงาน −10'},
  mold_queen:{name:'ราชินีราเงา',img:'mold_queen',el:'มืด',hp:12480,atk:210,gd:300,h:1.25,elite:1,tip:'3 เฟส · มงกุฎรา: ลูกน้องตาย 3 ตัว ท่าใหญ่ครั้งถัดไป +30%'},
  pink_cocoon:{name:'ดักแด้ชมพู',img:'pink_cocoon',el:'แสง',hp:1560,atk:0,gd:200,h:1.05,elite:1,tip:'ทุบให้แตก ชมพูเป็นอิสระ ราชินีเสียโล่และมึน'}
};
const ZONES={
  '1-1':{name:'สวนบ้าน',stage:'garden_iso',waves:[['fruit_ant','cabbage_slug','scout_ant',null],['aphid_trio','fruit_ant','scout_ant','cabbage_slug'],[null,'big_ant','scout_ant','fruit_ant']]},
  '1-2':{name:'ลานป่า',stage:'forest_iso',waves:[['pompadour_beetle','turf_wasp','scout_ant_2',null],['train_millipede','speaker_cicada','pompadour_beetle','turf_wasp'],['turf_wasp','brokenhorn_boss','pompadour_beetle','speaker_cicada']]},
  '1-3':{name:'ทุ่งเห็ด',stage:'mush_iso',waves:[['spore_shroom','mushroom_toad','spore_shroom','garden_snail'],['purple_ladybug','turf_wasp_mold','mushroom_toad','garden_snail'],['spore_shroom','mushroom_king','purple_ladybug','garden_snail']]},
  '1-4':{name:'ลำธารรากไม้',stage:'stream_iso',waves:[['mold','mold_grub','mold',null],['mold_strider','mold_leech','mushroom_toad_mold','mold_grub'],['mold','giant_mold_worm','mold_strider','mold_leech']]},
  '1-5':{name:'ถ้ำใยมืด',stage:'mush_iso',waves:[['spore_moth','mold_bat','ice_spider',null],['dark_firefly','mold_grub_5','spore_moth','mold_bat'],['ice_spider','armored_centipede','dark_firefly','spore_moth']]},
  // 1-6: one wave, then the boss room (tuned 2026-12-20 with hero levels: a second wave before the boss wore every team down)
  '1-6':{name:'ต้นไม้แม่',stage:'forest_iso',waves:[['mold_soldier','mold_butterfly','mold_bat_6','mold_root_guard']],
    boss:{kind:'mold_queen',escort:['mold_root_guard','mold_butterfly','mold_root_guard',null]}},
  // daily stages (js/level.js DAILY): 2 waves of island-1 enemies picked for the tier's level · tag = the short name on the HUD
  'd-exp-1':{name:'ลานฝึกฮีโร่ ขั้น 1',tag:'ลานฝึก 1',daily:1,stage:'garden_iso',waves:[['pompadour_beetle','turf_wasp','scout_ant_2',null],['train_millipede','speaker_cicada','pompadour_beetle','turf_wasp']]},
  'd-exp-2':{name:'ลานฝึกฮีโร่ ขั้น 2',tag:'ลานฝึก 2',daily:1,stage:'garden_iso',waves:[['mold','mold_grub','mold_strider',null],['mold_strider','mold_leech','mushroom_toad_mold','mold_grub']]},
  'd-exp-3':{name:'ลานฝึกฮีโร่ ขั้น 3',tag:'ลานฝึก 3',daily:1,stage:'garden_iso',waves:[['mold_soldier','mold_butterfly','mold_bat_6',null],['mold_root_guard','mold_soldier','spore_moth','dark_firefly']]},
  'd-stone-1':{name:'เหมืองหินทะลวง ขั้น 1',tag:'เหมือง 1',daily:1,stage:'mush_iso',waves:[['train_millipede','garden_snail','train_millipede',null],['train_millipede','garden_snail','pompadour_beetle','turf_wasp']]},
  'd-stone-2':{name:'เหมืองหินทะลวง ขั้น 2',tag:'เหมือง 2',daily:1,stage:'mush_iso',waves:[['train_millipede','mold_strider','garden_snail',null],['brokenhorn_boss','train_millipede','mold_leech','garden_snail']]},
  'd-stone-3':{name:'เหมืองหินทะลวง ขั้น 3',tag:'เหมือง 3',daily:1,stage:'mush_iso',waves:[['mold_root_guard','mold_soldier','mold_root_guard',null],['armored_centipede','mold_root_guard','ice_spider','dark_firefly']]}
};
const one=(o)=>Object.assign({ai:true,kind:'one',h:F.tgt()},o||{});
const at=(f,n,k)=>((f.age|0)%n)===(k==null?n-1:k);            // true on the rounds k, k+n, k+2n… of this enemy's life (age 0 = first round)
const lane=()=>{const h=F.tgt();return h?h.lane:1;};
const AI={};
const wasp={intent:()=>one({fx:'lunge',on:h=>F.wound(h,{nm:'แผลเข็ม',d:.3})})};
const grub={intent:()=>one({fx:'lunge',on:h=>F.wound(h,{nm:'แผลพิษ',d:.3})}),onDeath:(f,i)=>{if(f.kind!=='mold_grub_s'){F.summon('mold_grub_s',i);F.summon('mold_grub_s');F.say(i,'แตกตัว!','#c99aff');}}};
const toad={intent:()=>one({fx:'hop'}),roundEnd:(f,i)=>F.swapLane(i)};
const bat={intent:()=>one({fx:'lunge',on:h=>F.drain(h,10)})};
// ---------- 1-2 ลานป่า ----------
AI.pompadour_beetle={intent:f=>one({fx:'lunge',mul:f.rage?1.2:1,post:()=>{f.rage=false;F.mark(f,'rage',null);}}),
  onHit:f=>{if(!f.rage){f.rage=true;F.mark(f,'rage',{g:'ไฟ',c:'#ff9a6a',n:'+20%',left:99});}}};
AI.turf_wasp=wasp;AI.turf_wasp_mold=wasp;
AI.speaker_cicada={intent:()=>({ai:true,kind:'row',mul:.5,fx:'sound',txt:'🔊 คลื่นเสียง',on:h=>{if(Math.random()<.3)F.slow(h);}})};
AI.train_millipede={intent:()=>({ai:true,kind:'lane',lane:lane(),mul:1,fx:'charge',txt:'🚂 ชนทั้งเลน'})};
AI.brokenhorn_boss={
  intent(f){if(at(f,3))return {ai:true,kind:'lane',lane:lane(),mul:2.5,big:true,fx:'charge',txt:'‼ ขวิดเต็มแรง · ทั้งเลน'};
    if(at(f,3,1))return one({mul:1.8,fx:'charge',on:h=>F.slow(h),sk:'จับทุ่ม'});
    if(at(f,2,0)&&!f.broke)return {ai:true,kind:'self',txt:'📣 ตะโกนเชียร์',pre:()=>{F.foes().forEach(q=>{if(q.alive&&q!==f)F.buff(q,'atk',.15,2,'cheer');});F.say(F.idx(f),'ลูกน้อง ATK +15%','#ffb07a');}};
    return one({mul:1.1,fx:'charge'});},
  atkMul:f=>f.broke?1.3:1,
  onBreak:(f,i)=>{F.say(i,'อย่าแตะเขา! ATK +30%','#ff9a6a');}};
// ---------- 1-3 ทุ่งเห็ด ----------
AI.spore_shroom={intent:()=>one({fx:'spore'}),onDeath:(f,i)=>{F.heroes().filter(h=>h.lane===f.lane).forEach(h=>F.wound(h,{nm:'แผลพิษ',d:.35,from:f}));F.say(i,'💥 ระเบิดสปอร์!','#c99aff');}};
AI.mushroom_toad=toad;AI.mushroom_toad_mold=toad;
AI.purple_ladybug={intent:()=>one({fx:'charge'}),atkMul:f=>1+.1*(f.anger|0),
  onHit:f=>{if((f.anger|0)<3){f.anger=(f.anger|0)+1;F.mark(f,'anger',{g:'ไฟ',c:'#c99aff',n:'+'+f.anger*10+'%',left:99});}}};
AI.garden_snail={intent:()=>one({fx:'slime'}),roundEnd:(f,i)=>{const q=F.foes().filter(x=>x.alive&&x.hp<1).sort((a,b)=>a.hp-b.hp)[0];if(q)F.healF(q,.1);}};
AI.mushroom_king={
  intent(f){if((f.inf|0)>=3)return {ai:true,kind:'row',mul:2.2,big:true,fx:'spore',txt:'‼ ระเบิดสปอร์ · ทั้งแถว',on:h=>F.wound(h,{nm:'แผลพิษ',d:.4,left:2}),post:()=>{f.inf=0;F.armor(f,0);F.say(F.idx(f),'แฟบ','#d9cdee');}};
    if(at(f,2,1))return {ai:true,kind:'row',mul:.5,fx:'spore',txt:'🍄 โปรยสปอร์',on:h=>F.wound(h,{nm:'แผลพิษ',d:.3})};
    return one({fx:'charge',on:h=>F.wound(h,{nm:'แผลพิษ',d:.3})});},
  roundEnd:(f,i)=>{if((f.inf|0)<3){f.inf=(f.inf|0)+1;F.armor(f,30*f.inf);F.say(i,`พองลม ${f.inf}/3 · เกราะ +30`,'#d9cdee');if(f.inf>=3)F.toast('‼ เห็ดราชาพองเต็ม! ทุบเกราะให้แตกก่อนระเบิด',1600);}},
  onBreak:(f,i)=>{if((f.inf|0)>0){const was=f.inf>=3&&f.intent&&f.intent.big;f.inf=0;F.armor(f,0);F.say(i,was?'แฟบ! ท่าใหญ่ยกเลิก มึน 1 รอบ':'แฟบ!','#ffe680');if(was){f.intent=null;f.stun=true;}}},
  mark:f=>({g:'BUB',c:'#d9cdee',n:(f.inf|0)+'/3'})};
// ---------- 1-4 ลำธารรากไม้ ----------
AI.mold={intent:()=>one({fx:'tendril',on:h=>F.wound(h,{nm:'แผลรา',d:.25,left:1,stack:true})})};
AI.mold_grub=grub;AI.mold_grub_s=grub;AI.mold_grub_5=grub;
AI.mold_strider={prio:10,intent:()=>one({fx:'hop',n:2,mul:.6})};
AI.mold_leech={intent:()=>one({fx:'tendril'}),onStrike:(f,i,h,dealt)=>{if(dealt>0){F.healF(f,dealt*1000/2/(f.tgh*800));}}};
AI.giant_mold_worm={
  intent(f){if(f.dive)return {ai:true,kind:'row',mul:2.6,big:true,fx:'tendril',txt:'‼ โผล่จากน้ำ · ทั้งแถว',pre:()=>{f.hidden=false;f.dive=0;}};
    if(at(f,3))return {ai:true,kind:'self',big:true,txt:'‼ มุดน้ำ · รอบหน้าโผล่ทั้งแถว',pre:()=>{f.hidden=true;f.dive=1;F.healF(f,.1);F.say(F.idx(f),'มุดหายลงน้ำ','#8fd0ff');}};
    if(f.ph2||at(f,2,1))return {ai:true,kind:'lane',lane:lane(),mul:.8,fx:'slime',txt:'🫧 พ่นเมือกรา · ทั้งเลน',on:h=>F.wound(h,{nm:'แผลรา',d:.3})};
    return one({mul:1.2,fx:'tendril'});},
  hitMul:(f,h)=>h.hw&&h.hw.length?1.25:1,
  onHit:(f,i)=>{if(!f.ph2&&f.hp<.5){f.ph2=true;F.summon('mold_grub');F.summon('mold_grub');F.toast('‼ หนอนรายักษ์คลั่ง! เรียกหนอนรา พ่นเมือกทุกรอบ',1600);}}};
// ---------- 1-5 ถ้ำใยมืด ----------
AI.spore_moth={intent:()=>({ai:true,kind:'lane',lane:lane(),mul:.5,fx:'spore',txt:'💤 ผงง่วง · ทั้งเลน',on:h=>F.drain(h,10)})};
AI.mold_bat=bat;AI.mold_bat_6=bat;
AI.ice_spider={intent:()=>one({fx:'pebble',on:h=>F.slow(h)})};
AI.dark_firefly={intent:()=>one({fx:'pebble',on:()=>F.lampOut()})};
AI.armored_centipede={
  init:f=>{f.layers=3;},
  intent(f){if(at(f,3))return {ai:true,kind:'row',mul:2.8,big:true,fx:'charge',txt:'‼ ม้วนตัวกวาด · ทั้งแถว'};
    if(at(f,4)&&(f.layers|0)<3)return {ai:true,kind:'self',txt:'🐛 ม้วนกำบัง',pre:()=>{f.layers=(f.layers|0)+1;f.g=1;f.broke=false;F.say(F.idx(f),'เกราะฟื้น 1 ปล้อง','#cfe8ff');}};
    if(at(f,2,1))return {ai:true,kind:'multi',n:3,mul:.5,fx:'lunge',txt:'🦶 ร้อยขา 3 ครั้ง'};
    return one({mul:1.2,fx:'charge'});},
  atkMul:f=>1-.15*(3-(f.layers==null?3:f.layers)),
  onBreak:(f,i)=>{if((f.layers|0)>1){f.layers--;F.say(i,`ปล้องแตก! เหลือ ${f.layers} · ATK −15%`,'#9fe8ff');return true;}if(f.layers===1){f.layers=0;F.say(i,'ปล้องสุดท้ายแตก!','#9fe8ff');}},
  mark:f=>({g:'SHARD',c:'#cfe8ff',n:(f.layers|0)+'/3'})};
// ---------- 1-6 ต้นไม้แม่ (บอส 3 เฟส) ----------
AI.mold_root_guard={intent:()=>one({fx:'tendril',mul:.8})};
AI.mold_soldier={intent:()=>one({fx:'lunge'})};
AI.mold_butterfly={intent:()=>one({fx:'spore'}),roundEnd:()=>{const Q=F.queen();if(Q){F.foeShield(Q,.1);}}};
AI.pink_cocoon={intent:()=>({none:true}),
  onDeath:(f,i)=>{const Q=F.queen();F.toast('💗 ชมพูเป็นอิสระ! ราชินีเสียโล่และมึน 1 รอบ',2200);F.say(i,'ชมพูเป็นอิสระ!','#ffb0d8');if(Q){Q.fsh=0;Q.stun=true;}F.story('free');}};
AI.mold_queen={
  init:f=>{f.ph=1;f.mg=0;},
  intent(f){const pw=f.mg>=3?1.3:1;
    if(f.ph>=3&&at(f,2))return {ai:true,kind:'row',mul:3*pw,big:true,fx:'wave',txt:'‼ ราเงาเต็มป่า · ทั้งแถว',post:()=>{F.lampOut();if(pw>1)f.mg=0;}};
    if(f.ph===1&&at(f,3))return {ai:true,kind:'row',mul:2.5*pw,big:true,fx:'wave',txt:'‼ ราเงากลืนป่า · ทั้งแถว',post:()=>{if(pw>1)f.mg=0;}};
    if(f.ph===1&&at(f,3,1))return {ai:true,kind:'summon',kinds:['mold_soldier'],txt:'👑 เรียกองครักษ์'};
    if(at(f,2,0))return {ai:true,kind:'row',mul:.6,fx:'spore',txt:'🍄 สปอร์ราชินี',on:h=>F.wound(h,{nm:'แผลรา',d:.35})};
    return one({mul:1.2,fx:'beam',queen:true});},
  onHit(f,i){if(f.ph===1&&f.hp<.6){f.ph=2;f.back=true;F.summon('pink_cocoon',4);F.toast('ราชินีถอยไปหลัง · ดักแด้ที่ขังชมพูโผล่ขึ้นมา! ทุบให้แตก',2600);F.story('ph2');}
    if(f.ph<3&&f.hp<.3){f.ph=3;f.back=false;f.imgOv='mold_queen_bloom';F.toast('‼ ราชินีราเงาบานเต็มร่าง! ท่าใหญ่ทุก 2 รอบ',2400);F.story('ph3');}},
  roundEnd(f){if(f.ph===2){const c=F.foes().find(q=>q.alive&&q.kind==='pink_cocoon');if(c)F.foeShield(f,.15);}},
  mark:f=>f.mg?{g:'CROWN',c:'#c99aff',n:f.mg+'/3'}:null};
return {EN,ZONES,AI};};
