// Real hero kits in battle (owner 2026-12-20: "ชุดสกิลจริงทุกตัว"). Kits = KITS_TH.md (19 new kits) and effects/<id>/KIT.md
// (11 originals; numbers the original does not give come from the KITS_TH frame, written down in KITS_BATTLE_TH.md).
// window.KITS_MAKE(G) → {heroId: kit}; G = the battle API made in index.html (line mechanics block). A kit:
//   desc {b,s1,u,t}            long-press text (t = talent)
//   b / s1 / u (h, T)           the moves; costs are already paid; play the hero's effect page with G.cine and act on its hit
//   follow(h, T, o)             own follow-up (signals, procs); onSignal(h, T) what a signal does instead; onShard / onGrudge
//   on {event(h, e)}            talents: hit break kill harvest ripe wound follow signal shard grudge gemsUsed extraStart extraDone
//                               aim aimBig struck foeAct hurt dying heal absorbed moveDone used roundStart roundEnd
//   init(h) per fight state in h.ks · chips(h) icons over the hero · ai(h, {pts, tg}) the auto pick
// Squad (red blue green yellow) keeps its prototype kit; owl witch and white tiger have theirs inside index.html.
window.KITS_MAKE=function(G){
const {BT,hit,cine,woundOn,ripen,harvest,harvestAll,wList,wCount,heal,heal0,shieldTo,tauntBy,gainEn,addBuff,hmark,slowOn,numbOn,markOn,
  giveShard,addGems,useGems,wearer,crownTo,sendSignal,followUp,asHero,later,mainHero,nextCmd,grudgeAdd,grudgeSend,grudgeToTank,
  talentPts,hfx,pop,heroPos,foeMid,foes,alive,aliveIdx,nbrs,wait,ulCost,skCost,pickT}=G;
const ks=h=>h.ks||(h.ks={});
const F=i=>foes()[i];
const live=i=>{const f=F(i);return !!(f&&f.alive);};
const all=()=>aliveIdx();
const say=(h,t,c)=>{const [x,y]=heroPos(h.id);pop(x,y-300,t,c||'#ffe27a',true);};
const sayF=(i,t,c)=>{const [x,y]=foeMid(i);pop(x,y-100,t,c||'#ffe27a',true);};
const low=ex=>alive().filter(q=>q!==ex).sort((a,b)=>a.hp-b.hp)[0]||null;
const lowAll=()=>alive().slice().sort((a,b)=>a.hp-b.hp)[0]||null;
const lowFoe=()=>all().slice().sort((a,b)=>F(a).hp-F(b).hp)[0];
const avgHp=()=>{const a=alive();return a.reduce((s,q)=>s+q.hp,0)/(a.length||1);};
const bigComing=()=>all().some(i=>{const f=F(i);return f.intent&&!['one','summon','flee'].includes(f.intent.kind);});
const blast=(T,p1,a1,p2,a2,col,big)=>{hit(T,p1,a1,col,big);nbrs(T).forEach(j=>hit(j,p2,a2,col));};
const sweep=(p,a,col,big)=>all().forEach(i=>hit(i,p,a,col,big!==false));
const tal=(h,T,fn)=>{const t=pickT(T);return t==null?Promise.resolve():cine(h,'talent',t,fn);};   // the talent's own effect page
const proc=(h,T,fn)=>asHero(h,{T,follow:true},fn);                                                  // talent work as this hero (its build counts)
const crowned=h=>wearer()===h;
const gemsN=()=>BT.crown?BT.crown.g:0;
const wR=f=>wList(f).reduce((s,w)=>s+w.r,0);
const K={};

// ======================= สายแผล =======================
K.scorpion={wound:{nm:'พิษหาง'},
  desc:{b:'เป้า 100%',s1:'เป้า 210% (3 ฮิต) · แผลทุกชนิดบนเป้าสุก +1 · ตัวข้างๆ ติดพิษหาง สุก 1',u:'โซ่มัดศัตรูทุกตัว 140% แล้วเก็บเกี่ยวทุกแผลบนทุกตัวทีละแผล · ทุกตัวติดพิษหางใหม่ สุก 1',t:'โจมตีเป้าที่มีแผลสุก 3: เขี้ยวพิษตีตาม 3 × 40% และเก็บเกี่ยวแผลนั้น ถ้าเป้าตาย แต้มทีม +1'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{hit(T,2.1,20,h.c2,true);if(live(T))ripen(T,1);nbrs(T).forEach(j=>woundOn(j,{r:1}));});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.4,30,h.c2);all().forEach(i=>harvestAll(i,h));all().forEach(i=>woundOn(i,{r:1,pop:false}));});},
  on:{moveDone(h,e){if(e.h!==h||!e.C)return;const T=e.C.T,f=F(T);if(!f||!f.alive)return;const w=wList(f).find(x=>x.r>=3);if(!w)return;
    later(()=>proc(h,T,async()=>{if(!live(T))return;await tal(h,T,()=>{hit(T,1.2,0,'#d39aff',true);harvest(T,h,w.ty);});if(!live(T))talentPts(1,h,'💀 เขี้ยวพิษ · แต้มทีม +1');}));}},
  ai(h,o){const ws=all().filter(i=>wCount(F(i))).length;if(o.pts>=ulCost(h)&&(ws>=2||G.isBoss()))return 'u';if(h.en>=skCost(h,'s1')&&o.tg&&wCount(o.tg))return 's1';return 'b';}};

K.hyena={wound:{nm:'Paint Bite'},
  desc:{b:'พ่นสีเป็นกรวย เป้า 3 × 35% ตัวข้างๆ 30% · เป้าติด Paint Bite',s1:'วิ่งพ่นข้ามแถว ศัตรูทุกตัว 90% · ทุกตัวติด Paint Bite',u:'ฝนสีถล่ม ศัตรูทุกตัว 120% · Paint Bite สุก 2 · แผลทุกแผลบนศัตรูอยู่นานขึ้น 2 รอบ',t:'ศัตรูที่มีแผลตาย แผลทั้งหมดของมันกระโดดไปติดศัตรูที่เลือดน้อยที่สุด ความสุกเท่าเดิม'},
  async b(h,T){await cine(h,'basic',T,()=>{blast(T,1.05,10,.3,5,h.c2);if(live(T))woundOn(T,{r:1});});},
  async s1(h,T){await cine(h,'skill',T,()=>{sweep(.9,15,h.c2,false);all().forEach(i=>woundOn(i,{r:1,pop:false}));});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.2,20,h.c2);all().forEach(i=>{woundOn(i,{r:2,pop:false});const f=F(i);if(f&&f.wds)Object.values(f.wds).forEach(w=>{w.left+=2;});});});},
  on:{kill(h,e){const f=e.f;if(!f||!wCount(f))return;const to=all().filter(j=>j!==e.i).sort((a,b)=>F(a).hp-F(b).hp)[0];if(to==null)return;const q=F(to);q.wds=q.wds||{};
    for(const [k,w] of Object.entries(f.wds)){const x=q.wds[k];q.wds[k]=x?Object.assign(x,{r:Math.max(x.r,w.r),left:Math.max(x.left,w.left)}):Object.assign({},w);}
    f.wds={};hfx(e.i,to,'hshot','#d39aff');sayF(to,'🦴 แผลกระโดด!','#d39aff');}},
  ai(h,o){const n=all().length;if(o.pts>=ulCost(h)&&n>=2)return 'u';if(h.en>=skCost(h,'s1')&&n>=2)return 's1';return 'b';}};

function stitch(i,every){const f=F(i);if(!f||!f.alive||!wCount(f))return 0;const L=Object.values(f.wds).filter(w=>!w.st).sort((a,b)=>a.r-b.r);let n=0;
  (every?L:L.slice(0,1)).forEach(w=>{w.st=true;const r0=w.r;w.r=Math.min(3,w.r+1);n++;if(r0<3&&w.r>=3)G.emit('ripe',{i,f,w});});if(n)sayF(i,'🧵 เย็บแผล สุก +1','#8ff0b8');return n;}
