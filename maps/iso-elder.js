/* =====================================================================
   TOTEM LEGEND — biome 03 'ป่าดึกดำบรรพ์ Elderroot' in the iso 2.5D kit (owner 2026-11-29 'ทำ' = build every map of the biome like
   biome 01). Replaces the configs of the seven slot maps of biome 03 (WORLD V1: 3A jpnF3 · 3B jpnF5 · 3C jpnH1 · 3D jpnF2 · 3E jpnE2 ·
   3F jpnD1a · 3X jpnD1b) with maps built from the generated Elderroot kit (tools/iso_art.py sheets A3–A12, AD1–AD2, AT1–AT5, AD0 →
   maps/iso-cat.js, prefix an). Loaded right after maps/iso-meadow.js, so maps/world.js still renames them, rewrites their exits and
   gives them their levels; VK_MONS unchanged. Same pattern as maps/iso-meadow.js (base / VG / ledges / river / bridges); ledges use
   the Elderroot faces (pre 'anLedge'). ?elder=0 = the old Japan configs.
   v2 2026-11-30 (owner 'ไม่สวยเลยแก้ใหม่ให้หน่อย จุดวางทำให้ มันเมคเซ้นหน่อย'): every map redrawn as scenes that make sense —
   forest masses drawn by hand (woods), sunny glades on the moss instead of noise quilts of roots / leaves, worn foTrail paths,
   every piece where it belongs (lanterns only at doors / stairs / bridge heads, a cairn only at a crossing, reeds only in water,
   giants standing apart with their roots spread over the moss, buildings facing their street / plaza); 'sun' light, no haze.
   ===================================================================== */
