/* =====================================================================
   TOTEM LEGEND — biome 01 'ทุ่งหญ้าแสงอรุณ Sunny Meadows' in the iso 2.5D kit (owner 2026-11-29 18:28
   'ทำแมพสวยๆให้เป็นธรรมชาติ ทำทุกแมพที่เป็นไบโอมนี้เลย'). Replaces the configs of the seven slot maps of biome 01
   (WORLD V1: 1A cE · 1B cW · 1C cSW · 1D cNE · 1E cS · 1F cata1 · 1X cata2) with maps built from the generated meadow kit
   (tools/iso_art.py sheets G3–G10, GD0–GD2, GT1–GT5, BR1–BR2 → maps/iso-cat.js). Loaded right after maps/iso-maps.js, so
   maps/world.js still renames them, rewrites their exits and gives them their levels (the warps below only fix WHERE each
   side's exit stands: world.js keeps a warp that already sits on the right side). The monster lists (VK_MONS) are unchanged.
   New engine parts used here (maps/fieldmap.js): cfg.river (a sunken river with banks) and cfg.bridges (long plank bridges
   with a deck you walk on, piles, posts and a shadow on the water). ?meadow=0 = the old capital-plains configs.
   ===================================================================== */
(function(){
const Q=new URLSearchParams(location.search);if(Q.get('meadow')==='0')return;
const M=window.VK_MAPS;if(!M)return;
const NOAO=Q.get('isoao')==='0';
const TREES=['glOakL','glTreeM','glTreeClump','glTreeM','glOakL','glTreeS','glPoplar'];
const BORDER=['glOakL','glTreeM','glTreeClump','glOakL','glTreeM','glTreeS'];
const R2=v=>[Math.round(v[0]),Math.round(v[1])];
const ring=(n,cx,cy,rx,ry,k,a0)=>{const o=[];for(let i=0;i<k;i++){const a=(a0||0)+i/k*6.2832;o.push({n,x:Math.round(cx+Math.cos(a)*rx),y:Math.round(cy+Math.sin(a)*ry)});}return o;};
/* fences: glFenceA runs up to the right (post feet left (-38.6,17.9) right (42.7,-9.2)), glFenceB down to the right (left (-39.1,-10.7)
   right (37,20.7)); a field is a parallelogram P0 → nA pieces up-right → nB pieces down-right, `gap` = indexes of pieces left out
   (gates, or broken fence on the abandoned farm). Returns the pieces and the four corners. */
const FA=[81.3,-27.1],FB=[76.1,31.4],OA=[38.6,-17.9],OB=[39.1,10.7];
const field=(P0,nA,nB,gap)=>{const o=[],P1=[P0[0]+FA[0]*nA,P0[1]+FA[1]*nA],P3=[P0[0]+FB[0]*nB,P0[1]+FB[1]*nB];let k=0;const skip=()=>gap&&gap.includes(k++);
  for(let j=0;j<nA;j++){if(!skip())o.push({n:'glFenceA',x:Math.round(P0[0]+FA[0]*j+OA[0]),y:Math.round(P0[1]+FA[1]*j+OA[1])});}
  for(let j=0;j<nB;j++){if(!skip())o.push({n:'glFenceB',x:Math.round(P1[0]+FB[0]*j+OB[0]),y:Math.round(P1[1]+FB[1]*j+OB[1])});}
  for(let j=0;j<nA;j++){if(!skip())o.push({n:'glFenceA',x:Math.round(P3[0]+FA[0]*j+OA[0]),y:Math.round(P3[1]+FA[1]*j+OA[1])});}
  for(let j=0;j<nB;j++){if(!skip())o.push({n:'glFenceB',x:Math.round(P0[0]+FB[0]*j+OB[0]),y:Math.round(P0[1]+FB[1]*j+OB[1])});}
  return o;};
const fcent=(P0,nA,nB)=>[P0[0]+(FA[0]*nA+FB[0]*nB)/2,P0[1]+(FA[1]*nA+FB[1]*nB)/2];
/* a continuous rock wall (cliffs of the meadow kit): pieces overlap by 16 % of their widths */
const WALLW={glCliffW:312.1,glCliffN:166.3,glMound:250,glFalls:226.6,glCave:254,glDWallW:275.7,glDWallN:138.4,glDPillar:131,glDTempleWall:189.6};
const wall=(x0,names,ys)=>{const o=[];let x=x0;names.forEach((n,i)=>{if(i)x+=(WALLW[names[i-1]]+WALLW[n])/2*.84;o.push({n,x:Math.round(x),y:ys[i%ys.length]});});return o;};
const wallAt=(names,i,x)=>{let s=0;for(let k=1;k<=i;k++)s+=(WALLW[names[k-1]]+WALLW[names[k]])/2*.84;return x-s;};   /* start x so piece i stands at x */
/* a long bridge across the river at point c, square to the river's direction t (map px) in GROUND space; hl = half length (ground units) */
const bridge=(c,t,hl,w)=>{const g=[t[0],t[1]/.62],l=Math.hypot(g[0],g[1]),u=[g[1]/l,-g[0]/l];
  return {a:R2([c[0]-u[0]*hl,c[1]-u[1]*hl*.62]),b:R2([c[0]+u[0]*hl,c[1]+u[1]*hl*.62]),w:w||104,T:9};};
/* a point along a polyline (the river's centre line): t = distance along it, off = sideways in map px (+ = right of the flow) */
const along=(P,t,off)=>{off=off||0;for(let i=1;i<P.length;i++){const dx=P[i][0]-P[i-1][0],dy=P[i][1]-P[i-1][1],l=Math.hypot(dx,dy);
  if(t<=l||i===P.length-1){const f=Math.min(t/l,1);return [Math.round(P[i-1][0]+dx*f-dy/l*off),Math.round(P[i-1][1]+dy*f+dx/l*off)];}t-=l;}};
const at=(n,P)=>({n,x:P[0],y:P[1]});
/* everything every map of the biome shares: the same grounding, light, kit textures and placement rules as isoField */
const base=o=>Object.assign({theme:'capital',mood:'sun',ground:'glGrass',W:7200,H:5400,_scaled:1,_pretty:1,colorMatch:0,baseAO:0,pool:0,lit:1,noDetails:1,
  camZoom:.8,camZoomMob:.75,isoAO:NOAO?null:{a:.5,line:.6,col:'30,48,52',tree:.25},sun:NOAO?null:{a:.82},
  trailKind:'trample',pathTex:'glPath',dirtTex:'glPath',lakeTex:'glWater',streamTex:'glWater',trailW:84,noPrints:1,
  texScale:{glGrass:.3,glMeadow:.32,glPath:.24,glWater:.34,glFarm:.3,glDFloor:.3},
  border:{set:BORDER,band:300},groves:{set:TREES,thr:.71,dens:.8},openTrees:.04,
  open:[],clearClean:1,decorOpen:0,
  edge:['glBush','glBushFlower','glGrassTall','glTreeS','glBush','glMushroom'],edgeN:.05,
  under:['glBush','glGrassTall','glBushFlower','glMushroom'],
  _decor:['glBush','glBushFlower','glGrassTall','glDaisy','glWildflower'],
  meadow:['glDaisy','glWildflower','glGrassTall','glDaisy','glWildflower','glBushFlower'],meadowPatch:'glMeadow',
  treeLitter:{set:['glMushroom'],p:.07,v:[.7,.95]},decals:[],grass:[],
  lakeSet:['glLily','glLily','glLily'],lakeBanks:{bankW:16,face:12},
  lakeBank:{set:['glReeds','glGrassTall','glReeds','glRocks','glBush','glReeds','glBushFlower','glWillow'],sp:120,skip:.3,off:[8,26]},
  lakeEdge:{set:['glCattails'],sp:210,skip:.35,off:[-30,-12],gap:50}},o);
/* composed groups that fit every meadow map (open ground, forest edges); maps add their own */
const VG=[
  {main:['glOakL','glTreeM'],set:['glBush','glBushFlower','glGrassTall','glTreeS'],k:[2,4],r:100,open:.12},
  {main:['glBlossom'],set:['glBushFlower','glDaisy','glWildflower','glGrassTall'],k:[3,5],r:95,open:.1},
  {main:['glBoulder'],set:['glRocks','glGrassTall','glBush','glDaisy'],k:[2,3],r:90,open:.06},
  {main:['glPoplar'],set:['glPoplar','glBush','glGrassTall'],k:[2,3],r:110,open:.1},
  {main:['glLog'],set:['glStump','glMushroom','glBush','glGrassTall'],k:[2,4],r:90,forest:[.02,.16]},
  {main:['glStump'],set:['glMushroom','glMushroom','glGrassTall'],k:[2,3],r:70,forest:[.02,.16]},
  {main:['glBushFlower'],set:['glBush','glTreeS','glGrassTall','glDaisy'],k:[2,4],r:80,forest:[.02,.16]}];
/* what grows along a raised edge (cfg.ledges foot / top dress): stones and tufts at its foot, low plants along its top */
const FOOT=['glRocks','glGrassTall','glBush','glRocks','glGrassTall','glBushFlower'],TOP=['glGrassTall','glBush','glBushFlower','glDaisy'];
/* the four exits of a field: 180 px in from each edge, on the side world.js gives them */
const EX={N:{id:'gN',x:3600,y:180},S:{id:'gS',x:3600,y:5220},W:{id:'gW',x:180,y:2700},E:{id:'gE',x:7020,y:2700}};
const ex=(sides,mv)=>sides.map(s=>Object.assign({to:'capT',at:'toS',label:''},EX[s],(mv||{})[s]||{}));

/* ---------- 1A Starting Meadow (Lv 1–2): the first field outside Totem City — a quiet meadow, a lily pond, a stone circle, a wayside shrine ---------- */
const A_POND={x:2050,y:1450,rx:560,ry:330};
M.cE=base({name:'ทุ่งแรกเริ่ม Starting Meadow',lv:'1–2',seed:9410,
  patches:[{tex:'glMeadow',scale:820,thr:.56,a:.9},{tex:'glPath',scale:260,thr:.25,soft:.06,a:.85,near:[[3600,2700,260,150],[760,2700,240,140],[4025,2505,130,60],[5200,4035,175,85]]}],
  woods:[{p:[4700,0,7200,0,7200,1700,6600,1900,6000,1500,5400,1280,4900,900],m:180},{p:[0,3800,900,3750,1700,4050,2400,4700,2700,5400,0,5400],m:180}],
  lakes:[A_POND],
  vign:{n:46,sp:520,strict:1,sets:[...VG,
    {main:['glReeds'],set:['glReeds','glGrassTall','glLily'],k:[2,4],r:80,zone:[[A_POND.x,A_POND.y,A_POND.rx+170,A_POND.ry+130]]},
    {main:['glStandStone'],set:['glRocks','glGrassTall','glDaisy'],k:[2,3],r:90,zone:[[5200,4000,520,300]]}]},
  trails:[[[180,2700],[900,2680],[1700,2790],[2500,2650],[3200,2730],[3600,2700]],
          [[3600,2700],[3480,2000],[3700,1300],[3540,700],[3600,180]],
          [[3600,2700],[4300,2810],[5100,2600],[5900,2760],[6600,2690],[7020,2700]],
          [[3600,2700],[3820,3400],[3500,4200],[3660,4800],[3600,5220]],
          [[2500,2650],[2350,2150],[2150,1840]]],
  land:[
    {n:'glStones',x:5200,y:4000},{n:'glStandStone',x:4880,y:4180},{n:'glStandStone',x:5560,y:3860},
    {n:'glShrine',x:4020,y:2470},{n:'glSign',x:3470,y:2600},{n:'glSign',x:760,y:2590},
    {n:'glBlossom',x:2600,y:1300},{n:'glLog',x:1560,y:1780},{n:'glStump',x:1450,y:1830},
    {n:'glStepStones',x:2470,y:1700},
    /* the pond: a little jetty on its far bank, a boat pulled up beside it, somebody's fishing spot, two willows */
    {n:'glJetty',x:2420,y:1270},{n:'glRowboat',x:2700,y:1430},{n:'glFishing',x:1760,y:1770},{n:'glWillow',x:1420,y:1400},{n:'glWillow',x:1880,y:1080}],
  clearings:[[5200,4020,330],[4030,2490,190],[3600,2700,220],[760,2700,240],[2560,1330,200]],
  safe:[[760,2700]],start:[760,2720],
  warps:ex(['N','E','S','W'])});

/* ---------- 1B Flower Field (Lv 3–4): meadow flowers everywhere, a blossom orchard with beehives, a shrine on a knoll, a pond ---------- */
const B_POND={x:2250,y:3950,rx:430,ry:260},ORCH=[];
for(let i=0;i<4;i++)for(let j=0;j<3;j++)ORCH.push({n:'glBlossom',x:Math.round(4700+i*230+j*120),y:Math.round(1150+j*170-i*60)});
M.cW=base({name:'ทุ่งดอกไม้ Flower Field',lv:'3–4',seed:9420,
  patches:[{tex:'glMeadow',scale:700,thr:.47,a:.92},{tex:'glPath',scale:240,thr:.3,soft:.06,a:.85,near:[[5250,1900,260,120],[1915,1395,150,70]]}],
  /* the shrine's knoll: a low grassy step with stone stairs where the path climbs it */
  ledges:[{x:1960,y:1460,h:58,s:['B0','B','C','A','Ramp','A1'],at:4,clear:160,foot:{set:['glBushFlower','glGrassTall','glDaisy','glRocks','glBush'],sp:100,skip:.35,off:[10,24]},
    top:{set:['glDaisy','glWildflower','glBushFlower'],sp:105,skip:.45,off:[14,32]}}],
  meadow:['glDaisy','glWildflower','glBushFlower','glDaisy','glWildflower','glGrassTall','glBushFlower'],
  woods:[{p:[0,0,3000,0,2700,450,1800,700,900,650,0,800],m:180},{p:[5600,3900,7200,3700,7200,5400,4900,5400,5200,4700],m:180}],
  lakes:[B_POND],
  vign:{n:50,sp:500,strict:1,sets:[...VG,
    {main:['glBlossom'],set:['glBushFlower','glWildflower','glDaisy'],k:[3,5],r:100,open:.1},
    {main:['glBushFlower'],set:['glDaisy','glWildflower','glBushFlower','glGrassTall'],k:[3,5],r:90,patch:'glMeadow'},
    {main:['glReeds'],set:['glReeds','glGrassTall'],k:[2,4],r:80,zone:[[B_POND.x,B_POND.y,B_POND.rx+160,B_POND.ry+120]]}]},
  trails:[[[7020,2700],[6200,2620],[5300,2780],[4500,2620],[3800,2650]],
          [[3800,2650],[2900,2780],[2000,2600],[1100,2760],[180,2700]],
          [[3800,2650],[3650,3400],[3800,4200],[3600,5220]],
          [[4500,2620],[5000,2200],[5250,1950]],
          [[2000,2600],[1965,1900],[1960,1500],[1960,1420],[1915,1378]]],
  land:[...ORCH,{n:'glHives',x:5260,y:1890},{n:'glHives',x:5480,y:1830},
    {n:'glShrine',x:1900,y:1330},{n:'glStandStone',x:1700,y:1420},{n:'glSign',x:3700,y:2560},
    {n:'glPoplar',x:3500,y:3300},{n:'glPoplar',x:3990,y:3600},{n:'glPoplar',x:3480,y:3950},{n:'glPoplar',x:3990,y:4350},
    {n:'glStepStones',x:2700,y:4130},{n:'glLog',x:2650,y:3650},
    {n:'glWillow',x:1820,y:3780},{n:'glFishing',x:2060,y:4250},{n:'glRowboat',x:2560,y:4230}],
  clearings:[[5300,1950,240],[1900,1380,230],[3800,2650,200]],
  warps:ex(['E','S','W'])});

/* ---------- 1C Riverside (Lv 5–6): the river falls out of the wooded high ground over a waterfall at the back of a cove in the northern
   ridge and winds down through the map; two long plank bridges cross it. The west exit is a cave mouth in the side of a wooded hill
   (the way down into the Underground Cave). ---------- */
const RV=[[5300,478],[5180,880],[4880,1170],[4700,1520],[4330,1820],[4020,2200],[3760,2480],[3640,2820],[3380,3180],[3020,3460],[2720,3900],[2380,4250],[2200,4680],[1960,5080],[1900,5650]];
const C_BR1=bridge([3700,2650],[-120,340],225),C_BR2=bridge([2720,3900],[-340,350],225);
M.cSW=base({name:'ริมฝั่งน้ำ Riverside',lv:'5–6',seed:9430,
  river:{p:RV,w:230,wv:.22,bankW:20,face:14,head:[.2,620]},
  bridges:[C_BR1,C_BR2],
  patches:[{tex:'glMeadow',scale:760,thr:.6,a:.88},{tex:'glPath',scale:220,thr:.3,soft:.06,a:.8,near:[[720,2785,220,105],[5600,1530,130,60],[1400,4335,175,85]]}],
  ledges:[
    /* the river's head: a waterfall at the back of the cove in the northern ridge, the forest on the high ground above it */
    {x:5300,y:470,h:100,s:['B0','B','C','A','Falls','B','C','A','A1'],at:4,clear:300,woods:{d:70,back:640,m:120},
     foot:{set:[...FOOT,'glBoulder'],sp:110,skip:.25,off:[10,30]},top:{set:TOP,sp:140,skip:.5,off:[16,40]}},
    /* the west exit: a cave mouth in the side of the wooded hill */
    {x:700,y:2710,h:120,s:['B0','B','Cave','B1'],at:2,clear:220,woods:{d:60,back:480,m:120},
     foot:{set:['glRocks','glMushroom','glGrassTall','glBush'],sp:100,skip:.3,off:[10,26]}}],
  woods:[{p:[6250,0,7200,0,7200,700,6700,600,6330,460],m:150},{p:[5800,3600,7200,3300,7200,5400,4600,5400,5000,4700],m:180},
         {p:[0,0,1900,0,1700,600,800,850,0,700],m:180},
         /* the forest the west exit's hill stands in */
         {p:[0,1700,650,1760,860,2120,860,2340,0,2380],m:120},{p:[0,2950,720,2980,920,3360,660,3700,0,3760],m:120}],
  vign:{n:46,sp:520,strict:1,sets:[...VG,
    {main:['glReeds'],set:['glReeds','glGrassTall','glBush'],k:[3,5],r:90,zone:RV.slice(1,-1).map(p=>[p[0],p[1],330,230])},
    {main:['glBoulder'],set:['glRocks','glReeds','glGrassTall'],k:[2,3],r:80,zone:RV.slice(1,-1).map(p=>[p[0],p[1],320,220])}]},
  trails:[[[700,2745],[1000,2800],[1800,2640],[2700,2700],[C_BR1.a[0]-60,C_BR1.a[1]],C_BR1.a],
          [C_BR1.b,[C_BR1.b[0]+80,C_BR1.b[1]+10],[4800,2860],[5800,2640],[6500,2730],[7020,2700]],
          [[3600,180],[3400,900],[3150,1600],[2950,2250],[2750,2690]],
          [[1500,2700],[1450,3400],[1800,3950],[C_BR2.a[0]-50,C_BR2.a[1]+10],C_BR2.a],
          [C_BR2.b,[C_BR2.b[0]+70,C_BR2.b[1]],[3700,4250],[4400,3800],[4900,3200],[4950,2840]]],
  land:[
    /* an old oak over the cave mouth */
    {n:'glOakL',x:700,y:2470},
    /* the river: rocks in the stream, cattails at the edges, willows on the banks, a fishing spot with its boat */
    ...[1000,1900,3600,5000].map((t,i)=>at('glRiverRocks',along(RV,t,i%2?28:-28))),
    ...[[650,1],[1400,-1],[2300,1],[3150,-1],[3900,1],[4750,-1],[5450,1]].map(([t,sd])=>at('glCattails',along(RV,t,sd*58))),
    ...[[1250,-1],[3300,1],[5150,-1]].map(([t,sd])=>at('glWillow',along(RV,t,sd*235))),
    at('glFishing',along(RV,2000,-185)),at('glRowboat',along(RV,2120,-215)),
    {n:'brSign',x:C_BR1.a[0]-70,y:C_BR1.a[1]-40},{n:'brCoil',x:C_BR1.b[0]+70,y:C_BR1.b[1]+40},
    {n:'brSign',x:C_BR2.b[0]+60,y:C_BR2.b[1]-36},
    {n:'glShrine',x:5600,y:1500},{n:'glStones',x:1400,y:4300}],
  clearings:[[700,2775,190],[5600,1520,200],[1400,4320,300]],
  warps:ex(['N','E','W'],{W:{x:700,y:2728}})});

/* ---------- 1D Abandoned Farm (Lv 7–8): a farm left to the weeds — ruined house and windmill, the old barn, fallow fields with
   broken fences and scarecrows. The south exit is a cave mouth in the side of a wooded hill (down into the Underground Cave). ---------- */
const F1=[1750,3330],F2=[4460,3420],F3=[1720,1500],YARD=[3560,2440];
M.cNE=base({name:'ไร่ร้าง Abandoned Farm',lv:'7–8',seed:9440,
  groves:{set:TREES,thr:.72,dens:.75},
  patches:[{tex:'glMeadow',scale:820,thr:.66,a:.85},
    {tex:'glFarm',scale:420,thr:-9,soft:.08,a:.95,near:[[...fcent(F1,9,5),430,215],[...fcent(F2,8,5),390,215],[...fcent(F3,7,4),330,180]]},
    {tex:'glPath',scale:170,thr:.32,soft:.12,a:.85,near:[[YARD[0],YARD[1],440,210],[4520,1680,175,80],[3620,4860,150,70]]}],
  ledges:[
    /* the south exit: a cave mouth in the side of the wooded hill, the hill's face rising to the west */
    {x:3620,y:4790,h:125,s:['B0','B','B','Cave','B1'],at:3,clear:170,woods:{d:60,back:520,m:130},
     foot:{set:['glRocks','glMushroom','glGrassTall','glBush','glRocks'],sp:105,skip:.3,off:[10,28]},top:{set:['glGrassTall','glBush'],sp:150,skip:.5,off:[16,40]}}],
  woods:[{p:[0,0,2600,0,2400,500,1400,750,0,850],m:180},{p:[5600,0,7200,0,7200,1700,6400,1500,5900,900],m:180},
         {p:[5400,4200,7200,3900,7200,5400,4500,5400],m:160},
         /* the forest west of the cave hill */
         {p:[0,4400,1500,4380,2450,4300,2620,4560,2950,4720,3150,4850,3260,5050,3300,5400,0,5400],m:140}],
  vign:{n:40,sp:540,strict:1,sets:[...VG,
    {main:['glHay'],set:['glHay','glGrassTall'],k:[2,3],r:70,zone:[[...fcent(F1,9,5),480,250],[...fcent(F2,8,5),440,250]]},
    {main:['glStump'],set:['glLog','glGrassTall','glMushroom'],k:[2,3],r:90,open:.08}]},
  trails:[[[7020,2700],[6200,2600],[5200,2720],[4300,2520],YARD],
          [YARD,[3420,3200],[3640,3900],[4300,4300],[4330,4640],[4050,4840],[3620,4830]],
          [[2700,2380],[2200,2200],[1900,1950]]],
  land:[
    /* the farmstead */
    {n:'glHouseRuin',x:3230,y:2180},{n:'glHayBarn',x:3980,y:2230},{n:'glMillRuin',x:4520,y:1620},
    {n:'glWell',x:3560,y:2480},{n:'glCart',x:3800,y:2640},{n:'glHay',x:4200,y:2420},{n:'glHay',x:4280,y:2460},{n:'glHay',x:4160,y:2480},
    {n:'glPot',x:3010,y:2380},{n:'glPot',x:3080,y:2420},{n:'glSign',x:4380,y:2560},
    /* the fallow fields: broken fences, a scarecrow in each */
    ...field(F1,9,5,[3,11,17,22]),{n:'glScarecrow',x:fcent(F1,9,5)[0]+30,y:fcent(F1,9,5)[1]},
    ...field(F2,8,5,[2,9,15,20]),{n:'glScarecrow',x:fcent(F2,8,5)[0]-40,y:fcent(F2,8,5)[1]},
    ...field(F3,7,4,[5,12,18]),{n:'glScarecrow',x:fcent(F3,7,4)[0],y:fcent(F3,7,4)[1]},
    /* trees on the hill above the cave */
    {n:'glTreeM',x:3470,y:4575},{n:'glOakL',x:3790,y:4590},{n:'glTreeClump',x:3620,y:4545}],
  clearings:[[YARD[0],YARD[1],330],[4520,1660,220],[3620,4840,230],[...fcent(F1,9,5),480],[...fcent(F2,8,5),440],[...fcent(F3,7,4),380]],
  warps:ex(['E','S'],{S:{x:3620,y:4810}})});

/* ---------- 1E Green Hills (Lv 9–10): the high wooded ground of the hills ends in a long earth ridge with a waterfall in its cove feeding a
   pond; the windmill stands on a low terrace with stone stairs up to it, a farmhouse with its yard below, a cave at the back of a little cliff
   bay in the south-west wood, a stone circle on the far hilltop. Height is real ground (cfg.ledges, RO style), not pieces set on the grass. ---------- */
const E_FX=5200,E_POND={x:E_FX-60,y:2120,rx:330,ry:190};
const E_YARD=[1720,3520],HF=[1050,3850];
M.cS=base({name:'เนินเขาเขียว Green Hills',lv:'9–10',seed:9450,
  patches:[{tex:'glMeadow',scale:780,thr:.58,a:.88},{tex:'glPath',scale:160,thr:.3,soft:.12,a:.85,near:[[E_YARD[0],E_YARD[1],320,160],[2120,1640,170,70],[5700,4185,175,85]]},
    {tex:'glFarm',scale:420,thr:-9,soft:.08,a:.92,near:[[...fcent(HF,5,3),250,120]]}],
  ledges:[
    /* the windmill's terrace: the path climbs its stone stairs */
    {x:2400,y:1700,h:72,s:['B0','B','C','A','Ramp','A1'],at:4,clear:170,foot:{set:FOOT,sp:105,skip:.3,off:[10,26]},top:{set:TOP,sp:115,skip:.45,off:[16,36]}},
    /* the east ridge: the wooded high ground, a waterfall at the back of its cove */
    {x:E_FX,y:1760,h:100,s:['B0','B','C','A','Falls','B','C','A','In','B','C','A','A1'],at:4,clear:260,woods:{d:70,back:1500,m:120},
     foot:{set:[...FOOT,'glBoulder'],sp:115,skip:.25,off:[10,30]},top:{set:TOP,sp:140,skip:.5,off:[16,40]}},
    /* the south-west wood: a cave at the back of a little cliff bay */
    {x:1700,y:4400,h:120,s:['A0','A','In','Cave','B','B1'],at:3,clear:200,woods:{d:60,back:420,m:120},
     foot:{set:['glRocks','glMushroom','glGrassTall','glBush'],sp:105,skip:.3,off:[10,26]}}],
  woods:[{p:[0,4100,900,4100,780,4500,720,4800,1150,5000,1300,5400,0,5400],m:150}],
  river:{p:[[E_FX,1768],[E_FX-30,1890],[E_FX-60,2010]],w:110,wv:.1,bankW:16,face:10,head:[.4,190]},
  lakes:[E_POND],
  vign:{n:46,sp:520,strict:1,sets:[...VG,
    {main:['glOutcrop'],set:['glRocks','glGrassTall','glDaisy'],k:[2,3],r:100,zone:[[4300,3700,900,300],[5700,4150,700,350]]},
    {main:['glReeds'],set:['glReeds','glGrassTall'],k:[2,3],r:70,zone:[[E_POND.x,E_POND.y,E_POND.rx+140,E_POND.ry+110]]},
    {main:['glStandStone'],set:['glRocks','glGrassTall'],k:[2,3],r:90,zone:[[5700,4150,450,260]]}]},
  trails:[[[3600,180],[3480,900],[3300,1700],[3420,2700]],
          [[3420,2700],[2400,2600],[1300,2800],[180,2700]],
          [[3420,2700],[4400,2820],[5500,2620],[6400,2760],[7020,2700]],
          /* up the stairs to the mill */
          [[2400,2600],[2380,2150],[2400,1740],[2400,1610],[2260,1605],[2130,1640]],
          [[1300,2800],[1500,3200],E_YARD]],
  land:[
    {n:'glTreeClump',x:1700,y:4190},
    {n:'glMill',x:2110,y:1600},{n:'glPoplar',x:1830,y:1575},{n:'glPoplar',x:2570,y:1560},{n:'glPoplar',x:2480,y:1500},
    {n:'glWillow',x:4790,y:2070},{n:'glFishing',x:5420,y:2290},
    {n:'glFarmhouse',x:1500,y:3420},{n:'glHives',x:1960,y:3420},{n:'glHay',x:2000,y:3640},{n:'glHay',x:2070,y:3680},{n:'glCart',x:2180,y:3560},
    ...field(HF,5,3,[2]),
    {n:'glStones',x:5700,y:4150},{n:'glSign',x:3300,y:2610},{n:'glSign',x:2480,y:1800}],
  clearings:[[2110,1640,230],[2400,1790,120],[E_YARD[0],E_YARD[1],250],[5700,4170,320],[1700,4500,220],[...fcent(HF,5,3),300]],
  warps:ex(['N','E','W'])});

/* ---------- 1F Underground Cave (Lv 8–10): a cave under the meadows — rock walls, stalagmites, glowing crystals and mushrooms, an old
   carved wall, a pool. Stairs up to the Abandoned Farm (north) and Riverside (east), stairs down to the Stone Shrine. ---------- */
const CW=['glDWallW','glDWallN','glDWallW','glDPillar','glDWallW'];
const DUN=o=>base(Object.assign({mood:'cave',ground:'glDFloor',W:5000,H:3700,monDens:22,
  border:{set:['glDWallW','glDWallN','glDWallW','glDPillar','glDWallW'],band:300},
  groves:{set:['glDWallW','glDWallN','glDPillar','glDStalag','glDWallW','glDStalag','glDCornerIn','glDCornerOut','glDRoots'],thr:.64,dens:.9},openTrees:0,
  edge:['glDCrystal','glDShrooms','glDRubble','glRocks','glDStalag','glDShrooms','glDRoots'],edgeN:.06,
  under:['glDRubble','glRocks','glDShrooms'],_decor:[],meadow:[],meadowPatch:null,treeLitter:null,lakes:[],lakeSet:null,lakeBank:null,
  isoAO:NOAO?null:{a:.6,line:.6,col:'20,16,40',tree:.25},sun:NOAO?null:{a:.6},flies:0},o));
M.cata1=DUN({name:'ถ้ำใต้ดิน Underground Cave',lv:'8–10',seed:9460,
  vign:{n:30,sp:460,strict:1,sets:[
    {main:['glDCrystal'],set:['glDCrystal','glRocks','glDRubble'],k:[2,4],r:90,open:.04},
    {main:['glDShrooms'],set:['glDShrooms','glMushroom','glRocks'],k:[2,4],r:90,open:.04},
    {main:['glDStalag'],set:['glDRubble','glRocks','glDStalag'],k:[2,3],r:100,open:.06},
    {main:['glDPool'],set:['glDCrystal','glDShrooms','glRocks'],k:[2,3],r:110,open:.08}]},
  trails:[],
  land:[
    {n:'glDStairs',x:2500,y:330},{n:'glDStairs',x:4700,y:1720},{n:'glDStairs',x:880,y:3060},
    /* torches at every stairway, braziers by the old carved wall */
    {n:'glDTorch',x:2380,y:420},{n:'glDTorch',x:2620,y:420},{n:'glDTorch',x:4560,y:1780},{n:'glDTorch',x:760,y:3130},{n:'glDTorch',x:1000,y:3130},
    {n:'glDBrazier',x:2150,y:1700},{n:'glDBrazier',x:2780,y:1720},{n:'glDArch',x:2500,y:2300},
    ...wall(2270,['glDTempleWall','glDTempleWall','glDPillar'],[1560,1560,1580]),{n:'glDRubble',x:2380,y:1680},{n:'glDStatue',x:2900,y:1650},
    {n:'glDPool',x:1500,y:1250},{n:'glDCrystal',x:1680,y:1180},{n:'glDShrooms',x:1330,y:1330},
    {n:'glDPool',x:3800,y:2900},{n:'glDCrystal',x:3990,y:2830}],
  clearings:[[2500,480,260],[4600,1860,260],[880,3200,260],[2500,1760,420],[2500,2400,260]],
  start:[2500,1900],
  warps:[{id:'gN',x:2500,y:470,to:'cNE',at:'gS',label:''},{id:'gE',x:4600,y:1860,to:'cSW',at:'gW',label:''},
         {id:'down',x:880,y:3200,to:'cata2',at:'up',label:'ชั้น 2'}]});

/* ---------- 1X Stone Shrine (boss room, Lv 10): a carved hall — the altar with its braziers at the head, the bear guardians, two rows of pillars ---------- */
M.cata2=DUN({name:'ศาลหิน Stone Shrine',lv:'10',seed:9470,W:3600,H:2700,monDens:14,
  groves:{set:['glDWallW','glDWallN','glDPillar'],thr:.8,dens:.9},
  vign:{n:10,sp:420,strict:1,sets:[
    {main:['glDCrystal'],set:['glDCrystal','glRocks'],k:[2,3],r:80,open:.04},
    {main:['glDShrooms'],set:['glDShrooms','glRocks'],k:[2,3],r:80,open:.04}]},
  trails:[],
  land:[
    {n:'glDAltar',x:1800,y:760},{n:'glDStatue',x:1380,y:930},{n:'glDStatue',x:2220,y:930},
    ...wall(1380,['glDTempleWall','glDTempleWall','glDTempleWall'],[560,545,560]).map((o,i)=>i===1?Object.assign(o,{x:1800,y:520}):o),
    {n:'glDPillar',x:1240,y:1320},{n:'glDPillar',x:2360,y:1320},{n:'glDPillar',x:1240,y:1700},{n:'glDPillar',x:2360,y:1700},
    {n:'glDPillar',x:1240,y:2080},{n:'glDPillar',x:2360,y:2080},
    {n:'glDRubble',x:900,y:1500},{n:'glDRubble',x:2700,y:1900},{n:'glDPool',x:640,y:2100},{n:'glDCrystal',x:2950,y:1250},
    {n:'glDStairs',x:1800,y:2330},
    /* braziers either side of the altar, torches down the pillar aisles and at the stairs, an arch over the way in */
    {n:'glDBrazier',x:1560,y:850},{n:'glDBrazier',x:2040,y:850},
    {n:'glDTorch',x:1100,y:1500},{n:'glDTorch',x:2500,y:1500},{n:'glDTorch',x:1100,y:1880},{n:'glDTorch',x:2500,y:1880},
    {n:'glDTorch',x:1640,y:2400},{n:'glDTorch',x:1960,y:2400},{n:'glDArch',x:1800,y:2200},{n:'glDRoots',x:620,y:1200},{n:'glDRoots',x:3000,y:1700}],
  clearings:[[1800,1500,520],[1800,2420,240],[1800,900,320]],
  start:[1800,2200],
  warps:[{id:'up',x:1800,y:2440,to:'cata1',at:'down',label:'ชั้น 1'}]});
})();