K.dragonfly_fairy={
  desc:{b:'เป้า 100%',s1:'ฮีลเพื่อน 1 ตัว 25% · ด้ายเย็บแผล 1 แผลบนศัตรูที่แผลเยอะที่สุด (สุก +1 ล้างไม่ได้)',u:'เข็มยิงศัตรูทุกตัว 120% · เย็บทุกแผลบนทุกตัว · ฮีลทั้งทีม 20%',t:'แผลที่ถูกเย็บโดนเก็บเกี่ยวหรือศัตรูตาย พลังสีเขียวฮีลเพื่อนที่เลือดน้อยที่สุด 8% ต่อความสุก'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const q=lowAll();await cine(h,'skill',T,()=>{if(q)heal(q,.25);const t=all().sort((a,b)=>wCount(F(b))-wCount(F(a)))[0];if(t!=null)stitch(t,false);});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.2,20,h.c2);all().forEach(i=>stitch(i,true));alive().forEach(q=>heal(q,.2));});},
  on:{harvest(h,e){if(e.w&&e.w.st){const q=lowAll();if(q){heal0(q,.08*e.r);hfx(e.i,q,'hheal','#8ff0b8');}}},
    kill(h,e){const ws=wList(e.f).filter(w=>w.st);if(!ws.length)return;const q=lowAll();if(q){heal0(q,.08*ws.reduce((s,w)=>s+w.r,0));hfx(e.i,q,'hheal','#8ff0b8');}}},
  ai(h,o){if(o.pts>=ulCost(h)&&(avgHp()<.7||o.pts>=5))return 'u';if(h.en>=skCost(h,'s1')&&(alive().some(q=>q.hp<.75)||all().some(i=>wCount(F(i)))))return 's1';return 'b';}};