(function(){
const Q=new URLSearchParams(location.search);if(Q.get('elder')==='0')return;
const M=window.VK_MAPS;if(!M)return;
const NOAO=Q.get('isoao')==='0';
const TREES=['anTreeL','anMossTree','anTreeClump','anTreeL','anMossTree','anTreeClump','anBronzeTree','anTreeL','anMossTree'];
const BORDER=['anTreeL','anTreeClump','anMossTree','anTreeL','anMossTree','anTreeClump','anBronzeTree'];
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
/* a giant tree standing apart: its clearing keeps other trees off, its roots spread over the moss in front of it (root carpet),
   a fern or two at its foot; k = which extras (c carpet, f ferns, r root knot on the east side) */
const giant=(x,y,k)=>{k=k||'cf';const o=[{n:'anGiant',x,y,r:170}];if(k.includes('c'))o.push({n:'anRootCarpet',x:x+20,y:y+40});
  if(k.includes('f'))o.push({n:'anFern',x:x-150,y:y+28},{n:'anFern',x:x+165,y:y+16});if(k.includes('r'))o.push({n:'anRootKnot',x:x+230,y:y+70});return o;};
/* two lanterns flanking the end of a path at door D, the path arriving from point F */
const lanterns=(D,F,o,s)=>{o=o||70;s=s||70;const dx=F[0]-D[0],dy=F[1]-D[1],l=Math.hypot(dx,dy),ux=dx/l,uy=dy/l,mx=D[0]+ux*o,my=D[1]+uy*o;
  return [{n:'anLantern',x:Math.round(mx-uy*s),y:Math.round(my+ux*s)},{n:'anLantern',x:Math.round(mx+uy*s),y:Math.round(my-ux*s)}];};
const base=o=>Object.assign({theme:'capital',mood:'sun',ground:'anMoss',W:7200,H:5400,_scaled:1,_pretty:1,colorMatch:0,baseAO:0,pool:0,lit:1,noDetails:1,
  camZoom:.8,camZoomMob:.75,isoAO:NOAO?null:{a:.55,line:.6,col:'24,40,36',tree:.28},sun:NOAO?null:{a:.78},
  trailKind:'trample',pathTex:'foTrail',dirtTex:'foTrail',lakeTex:'anWater',streamTex:'anWater',trailW:86,noPrints:1,roadWear:.8,
  texScale:{anMoss:.3,anRoots:.3,anRoad:.26,anWater:.34,anGold:.3,anDFloor:.3,foTrail:.26,foFloor:.3,foMossStone:.3,foLeaves:.32,glGrass:.3,glMeadow:.3},
  /* thr .95: the grove noise alone never makes a forest (its top is ~.92) — every wood, its edge plants and fallen trees come from
     the hand-drawn woods, so nothing grows in the middle of a glade by chance */
  border:{set:BORDER,band:320},groves:{set:TREES,thr:.95,dens:.86},openTrees:.02,
  open:[],clearClean:1,decorOpen:0,
  edge:['anFern','anMossShrub','anGoldBush','anSeedGrass','anFern','anMossShrub'],edgeN:.06,
  under:['anFern','anMossShrub','anSeedGrass','anFern'],
  _decor:['anFern','anMossShrub','anSeedGrass','anFern'],
  /* flowers grow only in the flower meadows each map places (a glMeadow patch: FLOWERS(...)) */
  meadow:['anStarFlower','anStarFlower','anSeedGrass','anStarFlower','anBellGlow'],meadowPatch:'glMeadow',
  treeLitter:{set:['anFern','anMossShrub'],p:.06,v:[.7,.95]},decals:[],grass:[],
  lakeSet:['anLilies','anLilies'],lakeBanks:{bankW:16,face:12},
  lakeBank:{set:['anReeds','anFern','anReeds','anMossShrub','anFern','anReeds'],sp:120,skip:.3,off:[8,26]},
  lakeEdge:{set:['anReeds'],sp:220,skip:.4,off:[-30,-12],gap:50}},o);
/* forest-edge groups only (things that fall or grow at the edge of a wood); nothing is scattered over open ground */
const VG=[
  {main:['anFallenGiant'],set:['anFern','anMossShrub','anSeedGrass'],k:[2,4],r:110,forest:[.02,.1]},
  {main:['anGoldBush'],set:['anFern','anMossShrub','anSeedGrass'],k:[2,4],r:80,forest:[.02,.1]},
  {main:['anRootKnot'],set:['anFern','anMossShrub'],k:[2,3],r:90,forest:[.02,.1]}];
/* flower meadows: soft discs of flowery grass on the glades, the only places the meadow flowers grow */
const FLOWERS=spots=>({tex:'glMeadow',scale:600,thr:-9,a:.5,near:spots});
const FOOT=['anFern','anMossShrub','anSeedGrass','anFern','anRootKnot'],TOP=['anFern','anSeedGrass','anMossShrub','anStarFlower'];
const LDG=o=>Object.assign({pre:'anLedge',foot:{set:FOOT,sp:110,skip:.3,off:[10,28]},top:{set:TOP,sp:130,skip:.45,off:[16,38]}},o);
const EX={N:{id:'gN',x:3600,y:180},S:{id:'gS',x:3600,y:5220},W:{id:'gW',x:180,y:2700},E:{id:'gE',x:7020,y:2700}};
const ex=(sides,mv)=>sides.map(s=>Object.assign({to:'capT',at:'toS',label:''},EX[s],(mv||{})[s]||{}));

/* ---------- 3A Giant Tree Forest (Lv 21–22) ----------
   From the west the road passes a moss-grown stag statue (it looks out at the way in) and two giants that stand like a gate, then runs
   east through sunny glades where the giants stand apart, their roots spread over the moss. A cairn marks the crossing. North, the path
   climbs through a root arch to the hollow giant at the edge of the deep forest (two lanterns at its door, glowing bellflowers beside
   it). East of the crossing the glowing pool lies south of the road, glow mushrooms on its banks. South, the path curls round the west
   end of a wooded knoll to the doorway in its face = the way down into the Root Labyrinth (3F). An autumn corner of bronze trees on
   golden leaves lies beside that path. ---------- */
const A_X=[3550,2900],A_ARCH=[3390,2275],A_HOL=[3230,1720],A_DOOR=[3650,4470];
const A_POOL={x:5250,y:3480,rx:400,ry:230};
M.jpnF3=base({name:'ป่าต้นไม้ยักษ์ Giant Tree Forest',lv:'21–22',seed:9610,
  patches:[
    /* sunlight on the glades between the giants; the moss stays dark near the woods */
    {tex:'foFloor',scale:900,thr:-9,a:.78,near:[[1900,2700,1350,650],[4700,2820,1500,700],[3500,3650,900,520],[3250,1950,560,300]]},
    FLOWERS([[1950,2380,300,170],[2950,3380,280,160],[4800,2450,320,180],[6150,3020,260,150]]),
    /* fallen golden leaves under the bronze trees, mossy stones at the two doors */
    {tex:'anGold',scale:400,thr:-9,a:.92,near:[[2280,4230,430,250]]},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[3120,1790,150,70],[A_DOOR[0]-10,A_DOOR[1]+70,170,70]]}],
  ledges:[
    /* the wooded knoll: its face bulges south, the doorway at its lowest point, forest on top */
    LDG({x:A_DOOR[0],y:A_DOOR[1],h:120,s:['B0','Cave','A1'],at:1,clear:230,woods:{d:60,back:430,m:120}})],
  woods:[
    /* the deep forest along the north */
    {p:[0,0,7200,0,7200,1300,6500,1560,5900,1380,5300,1520,4700,1330,4050,1480,3550,1420,2950,1450,2350,1280,1700,1470,1000,1320,400,1500,0,1420],m:180},
    /* south-west and south-east woods, the wood east of the knoll */
    {p:[0,3850,800,3700,1300,4050,1550,4600,1750,5400,0,5400],m:180},
    {p:[7200,3450,6650,3650,6300,4050,6000,4600,5700,5400,7200,5400],m:180},
    {p:[4350,4250,5000,4150,5700,4450,5900,5400,4300,5400,4200,4850],m:160},
    /* two copses that break the long glades */
    {e:[1650,1850,300,170],m:150},{e:[5550,2020,380,210],m:160}],
  lakes:[A_POOL],
  vign:{n:22,sp:620,strict:1,sets:VG},
  trails:[
    [[180,2720],[800,2780],[1500,2820],[2300,2720],[3000,2830],A_X,[4200,2840],[4900,2720],[5600,2770],[6300,2700],[7020,2720]],
    [A_X,[3470,2560],A_ARCH],
    [A_ARCH,[3330,1990],[A_HOL[0]-90,A_HOL[1]+48]],
    [A_X,[3420,3380],[3110,3800],[2990,4230],[3120,4560],[3400,4620],[A_DOOR[0],A_DOOR[1]+30]]],
  land:[
    /* the way in from the west: the stag statue and the gate of giants */
    {n:'anStatue',x:720,y:2560},{n:'anFern',x:640,y:2590},{n:'anMossShrub',x:810,y:2600},
    ...giant(1150,2470,'cfr'),...giant(1600,3130,'cf'),
    /* giants of the glades */
    ...giant(2250,2150,'cf'),...giant(2700,1980,'f'),...giant(2450,3470,'cf'),
    ...giant(4150,2250,'cf'),...giant(6300,2250,'cfr'),...giant(3900,3560,'cf'),...giant(4350,3760,'f'),
    /* the north path: root arch, the hollow giant at the forest edge with lanterns at its door, giants either side */
    {n:'anRootArch',x:A_ARCH[0],y:A_ARCH[1]},
    {n:'anHollowXL',x:A_HOL[0],y:A_HOL[1],r:230},...lanterns([A_HOL[0]-90,A_HOL[1]+48],[3330,1990],80,72),
    {n:'anBellBed',x:A_HOL[0]+170,y:A_HOL[1]+40},{n:'anBellGiant',x:A_HOL[0]+190,y:A_HOL[1]-30},
    ...giant(2780,1640,''),...giant(3720,1600,''),
    {n:'anFallenGiant',x:4520,y:1640},
    /* the crossing */
    {n:'anCairn',x:A_X[0]+150,y:A_X[1]+70},
    /* the glowing pool: glow mushrooms on the north bank, a bellflower bed and a giant on the east bank */
    {n:'anGlowShroom',x:4930,y:3255},{n:'anGlowShroom',x:5570,y:3195},{n:'anBellBed',x:5700,y:3760},{n:'anBellGiant',x:4800,y:3640},
    ...giant(6000,3660,'f'),
    /* the autumn corner by the south path */
    {n:'anBronzeTree',x:2100,y:4140,r:110},{n:'anBronzeTree',x:2420,y:4010,r:110},{n:'anBronzeTree',x:2330,y:4390,r:110},
    {n:'anGoldBush',x:2000,y:4300},{n:'anGoldBush',x:2560,y:4240},{n:'anGoldBush',x:2200,y:4480},
    /* the knoll doorway: lanterns either side */
    ...lanterns([A_DOOR[0],A_DOOR[1]+30],[3400,4620],60,95)],
  clearings:[[720,2640,220],[A_X[0],A_X[1],200],[A_ARCH[0],A_ARCH[1]+10,170],[A_HOL[0]-40,A_HOL[1]+30,260],[A_DOOR[0],A_DOOR[1]+140,260],
    [6850,2720,200],[A_POOL.x,A_POOL.y-260,240]],
  warps:ex(['E','S','W'],{S:{x:A_DOOR[0],y:A_DOOR[1]+18}})});

/* ---------- 3B Root Path (Lv 23–24): the old paved road of the forest people crosses the map from the Ruined Village (west) to the
   Giant Tree Forest (east): a ruined gateway of two pillars at the west end, stone lanterns lining the road, a cart left at a resting
   spot under a giant, roots surfacing on both sides of the road where it reaches the giants, two giants standing as the east gate.
   At the crossroads a signpost: north a path under a root arch to the stairs of a mossy terrace, where a sacred giant tree stands
   behind the forest people's altar; south a trail down to the Glowing Forest, bellflowers and glowing mushrooms by the way.
   v2 2026-11-30: placed along the BUILT road (land tr:[trail, fraction, offset], fieldmap.js) so lanterns stand just beside it ---------- */
