/* =====================================================================
   TOTEM LEGEND — biome 03 'ป่าดึกดำบรรพ์ Elderroot' in the iso 2.5D kit (owner 2026-11-29 'ทำ' = build every map of the biome like
   biome 01). Replaces the configs of the seven slot maps of biome 03 (WORLD V1: 3A jpnF3 · 3B jpnF5 · 3C jpnH1 · 3D jpnF2 · 3E jpnE2 ·
   3F jpnD1a · 3X jpnD1b) with maps built from the generated Elderroot kit (tools/iso_art.py sheets A3–A12, AD1–AD2, AT1–AT5, AD0 →
   maps/iso-cat.js, prefix an). Loaded right after maps/iso-meadow.js, so maps/world.js still renames them, rewrites their exits and
   gives them their levels; VK_MONS unchanged. Same pattern as maps/iso-meadow.js (base / VG / ledges / river / bridges); ledges use
   the Elderroot faces (pre 'anLedge'). ?elder=0 = the old Japan configs.
   ===================================================================== */
(function(){
const Q=new URLSearchParams(location.search);if(Q.get('elder')==='0')return;
const M=window.VK_MAPS;if(!M)return;
const NOAO=Q.get('isoao')==='0';
const TREES=['anTreeL','anMossTree','anTreeClump','anBronzeTree','anTreeL','anMossTree','anTreeClump'];
const BORDER=['anTreeL','anTreeClump','anMossTree','anTreeL','anBronzeTree','anTreeClump'];
const R2=v=>[Math.round(v[0]),Math.round(v[1])];
const ring=(n,cx,cy,rx,ry,k,a0)=>{const o=[];for(let i=0;i<k;i++){const a=(a0||0)+i/k*6.2832;o.push({n,x:Math.round(cx+Math.cos(a)*rx),y:Math.round(cy+Math.sin(a)*ry)});}return o;};
/* a long bridge across the river at point c, square to the river's direction t (map px) in GROUND space; hl = half length */
const bridge=(c,t,hl,w)=>{const g=[t[0],t[1]/.62],l=Math.hypot(g[0],g[1]),u=[g[1]/l,-g[0]/l];
  return {a:R2([c[0]-u[0]*hl,c[1]-u[1]*hl*.62]),b:R2([c[0]+u[0]*hl,c[1]+u[1]*hl*.62]),w:w||104,T:9};};
const along=(P,t,off)=>{off=off||0;for(let i=1;i<P.length;i++){const dx=P[i][0]-P[i-1][0],dy=P[i][1]-P[i-1][1],l=Math.hypot(dx,dy);
  if(t<=l||i===P.length-1){const f=Math.min(t/l,1);return [Math.round(P[i-1][0]+dx*f-dy/l*off),Math.round(P[i-1][1]+dy*f+dx/l*off)];}t-=l;}};
const at=(n,P)=>({n,x:P[0],y:P[1]});
/* a row of pieces along a line (low broken walls, lanterns down a road …) */
const row=(n,P0,P1,k)=>{const o=[];for(let i=0;i<k;i++){const f=k>1?i/(k-1):0;o.push({n:Array.isArray(n)?n[i%n.length]:n,x:Math.round(P0[0]+(P1[0]-P0[0])*f),y:Math.round(P0[1]+(P1[1]-P0[1])*f)});}return o;};
const base=o=>Object.assign({theme:'capital',mood:'jungle',ground:'anMoss',W:7200,H:5400,_scaled:1,_pretty:1,colorMatch:0,baseAO:0,pool:0,lit:1,noDetails:1,
  camZoom:.8,camZoomMob:.75,isoAO:NOAO?null:{a:.55,line:.6,col:'24,40,36',tree:.28},sun:NOAO?null:{a:.78},
  trailKind:'trample',pathTex:'anRoots',dirtTex:'anRoots',lakeTex:'anWater',streamTex:'anWater',trailW:90,noPrints:1,
  texScale:{anMoss:.3,anRoots:.3,anRoad:.26,anWater:.34,anGold:.3,anDFloor:.3},
  border:{set:BORDER,band:320},groves:{set:TREES,thr:.69,dens:.85},openTrees:.05,
  open:[],clearClean:1,decorOpen:0,
  edge:['anFern','anMossShrub','anGoldBush','anSeedGrass','anFern','anRootKnot'],edgeN:.06,
  under:['anFern','anMossShrub','anSeedGrass','anFern'],
  _decor:['anFern','anMossShrub','anSeedGrass','anStarFlower','anBellGlow'],
  meadow:['anStarFlower','anSeedGrass','anFern','anBellGlow','anStarFlower','anGoldBush'],meadowPatch:'anGold',
  treeLitter:{set:['anFern','anMossShrub'],p:.06,v:[.7,.95]},decals:[],grass:[],
  lakeSet:['anLilies','anLilies'],lakeBanks:{bankW:16,face:12},
  lakeBank:{set:['anReeds','anFern','anReeds','anMossShrub','anFern','anReeds'],sp:120,skip:.3,off:[8,26]},
  lakeEdge:{set:['anReeds'],sp:220,skip:.4,off:[-30,-12],gap:50}},o);
const VG=[
  {main:['anGiant'],set:['anFern','anMossShrub','anRootKnot','anSeedGrass'],k:[3,5],r:150,open:.12},
  {main:['anBronzeTree'],set:['anGoldBush','anFern','anSeedGrass'],k:[2,4],r:110,open:.1},
  {main:['anRootKnot'],set:['anFern','anMossShrub','anStarFlower'],k:[2,3],r:90,open:.06},
  {main:['anCairn'],set:['anFern','anSeedGrass','anStarFlower'],k:[2,3],r:80,open:.05},
  {main:['anFallenGiant'],set:['anFern','anMossShrub','anSeedGrass'],k:[2,4],r:110,forest:[.02,.16]},
  {main:['anGoldBush'],set:['anFern','anMossShrub','anSeedGrass'],k:[2,4],r:80,forest:[.02,.16]}];
const FOOT=['anFern','anMossShrub','anSeedGrass','anFern','anRootKnot'],TOP=['anFern','anSeedGrass','anMossShrub','anStarFlower'];
const LDG=o=>Object.assign({pre:'anLedge',foot:{set:FOOT,sp:110,skip:.3,off:[10,28]},top:{set:TOP,sp:130,skip:.45,off:[16,38]}},o);
const EX={N:{id:'gN',x:3600,y:180},S:{id:'gS',x:3600,y:5220},W:{id:'gW',x:180,y:2700},E:{id:'gE',x:7020,y:2700}};
const ex=(sides,mv)=>sides.map(s=>Object.assign({to:'capT',at:'toS',label:''},EX[s],(mv||{})[s]||{}));

/* ---------- 3A Giant Tree Forest (Lv 21–22): colossal trees stand apart in mossy ground, a hollow giant, a fallen giant across the
   way, a glowing pool, the trail passes under a root arch ---------- */
const A_POOL={x:4700,y:3900,rx:420,ry:250};
M.jpnF3=base({name:'ป่าต้นไม้ยักษ์ Giant Tree Forest',lv:'21–22',seed:9610,
  patches:[{tex:'anGold',scale:640,thr:.58,a:.9},{tex:'anRoots',scale:520,thr:.5,a:.85},
    {tex:'anRoots',scale:200,thr:.28,soft:.08,a:.85,near:[[2300,1900,260,130],[3600,2700,260,130]]}],
  woods:[{p:[0,0,2700,0,2500,600,1600,850,700,800,0,900],m:180},{p:[5200,0,7200,0,7200,1500,6400,1700,5700,1300],m:180},
         {p:[0,4300,1300,4200,2200,4600,2500,5400,0,5400],m:170}],
  lakes:[A_POOL],
  vign:{n:46,sp:520,strict:1,sets:[...VG,
    {main:['anGiant'],set:['anFern','anRootKnot','anMossShrub'],k:[2,4],r:160,open:.14},
    {main:['anReeds'],set:['anReeds','anFern'],k:[2,3],r:80,zone:[[A_POOL.x,A_POOL.y,A_POOL.rx+160,A_POOL.ry+120]]}]},
  trails:[[[180,2700],[900,2780],[1700,2620],[2600,2760],[3600,2700]],
          [[3600,2700],[4400,2600],[5300,2760],[6200,2640],[7020,2700]],
          [[3600,2700],[3480,3500],[3700,4300],[3600,5220]],
          [[2600,2760],[2350,2200],[2300,1950]]],
  land:[
    {n:'anRootArch',x:1700,y:2640},{n:'anHollowXL',x:2300,y:1800},{n:'anGiant',x:2700,y:1700},{n:'anGiant',x:1950,y:1650},
    {n:'anFallenGiant',x:5250,y:2400},{n:'anRootKnot',x:5500,y:2500},{n:'anGiant',x:4300,y:2150},{n:'anGiant',x:3000,y:3300},
    {n:'anGiant',x:5900,y:3300},{n:'anBronzeTree',x:5200,y:3500},{n:'anBronzeTree',x:4200,y:3550},
    {n:'anLilies',x:4600,y:3850},{n:'anReeds',x:4320,y:3820},{n:'anCairn',x:3800,y:2600},{n:'anLantern',x:3450,y:2580},
    {n:'anGlowShroom',x:2050,y:3500},{n:'anGlowShroom',x:6200,y:2100}],
  clearings:[[3600,2700,230],[2300,1900,220],[1700,2690,200],[760,2700,240]],
  warps:ex(['E','S','W'])});

/* ---------- 3B Root Path (Lv 23–24): the old flagstone road of the forest people runs between root carpets and a long mossy terrace;
   lanterns and cairns mark the way, stone stairs climb to the terrace where the root knots grow ---------- */
const B_ROAD=[[180,2700],[1100,2620],[2100,2760],[3000,2600],[3700,2700],[4700,2560],[5700,2720],[7020,2700]];
M.jpnF5=base({name:'ทางเดินรากไม้ Root Path',lv:'23–24',seed:9620,
  patches:[{tex:'anRoots',scale:560,thr:.45,a:.9},{tex:'anGold',scale:700,thr:.66,a:.85},
    {tex:'anRoad',scale:150,thr:-9,soft:.07,a:.95,near:B_ROAD.map(p=>[p[0],p[1],170,85])}],
  ledges:[LDG({x:3700,y:1500,h:90,s:['B0','B','C','A','Ramp','B','C','A','In','B','A1'],at:4,clear:200,woods:{d:70,back:900,m:120}})],
  woods:[{p:[0,0,1800,0,1600,700,600,900,0,900],m:180},{p:[0,4200,1700,4100,2600,4500,3000,5400,0,5400],m:170},
         {p:[5300,4000,7200,3800,7200,5400,4600,5400],m:170}],
  vign:{n:48,sp:500,strict:1,sets:[...VG,
    {main:['anRootKnot'],set:['anRootKnot','anFern','anMossShrub'],k:[2,4],r:100,patch:'anRoots'},
    {main:['anGoldBush'],set:['anFern','anStarFlower','anSeedGrass'],k:[3,5],r:90,patch:'anGold'}]},
  trails:[B_ROAD,[[3700,2700],[3700,2100],[3700,1560],[3700,1400]],[[3700,2700],[3600,3500],[3750,4400],[3600,5220]]],
  land:[
    ...row('anLantern',[1000,2560],[6000,2560],7),...row('anCairn',[1400,2860],[6400,2860],5),
    {n:'anRootArch',x:2100,y:2730},{n:'anRootArch',x:5700,y:2700},
    {n:'anRootKnot',x:3300,y:1180},{n:'anRootKnot',x:4300,y:1150},{n:'anGiant',x:3800,y:1100},{n:'anStatue',x:3700,y:1260},
    {n:'anFallenGiant',x:2500,y:3600},{n:'anCart',x:4700,y:2830},{n:'anShards',x:5000,y:3350},{n:'anRootCarpet',x:5200,y:3700},
    {n:'anBellGiant',x:1600,y:3500},{n:'anBellBed',x:1800,y:3700}],
  clearings:[[3700,1250,280],[3700,2700,220],[760,2700,230]],
  warps:ex(['E','S','W'])});

/* ---------- 3C Glowing Forest (Lv 25–26): a misty forest that lights itself — glowing trees and mushrooms, bellflower beds, a deep
   teal stream out of a mossy falls with a long plank bridge beside the broken piers of an old stone bridge ---------- */
const CR=[[3400,478],[3300,900],[3050,1300],[2950,1800],[3150,2300],[3500,2750],[3550,3200],[3300,3700],[3000,4200],[2900,4700],[2950,5650]];
const C_BR=bridge([3500,2750],[350,450],235),C_BR2=bridge([3000,4200],[-300,500],225);
M.jpnH1=base({name:'ป่าเรืองแสง Glowing Forest',lv:'25–26',seed:9630,mood:'cloud',
  river:{p:CR,w:220,wv:.22,bankW:20,face:14,head:[.2,620]},
  bridges:[C_BR,C_BR2],
  patches:[{tex:'anRoots',scale:600,thr:.5,a:.88},{tex:'anGold',scale:700,thr:.68,a:.8}],
  ledges:[LDG({x:3400,y:470,h:100,s:['B0','B','C','A','Falls','B','C','A','A1'],at:4,clear:300,woods:{d:70,back:640,m:120}})],
  groves:{set:['anGlowTree','anMossTree','anTreeL','anGlowTree','anTreeClump','anBellGiant'],thr:.7,dens:.85},
  woods:[{p:[5200,0,7200,0,7200,1500,6400,1300,5800,800],m:170},{p:[0,0,1500,0,1300,700,0,850],m:170},
         {p:[5600,4100,7200,3900,7200,5400,5000,5400],m:170}],
  meadow:['anBellGlow','anStarFlower','anFern','anBellGlow','anSeedGrass'],
  vign:{n:50,sp:500,strict:1,sets:[...VG,
    {main:['anGlowShroom'],set:['anBellGlow','anFern','anStarFlower'],k:[2,4],r:110,open:.1},
    {main:['anGlowTree'],set:['anBellGlow','anFern','anMossShrub'],k:[2,4],r:120,open:.12},
    {main:['anBellGiant'],set:['anBellGlow','anStarFlower'],k:[2,3],r:100,forest:[.02,.16]},
    {main:['anReeds'],set:['anReeds','anFern'],k:[3,5],r:90,zone:CR.slice(1,-1).map(p=>[p[0],p[1],330,230])}]},
  trails:[[[180,2700],[1100,2780],[2200,2620],[2900,2700],C_BR.a],[C_BR.b,[4300,2800],[5200,2640],[6200,2760],[7020,2700]],
          [[4900,180],[4700,800],[4300,1500],[4000,2300],[4300,2800]],
          [[2200,2620],[2100,3400],[2400,4000],C_BR2.a],[C_BR2.b,[3500,4600],[3600,5220]]],
  land:[
    ...[[700,1],[1500,-1],[2000,1],[3200,-1],[3700,1],[4900,-1]].map(([t,sd])=>at('anReeds',along(CR,t,sd*135))),
    ...[1100,3300,4800].map((t,i)=>at('anRiverRocks',along(CR,t,i%2?30:-30))),
    at('anBridgeRuin',along(CR,1950,-40)),at('anBridgeRuin',along(CR,1950,60)),
    {n:'brSign',x:C_BR.a[0]-70,y:C_BR.a[1]-40},{n:'brPostB',x:C_BR2.b[0]+60,y:C_BR2.b[1]-30},
    {n:'anGlowPool',x:5200,y:3500},{n:'anBellBed',x:1500,y:3600},{n:'anGlowShroom',x:1350,y:3400},{n:'anGlowShroom',x:5500,y:3300},
    {n:'anGlowTree',x:1900,y:1700},{n:'anGlowTree',x:5100,y:1900},{n:'anAltar',x:5200,y:3250},{n:'anLantern',x:4950,y:3350}],
  clearings:[[5200,3450,280],[4900,320,180],[760,2700,230]],
  start:[760,2720],
  warps:ex(['N','E','S','W'],{N:{x:4900}})});

/* ---------- 3D Ruined Village (Lv 27–28): the forest people's village, abandoned to moss — cottages, a stilt hut over a pond, the
   watch tower, the well on the little plaza, old fields with broken low walls ---------- */
const D_POND={x:5300,y:1500,rx:480,ry:280},PLZ=[3500,2600];
M.jpnF2=base({name:'ซากหมู่บ้าน Ruined Village',lv:'27–28',seed:9640,
  groves:{set:TREES,thr:.72,dens:.78},
  patches:[{tex:'anGold',scale:700,thr:.6,a:.85},
    {tex:'anRoad',scale:150,thr:-9,soft:.07,a:.95,near:[[PLZ[0],PLZ[1],420,210],[2800,2700,170,85],[4300,2700,170,85]]},
    {tex:'anRoots',scale:200,thr:.3,soft:.1,a:.85,near:[[2600,2100,200,100],[4500,2150,200,100],[3500,3500,200,100]]}],
  woods:[{p:[0,0,2400,0,2200,650,1100,850,0,800],m:180},{p:[0,4200,1500,4100,2300,4600,2600,5400,0,5400],m:170},
         {p:[5800,4300,7200,4000,7200,5400,5200,5400],m:170}],
  lakes:[D_POND],
  vign:{n:42,sp:520,strict:1,sets:[...VG,
    {main:['anWallA'],set:['anFern','anSeedGrass','anMossShrub'],k:[2,3],r:90,open:.06},
    {main:['anReeds'],set:['anReeds','anFern'],k:[2,4],r:80,zone:[[D_POND.x,D_POND.y,D_POND.rx+160,D_POND.ry+120]]}]},
  trails:[[[7020,2700],[6200,2620],[5200,2780],[4300,2650],PLZ],[PLZ,[3600,3400],[3450,4300],[3600,5220]],
          [PLZ,[2700,2700],[1800,2600],[1200,2700]],[[4300,2650],[4800,2100],[5000,1850]]],
  land:[
    {n:'anWell',x:PLZ[0],y:PLZ[1]},{n:'anPlaza',x:PLZ[0],y:PLZ[1]+30},
    {n:'anCottage',x:2650,y:2150},{n:'anCottageB',x:4450,y:2180},{n:'anCottage',x:3050,y:3350},{n:'anCottageB',x:4000,y:3400},
    {n:'anTower',x:2100,y:2350},{n:'anStiltHut',x:5050,y:1700},{n:'anAltar',x:3500,y:1900},{n:'anCart',x:3850,y:2780},
    {n:'anLantern',x:3250,y:2450},{n:'anLantern',x:3750,y:2450},
    {n:'anOldField',x:1400,y:3500},{n:'anOldField',x:5600,y:3300},{n:'anOldField',x:1700,y:3750},
    ...row(['anWallA','anWallB'],[1050,3250],[1950,3350],5),...row(['anWallB','anWallA'],[5200,3050],[6050,3050],5),
    {n:'anCairn',x:1200,y:2620},{n:'anShards',x:4700,y:3000},{n:'anFallenGiant',x:1500,y:2100}],
  clearings:[[PLZ[0],PLZ[1],460],[2650,2240,220],[4450,2270,220],[3050,3440,220],[4000,3490,220],[2100,2420,170],[3500,1960,160]],
  warps:ex(['E','S'])});

/* ---------- 3E Temple Ruins (Lv 29–30): a raised temple terrace of fitted mossy stone with ancient stairs, the temple front, a
   colonnade and the toppled owl head on top; the bear-head spout pours a teal stream down past a long plank bridge; the west exit is the
   root-maze doorway in the terrace wall that leads into the Grove Temple ---------- */
const ER=[[4600,1478],[4500,1900],[4700,2400],[5000,2800],[5100,3300],[4900,3800],[4950,4400],[5050,5650]];
const E_BR=bridge([5000,2800],[300,400],230);
M.jpnE2=base({name:'ซากวิหาร Temple Ruins',lv:'29–30',seed:9650,
  river:{p:ER,w:210,wv:.2,bankW:20,face:14,head:[.25,520]},
  bridges:[E_BR],
  patches:[{tex:'anRoots',scale:600,thr:.55,a:.85},{tex:'anGold',scale:700,thr:.66,a:.85},
    {tex:'anRoad',scale:150,thr:-9,soft:.07,a:.95,near:[[3300,1250,520,240],[3300,2000,170,85],[3200,2700,190,90],[2200,2700,170,85],[4200,2700,170,85]]}],
  ledges:[
    /* the temple terrace: stairs in front, the bear-head spout on its east wall */
    LDG({x:3300,y:1470,h:110,s:['B0','B','C','A','Ramp','B','C','A','Falls','B','A1'],at:4,clear:240,woods:{d:70,back:1100,m:120}}),
    /* the west exit: the root-maze doorway in an old wall */
    LDG({x:700,y:2710,h:120,s:['B0','B','Cave','B1'],at:2,clear:220,woods:{d:60,back:480,m:120}})],
  woods:[{p:[0,0,1500,0,1300,600,0,800],m:170},{p:[0,1700,650,1760,860,2120,860,2340,0,2380],m:120},
         {p:[0,2950,720,2980,920,3360,660,3700,0,3760],m:120},{p:[0,4300,1600,4200,2400,4700,2600,5400,0,5400],m:170}],
  vign:{n:44,sp:520,strict:1,sets:[...VG,
    {main:['anPillar'],set:['anShards','anFern','anMossShrub'],k:[2,3],r:110,open:.08},
    {main:['anWallB'],set:['anFern','anSeedGrass'],k:[2,3],r:90,open:.06},
    {main:['anReeds'],set:['anReeds','anFern'],k:[3,5],r:90,zone:ER.slice(1,-1).map(p=>[p[0],p[1],320,220])}]},
  trails:[[[700,2745],[1300,2800],[2200,2650],[3200,2700]],[[3200,2700],[3300,2100],[3300,1530],[3300,1350]],
          [[3200,2700],[4200,2720],[E_BR.a[0]-60,E_BR.a[1]],E_BR.a],[E_BR.b,[5800,2800],[6500,2660],[7020,2700]],
          [[3600,180],[2700,700],[2300,1500],[2200,2650]],[[3200,2700],[3100,3600],[3400,4400],[3600,5220]]],
  land:[
    {n:'anTemple',x:3300,y:1080},{n:'anColonnade',x:2750,y:1220},{n:'anColonnade',x:3850,y:1200},{n:'anHead',x:2500,y:1050},
    {n:'anStatue',x:3050,y:1350},{n:'anStatue',x:3550,y:1350},{n:'anPillar',x:4100,y:1000},
    {n:'anArch',x:3250,y:2720},{n:'anRootArch',x:2200,y:2680},
    ...row('anPillar',[2600,3200],[2600,4000],3),...row('anPillar',[3800,3200],[3800,4000],3),
    {n:'anShards',x:2800,y:3700},{n:'anHead',x:4300,y:3900},{n:'anFallsBig',x:6500,y:900},
    ...[[500,1],[1000,-1],[2000,1],[2700,-1],[3400,1]].map(([t,sd])=>at('anReeds',along(ER,t,sd*130))),
    at('anRiverRocks',along(ER,900,28)),at('anRiverRocks',along(ER,2400,-28)),
    at('anBridgeRuin',along(ER,2150,-40)),at('anBridgeRuin',along(ER,2150,60)),
    {n:'brSign',x:E_BR.a[0]-70,y:E_BR.a[1]-40},{n:'anGlowPool',x:5700,y:4200},{n:'anOutcrop',x:6200,y:3700}],
  clearings:[[3300,1250,420],[3250,2760,200],[700,2775,190],[2200,2720,180],[5350,2760,240],[4550,2820,200]],
  warps:ex(['N','E','S','W'],{W:{x:700,y:2728}})});

/* ---------- 3F Root Labyrinth (Lv 28–30): a maze of root walls under the forest — glowing seed pods, thorn knots, hanging roots,
   lanterns at every stair; stairs up to the Giant Tree Forest (north) and the Glowing Forest (west) (world.js: 3F has no stairs to 3X) ---------- */
const DUN=o=>base(Object.assign({mood:'cave',ground:'anDFloor',W:5000,H:3700,monDens:22,
  border:{set:['anDWallW','anDWallN','anDWallW','anDPillar','anDWallGlow'],band:300},
  groves:{set:['anDWallW','anDWallN','anDPillar','anDWallGlow','anDWallW','anDHanging','anDCornerIn','anDCornerOut','anDThorns'],thr:.63,dens:.9},openTrees:0,
  edge:['anDPod','anDShrooms','anDThorns','anDLow','anDShrooms','anDPod'],edgeN:.06,
  under:['anDShrooms','anDPod','anFern'],_decor:[],meadow:[],meadowPatch:null,treeLitter:null,lakes:[],lakeSet:null,lakeBank:null,lakeEdge:null,
  isoAO:NOAO?null:{a:.6,line:.6,col:'20,28,24',tree:.25},sun:NOAO?null:{a:.6},flies:0},o));
M.jpnD1a=DUN({name:'เขาวงกตรากไม้ Root Labyrinth',lv:'28–30',seed:9660,
  vign:{n:30,sp:460,strict:1,sets:[
    {main:['anDPod'],set:['anDPod','anDShrooms','anFern'],k:[2,4],r:90,open:.04},
    {main:['anDShrooms'],set:['anDShrooms','anDPod'],k:[2,4],r:90,open:.04},
    {main:['anDThorns'],set:['anDLow','anDShrooms'],k:[2,3],r:100,open:.06},
    {main:['anDPool'],set:['anDPod','anDShrooms'],k:[2,3],r:110,open:.08}]},
  trails:[],
  land:[
    {n:'anDStairs',x:2500,y:330},{n:'anDStairs',x:330,y:1750},{n:'anDTotem',x:4200,y:3060},
    {n:'anDLantern',x:2360,y:420},{n:'anDLantern',x:2640,y:420},{n:'anDLantern',x:470,y:1650},{n:'anDLantern',x:470,y:1880},
    {n:'anDLantern',x:4040,y:3150},{n:'anDLantern',x:4360,y:3150},
    {n:'anDTotem',x:2500,y:1650},{n:'anDArch',x:2500,y:2300},{n:'anDPool',x:2200,y:1850},{n:'anDPod',x:2820,y:1800},
    {n:'anDPool',x:1400,y:1200},{n:'anDPod',x:1600,y:1130},{n:'anDShrooms',x:1250,y:1320},
    {n:'anDPool',x:3800,y:1300},{n:'anDHanging',x:3500,y:2400},{n:'anDThorns',x:1500,y:2700}],
  clearings:[[2500,480,260],[480,1760,260],[4200,3200,260],[2500,1760,420],[2500,2400,260]],
  start:[2500,1950],
  warps:[{id:'gN',x:2500,y:470,to:'jpnF3',at:'gS',label:''},{id:'gW',x:470,y:1760,to:'jpnH1',at:'gE',label:''}]});

/* ---------- 3X Grove Temple (boss room, Lv 30): the forest people's last shrine under the roots — the root altar at the head with the
   two totems, glowing walls and lanterns down the aisle; the way in is the root gate on the east side, from the Temple Ruins ---------- */
M.jpnD1b=DUN({name:'วิหารพฤกษา Grove Temple',lv:'30',seed:9670,W:3600,H:2700,monDens:14,
  groves:{set:['anDWallW','anDWallN','anDPillar','anDWallGlow'],thr:.8,dens:.9},
  vign:{n:10,sp:420,strict:1,sets:[
    {main:['anDPod'],set:['anDPod','anDShrooms'],k:[2,3],r:80,open:.04},
    {main:['anDShrooms'],set:['anDShrooms','anDPod'],k:[2,3],r:80,open:.04}]},
  trails:[],
  land:[
    {n:'anDAltar',x:1800,y:760},{n:'anDTotem',x:1380,y:930},{n:'anDTotem',x:2220,y:930},
    {n:'anDWallGlow',x:1500,y:540},{n:'anDWallGlow',x:2100,y:540},
    ...row('anDPillar',[1240,1320],[1240,2080],3),...row('anDPillar',[2360,1320],[2360,2080],3),
    {n:'anDLantern',x:1560,y:860},{n:'anDLantern',x:2040,y:860},
    ...row('anDLantern',[1100,1500],[1100,1880],2),...row('anDLantern',[2500,1500],[2500,1880],2),
    {n:'anDGate',x:3255,y:1330},{n:'anDPool',x:1800,y:2350},{n:'anDHanging',x:620,y:1200},{n:'anDHanging',x:3000,y:1700},
    {n:'anDPool',x:640,y:2100},{n:'anDThorns',x:2950,y:1250}],
  clearings:[[1800,1500,520],[1800,900,320],[3150,1350,260]],
  start:[2900,1350],
  warps:[{id:'gE',x:3260,y:1350,to:'jpnE2',at:'gW',label:''}]});
})();