function resE(h){return (h.shs||[]).find(s=>s.o==='bat_res');}
function resSync(h){const r=resE(h),v=r?r.v:0;h.bf=(h.bf||[]).filter(b=>b.src!=='reserve');if(v>0)h.bf.push({k:'atk',v:v/2,left:999,src:'reserve'});}
K.bat={wound:{nm:'รอยเขี้ยว'},
  desc:{b:'แทงเข็ม เป้า 100% · ติดรอยเขี้ยว',s1:'ดูดชีวิตจากทุกแผลบนเป้า 100% +30% ต่อความสุกรวม · ฮีลตัวเอง 8% +3% ต่อความสุก · รอยเขี้ยวสุก +1',u:'ฝูงค้างคาวกวาดศัตรูทุกตัว 150% +15% ต่อความสุกบนตัวนั้น · ฮีลทีม 10% · แทงปิดท้ายตัวที่แผลเยอะที่สุดอีก 100%',t:'ฮีลเกินเลือดเต็มเก็บเป็น Reserve (สูงสุด 50%) ได้ ATK +ครึ่งหนึ่งของ Reserve · Reserve รับดาเมจก่อนเลือด'},
  async b(h,T){await cine(h,'basic',T,()=>{hit(T,1,10,h.c2);if(live(T))woundOn(T,{r:1});});},
  async s1(h,T){await cine(h,'skill',T,()=>{const f=F(T),R=wR(f);hit(T,1+.3*R,20,h.c2,true);heal(h,.08+.03*R);if(live(T)){if(f.wds&&f.wds[h.id])ripen(T,1,h.id);else woundOn(T,{r:1});}});},
  async u(h,T){await cine(h,'ult',T,()=>{all().forEach(i=>hit(i,1.5+.15*wR(F(i)),30,h.c2,true));alive().forEach(q=>heal(q,.1));
    const M=all().sort((a,b)=>wCount(F(b))-wCount(F(a)))[0];if(M!=null)hit(M,1,10,h.c2,true);});},
  on:{heal(h,e){if(e.q!==h||!(e.over>0))return;h.shs=h.shs||[];let r=resE(h);if(!r){r={v:0,left:999,o:'bat_res',hard:true};h.shs.unshift(r);}r.v=Math.min(.5,r.v+e.over);resSync(h);G.shSync(h);},
    hurt(h,e){if(e.h===h)resSync(h);}},
  chips(h){const r=resE(h);return r&&r.v>.005?[['DROP','+'+Math.round(r.v*50)+'%','#c99aff']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1')&&o.tg&&wCount(o.tg))return 's1';return 'b';}};

function still(h){const C=G.ctx();if(ks(h).still&&C&&C.h===h){C.forceCrit=true;C.nx=(C.nx||0)+.4;say(h,'🎯 STILL คริ +40%','#ffcc4f');}}
const web=i=>markOn(i,'web',{g:'WEB',c:'#e8d2a0',left:2});
K.spider={wound:{nm:'พิษแมงมุม'},
  init(h){ks(h).still=true;},
  desc:{b:'ยิงนัดเดียว เป้า 100% · ติดพิษแมงมุม',s1:'กระสุนใย เป้า 140% ตัวข้างๆ 70% ติดใย 2 รอบ · ศัตรูติดใยลงมือ: ยิงซุ่ม 60% และแผลทุกแผลบนตัวนั้นสุก +1',u:'ตาแปดดวงล็อกเป้า ยิง 8 นัด (ศัตรูทุกตัว 200%) · ทุกตัวติดใย',t:'ไม่โดนตีตั้งแต่ตาที่แล้ว (STILL): นัดถัดไปคริแน่นอนและแรง +40% · โดนตีแล้วหาย'},
  async b(h,T){still(h);await cine(h,'basic',T,()=>{hit(T,1,10,h.c2);if(live(T))woundOn(T,{r:1});});ks(h).still=true;},
  async s1(h,T){still(h);const L=[T,...nbrs(T)];await cine(h,'skill',T,()=>{hit(T,1.4,20,h.c2,true);nbrs(T).forEach(j=>hit(j,.7,8,h.c2));L.forEach(web);});ks(h).still=true;},
  async u(h,T){still(h);await cine(h,'ult',T,()=>{const L=all();for(let k=0;k<8;k++){const i=L[k%L.length];if(live(i))hit(i,2*L.length/8,4,h.c2,k>=6);}all().forEach(web);});ks(h).still=true;},
  on:{foeAct(h,e){const f=e.f;if(!(f.mk&&f.mk.web))return;const i=e.i;later(()=>proc(h,i,async()=>{if(!live(i))return;hfx(h,i,'hshot','#e8d2a0');await wait(260);hit(i,.6,6,'#e8d2a0');if(live(i)&&wCount(F(i)))ripen(i,1);}));},
    hurt(h,e){if(e.h===h&&e.d>0)ks(h).still=false;}},
  chips(h){return ks(h).still?[['EYE','','#ffcc4f']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1')&&all().length>=2&&o.tg&&!(o.tg.mk&&o.tg.mk.web))return 's1';return 'b';}};

K.shark={wound:{nm:'แผลฟันเลื่อย'},
  init(h){Object.assign(ks(h),{fz:0,bites:0,sc:0});},
  desc:{b:'ฟันดาบเลื่อย เป้า 100% · ติดแผลฟันเลื่อย',s1:'ลากดาบ 3 ฮิต รวม 240% · แผลซ้อนทุกฮิต (สุก +3) · เป้าเลือดต่ำกว่า 50% แรง +30%',u:'ฟันคลื่นศัตรูทุกตัว 200% · FRENZY 2 รอบ: เพื่อนตีศัตรูที่มีแผล เขาพุ่งกัดตาม 60% +10% ต่อครั้ง (สูงสุด 6 ครั้ง)',t:'แผลสุกเต็ม 3: ได้กลิ่นเลือด พุ่งฟันตามทันที 80% (รอบละ 2 ครั้ง)'},
  async b(h,T){await cine(h,'basic',T,()=>{hit(T,1,10,h.c2);if(live(T))woundOn(T,{r:1});});},
  async s1(h,T){await cine(h,'skill',T,()=>{const f=F(T),lo=!!(f&&f.hp<.5);hit(T,2.4*(lo?1.3:1),20,h.c2,true);if(lo)sayF(T,'+30%','#ff8a8a');if(live(T)){woundOn(T,{r:1,pop:false});ripen(T,2,h.id);}});},
  async u(h,T){await cine(h,'ult',T,()=>sweep(2,30,h.c2));const S=ks(h);S.fz=2;S.bites=0;say(h,'🦈 FRENZY!','#ff8a8a');},
  async follow(h,T,o){const S=ks(h),bite=!!o.bite;hfx(h,T,'hstrike',bite?'#ff8a8a':'#8fd0ff');await wait(220);if(!live(T))return;
    if(bite){hit(T,.6+.1*(S.bites|0),8,'#ff8a8a',true);S.bites=(S.bites|0)+1;}else hit(T,o.pct||.8,8,'#8fd0ff');await wait(120);},
  on:{hit(h,e){const S=ks(h);if(!(S.fz>0)||(S.bites|0)>=6||!e.h||e.h===h||!e.C||!e.f.alive||!wCount(e.f))return;const C=e.C;C._shk=C._shk||new Set();if(C._shk.has(e.i))return;C._shk.add(e.i);
      const i=e.i;later(()=>followUp(h,i,{bite:true}));},
    ripe(h,e){const S=ks(h);if((S.sc|0)>=2||!e.f||!e.f.alive)return;S.sc=(S.sc|0)+1;const i=e.i;later(()=>followUp(h,i,{pct:.8}));},
    roundEnd(h){const S=ks(h);if(S.fz>0)S.fz--;S.sc=0;}},
  chips(h){const S=ks(h);return S.fz>0?[['DROP',(S.bites|0)+'/6','#ff8a8a']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&(all().length>=2||G.isBoss()))return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

K.owl_sage={wound:{nm:'Tome Mark'},
  desc:{b:'เป้า 100% เกราะ −10',s1:'สแกนจุดอ่อน เป้า 120% เกราะ −25% ของเกราะเต็ม · แผลบนเป้าสุก +1 (ไม่มีแผล ติด Tome Mark สุก 1)',u:'ดาวตกถล่มศัตรูทุกตัว 140% เกราะ −30 · ตัวที่เกราะแตกจากท่านี้ แผลทุกแผลสุกเต็ม 3',t:'เกราะแตกบนศัตรูที่มีแผล แผลทุกแผลบนตัวนั้นสุก +1'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{const f=F(T);hit(T,1.2,f?.25*G.foeDef(f).gd:15,h.c2,true);if(!live(T))return;if(wCount(F(T)))ripen(T,1);else woundOn(T,{r:1});});},
  async u(h,T){const before=new Set(all().filter(i=>F(i).g<=0));await cine(h,'ult',T,()=>{sweep(1.4,30,h.c2);
    all().forEach(i=>{const f=F(i);if(f.g<=0&&!before.has(i)&&wCount(f)){Object.values(f.wds).forEach(w=>{if(w.r<3){w.r=3;G.emit('ripe',{i,f,w});}});sayF(i,'📖 แผลสุกเต็ม!','#b89aff');}});});},
  on:{break(h,e){if(e.f&&e.f.alive&&wCount(e.f))ripen(e.i,1);}},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

// ======================= สายส่งไม้ =======================
K.bear_bass={
  init(h){ks(h).amp=0;},
  desc:{b:'เป้า 100%',s1:'ปิ๊กสายฟ้า เป้า 160% ศัตรูตัวอื่นทุกตัว 70% · ส่งสัญญาณให้เพื่อน 1 ตัว (ตีตามทันที) เพื่อนคนนั้นแรงขึ้น 20% นาน 2 รอบ',u:'คลื่นเสียงถล่มศัตรูทุกตัว 180% · เพื่อนทุกตัวได้สัญญาณ (ตีตามตามลำดับ) แล้ว SONG TIME 2 รอบ: ตีตามของทีมแรงขึ้น 20%',t:'เพื่อนตีตาม 1 ครั้ง AMP +1 · ครบ 8 = DROP: เสาสายฟ้าลงเป้าล่าสุด 240% แล้ว AMP หมด'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{hit(T,1.6,20,h.c2,true);all().filter(i=>i!==T).forEach(i=>hit(i,.7,5,h.c2));});
    const to=nextCmd(h)||(mainHero()!==h?mainHero():null)||alive().find(q=>q!==h);if(to){addBuff(to,'atk',.2,2,'bear');await sendSignal(h,to,{T});}},
  async u(h,T){await cine(h,'ult',T,()=>sweep(1.8,30,h.c2));for(const q of G.HERO.filter(x=>x!==h&&x.hp>0)){if(!all().length)break;await sendSignal(h,q,{T});}BT.song=2;say(h,'🎵 SONG TIME 2 รอบ','#9fd2ff');},
  on:{follow(h,e){if(e.h===h)return;const S=ks(h);S.amp=(S.amp|0)+(e.n||1);S.lastT=e.T;if(S.amp>=8&&!S.drop){S.drop=true;
    later(async()=>{S.amp=0;S.drop=false;const T=pickT(S.lastT);if(T==null)return;await proc(h,T,()=>tal(h,T,()=>hit(T,2.4,20,'#9fd2ff',true)));say(h,'⚡ DROP!','#9fd2ff');});}}},
  chips(h){const a=ks(h).amp|0;return a?[['ZIG',a+'/8','#9fd2ff']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&alive().length>=2)return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

K.octopus_captain={
  init(h){Object.assign(ks(h),{tent:8,free:0});},
  desc:{b:'เหวี่ยงสมอ เป้า 120%',s1:'สมอตกใส่เป้า 260% · ติด ANCHORED 2 รอบ: เพื่อนตีเป้านี้ หนวดโผล่ฟาดตาม 60% (ใช้หนวด 1 เส้น)',u:'หนวดยักษ์ฟาดศัตรูทุกตัว 160% · สมอยักษ์ใส่เป้าที่ ANCHORED อีก 300% · หนวดเต็ม 8 และ 2 รอบนี้ตีตามไม่ใช้หนวด',t:'มีหนวด 8 เส้น ตีตามแต่ละครั้งใช้ 1 เส้น หมดแล้วตีตามไม่ได้ · ได้สัญญาณ: ฟาดสมอเต็มแรง 180% และได้หนวดคืน 2 เส้น'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1.2,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{hit(T,2.6,20,h.c2,true);markOn(T,'anchor',{g:'ANCHOR',c:'#8fd0ff',left:2});});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.6,30,h.c2);const A=all().find(i=>F(i).mk&&F(i).mk.anchor);const t=A!=null?A:T;if(live(t))hit(t,3,20,'#8fd0ff',true);const S=ks(h);S.tent=8;S.free=2;});say(h,'🐙 ตีตามไม่ใช้หนวด 2 รอบ','#8fd0ff');},
  async follow(h,T,o){const S=ks(h);if(!(S.free>0)){if((S.tent|0)<=0){say(h,'NO TENTACLES','#9fb4d8');return;}S.tent--;}
    hfx(h,T,'hstrike','#8fd0ff');await wait(220);if(live(T))hit(T,o.pct||.6,6,'#8fd0ff');await wait(120);},
  async onSignal(h,T){const S=ks(h);await tal(h,T,()=>{if(live(T))hit(T,1.8,15,'#8fd0ff',true);});S.tent=Math.min(8,(S.tent|0)+2);say(h,'⚓ สมอเต็มแรง! หนวด +2','#8fd0ff');},
  on:{hit(h,e){if(!e.h||e.h===h||!e.C||!e.f.alive||!(e.f.mk&&e.f.mk.anchor))return;const C=e.C;C._oct=C._oct||new Set();if(C._oct.has(e.i))return;C._oct.add(e.i);
      const i=e.i;later(()=>followUp(h,i,{pct:.6}));},
    roundEnd(h){const S=ks(h);if(S.free>0)S.free--;}},
  chips(h){const S=ks(h);return [['ANCHOR',S.free>0?'∞':(S.tent|0),'#8fd0ff']];},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1')&&o.tg&&!(o.tg.mk&&o.tg.mk.anchor))return 's1';return 'b';}};

function feather(h,T){const S=ks(h);S.fe=(S.fe|0)+1;if(S.fe<4)return;S.fe=0;const m=mainHero(),to=m&&m!==h?m:(nextCmd(h)||alive().find(q=>q!==h));
  if(to)later(async()=>{await tal(h,T,()=>{});await sendSignal(h,to,{T});});}
K.swan={
  init(h){Object.assign(ks(h),{fe:0,pt:null,pl:0});},
  desc:{b:'แทง 2 ครั้ง 2 × 55%',s1:'แทง 3 จังหวะ 3 × 65% · เพื่อน 1 ตัวเป็น PARTNER 2 รอบ: partner โจมตีเมื่อไร เธอตีตามเป้าเดียวกัน 60%',u:'หมุนตัวแทงทั่วสนาม ศัตรูทุกตัว 140% แล้วแทงทะลุเป้าหลักอีก 250%',t:'โจมตี 1 ครั้ง (รวมตีตาม) ได้ขนนก 1 อัน ครบ 4 รวมเป็นสัญญาณส่งให้ตัวหลัก'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1.1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>hit(T,1.95,20,h.c2,true));const m=mainHero(),p=m&&m!==h?m:(nextCmd(h)||alive().find(q=>q!==h));
    if(p){const S=ks(h);S.pt=p.id;S.pl=2;hmark(p,'partner',{g:'ลม',c:'#e0f8ff',left:2});say(p,'🦢 PARTNER','#e0f8ff');}},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.4,30,h.c2);if(live(T))hit(T,2.5,20,h.c2,true);});},
  on:{moveDone(h,e){const S=ks(h);if(e.h===h){if(e.C&&e.C.hitAny)feather(h,e.C.T);return;}
      if(S.pl>0&&e.h.id===S.pt&&e.C&&e.C.hitAny){const T=e.C.T;later(()=>followUp(h,T,{pct:.6}));}},
    follow(h,e){if(e.h===h)feather(h,e.T);},
    roundEnd(h){const S=ks(h);if(S.pl>0&&--S.pl<=0)S.pt=null;}},
  chips(h){const f=ks(h).fe|0;return f?[['ลม',f+'/4','#e0f8ff']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1')&&(!(ks(h).pl>0)||h.en>=skCost(h,'s1')+20))return 's1';return 'b';}};

K.peacock={
  init(h){ks(h).am=0;},
  desc:{b:'ยิงปืนคู่ 2 นัด รวม 100%',s1:'หมุนโม่ เติมกระสุน 6/6 · ยิงประทับ Feather Eye ใส่เป้า 120% (2 รอบ): เพื่อนตีเป้านี้ เธอยิงตาม 50% (ใช้กระสุน 1 นัด)',u:'รำแพน ยิง 12 นัด ศัตรูทุกตัว 180% · โม่เต็ม 6/6 · ทุกตัวติด Feather Eye',t:'ได้สัญญาณ: เทกระสุนที่เหลือทั้งหมดใส่เป้าเดียว นัดละ 35% +10% ต่อนัด นัดที่ 6 คริ'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{ks(h).am=6;hit(T,1.2,20,h.c2,true);markOn(T,'eye',{g:'EYE',c:'#ffd27a',left:2});});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.8,30,h.c2);ks(h).am=6;all().forEach(i=>markOn(i,'eye',{g:'EYE',c:'#ffd27a',left:2}));});},
  async follow(h,T,o){const S=ks(h);if(o.hip){if((S.am|0)<=0)return;S.am--;}hfx(h,T,'hshot','#ffd27a');await wait(200);if(live(T))hit(T,o.hip?.5:(o.pct||.8),o.hip?5:8,'#ffd27a');await wait(100);},
  async onSignal(h,T){const S=ks(h),n=Math.max(2,S.am|0);await tal(h,T,()=>{for(let k=0;k<n;k++){if(!live(T))break;const C=G.ctx();if(C)C.forceCrit=k===5;hit(T,.35+.1*k,5,'#ffd27a',k>=4);if(C)C.forceCrit=false;}});
    S.am=0;say(h,'🔫 Fan the Hammer!','#ffd27a');},
  on:{hit(h,e){const S=ks(h);if(!e.h||e.h===h||!e.C||!e.f.alive||!(e.f.mk&&e.f.mk.eye)||(S.am|0)<=0)return;const C=e.C;C._pk=C._pk||new Set();if(C._pk.has(e.i))return;C._pk.add(e.i);
    const i=e.i;later(()=>followUp(h,i,{hip:true}));}},
  chips(h){return [['EYE',(ks(h).am|0)+'/6','#ffd27a']];},
  ai(h,o){if(h.en>=skCost(h,'s1')&&(ks(h).am|0)<3)return 's1';if(o.pts>=ulCost(h)&&all().length>=2)return 'u';return 'b';}};