const pair=(n,ti,f,o)=>[{n,tr:[ti,f,-o]},{n,tr:[ti,f,o]}];
const B_ROAD=[[180,2720],[900,2770],[1700,2660],[2500,2740],[3300,2860],[4100,2790],[4900,2660],[5700,2730],[6400,2780],[7020,2720]];
const B_STAIR=[3596,1700],B_ALT=[3600,1330],B_POND={x:5650,y:1980,rx:330,ry:190};
M.jpnF5=base({name:'ทางเดินรากไม้ Root Path',lv:'23–24',seed:9620,
  trailTex:['anRoad'],trailWk:[1.15],
  patches:[
    {tex:'foFloor',scale:900,thr:-9,a:.78,near:[[1500,2200,900,420],[3600,2250,620,330],[5300,2350,800,360],[2700,3550,1100,450],[4600,3500,1000,450]]},
    FLOWERS([[1350,2280,280,160],[3200,2200,230,130],[4000,2240,230,130],[2850,3850,300,170],[5050,3250,280,160],[6350,2300,230,130]]),
    {tex:'anRoots',scale:500,thr:-9,a:.85,near:[[5960,2520,380,170],[6160,3000,360,160],[2050,3300,300,140]]},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[B_ALT[0],B_ALT[1]+70,230,100],[B_STAIR[0],B_STAIR[1]+60,140,60]]}],
  ledges:[LDG({x:B_STAIR[0],y:B_STAIR[1],h:110,s:['B0','B','C','A','Ramp','B','C','A','A1'],at:4,clear:230,woods:{d:70,back:760,m:120}})],
  woods:[
    {p:[0,0,2800,0,2650,1050,2350,1330,1900,1470,1300,1420,700,1560,0,1480],m:180},
    {p:[4450,0,7200,0,7200,1480,6650,1600,6050,1450,5450,1560,4950,1420,4600,1150],m:180},
    {p:[2600,0,4650,0,4650,820,4200,700,3600,640,3000,700,2600,820],m:160},
    {p:[0,3800,700,3680,1400,3900,1950,4250,2550,4550,3050,4950,3250,5400,0,5400],m:180},
    {p:[7200,3550,6550,3700,5950,4000,5300,4300,4600,4550,4100,4950,3950,5400,7200,5400],m:180},
    {e:[1050,2080,280,160],m:150},{e:[5250,3800,300,170],m:150}],
  lakes:[B_POND],
  vign:{n:22,sp:620,strict:1,sets:VG},
  trails:[B_ROAD,
    [[3600,2830],[3560,2420],[3620,2060],[B_STAIR[0],B_STAIR[1]+40]],
    [[3600,2850],[3480,3350],[3660,3900],[3520,4500],[3600,5220]]],
  land:[
    /* the west gateway (from the Ruined Village): two pillars across the road, broken walls of the old gatehouse */
    ...pair('anPillar',0,.07,118),{n:'anWallA',tr:[0,.045,-215]},{n:'anWallB',tr:[0,.095,205]},{n:'anShards',tr:[0,.11,-190]},
    ...pair('anLantern',0,.15,68),{n:'anCairn',tr:[0,.24,-110]},
    /* resting spot: a cart left under a giant, broken pots */
    ...giant(2060,3260,'cf'),{n:'anCart',tr:[0,.29,135]},{n:'anShards',tr:[0,.31,150]},
    ...pair('anLantern',0,.40,68),
    /* the crossroads: signpost and cairn in the corners */
    {n:'brSign',tr:[1,.1,96]},{n:'anCairn',tr:[2,.05,100]},
    ...pair('anLantern',0,.60,68),
    /* north: under the root arch to the terrace stairs, the sacred giant and the altar on top */
    {n:'anRootArch',tr:[1,.42,0]},
    ...giant(2780,2140,'cf'),...giant(4430,2080,'cf'),
    ...lanterns([B_STAIR[0],B_STAIR[1]+40],[3600,2060],55,96),
    {n:'anPlaza',x:B_ALT[0],y:B_ALT[1]+70},{n:'anAltar',x:B_ALT[0],y:B_ALT[1]},
    {n:'anLantern',x:B_ALT[0]-150,y:B_ALT[1]+40},{n:'anLantern',x:B_ALT[0]+150,y:B_ALT[1]+40},
    {n:'anGiant',x:B_ALT[0]+10,y:B_ALT[1]-210,r:170},{n:'anRootCarpet',x:B_ALT[0]+30,y:B_ALT[1]-170},
    {n:'anRootKnot',x:B_ALT[0]-290,y:B_ALT[1]-120},{n:'anRootKnot',x:B_ALT[0]+300,y:B_ALT[1]-110},
    /* the old road reaches the giants: roots surface on both sides, two giants stand as the east gate */
    ...pair('anRootKnot',0,.79,150),
    ...giant(5930,2420,'c'),...giant(6170,3130,'cf'),
    ...pair('anLantern',0,.94,68),
    /* a quiet pond in the north-east glade */
    {n:'anFallenGiant',x:B_POND.x+380,y:B_POND.y-280},{n:'anLantern',x:B_POND.x-370,y:B_POND.y+70},
    /* the west glade: a giant at the forest edge, a fallen one */
    ...giant(1550,2120,'cf'),{n:'anFallenGiant',x:820,y:1700},
    /* south: toward the Glowing Forest the first bellflowers and glowing mushrooms */
    ...giant(4700,3400,'cf'),
    {n:'anBellBed',x:3220,y:4330},{n:'anBellGiant',x:3170,y:4260},{n:'anGlowShroom',x:3980,y:4470},{n:'anBellGlow',x:3900,y:4540},
    {n:'anGlowShroom',x:3260,y:4820},{n:'anBellGlow',x:3330,y:4880}],
  clearings:[[B_ALT[0],B_ALT[1]-30,330],[B_STAIR[0],B_STAIR[1]+130,200],[3600,2840,190],[2150,2950,200],[B_POND.x,B_POND.y-230,200],[3600,4400,220]],
  warps:ex(['E','S','W'])});

/* ---------- 3C Glowing Forest (Lv 25–26): where the Root Path's south trail ends the forest grows dim and starts to light itself.
   A spring pours from the bear-head spout in a mossy terrace in the north-west; its teal stream winds south under the main road
   (a long plank bridge, the broken piers of the old stone bridge just downstream) and fills the Moon Pool in the south-west.
   The paths meet at a crossroads (signpost, cairn): north to the Root Path past giant glowing mushrooms, with a side path to the
   sacred spring in the north-east glade (glowing trees behind it, lanterns at the path's end, a small altar); east to the wooded
   knoll whose doorway leads down into the Root Labyrinth (3F); south to the Oak Forest; west over the bridge to the Temple Ruins.
   Glowing trees stand apart in the glades, bellflower beds and a fairy ring of mushrooms on the moss. Mood 'glowwood': every
   glowing piece lights a soft pool by day, spores drift up, fireflies (fieldmap.js) ---------- */