function crane(h,free){const S=ks(h);if(!free&&(S.cr|0)<=0)return;if(!free)S.cr--;const q=lowAll();
  if(q){heal0(q,.1);hfx(h,q,'hheal','#ffc0d8');const [x,y]=heroPos(q.id);pop(x,y-260,'🕊 นกกระเรียน','#ffc0d8');}
  S.no=(S.no|0)+1;if(S.no>=4){S.no=0;later(()=>proc(h,lowFoe(),async()=>{const T=lowFoe();if(T==null)return;await tal(h,T,()=>hit(T,1.5,15,'#ffc0d8',true));say(h,'⚔ ดาบพันปี!','#ffc0d8');}));}}
K.crane_samurai={
  init(h){Object.assign(ks(h),{cr:0,no:0,aura:0,cu:0});},
  desc:{b:'ชักดาบเร็ว เป้า 100%',s1:'พับนกกระเรียนฮีลเพื่อน 1 ตัว 25% · นกกระเรียน +3 (สูงสุด 8)',u:'นกพันตัวฮีลทั้งทีม 30% ล้างสถานะร้าย · นกเต็ม 8 · 2 รอบ: เพื่อนที่เธอฮีลได้พลังงาน +10',t:'เพื่อนโดนตีจนเลือดต่ำกว่า 60%: นก 1 ตัวบินไปฮีลเพื่อนเลือดน้อยที่สุด 10% (รอบละ 2) · ได้สัญญาณ: ส่งนกฟรี · ใช้นกครบ 4 ตัว ฟันไอไอโดะตามใส่ศัตรูเลือดน้อยที่สุด 150%'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const q=lowAll(),S=ks(h);await cine(h,'skill',T,()=>{if(q)heal(q,.25);S.cr=Math.min(8,(S.cr|0)+3);});},
  async u(h,T){const S=ks(h);await cine(h,'ult',T,()=>{alive().forEach(q=>{heal(q,.3);G.cleanse(q);});S.cr=8;S.aura=2;});},
  async follow(h){crane(h,true);await wait(300);},
  on:{struck(h,e){const S=ks(h);if(!e.h||e.h.hp<=0||e.h.hp>=.6||(S.cr|0)<=0||(S.cu|0)>=2)return;S.cu=(S.cu|0)+1;later(async()=>{crane(h,false);await wait(250);});},
    heal(h,e){const S=ks(h);if(S.aura>0&&e.by===h&&e.q!==h)gainEn(e.q,10);},
    roundEnd(h){const S=ks(h);if(S.aura>0)S.aura--;S.cu=0;}},
  chips(h){return [['แสง',(ks(h).cr|0)+'/8','#ffc0d8']];},
  ai(h,o){if(o.pts>=ulCost(h)&&(avgHp()<.65||o.pts>=5))return 'u';if(h.en>=skCost(h,'s1')&&(alive().some(q=>q.hp<.75)||(ks(h).cr|0)<3))return 's1';return 'b';}};

// ======================= สายทุบเกราะ =======================
function apBuff(h){const a=ks(h).ap|0;h.bf=(h.bf||[]).filter(b=>b.src!=='ap');if(a)h.bf.push({k:'taken',v:-.06*a,left:999,src:'ap'});}
K.stag_beetle={
  init(h){ks(h).ap=0;},
  desc:{b:'ตัด เป้า 100% เกราะ −12',s1:'หนีบเป้า 200% เกราะ −27 · ถ้าเกราะเป้าแตกอยู่แล้ว หนีบซ้ำอีก 100% (รวม 300%)',u:'เกราะที่ใส่อยู่บินเข้ากรรไกร: เป้า 400% +10% ต่อชิ้น เกราะแตกทันที · รอยตัดลามตัวข้างๆ 150% เกราะ −24 · ใช้เกราะที่ใส่หมด',t:'ได้เศษเกราะ (ตอนเป็นตัวหลัก) ตัดเป็นเกราะใส่ตัว DEF +6% ต่อชิ้น เก็บได้ 5 · เกราะศัตรูแตกจากมือเขา หนีบตามทันที 80%'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,12,h.c2));},
  async s1(h,T){const was=!!(F(T)&&F(T).g<=0);await cine(h,'skill',T,()=>{hit(T,2,27,h.c2,true);if(was&&live(T)){hit(T,1,0,h.c2,true);sayF(T,'หนีบซ้ำ +50%','#b89aff');}});},
  async u(h,T){const S=ks(h),n=S.ap|0;await cine(h,'ult',T,()=>{hit(T,4*(1+.1*n),999,h.c2,true);nbrs(T).forEach(j=>hit(j,1.5,24,h.c2));});S.ap=0;apBuff(h);},
  onShard(h,n){const S=ks(h);S.ap=Math.min(5,(S.ap|0)+n);apBuff(h);say(h,'🛡 เกราะใส่ตัว '+S.ap+'/5','#b89aff');},
  on:{break(h,e){if(e.h!==h)return;const i=e.i;later(()=>followUp(h,i,{pct:.8}));}},
  chips(h){const a=ks(h).ap|0;return a?[['SHARD',a+'/5','#b89aff']]:[];},
  ai(h,o){if(o.pts>=ulCost(h)&&((ks(h).ap|0)>=3||G.isBoss()||all().length>=3))return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

function bounce(h,from,n,p,a){let prev=from;for(let k=0;k<n;k++){const L=all().filter(i=>i!==prev),c=(L.length?L:all()).sort((x,y)=>F(x).g-F(y).g)[0];if(c==null)return;hit(c,p,a,h.c2);prev=c;}}
K.giraffe={
  init(h){Object.assign(ks(h),{xb:0,lk:0});},
  desc:{b:'จักรคู่ เป้า 60% แล้วเด้งไปอีก 1 ตัว 60% · เกราะ −10 ทั้งสองตัว',s1:'จักร 2 วงเด้ง 6 ครั้ง ไปหาตัวที่เกราะน้อยก่อน ครั้งละ 45% เกราะ −12 แล้วไขว้กันที่เป้า 80%',u:'จักรหมุนรอบสนาม ศัตรูทุกตัว 160% เกราะ −30 · 2 รอบหลังจากนี้จักรเด้งเพิ่มอีก 2 ครั้ง',t:'เกราะศัตรูแตก: จักรบินออกไปเอง เด้ง 2 ครั้ง ครั้งละ 45% · ตัวหลัก ATK +15% 2 รอบ · เพื่อนทุกตัวได้โล่ 10% · รอบละครั้ง'},
  async b(h,T){const S=ks(h);await cine(h,'basic',T,()=>{hit(T,.6,10,h.c2);bounce(h,T,1+(S.xb>0?2:0),.6,10);});},
  async s1(h,T){const S=ks(h);await cine(h,'skill',T,()=>{bounce(h,null,6+(S.xb>0?2:0),.45,12);if(live(T))hit(T,.8,10,h.c2,true);});},
  async u(h,T){await cine(h,'ult',T,()=>sweep(1.6,30,h.c2));ks(h).xb=2;},
  on:{break(h,e){const S=ks(h);if(S.lk===BT.round)return;S.lk=BT.round;
      later(()=>proc(h,pickT(e.i),async()=>{await tal(h,pickT(e.i),()=>bounce(h,null,2,.45,10));const m=mainHero();if(m)addBuff(m,'atk',.15,2,'giraffe');alive().forEach(q=>shieldTo(q,.1,false));say(h,'🦒 จักรเก็บเศษ! ตัวหลัก ATK +15%','#ffe27a');}));},
    roundEnd(h){const S=ks(h);if(S.xb>0)S.xb--;}},
  ai(h,o){const n=all().length;if(o.pts>=ulCost(h)&&n>=2)return 'u';if(h.en>=skCost(h,'s1')&&n>=2)return 's1';return 'b';}};

function prey(i){markOn(i,'prey',{g:'MARK',c:'#f0c27a',left:2});const f=F(i);if(f){f.bf=(f.bf||[]).filter(b=>b.src!=='prey');f.bf.push({k:'taken',v:.1,left:2,src:'prey'});}}
K.tiger={
  desc:{b:'แทงหอก เป้า 100% เกราะ −15',s1:'ปาหอกใส่เป้า 140% เกราะ −8 · ติด PREY 2 รอบ: เกราะของเหยื่อโดนลดเพิ่ม 50% จากทุกคน และรับดาเมจ +10%',u:'เสือเขี้ยวดาบตะปบศัตรูทุกตัว 140% เกราะ −30 · เหยื่อเลือดต่ำกว่า 30% แตกตายทันที (ไม่ใช้กับบอส) ได้เศษเกราะ 2 ชิ้น',t:'เกราะของเหยื่อแตก: ตัวหลัก ATK +20% 2 รอบ และตัวเธอได้โล่ 20%'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,15,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{hit(T,1.4,8,h.c2,true);if(live(T))prey(T);});},
  async u(h,T){await cine(h,'ult',T,()=>{sweep(1.4,30,h.c2);all().forEach(i=>{const f=F(i);if(f.mk&&f.mk.prey&&f.hp<.3&&!f.boss){G.hitFoe0(i,99,0,'#f0c27a',true);sayF(i,'💥 แตกสลาย!','#f0c27a');giveShard(2,{i});}});});},
  on:{break(h,e){if(!(e.f.mk&&e.f.mk.prey))return;const m=mainHero();if(m)addBuff(m,'atk',.2,2,'tiger');shieldTo(h,.2,'🐯 แบ่งเหยื่อ! ตัวหลัก ATK +20%');}},
  ai(h,o){if(h.en>=skCost(h,'s1')&&o.tg&&!(o.tg.mk&&o.tg.mk.prey))return 's1';if(o.pts>=ulCost(h)&&all().length>=2)return 'u';return 'b';}};

K.crow_tengu={
  desc:{b:'ฟันขนนก เป้า 100% เกราะ −15',s1:'กางปีก ยั่วศัตรูทุกตัว 2 รอบ · เพื่อนทุกตัวได้โดมแสงเป็นโล่ 15%',u:'พายุขนนกดำ ศัตรูทุกตัว 150% เกราะ −60 (เกราะลูกน้องแตกหมด) · ส่งความแค้นให้ตัวหลัก',t:'ระหว่างยั่ว โดนตีแล้วสวนกลับ 80% เกราะ −24 · เกราะแตกจากมือเขา: โล่ 15% ให้เพื่อนเลือดน้อยที่สุด และโล่ 5% ทุกคน (เศษนี้ไม่ไปที่ตัวหลัก) · ด่านละครั้ง HP ต่ำกว่า 30%: กันการโจมตีครั้งถัดไปได้หมด'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,15,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{tauntBy(h,'🪶 ยั่ว! ศัตรูหันมาตีเทนงุ');h.taunt=2;alive().forEach(q=>shieldTo(q,.15,false));});},
  async u(h,T){await cine(h,'ult',T,()=>sweep(1.5,60,h.c2));const m=mainHero();if(m&&m!==h)grudgeSend(h,m);},
  async follow(h,T,o){hfx(h,T,'hstrike','#8ff0b8');await wait(220);if(live(T))hit(T,o.pct||.8,o.arm||24,'#8ff0b8');await wait(120);},
  on:{struck(h,e){if(e.h!==h||!(h.taunt>0)||!live(e.i))return;const i=e.i;later(()=>followUp(h,i,{pct:.8,arm:24}));},
    break(h,e){if(e.h!==h)return;e.noShard=true;const q=lowAll()||h;shieldTo(q,.15,false);alive().forEach(x=>shieldTo(x,.05,false));say(h,'🪶 เศษเกราะกลายเป็นแสงโล่','#cfe8ff');},
    hurt(h,e){const S=ks(h);if(e.h===h&&h.hp>0&&h.hp<.3&&!S.nu){S.nu=1;S.nul=true;say(h,'🪶 ปีกห่อตัว!','#cfe8ff');}},
    aim(h,e){const S=ks(h);if(e.h===h&&S.nul){S.nul=false;e.mul=0;}}},
  chips(h){return ks(h).nul?[['SHIELD','','#cfe8ff']]:[];},
  ai(h,o){if(h.en>=skCost(h,'s1')&&!(h.taunt>0))return 's1';if(o.pts>=ulCost(h)&&all().length>=2)return 'u';return 'b';}};