const CR=[[1700,1058],[1760,1450],[1980,1900],[2300,2300],[2380,2720],[2250,3150],[2150,3550],[2230,3900]];
const C_BR=bridge([2380,2720],[-25,425],230),C_LAKE={x:2300,y:4130,rx:540,ry:290};
const C_DOOR=[6250,2420],C_SPF=[4720,1560],C_SP=[4950,1490];
/* a glowing tree standing apart: roots spread over the moss in front, glowing bellflowers at its foot */
const glowT=(x,y)=>[{n:'anGlowTree',x,y,r:130},{n:'anRootCarpet',x:x+15,y:y+35},{n:'anBellGlow',x:x-120,y:y+30},{n:'anBellGlow',x:x+130,y:y+18}];
M.jpnH1=base({name:'ป่าเรืองแสง Glowing Forest',lv:'25–26',seed:9630,mood:'glowwood',
  river:{p:CR,w:190,wv:.2,bankW:20,face:14,head:[.2,520]},
  bridges:[C_BR],
  patches:[
    {tex:'foFloor',scale:900,thr:-9,a:.55,near:[[1250,2700,780,420],[3600,2700,700,380],[4950,3150,950,450],[3600,1550,520,300],[4900,1500,430,250]]},
    FLOWERS([[1250,2450,260,150],[2950,2280,230,130],[4300,3300,280,160],[4800,3420,260,150],[4500,2280,220,130],[3150,3780,230,130]]),
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[C_DOOR[0],C_DOOR[1]+70,160,70],[C_SPF[0]+40,C_SPF[1]+10,150,70]]}],
  ledges:[
    /* the spring terrace: the bear-head spout in the middle of its face, forest on top */
    LDG({x:1700,y:1050,h:110,s:['B0','B','C','A','Falls','B','C','A','A1'],at:4,clear:260,woods:{d:70,back:700,m:120}}),
    /* the wooded knoll in the east: its doorway = the way down into the Root Labyrinth */
    LDG({x:C_DOOR[0],y:C_DOOR[1],h:120,s:['B0','Cave','A1'],at:1,clear:230,woods:{d:60,back:430,m:120}})],
  groves:{set:['anGlowTree','anMossTree','anTreeL','anTreeClump','anMossTree','anTreeL','anGlowTree','anBellGiant'],thr:.95,dens:.86},
  edge:['anFern','anMossShrub','anBellGlow','anSeedGrass','anFern','anBellGlow'],
  meadow:['anBellGlow','anStarFlower','anBellGlow','anSeedGrass','anStarFlower'],
  woods:[
    {p:[0,0,3300,0,3200,550,2950,760,2600,820,1500,800,700,820,450,1200,250,1700,0,1850],m:180},
    {p:[3850,0,7200,0,7200,3350,6850,3200,6720,2750,6680,2300,6350,2080,5850,1950,5650,1600,5550,1150,5000,1020,4450,1060,4050,820,3880,480],m:180},
    {p:[0,3250,600,3120,1150,3380,1450,3850,1550,4450,1950,4680,2700,4620,3150,4800,3300,5400,0,5400],m:180},
    {p:[7200,3500,6650,3650,6100,3950,5550,4250,4900,4450,4200,4650,3950,4900,3920,5400,7200,5400],m:180},
    {e:[4450,4020,260,150],m:150},{e:[880,2060,240,140],m:150},{e:[2980,3380,220,130],m:140}],
  lakes:[C_LAKE],
  vign:{n:24,sp:600,strict:1,sets:[...VG,
    {main:['anGlowShroom'],set:['anBellGlow','anFern','anMossShrub'],k:[2,3],r:100,forest:[.02,.1]},
    {main:['anBellGiant'],set:['anBellGlow','anStarFlower'],k:[2,3],r:90,forest:[.02,.1]}]},
  trailWk:[1,1.35],
  trails:[
    [C_BR.b,[3000,2760],[3600,2700],[4300,2790],[5000,2690],[5600,2760],[6080,2650],[C_DOOR[0],C_DOOR[1]+30]],
    [C_BR.a,[1800,2700],[1300,2640],[700,2760],[180,2700]],
    [[3600,2700],[3520,2100],[3680,1450],[3480,800],[3600,180]],
    [[3600,2700],[3480,3400],[3700,4100],[3540,4700],[3600,5220]],
    [[3680,1450],[4200,1560],C_SPF]],
  land:[
    /* the crossroads: signpost in the north-east corner, cairn in the south-west */
    {n:'brSign',tr:[2,.06,100]},{n:'anCairn',tr:[3,.06,105]},
    /* the stream: rocks, reeds at its banks, the broken piers of the old stone bridge below the new plank bridge */
    ...[[150,0],[1080,-35],[2600,40]].map(([t,o])=>at('anRiverRocks',along(CR,t,o))),
    ...[[420,1],[760,-1],[1250,1],[1560,-1],[2420,1],[2850,-1]].map(([t,sd])=>at('anReeds',along(CR,t,sd*78))),
    at('anBridgeRuin',along(CR,2060,-48)),at('anBridgeRuin',along(CR,2060,52)),
    /* north path: giant glowing mushrooms either side, a fairy ring in the glade west of it */
    {n:'anGlowShroom',tr:[2,.46,-160]},{n:'anGlowShroom',tr:[2,.6,170]},{n:'anBellGlow',tr:[2,.5,-120]},
    {n:'foFairyRing',x:2950,y:1680},
    /* the sacred spring: lanterns at the path's end, the pool, glowing trees behind it, a small altar for offerings */
    ...lanterns(C_SPF,[4200,1560],55,80),
    {n:'anGlowPool',x:C_SP[0],y:C_SP[1]},{n:'anAltar',x:C_SP[0]+200,y:C_SP[1]+130},
    ...glowT(4760,1230),...glowT(5190,1270),{n:'anBellGiant',x:5330,y:1560},{n:'anBellGlow',x:5250,y:1640},
    /* the west glade: a glowing tree, a bellflower bed, a giant mushroom by the road */
    ...glowT(1320,2280),{n:'anBellBed',x:1520,y:3150},{n:'anBellGiant',x:1440,y:3070},{n:'anGlowShroom',tr:[1,.5,140]},
    /* along the east path: glowing trees standing apart, the knoll doorway with lanterns */
    ...glowT(4650,2430),...glowT(5350,3020),
    ...lanterns([C_DOOR[0],C_DOOR[1]+30],[6080,2650],60,95),
    /* the way into the south-east glade (Jorogumo's lair, bossAt): a bed of glowing bellflowers among giant ones lures travellers in */
    {n:'anBellBed',x:4800,y:3330},{n:'anBellGiant',x:4690,y:3260},{n:'anBellGiant',x:4960,y:3400},...glowT(5980,3180),
    /* the south path: a giant mushroom where the forest closes in */
    {n:'anGlowShroom',tr:[3,.62,160]},
    /* the Moon Pool: glowing mushrooms on its north-east shore, a bellflower bed on the north shore */
    {n:'anGlowShroom',x:2830,y:3870},{n:'anBellGlow',x:2700,y:3800},{n:'anBellBed',x:2050,y:3700},{n:'anBellGiant',x:1960,y:3640}],
  clearings:[[3600,2700,200],[C_SP[0],C_SP[1]-20,330],[5350,3480,380],[2300,3760,180],[2950,1700,230]],
  bossAt:[5350,3480],
  warps:ex(['N','E','S','W'],{E:{x:C_DOOR[0],y:C_DOOR[1]+18}})});

/* ---------- 3D Ruined Village (Lv 27–28): the forest people's village, left to the moss. The road from the Root Path (east) passes two
   carved totem pillars (one guardian statue lies toppled beside them) = the old village gate, and becomes the paved main street. The
   houses stand on its north side, doors on the street (only the two front walls show in iso, so a house always faces down onto its
   street); between them only the low walls of a fallen house are left, flowers growing inside. An abandoned cart stands by the road. The
   street ends on the round plaza: the village emblem carved in its middle, the well in its south-west corner, two houses on its north
   side flanking the lane up to the village shrine (the deer stele, two lanterns, the sacred giant behind it). West, a lane runs past one
   more house and round the front of the watch tower to its door. South, the paving runs out and the dirt path to the Temple Ruins runs
   on between the old fields, each closed by broken low walls. North-east a path leaves the street for the pond and the fisherman's
   stilt hut, standing on its posts in the shallows, its ladder at the end of the path. Giants stand apart round the village. ------- */