K.drill_ram={
  init(h){ks(h).heat=0;},
  desc:{b:'สว่านเบา 3 ฮิต รวม 100% เกราะ −15',s1:'เจาะลึก 6 ฮิต รวม 240% เกราะ −30 · Heat +2 · เกราะแตกกลางท่า ทะลุไปศัตรูตัวถัดไป 80% · Heat 8 (OVERHEAT): ทะลุเกราะทั้งหมด แรง +30% แล้ว Heat หมด',u:'มุดดินโผล่ใต้ศัตรูทุกตัว 200% +10% ต่อ Heat เกราะ −30',t:'ได้เศษเกราะ (ตอนเป็นตัวหลัก): หลอมเข้าสว่าน Heat +1 ต่อชิ้น (สูงสุด 8)'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,15,h.c2));},
  async s1(h,T){const S=ks(h),oh=(S.heat|0)>=8,f=F(T),g0=f?f.g:0;
    await cine(h,'skill',T,()=>{hit(T,2.4*(oh?1.3:1),oh?999:30,h.c2,true);const f2=F(T);
      if(f2&&g0>0&&f2.g<=0){const lane=f2.lane,nb=all().find(j=>j!==T&&F(j).lane===lane);const t=nb!=null?nb:all().find(j=>j!==T);if(t!=null){hit(t,.8,15,h.c2);sayF(t,'PIERCE','#ffb84d');}}});
    if(oh){S.heat=0;say(h,'♨ OVERHEAT! Heat หมด','#ffffff');}else S.heat=Math.min(8,(S.heat|0)+2);},
  async u(h,T){const S=ks(h);await cine(h,'ult',T,()=>sweep(2+.1*(S.heat|0),30,h.c2));},
  onShard(h,n){const S=ks(h);S.heat=Math.min(8,(S.heat|0)+n);say(h,'♨ Heat '+S.heat+'/8','#ffb84d');},
  chips(h){const n=ks(h).heat|0;return [['HEAT',n+'/8',n>=8?'#ffffff':'#ffb84d']];},
  ai(h,o){if(o.pts>=ulCost(h)&&(all().length>=2||(ks(h).heat|0)>=6))return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

K.rhino={
  desc:{b:'ยิงลูกปราย เป้า 80% ตัวข้างๆ 30% · เกราะ −15',s1:'กระสุนเจาะเกราะ เป้า 200% เกราะ −40 · เกราะเป้าเต็มอยู่: x2 BREACH เกราะ −80 และแรง +30%',u:'แรดไฟพุ่งชน ศัตรูทุกตัว 200% เกราะ −30 · ตัวที่เกราะแตกจากท่านี้ติด "ช้า" (STAGGER)',t:'เกราะแตกจากนัดของเธอ ได้เศษเกราะเพิ่มอีก 1 ชิ้นให้ตัวหลัก'},
  async b(h,T){await cine(h,'basic',T,()=>blast(T,.8,15,.3,5,h.c2));},
  async s1(h,T){const f=F(T),full=!!(f&&f.g>=.999);await cine(h,'skill',T,()=>{hit(T,2*(full?1.3:1),full?80:40,h.c2,true);if(full)sayF(T,'x2 BREACH','#ffb07a');});},
  async u(h,T){const before=new Set(all().filter(i=>F(i).g<=0));await cine(h,'ult',T,()=>{sweep(2,30,h.c2);all().forEach(i=>{const f=F(i);if(f.g<=0&&!before.has(i)){slowOn(i);sayF(i,'STAGGER','#ffb07a');}});});},
  on:{break(h,e){if(e.h===h)giveShard(1,{i:e.i});}},
  ai(h,o){if(h.en>=skCost(h,'s1')&&o.tg&&o.tg.g>.5)return 's1';if(o.pts>=ulCost(h)&&all().length>=2)return 'u';return 'b';}};

// ======================= สายมงกุฎ =======================
K.wolf={
  desc:{b:'ฟันหิมะ เป้า 110%',s1:'กัดกากบาทใส่เป้า 240% เศษน้ำแข็งใส่ตัวข้างๆ 80% · ถ้าสวมมงกุฎ แรงขึ้น 10% ต่อพลอยที่ติด',u:'ใช้พลอยที่ติดทั้งหมด: ดาบน้ำแข็งยักษ์กวาดศัตรูทุกตัว 220% +20% ต่อพลอยที่ใช้ แล้วจุดพลอยคืน 1 เม็ด',t:'ได้ลงมือเพิ่มจากมงกุฎ: ก่อนลงมือหอนเรียกฝูง ศัตรูทุกตัว 120% และเพื่อนทุกตัวพลังงาน +10'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1.1,10,h.c2));},
  async s1(h,T){const b=crowned(h)?1+.1*gemsN():1;await cine(h,'skill',T,()=>{hit(T,2.4*b,20,h.c2,true);nbrs(T).forEach(j=>hit(j,.8*b,8,h.c2));});},
  async u(h,T){const n=crowned(h)?useGems(null):0;await cine(h,'ult',T,()=>sweep(2.2+.2*n,30,h.c2));if(n)say(h,`❄ ใช้พลอย ${n} เม็ด`,'#9fe0ff');if(crowned(h))addGems(1,{from:h});},
  on:{extraStart(h,e){if(e.h!==h||e.why!=='crown')return;later(()=>proc(h,pickT(),async()=>{const T=pickT();if(T==null)return;await tal(h,T,()=>sweep(1.2,10,'#9fe0ff'));alive().forEach(q=>{if(q!==h)gainEn(q,10);});say(h,'🐺 หอนเรียกฝูง!','#9fe0ff');}));}},
  ai(h,o){if(o.pts>=ulCost(h)&&crowned(h)&&gemsN()>=3)return 'u';if(h.en>=skCost(h,'s1'))return 's1';if(o.pts>=ulCost(h)&&(G.isBoss()||all().length>=3))return 'u';return 'b';}};

K.lace_lady={
  desc:{b:'ปลายร่ม เป้า 100%',s1:'การ์ดหุ้นทองให้คนสวมมงกุฎ ATK +30% 2 รอบ และพลอย +1 · ต้นรอบถัดไปได้ดอกเบี้ย พลอย +1',u:'ร่มลูกไม้ยักษ์ครอบคนสวมมงกุฎ โล่ 30% รับดาเมจ −50% 2 รอบ และพลอย +2',t:'พลอยมงกุฎถูกใช้ เธอได้พลังงาน +20 และทีมได้แต้มทีม +1'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const W=wearer()||mainHero();await cine(h,'skill',T,()=>{if(W){addBuff(W,'atk',.3,2,'lace');say(W,'💳 การ์ดหุ้น ATK +30%','#ffcc4f');}addGems(1,{from:h});});ks(h).intr=true;},
  async u(h,T){const W=wearer()||mainHero();await cine(h,'ult',T,()=>{if(W){shieldTo(W,.3,'☂ ร่มลูกไม้');addBuff(W,'taken',-.5,2,'parasol');}addGems(2,{from:h});});},
  on:{gemsUsed(h){gainEn(h,20);talentPts(1,h,'💰 ปันผล · แต้มทีม +1');},
    roundStart(h){const S=ks(h);if(S.intr){S.intr=false;addGems(1,{from:h});say(h,'💰 ดอกเบี้ย พลอย +1','#ffcc4f');}}},
  ai(h,o){const W=wearer();if(o.pts>=ulCost(h)&&W&&(W.hp<.5||gemsN()>=3))return 'u';if(h.en>=skCost(h,'s1')&&!ks(h).intr)return 's1';return 'b';}};

K.lion={
  desc:{b:'ฟันสิงห์ เป้า 100%',s1:'แต่งตั้งเพื่อน 1 ตัว: มงกุฎย้ายไปพร้อมพลอย · เพื่อนคนนั้น ATK +25% 2 รอบ และพลอย +1',u:'คำรามพร้อมวิญญาณสิงโต เพื่อนทุกตัว ATK +15% 2 รอบ พลังงาน +15 · พลอย +2',t:'คนสวมมงกุฎได้ลงมือเพิ่ม: สิงโตพุ่งฟันเป้าเดียวกันตาม 120% และแต้มทีม +1'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const m=mainHero(),q=m&&m!==h?m:(nextCmd(h)||alive().find(x=>x!==h)||h);await cine(h,'skill',T,()=>{crownTo(q);addBuff(q,'atk',.25,2,'knight');addGems(1,{from:h});});},
  async u(h,T){await cine(h,'ult',T,()=>{alive().forEach(q=>{addBuff(q,'atk',.15,2,'roar');gainEn(q,15);});addGems(2,{from:h});});},
  on:{extraDone(h,e){if(e.why!=='crown'||e.h===h)return;const T=e.T;later(async()=>{await followUp(h,T,{pct:1.2});talentPts(1,h,'🦁 กองทัพราชา · แต้มทีม +1');});}},
  ai(h,o){const m=mainHero();if(h.en>=skCost(h,'s1')&&m&&m!==h&&!(m.bf||[]).some(b=>b.src==='knight'))return 's1';if(o.pts>=ulCost(h)&&alive().length>=2)return 'u';return 'b';}};

K.phoenix={
  desc:{b:'ดาวตก เป้า 100%',s1:'เสาแสงดาวฮีลเพื่อน 1 ตัว 30% เพื่อนตัวอื่น 12%',u:'นกไฟพุ่งผ่านทีม ฮีลทุกตัว 30% และพลอย +2',t:'ด่านละครั้ง คนสวมมงกุฎจะล้ม: ดาว 5 ดวงต่อเป็นนกไฟ ฟื้นด้วย HP 60% แล้วพลอยดับหมด'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const q=lowAll();await cine(h,'skill',T,()=>alive().forEach(x=>heal(x,x===q?.3:.12)));},
  async u(h,T){await cine(h,'ult',T,()=>{alive().forEach(x=>heal(x,.3));addGems(2,{from:h});});},
  on:{dying(h,e){const W=wearer(),S=ks(h);if(!W||e.h!==W||S.used)return;S.used=1;e.revive=.6;if(BT.crown)BT.crown.g=0;say(W,'🔥 กลุ่มดาวนกไฟ! ฟื้นคืน','#ff9a6a');later(()=>tal(h,pickT(),()=>{}));}},
  ai(h,o){if(o.pts>=ulCost(h)&&(avgHp()<.7||o.pts>=5))return 'u';if(h.en>=skCost(h,'s1')&&alive().some(q=>q.hp<.75))return 's1';return 'b';}};

function nine(h,T){if(!ks(h).nine)return;later(()=>proc(h,T,async()=>{if(!live(T))return;hfx(h,T,'hshot','#ffd27a');await wait(160);if(live(T))hit(T,.3,3,'#ffd27a');}));}
K.kitsune={
  init(h){Object.assign(ks(h),{tails:2,orbs:0,nine:false});},
  desc:{b:'ฟันนางินาตะ เป้า 100% ปลายใบมีดเฉี่ยวตัวข้างๆ 30%',s1:'กวาดเป้า 180% ตัวข้างๆ 70% · ลูกไฟจิ้งจอก +2 (ต้นรอบลูกไฟทุกลูกบินใส่ศัตรู ลูกละ 30%)',u:'ระบำเก้าหาง ศัตรูทุกตัว 200% +15% ต่อหาง · พลอยมงกุฎ +1',t:'ได้ลงมือเพิ่ม: หางงอก +1 (เริ่ม 2 สูงสุด 9) ลูกไฟ +1 · ครบ 9 หาง (NINE-TAILED FORM): ทุกการโจมตีปล่อยลูกไฟ'},
  async b(h,T){await cine(h,'basic',T,()=>{hit(T,1,10,h.c2);const n=nbrs(T)[0];if(n!=null)hit(n,.3,3,h.c2);});nine(h,T);},
  async s1(h,T){const S=ks(h);await cine(h,'skill',T,()=>{blast(T,1.8,20,.7,8,h.c2,true);S.orbs=Math.min(9,(S.orbs|0)+2);});nine(h,T);},
  async u(h,T){const S=ks(h);await cine(h,'ult',T,()=>sweep(2+.15*(S.tails|0),30,h.c2));addGems(1,{from:h});nine(h,T);},
  on:{extraStart(h,e){if(e.h!==h)return;const S=ks(h);S.tails=Math.min(9,(S.tails|0)+1);S.orbs=Math.min(9,(S.orbs|0)+1);say(h,`🦊 หาง ${S.tails}/9`,'#ff9a6a');
      if(S.tails>=9&&!S.nine){S.nine=true;say(h,'🦊 NINE-TAILED FORM','#ffd27a');later(()=>tal(h,pickT(),()=>{}));}},
    roundStart(h){const S=ks(h),n=S.orbs|0;if(!n)return;S.orbs=0;later(()=>proc(h,pickT(),async()=>{for(let k=0;k<n;k++){const L=all();if(!L.length)break;const i=L[Math.floor(Math.random()*L.length)];hfx(h,i,'hshot','#ff9a6a');await wait(160);if(live(i))hit(i,.3,3,'#ff9a6a');}}));}},
  chips(h){const S=ks(h);return [['ไฟ',(S.tails|0)+'/9','#ff9a6a']].concat(S.orbs?[['BUB',S.orbs,'#ffb07a']]:[]);},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1'))return 's1';return 'b';}};

// ======================= สายรับแทน =======================
K.bull={
  init(h){ks(h).blk=0;},
  desc:{b:'ชนไหล่ เป้า 100% · ความแค้นเต็ม: กลายเป็น RAMPAGE ชนทะลุศัตรูทุกตัว 150% แล้วความแค้นหมด',s1:'ทุบพื้นสร้างกำแพงไฟ 2 รอบ: การโจมตีเดี่ยวที่เล็งเพื่อนเลี้ยวมาโดนเขา (BLOCK) ดาเมจ −30% และความแค้น +20 ต่อครั้ง',u:'พุ่งชนทะลุศัตรูทุกตัว 180% แล้วรวมความแค้นทั้งหมดส่งให้ตัวหลัก (TOUCHDOWN!)',t:'ความแค้นเต็ม: ตีธรรมดาครั้งถัดไปกลายเป็น RAMPAGE'},
  async b(h,T){const full=(h.grudge|0)>=(G.It(h,'ผ้าพันแค้น')?150:100);
    if(full){await tal(h,T,()=>sweep(1.5,20,'#ff9a6a'));h.grudge=0;say(h,'🐂 RAMPAGE!','#ff9a6a');return;}
    await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{ks(h).blk=2;say(h,'🧱 กำแพงไฟ BLOCK 2 รอบ','#ff9a6a');});},
  async u(h,T){await cine(h,'ult',T,()=>sweep(1.8,30,h.c2));const m=mainHero();if(m&&m!==h&&(h.grudge|0)>0){grudgeSend(h,m);say(h,'🏈 TOUCHDOWN!','#ff9a6a');}},
  on:{aim(h,e){const S=ks(h);if(!(S.blk>0)||e.h===h||h.hp<=0)return;e.h=h;e.mul*=.7;e.redir=true;e.label='🧱 BLOCK!';grudgeAdd(h,10);},
    roundEnd(h){const S=ks(h);if(S.blk>0)S.blk--;}},
  chips(h){return ks(h).blk>0?[['SHIELD',ks(h).blk,'#ff9a6a']]:[];},
  ai(h,o){if(h.en>=skCost(h,'s1')&&!(ks(h).blk>0))return 's1';if(o.pts>=ulCost(h)&&((h.grudge|0)>=60||all().length>=3))return 'u';return 'b';}};

K.pearl={
  init(h){ks(h).nac=0;},
  desc:{b:'ฟองมุก เป้า 100%',s1:'โล่มุกให้เพื่อนทุกตัว 18% อยู่ 2 รอบ (+4% ต่อมุก แล้วมุกหมด)',u:'หอยยักษ์ครอบทีม โล่ทุกตัว 30% ล้างสถานะร้าย · หอยค้างอยู่ กันการโจมตีครั้งถัดไปของศัตรูได้หมด (ท่าใหญ่ลดเหลือครึ่ง) · มุกเต็ม 5',t:'ศัตรูตีโดนเพื่อน 1 ครั้ง มุก +1 (สูงสุด 5) · โล่ของเธอดูดดาเมจ แท็งก์ได้ความแค้น +10'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const S=ks(h),v=.18+.04*(S.nac|0);await cine(h,'skill',T,()=>{alive().forEach(q=>shieldTo(q,v,false,{left:2}));S.nac=0;});say(h,`🫧 โล่มุก ${Math.round(v*100)}%`,'#bfe8ff');},
  async u(h,T){await cine(h,'ult',T,()=>{alive().forEach(q=>{shieldTo(q,.3,false);G.cleanse(q);});BT.clam=true;ks(h).nac=5;});say(h,'🐚 หอยยักษ์ครอบทีม','#bfe8ff');},
  on:{struck(h,e){const S=ks(h);if(e.h)S.nac=Math.min(5,(S.nac|0)+1);},
    absorbed(h,e){if(e.by&&e.by[h.id]>0)grudgeToTank(10);},
    aim(h,e){if(BT.clam){BT.clam=false;e.mul=0;}},
    aimBig(h,e){if(BT.clam){BT.clam=false;e.mul*=.5;say(h,'🐚 หอยรับท่าใหญ่ไว้ครึ่งหนึ่ง','#bfe8ff');}}},
  chips(h){const n=ks(h).nac|0;return [['BUB',n+'/5','#bfe8ff']].concat(BT.clam?[['SHIELD','','#bfe8ff']]:[]);},
  ai(h,o){if(o.pts>=ulCost(h)&&!BT.clam&&(bigComing()||avgHp()<.6))return 'u';if(h.en>=skCost(h,'s1')&&alive().some(q=>(q.shield||0)<.1))return 's1';return 'b';}};

K.betta={
  init(h){ks(h).bub=2;},
  desc:{b:'แส้ริบบิ้นน้ำ เป้า 100%',s1:'ร่ายรำฮีลเพื่อน 1 ตัว 30% ส่วนที่เกินเลือดเต็มเป็นโล่ (สูงสุด 15%) · รังได้ฟอง +1',u:'คลื่นฮีลทั้งทีม 25% · 2 รอบนี้แท็งก์ได้ความแค้นเป็นสองเท่า',t:'รังเก็บฟองได้ 5 (เริ่ม 2) · จบรอบ ฟอง 1 ลูกลอยไปแตกที่เพื่อนเลือดน้อยที่สุด ฮีล 15%'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const q=lowAll(),S=ks(h);await cine(h,'skill',T,()=>{if(!q)return;const room=1-q.hp;heal(q,.3);const over=Math.max(0,.3-room);if(over>0)shieldTo(q,Math.min(.15,over),'💧 OVERFLOW');S.bub=Math.min(5,(S.bub|0)+1);});},
  async u(h,T){await cine(h,'ult',T,()=>{alive().forEach(q=>heal(q,.25));BT.gx2=2;});say(h,'🐟 ความแค้น x2 · 2 รอบ','#8fd0ff');},
  on:{roundEnd(h){const S=ks(h);if((S.bub|0)<=0)return;const q=lowAll();if(q&&q.hp<1){S.bub--;heal0(q,.15);hfx(h,q,'hheal','#8fd0ff');}}},
  chips(h){return [['BUB',(ks(h).bub|0)+'/5','#8fd0ff']];},
  ai(h,o){if(o.pts>=ulCost(h)&&(avgHp()<.65||o.pts>=5))return 'u';if(h.en>=skCost(h,'s1')&&alive().some(q=>q.hp<.75))return 's1';return 'b';}};