const D_P=[3500,2500],D_POND={x:5300,y:1500,rx:480,ry:280},D_ALT=[3500,1790],D_TWR=[2160,2545];
/* a house set so its door step S lands on the street: anCottage has its door on the left wall, anCottageB on the right wall */
const DOORK={anCottage:[-95,30],anCottageB:[76,22],anTower:[-45,40]};
const house=(n,S,extra)=>{const d=DOORK[n];return [{n,x:S[0]-d[0],y:S[1]-d[1],r:150},...(extra||[])];};
/* an old field: 4 overgrown field tiles in an iso diamond, closed by low walls along its 4 edges (skip = which walls have fallen) */
const ofield=(cx,cy,skip)=>{skip=skip||'';const o=[[-150,0],[150,0],[0,-92],[0,92]].map(([x,y])=>({n:'anOldField',x:cx+x,y:cy+y}));
  const W=[['anWallB',-220,70],['anWallB',-75,160],['anWallA',75,160],['anWallA',220,70],['anWallA',-220,-62],['anWallA',-75,-150],['anWallB',75,-150],['anWallB',220,-62]];
  W.forEach((w,i)=>{if(!skip.includes(String(i)))o.push({n:w[0],x:cx+w[1],y:cy+w[2]});});return o;};
/* the low walls left of a fallen house, its old floor taken by roots and ferns */
const fallen=(cx,cy)=>[{n:'anWallB',x:cx-106,y:cy+66},{n:'anWallA',x:cx+106,y:cy+66},{n:'anWallA',x:cx-106,y:cy-66},{n:'anWallB',x:cx+106,y:cy-66},
  {n:'anRootKnot',x:cx+10,y:cy-10},{n:'anFern',x:cx+60,y:cy+40},{n:'anMossShrub',x:cx-55,y:cy+30}];
M.jpnF2=base({name:'ซากหมู่บ้าน Ruined Village',lv:'27–28',seed:9640,
  trailTex:['anRoad','anRoad','anRoad','anRoad'],trailWk:[1.15,.95,.85,1],
  patches:[
    {tex:'foFloor',scale:900,thr:-9,a:.6,near:[[3800,2700,1750,900]]},
    /* the plaza paving, a mossy patch at the shrine, wild flowers taking over the fallen house and the fallow ground */
    {tex:'anRoad',scale:150,thr:-9,soft:.07,a:.95,near:[[D_P[0],D_P[1],430,250]]},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[D_ALT[0],D_ALT[1]+40,190,90]]},
    FLOWERS([[4650,2400,230,120],[2900,2950,300,170],[5600,2350,280,150],[4700,2950,240,130]]),
    {tex:'anRoots',scale:220,thr:-9,soft:.12,a:.75,near:[[3560,1540,260,120],[1900,2990,240,110],[6250,2330,230,110]]}],
  woods:[
    {p:[0,0,7200,0,7200,1550,6650,1700,6250,1450,5950,1100,5300,980,4650,1080,4250,1300,3900,1250,3500,1150,3050,1300,2550,1500,1900,1700,1300,1900,650,2050,0,2100],m:180},
    {p:[0,2100,650,2050,1350,2250,1600,2700,1450,3300,1200,3900,800,4300,0,4400],m:180},
    {p:[0,4400,800,4300,1500,4500,2300,4420,3050,4600,3200,5400,0,5400],m:180},
    {p:[3950,5400,4150,4650,5000,4450,5800,4550,6600,4300,7200,4200,7200,5400],m:180},
    {p:[7200,1550,6650,1700,6500,2250,6650,2450,7200,2450],m:170},
    {p:[7200,3320,6750,3360,6480,3750,6850,4050,7200,4200],m:170}],
  lakes:[D_POND],
  vign:{n:18,sp:620,strict:1,sets:VG},
  trails:[
    /* 0 the main street (paved) · 1 the west lane round the front of the tower to its door · 2 the shrine lane · 3 the paving south out
       of the plaza · 4 the dirt path on to the Temple Ruins (it starts under the end of the paving) · 5 the path to the pond */
    [[7020,2700],[6000,2660],[5200,2600],[4300,2560],[3930,2520]],
    [[3080,2505],[2780,2525],[2450,2600],[2230,2625],[D_TWR[0],D_TWR[1]]],
    [[3500,2265],[3480,2020],[D_ALT[0],D_ALT[1]+60]],
    [[3500,2745],[3530,2880],[3550,3000]],
    [[3550,2990],[3520,3400],[3440,3900],[3580,4500],[3600,5220]],
    [[5250,2600],[5150,2250],[5040,1960],[4998,1730]]],
  land:[
    /* the old village gate: two carved totem pillars and two lanterns where the road from the east becomes the main street, one
       guardian statue toppled beside them */
    ...pair('anPillar',0,.07,125),...pair('anLantern',0,.1,92),{n:'anShards',tr:[0,.05,215]},
    /* the main street: two houses on its north side, the low walls of a fallen house between them, a cart left by the road */
    ...house('anCottageB',[4340,2490]),...house('anCottage',[4960,2510]),...fallen(4650,2400),
    {n:'anCart',tr:[0,.56,-88]},
    /* the plaza: the village emblem in its middle, the well in its south-west corner, two houses on its north side facing it, two
       lanterns where the main street comes in */
    {n:'anPlaza',x:D_P[0],y:D_P[1]},{n:'anWell',x:3230,y:2610},
    ...house('anCottageB',[3150,2300]),...house('anCottage',[3850,2310]),
    ...pair('anLantern',0,.97,92),
    /* the shrine: the deer stele at the top of its lane, two lanterns, an old statue fallen beside it, the sacred giant behind */
    {n:'anAltar',x:D_ALT[0],y:D_ALT[1]},...lanterns([D_ALT[0],D_ALT[1]+60],[3480,2020],40,85),{n:'anShards',x:3700,y:1880},...giant(3560,1460,'c'),
    /* the west lane: one more house, the watch tower at its end */
    ...house('anCottage',[2700,2465]),...house('anTower',D_TWR),{n:'anCairn',x:2020,y:2700},
    /* south: the fields along the path to the Temple Ruins */
    ...ofield(2980,3330,'36'),...ofield(4100,3380,'27'),...ofield(2900,3950,'15'),...ofield(4050,4000,'04'),
    {n:'anCairn',tr:[4,.3,95]},
    /* the pond: the fisherman's stilt hut standing in its shallows, a sign where its path leaves the street */
    {n:'anStiltHut',x:5070,y:1610},{n:'brSign',tr:[5,.05,90]},
    /* giants standing apart round the village */
    ...giant(1900,2990,'cf'),...giant(6250,2280,'cr'),...giant(5850,1980,'f'),...giant(1550,4150,'c'),...giant(5650,3500,'cf')],
  clearings:[[D_P[0],D_P[1],480],[4650,2420,260],[D_ALT[0],D_ALT[1],240],[2980,3330,360],[4100,3380,360],[2900,3950,360],[4050,4000,360],
    [4490,2790,240],[3570,2930,240],[6700,2830,260],[D_TWR[0]+40,D_TWR[1]-40,200]],
  warps:ex(['E','S'])});

/* ---------- 3E Temple Ruins (Lv 29–30): the forest people's great temple. Its precinct stands on a raised terrace of fitted mossy
   stone in the north: ancient stairs in the middle of the terrace face, two deer statues guarding their foot, the paved court on top
   with the carved emblem, the temple at its head facing down the stairs, a ruined colonnade along the court's west side; the owl-head
   guardian lies toppled on the west bastion, a totem pillar still stands on the east one, and the bear-head spout in the east face
   pours the teal stream that runs south past the plank bridge (the broken piers of the old stone bridge just below it). From the
   stairs the sacred way runs straight south between pairs of totem pillars (one fallen) to the stone gate at the crossroads: east over
   the bridge to the Glowing Forest (3C), south to the Forest Falls (2D), west to the knoll whose doorway leads down into the Grove
   Temple (3X); from the west road a forest lane climbs north past the end of the terrace, under a root arch, to the Ruined Village
   (3D). West of the sacred way lies the ablution pond (stepping stones at the end of its path), south-west the walled temple garden
   with its sacred giant and old well. Giants stand apart on the glades. ---------- */
const E_ST=[3300,1560],E_X=[3300,2700],E_DOOR=[700,2710];
const ER=[[4700,1570],[4650,1950],[4780,2380],[5000,2760],[5130,3200],[5020,3700],[5080,4300],[5200,5000],[5260,5650]];
const E_BR=bridge([5000,2760],[350,820],230),E_POND={x:2480,y:2080,rx:360,ry:200};
/* a walled garden: low walls along the 4 edges of an iso diamond (n wall pieces a side); gaps = fallen pieces ('bl0' … 'tr2'):
   bl = bottom-left edge (W → S corner), br = bottom-right (S → E), tl = top-left (W → N), tr = top-right (N → E) */
const cloister=(cx,cy,n,gaps)=>{gaps=gaps||[];const o=[];const g=s=>gaps.includes(s);
  for(let i=0;i<n;i++){
    if(!g('bl'+i))o.push({n:'anWallB',x:cx-n*145+72.5+145*i,y:cy+45+90*i+25});
    if(!g('br'+i))o.push({n:'anWallA',x:cx+72.5+145*i,y:cy+n*90-45-90*i+25});
    if(!g('tl'+i))o.push({n:'anWallA',x:cx-n*145+72.5+145*i,y:cy-45-90*i-17});
    if(!g('tr'+i))o.push({n:'anWallB',x:cx+72.5+145*i,y:cy-n*90+45+90*i-17});}
  return o.map(p=>({n:p.n,x:Math.round(p.x),y:Math.round(p.y)}));};
const PAVE={tex:'anRoad',shade:'rgba(255,255,255,0)'};
M.jpnE2=base({name:'ซากวิหาร Temple Ruins',lv:'29–30',seed:9650,
  river:{p:ER,w:210,wv:.2,bankW:20,face:14,head:[.25,520]},
  bridges:[E_BR],
  /* the sacred way (straight, paved) from the crossroads to the foot of the stairs; the paved crossroads at the gate; the temple court */
  roads:[Object.assign({pts:[[E_X[0],E_X[1]-40],[E_ST[0],2100],[E_ST[0],E_ST[1]+55]],w:124},PAVE)],
  squares:[Object.assign({x:E_X[0],y:E_X[1]+10,rx:210,ry:125},PAVE),Object.assign({x:E_ST[0],y:1290,rx:300,ry:165},PAVE)],
  patches:[
    {tex:'foFloor',scale:900,thr:-9,a:.6,near:[[3300,2150,700,450],[4300,2250,520,330],[1900,2950,800,380],[2450,3550,700,380],[4300,3600,700,480]]},
    FLOWERS([[2585,3575,140,80],[4200,2450,260,150],[2280,2930,250,140],[1650,3350,240,130],[4100,3950,260,150],[5900,2550,230,130]]),
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[E_DOOR[0],E_DOOR[1]+80,170,70]]},
    {tex:'anRoots',scale:220,thr:-9,soft:.12,a:.75,near:[[2450,3480,230,110]]}],
  ledges:[
    /* the temple terrace: the stairs in the middle, a bastion either side, the bear-head spout in the east face */
    LDG({x:E_ST[0],y:E_ST[1],h:120,s:['B0','B','C','A','Ramp','B','C','A','Falls','B','A1'],at:4,clear:260}),
    /* the wooded knoll in the west: its doorway = the way down into the Grove Temple */
    LDG({x:E_DOOR[0],y:E_DOOR[1],h:120,s:['B0','Cave','A1'],at:1,clear:230,woods:{d:60,back:430,m:120}})],
  woods:[
    /* the old forest behind the temple, opened round the court */
    {p:[2000,0,7200,0,7200,2400,6700,2400,6300,2250,5900,2000,5650,1650,5400,1350,4900,1250,4550,1150,4250,1180,3950,1080,3800,880,3600,800,3000,800,2800,900,2650,1100,2400,1200,2150,1250,2050,800],m:170},
    {p:[0,0,1450,0,1400,500,1300,1100,1200,1650,1150,2150,900,2350,0,2400],m:180},
    {p:[0,3150,600,3100,1100,3300,1250,3650,1050,4050,700,4150,0,4200],m:170},
    {p:[0,4200,700,4150,1300,4300,1900,4450,2500,4650,2900,4900,3100,5400,0,5400],m:180},
    {p:[3950,5400,4000,4800,4300,4500,4800,4450,4900,5400],m:170},
    {p:[7200,3050,6550,3100,6100,3350,5800,3750,5650,4300,5500,4900,5450,5400,7200,5400],m:180}],
  lakes:[E_POND],
  vign:{n:20,sp:620,strict:1,sets:VG},
  trailWk:[1.1,1.1,1,.9,.85,.7,.7],
  trails:[
    /* 0 the east road to the bridge · 1 on from the bridge to the Glowing Forest · 2 the west road to the knoll door · 3 the south path ·
       4 the forest lane north to the Ruined Village · 5 the garden path · 6 the path to the ablution pond */
    [E_X,[3900,2760],[4450,2740],E_BR.a],
    [E_BR.b,[5700,2720],[6400,2760],[7020,2700]],
    [E_X,[2600,2650],[1800,2720],[1250,2760],[E_DOOR[0],E_DOOR[1]+30]],
    [E_X,[3240,3250],[3400,3800],[3330,4400],[3480,4900],[3600,5220]],
    [[1800,2720],[1700,2300],[1650,1850],[1700,1300],[1800,700],[1900,180]],
    [[3290,3500],[2980,3540],[2840,3555]],
    [[3300,2150],[3000,2120],[2880,2100]]],
  land:[
    /* the precinct on the terrace: the temple at the head of the court facing the stairs, the carved emblem in the court, a ruined
       colonnade along the court's west side, two lanterns at the top of the stairs */
    {n:'anTemple',x:3390,y:1110,v:1.25,r:180},{n:'anPlaza',x:E_ST[0],y:1300},{n:'anColonnade',x:3030,y:1245},
    {n:'anLantern',x:E_ST[0]-125,y:1405},{n:'anLantern',x:E_ST[0]+125,y:1405},
    /* the bastions: the owl-head guardian toppled on the west one among its broken stones, a totem pillar on the east one */
    {n:'anHead',x:2610,y:1420},{n:'anShards',x:2450,y:1395},{n:'anPillar',x:4040,y:1440},
    /* the foot of the stairs: two deer statues guarding them */
    {n:'anStatue',x:E_ST[0]-150,y:E_ST[1]+85},{n:'anStatue',x:E_ST[0]+150,y:E_ST[1]+85},
    /* the sacred way: pairs of totem pillars, one fallen; the stone gate where it leaves the crossroads, lanterns either side */
    {n:'anPillar',x:3160,y:1830},{n:'anPillar',x:3440,y:1830},{n:'anShards',x:3150,y:2050},{n:'anPillar',x:3440,y:2040},
    {n:'anPillar',x:3160,y:2250},{n:'anPillar',x:3440,y:2250},
    {n:'anArch',x:E_X[0],y:2470},{n:'anLantern',x:E_X[0]-150,y:2560},{n:'anLantern',x:E_X[0]+150,y:2560},
    /* the crossroads: signpost and cairn in the south corners */
    {n:'brSign',x:E_X[0]+215,y:E_X[1]+120},{n:'anCairn',x:E_X[0]-220,y:E_X[1]+115},
    /* the stream: rocks, reeds at its banks, the broken piers of the old stone bridge below the plank bridge, a sign at the bridge */
    ...[[200,30],[1100,-30],[2600,30]].map(([t,o])=>at('anRiverRocks',along(ER,t,o))),
    ...[[700,1],[1000,-1],[1900,1],[2300,-1],[2800,1],[3300,-1]].map(([t,sd])=>at('anReeds',along(ER,t,sd*85))),
    at('anBridgeRuin',along(ER,1650,-55)),at('anBridgeRuin',along(ER,1650,60)),
    {n:'brSign',tr:[0,.93,-100]},
    /* the ablution pond: stepping stones at the end of its path */
    {n:'anSteps',x:2805,y:2105},
    /* the west road: the knoll door with its lanterns; a cairn where the lane to the village leaves the road, the root arch over it */
    {n:'anLantern',x:E_DOOR[0]-115,y:E_DOOR[1]+68},{n:'anLantern',x:E_DOOR[0]+115,y:E_DOOR[1]+68},
    {n:'anCairn',tr:[4,.03,100]},{n:'anRootArch',tr:[4,.14,0]},
    /* the walled temple garden: its sacred giant, the old well, roots taking the paving */
    ...cloister(2450,3550,3,['br2','tr2','tl1']),{n:'anGiant',x:2440,y:3440,r:140},{n:'anWell',x:2330,y:3650},{n:'anRootKnot',x:2600,y:3660},
    /* giants standing apart on the glades */
    ...giant(3990,2110,'cf'),...giant(1500,3600,'c'),...giant(4350,3600,'cf'),...giant(5900,2250,'cr'),...giant(1900,1950,'f')],
  clearings:[[E_ST[0],1250,420],[2560,1430,240],[4040,1440,200],[E_ST[0],2100,330],[E_X[0],E_X[1],280],[2450,3550,500],
    [E_DOOR[0],E_DOOR[1]+80,220],[1730,2400,200],[5350,2760,240],[4560,2800,200]],
  warps:ex(['N','E','S','W'],{W:{x:E_DOOR[0],y:E_DOOR[1]+18},N:{x:1900,y:180}})});