function chainBuff(h){const b=ks(h).br|0;h.bf=(h.bf||[]).filter(x=>x.src!=='chain');if(b){h.bf.push({k:'atk',v:.08*b,left:999,src:'chain'});h.bf.push({k:'taken',v:.04*b,left:999,src:'chain'});}}
K.ox_samurai={
  init(h){Object.assign(ks(h),{br:0,gs:0});},
  desc:{b:'ฟันทั้งโซ่ เป้า 100%',s1:'ฟาดโซ่ เป้า 180% ตัวข้างๆ 70% · เสีย HP 10% ของตัวเอง ได้ความแค้น +20',u:'โซ่ที่เหลือขาดหมด ฟันศัตรูทุกตัว 200% · ถ้าโซ่ขาดครบ 5 อยู่แล้ว: ฟันเดี่ยวใส่เป้า 450% · จบท่าโซ่กลับมา 2 เส้น',t:'ความแค้นทุก 20 แต้ม โซ่ขาด 1 เส้น (สูงสุด 5) · โซ่ขาดเส้นละ ATK +8% รับดาเมจ +4% · ความแค้นที่แท็งก์ส่งมาก็นับ'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){await cine(h,'skill',T,()=>{blast(T,1.8,20,.7,8,h.c2,true);h.hp=Math.max(.05,h.hp-.1);const [x,y]=heroPos(h.id);pop(x,y-210,'-100','#ff6b6b');grudgeAdd(h,20);});},
  async u(h,T){const S=ks(h),full=(S.br|0)>=5;await cine(h,'ult',T,()=>{if(full)hit(T,4.5,30,'#ff9a6a',true);else{S.br=5;chainBuff(h);sweep(2,30,h.c2);}});
    S.br=Math.max(0,(S.br|0)-2);chainBuff(h);say(h,full?'⛓ ตัดเดี่ยว!':'⛓ ปลดโซ่!','#ff9a6a');},
  onGrudge(h,n){grudgeAdd(h,n);},
  on:{grudge(h,e){if(e.h!==h)return;const S=ks(h);S.gs=(S.gs|0)+e.n;while(S.gs>=20&&(S.br|0)<5){S.gs-=20;S.br=(S.br|0)+1;say(h,'⛓ โซ่ขาด '+S.br+'/5','#ff9a6a');}if((S.br|0)>=5)S.gs=0;chainBuff(h);}},
  chips(h){return [['SWORD',(ks(h).br|0)+'/5','#ff9a6a']];},
  ai(h,o){if(o.pts>=ulCost(h)&&((ks(h).br|0)>=3||all().length>=3))return 'u';if(h.en>=skCost(h,'s1')&&h.hp>.35)return 's1';return 'b';}};

function dome(h,n){const S=ks(h);S.dome=n;S.st=0;alive().forEach(q=>addBuff(q,'taken',-.5,n,'dome'));say(h,'🛡 โดม DMG −50%','#cfe8ff');}
K.armadillo={
  init(h){Object.assign(ks(h),{pl:6,bg:null,bgl:0,dome:0,st:0});},
  desc:{b:'ลูกซองระยะประชิด เป้า 100%',s1:'คุ้มกันเพื่อน 1 ตัว 2 รอบ: ศัตรูตีเพื่อนคนนั้น เขาสไลด์มารับแทน ดาเมจ −40% เกล็ดหลุด 1 แผ่น และยิงสวน 60%',u:'ม้วนเป็นลูกบอล โดมทั้งทีมรับดาเมจ −50% 2 รอบ เก็บแรงกระแทก · จบโดม กลิ้งชนศัตรูทุกตัว 150% +10% ต่อครั้งที่เก็บ แล้วส่งความแค้นให้ตัวหลัก',t:'เกล็ด 6 แผ่น รับแทน 1 ครั้งหลุด 1 แผ่น ต้นรอบงอกคืน 1 แผ่น · เกล็ดหมด: ม้วนตัวเอง (โดม 1 รอบ)'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const S=ks(h),m=mainHero(),q=m&&m!==h?m:low(h);await cine(h,'skill',T,()=>{if(!q)return;S.bg=q.id;S.bgl=2;hmark(q,'guard',{g:'SHIELD',c:'#e0c890',left:2});say(q,'🛡 คุ้มกัน','#e0c890');});},
  async u(h,T){await cine(h,'ult',T,()=>dome(h,2));},
  on:{aim(h,e){const S=ks(h);if(!S.bg||!(S.bgl>0)||!e.h||e.h.id!==S.bg||e.h===h||h.hp<=0)return;e.h=h;e.mul*=.6;e.redir=true;e.label='🛡 คุ้มกัน −40%';S.pl=Math.max(0,(S.pl|0)-1);
      const i=e.i;later(()=>proc(h,i,async()=>{if(!live(i))return;hfx(h,i,'hshot','#e0c890');await wait(200);if(live(i))hit(i,.6,8,'#e0c890');}));
      if(S.pl<=0&&!(S.dome>0)){dome(h,1);say(h,'AUTO-CURL!','#e0c890');}},
    struck(h){const S=ks(h);if(S.dome>0)S.st=Math.min(10,(S.st|0)+1);},
    roundStart(h){const S=ks(h);if((S.pl|0)<6)S.pl=(S.pl|0)+1;},
    roundEnd(h){const S=ks(h);if(S.bgl>0&&--S.bgl<=0)S.bg=null;
      if(S.dome>0&&--S.dome<=0){const n=S.st|0;S.st=0;later(()=>proc(h,pickT(),async()=>{const T=pickT();if(T==null)return;await tal(h,T,()=>sweep(1.5+.1*n,30,h.c2));const m=mainHero();if(m&&m!==h)grudgeSend(h,m);say(h,'🎳 กลิ้งชน!','#e0c890');}));}}},
  chips(h){const S=ks(h);return [['SHIELD',(S.pl|0)+'/6','#e0c890']];},
  ai(h,o){const S=ks(h);if(h.en>=skCost(h,'s1')&&!(S.bgl>0))return 's1';if(o.pts>=ulCost(h)&&!(S.dome>0)&&(bigComing()||avgHp()<.6))return 'u';return 'b';}};

function talTarget(h){const cnt={};foes().forEach(f=>{if(f.alive&&f.intent&&f.intent.h)cnt[f.intent.h.id]=(cnt[f.intent.h.id]||0)+1;});
  return alive().filter(q=>q!==h).sort((a,b)=>(cnt[b.id]||0)-(cnt[a.id]||0))[0]||mainHero()||h;}
K.jellyfish={
  init(h){ks(h).re=0;},
  desc:{b:'ยันต์ลอย เป้า 100%',s1:'ยันต์หนวดให้เพื่อน 1 ตัว 2 รอบ: ศัตรูตีเพื่อนคนนั้น หนวดฟาดสวน 60% ติดชา +1 และแท็งก์ได้ความแค้น +5',u:'ทะเลแมงกะพรุน: เพื่อนทุกตัวได้หนวด 2 รอบ · ต่อยศัตรูทุกตัว 140% ติดชา 2 ชั้น',t:'ด่านละครั้ง จะล้ม: หดเป็นโพลิปแล้วโตกลับ ฟื้นด้วย HP 40%'},
  async b(h,T){await cine(h,'basic',T,()=>hit(T,1,10,h.c2));},
  async s1(h,T){const q=talTarget(h);await cine(h,'skill',T,()=>{if(q){hmark(q,'tal',{g:'ZIG',c:'#8fc4ff',left:2});say(q,'🪼 ยันต์หนวด','#8fc4ff');}});},
  async u(h,T){await cine(h,'ult',T,()=>{alive().forEach(q=>hmark(q,'tal',{g:'ZIG',c:'#8fc4ff',left:2}));sweep(1.4,20,h.c2);all().forEach(i=>numbOn(i,2));});},
  on:{struck(h,e){if(!e.h||!(e.h.mk&&e.h.mk.tal)||!live(e.i))return;const i=e.i,q=e.h;later(()=>proc(h,i,async()=>{if(!live(i))return;hfx(q,i,'hstrike','#8fc4ff');await wait(220);if(live(i)){hit(i,.6,6,'#8fc4ff');numbOn(i,1);}grudgeToTank(5);}));},
    dying(h,e){const S=ks(h);if(e.h!==h||S.re)return;S.re=1;e.revive=.4;say(h,'🪼 REJUVENATE','#8fc4ff');later(()=>tal(h,pickT(),()=>{}));}},
  ai(h,o){if(o.pts>=ulCost(h)&&all().length>=2)return 'u';if(h.en>=skCost(h,'s1')&&!alive().some(q=>q.mk&&q.mk.tal))return 's1';return 'b';}};

return K;};