/* ---------- 3F + 3X dungeons, v3 2026-11-30 (owner 'จุดวางทำให้มันเมคเซ้นหน่อย'): dug out of the root mass (fieldmap.js cfg.dig) —
   rooms joined by tunnels, a root wall along every edge (the wall the camera looks at shows its face, the near side only a low lip so
   the floor stays in view), the rock between them a dark tangle. Every room has one job and its pieces stand where that job puts them:
   stairs and gates sit IN a wall (wall:1) with a lantern on each side, pools lie under the hanging taproots that drip into them, seed
   pods grow in beds, the thorns choke the passage they block. ---------- */
const DIGW={m:150,keep:170,deep:130,backDeep:55,backSp:86,top:14,topF:34,topTex:'anRoots',topCol:'rgba(10,16,12,.82)',ao:[95,.34],aoCol:[6,12,8],
  face:['anDWallW','anDWallW','anDWallW','anDWallW','anDCornerIn','anDWallGlow'],back:['anDLow','anDLow','anDThorns'],
  sideE:['anDWallN','anDWallN','anDWallN','anDPillar'],sideW:['anDPillar','anDHanging','anDPillar','anDWallN'],
  fringe:['anDShrooms','anDLow','anDPod','anDLow']};
const DUN=o=>base(Object.assign({mood:'cave',ground:'anDFloor',W:5000,H:3700,monDens:26,
  border:null,groves:{set:['anDWallW','anDWallW','anDCornerOut','anDWallN','anDWallW'],thr:.9,dens:.95},openTrees:0,
  edge:['anDShrooms','anDPod','anDShrooms'],edgeN:.06,propDens:.5,
  under:['anDShrooms','anDPod','anDLow','anDShrooms'],_decor:[],meadow:[],meadowPatch:null,treeLitter:null,lakes:[],lakeSet:null,lakeBanks:null,lakeBank:null,lakeEdge:null,
  vign:null,trails:[],clearings:[],
  isoAO:NOAO?null:{a:.6,line:.6,col:'16,24,20',tree:.25},sun:NOAO?null:{a:.45},flies:0},o));
const DPAVE={tex:'anRoad',shade:'rgba(255,255,255,0)'};
/* stairs / gate / arch set into a wall at x, the wall's foot line at y (the piece stands a few px into the room), with lanterns */
const inWall=(n,x,y,lan)=>{const o=[{n,x,y:y+12,wall:1}];if(lan)o.push({n:'anDLantern',x:x-lan,y:y+70},{n:'anDLantern',x:x+lan,y:y+70});return o;};

/* ---------- 3F Root Labyrinth (Lv 28–30): the roots of the Giant Tree Forest dug through by the forest people. In from the stairs under
   3A (north): the Stair Hall, a paved landing between two lanterns. West of it the Glowworm Hollow (a dead end: glowing walls and
   mushrooms round a small pool); east the Pool Grotto (two taproots hang from the roof, each dripping into its pool). South the Owl
   Shrine at the crossing of the ways: the owl totem on a paved square between four lanterns. West of the shrine the West Stair Hall with
   the stairs up to the Glowing Forest (3C); south-west the Thorn Hollow, where an old passage is choked by thorns and the shrine's
   second owl is overgrown; south the Taproot Hall (three taproots come down into one pool); south-east the Seed Nursery (beds of seed
   pods). Loops: A–B–east–D–A, B–H–E–D, B–C–F–H. (world.js: 3F has no stairs to 3X.) ---------- */
const F_A=[2500,700],F_B=[2500,1900],F_C=[780,1700];
M.jpnD1a=DUN({name:'เขาวงกตรากไม้ Root Labyrinth',lv:'28–30',seed:9660,monDens:34,
  dig:Object.assign({},DIGW,{
    halls:[{e:[2500,700,440,260]},{e:[1250,820,390,250]},{e:[3980,920,470,290]},{e:[2500,1900,600,380]},
      {e:[780,1700,400,270]},{e:[1100,2980,420,270]},{e:[2550,3020,470,290]},{e:[3960,2860,480,300]}],
    tunnels:[{l:[2090,720,1820,650,1560,760],w:330},{l:[2910,720,3200,820,3540,860],w:340},{l:[2480,940,2380,1240,2420,1560],w:330},
      {l:[1920,1900,1560,1800,1160,1730],w:340},{l:[760,1960,650,2380,780,2820],w:320},{l:[2560,2270,2660,2560,2560,2760],w:330},
      {l:[3010,3020,3250,2960,3500,2900],w:340},{l:[4120,1190,4360,1600,4300,2100,4080,2580],w:330},
      {l:[3090,1880,3500,1820,3900,1720,4330,1640],w:320},{l:[1510,3000,1800,3080,2090,3040],w:320}]}),
  squares:[Object.assign({x:2500,y:575,rx:200,ry:95},DPAVE),Object.assign({x:2500,y:1880,rx:270,ry:165},DPAVE),Object.assign({x:780,y:1570,rx:190,ry:90},DPAVE)],
  patches:[
    /* moss on the floor of the two rooms where light and water are: the Glowworm Hollow and the Seed Nursery */
    {tex:'anMoss',scale:500,thr:-9,a:.55,near:[[1250,860,300,170],[3960,2880,360,200]]},
    {tex:'anRoots',scale:500,thr:-9,a:.6,near:[[2550,3030,360,210],[3980,930,360,200]]}],
  land:[
    /* A Stair Hall: the stairs up to the Giant Tree Forest in the north wall, a lantern on each side */
    ...inWall('anDStairs',2500,440,125),{n:'anDPod',x:2245,y:570},{n:'anDShrooms',x:2810,y:830},
    /* G Glowworm Hollow: glowing walls, mushrooms round a small pool */
    {n:'anDWallGlow',x:1110,y:590,wall:1},{n:'anDWallGlow',x:1400,y:600,wall:1},
    {n:'anDPool',x:1240,y:930},{n:'anDShrooms',x:1080,y:880},{n:'anDShrooms',x:1400,y:960},{n:'anDShrooms',x:1180,y:1010},
    /* D Pool Grotto: two taproots hang from the roof, each drips into its pool */
    {n:'anDHanging',x:3820,y:780},{n:'anDPool',x:3825,y:875},{n:'anDHanging',x:4160,y:820},{n:'anDPool',x:4165,y:915},
    {n:'anDWallGlow',x:3990,y:650,wall:1},{n:'anDShrooms',x:3640,y:1000},{n:'anDShrooms',x:4330,y:1010},
    /* B Owl Shrine at the crossing: the owl totem on a paved square between four lanterns, seed pods at the corners */
    {n:'anDTotem',x:F_B[0],y:F_B[1]-20},
    {n:'anDLantern',x:F_B[0]-184,y:F_B[1]-114},{n:'anDLantern',x:F_B[0]+184,y:F_B[1]-114},{n:'anDLantern',x:F_B[0]-184,y:F_B[1]+114},{n:'anDLantern',x:F_B[0]+184,y:F_B[1]+114},
    {n:'anDPod',x:2010,y:1730},{n:'anDPod',x:2990,y:1750},{n:'anDShrooms',x:2080,y:2120},{n:'anDShrooms',x:2930,y:2110},
    /* C West Stair Hall: the stairs up to the Glowing Forest, lanterns, a pool in the far corner */
    ...inWall('anDStairs',F_C[0],1430,120),{n:'anDPool',x:560,y:1840},{n:'anDShrooms',x:470,y:1760},
    /* F Thorn Hollow: the old passage north is choked by thorns; the second owl of the shrine stands overgrown */
    ...inWall('anDArch',1100,2712),{n:'anDThorns',x:1040,y:2800},{n:'anDThorns',x:1160,y:2795},
    {n:'anDTotem',x:840,y:2940},{n:'anDThorns',x:770,y:3010},{n:'anDThorns',x:920,y:3020},
    {n:'anDHanging',x:1380,y:2920},{n:'anDShrooms',x:1260,y:3110},
    /* H Taproot Hall: three taproots come down together into one pool */
    {n:'anDHanging',x:2470,y:2960},{n:'anDHanging',x:2610,y:2985},{n:'anDHanging',x:2535,y:3055},{n:'anDPool',x:2580,y:3150},
    {n:'anDShrooms',x:2240,y:2960},{n:'anDShrooms',x:2850,y:3110},
    /* E Seed Nursery: beds of seed pods, mushrooms between them, a pool */
    {n:'anDPod',x:3700,y:2850},{n:'anDPod',x:3775,y:2800},{n:'anDPod',x:3790,y:2890},
    {n:'anDPod',x:4150,y:2760},{n:'anDPod',x:4235,y:2815},
    {n:'anDPod',x:3990,y:3010},{n:'anDPod',x:4075,y:3055},
    {n:'anDShrooms',x:3900,y:2720},{n:'anDShrooms',x:3900,y:2930},{n:'anDPool',x:4300,y:2960}],
  start:[2500,2050],
  warps:[{id:'gN',x:2500,y:548,to:'jpnF3',at:'gS',label:''},{id:'gW',x:F_C[0],y:1540,to:'jpnH1',at:'gE',label:''}]});

/* ---------- 3X Grove Temple (boss room, Lv 30): the forest people's last shrine under the roots. In through the stone gate from the
   Temple Ruins (3E) into the east vestibule; west of it the temple hall: two rows of root pillars make a nave with an aisle on each
   side, the stone court in the middle is the Jonin Shadow's lair (cfg.bossAt), the root altar stands in its own alcove at the head with
   the two owl totems at the alcove's mouth, glowing walls on either side, a lantern at each end of the altar steps; taproots hang at
   the head of each aisle, seed pods at their foot. ---------- */
M.jpnD1b=DUN({name:'วิหารพฤกษา Grove Temple',lv:'30',seed:9670,W:3600,H:2700,monDens:10,
  dig:Object.assign({},DIGW,{
    halls:[{e:[1650,1350,920,540]},{e:[1650,770,300,180]},{e:[3050,1320,290,220]}],
    tunnels:[{l:[2520,1345,2800,1330],w:300}]}),
  squares:[Object.assign({x:1650,y:1390,rx:430,ry:250},DPAVE),Object.assign({x:1650,y:830,rx:190,ry:90},DPAVE)],
  roads:[Object.assign({pts:[[2960,1310],[2600,1340],[2100,1380]],w:150},DPAVE),Object.assign({pts:[[1650,1150],[1650,960]],w:140},DPAVE)],
  land:[
    /* the altar in its alcove, the owls at the alcove's mouth, glowing walls on each side of the head, lanterns by the altar steps */
    {n:'anDAltar',x:1650,y:650,wall:1},{n:'anDTotem',x:1320,y:900},{n:'anDTotem',x:1980,y:900},
    {n:'anDWallGlow',x:1030,y:965,wall:1},{n:'anDWallGlow',x:2270,y:965,wall:1},
    {n:'anDLantern',x:1505,y:770},{n:'anDLantern',x:1795,y:770},
    /* the nave: two rows of root pillars */
    ...row('anDPillar',[1090,1160],[1090,1620],3),...row('anDPillar',[2210,1160],[2210,1620],3),
    /* the aisles: a taproot at the head of each, seed pods at the foot */
    {n:'anDHanging',x:880,y:1200},{n:'anDHanging',x:2420,y:1200},{n:'anDPod',x:900,y:1660},{n:'anDPod',x:2400,y:1660},
    {n:'anDShrooms',x:820,y:1450},{n:'anDShrooms',x:2470,y:1535},
    /* the vestibule: the stone gate from the Temple Ruins in its north wall, a lantern on each side */
    ...inWall('anDGate',3050,1100,135),{n:'anDPod',x:3260,y:1430}],
  bossAt:[1650,1400],
  start:[2950,1330],safe:[[3000,1320]],
  warps:[{id:'gE',x:3050,y:1188,to:'jpnE2',at:'gW',label:''}]});
})();
