/* =====================================================================
   TOTEM LEGEND — biome 02 'ป่าใหญ่ Greatwood' in the iso 2.5D kit (owner 2026-11-29 19:47 'ขอพร้อมทำไบโอมใหม่ … ใบโอมต่อไปจากทุ่งหญ้า'
   → 20:34 his 17 pictures of the forest kit). Replaces the configs of the seven slot maps of biome 02 (WORLD V1: 2A aztF3 ·
   2B aztF1 · 2C aztF6 · 2D aztF2 · 2E aztH1 · 2F aztD1a · 2X aztD1b) with maps built from the generated forest kit
   (tools/iso_art.py sheets F3–F12, FD0–FD2, FT1–FT5 → maps/iso-cat.js). Loaded right after maps/iso-meadow.js, so maps/world.js
   still renames them, rewrites their exits and gives them their levels (the warps below only fix WHERE each side's exit stands).
   The monster lists (VK_MONS) are unchanged.
   Height like Ragnarok: raised forest ground = a chain of FACE pieces (window.ISO_FACE, foLedge*): each piece is cut into
   ~33 px slices that stand on the face's foot line, so a hero on the raised ground (north of the top line) is drawn behind the
   face and a hero below in front of it; the band between top and foot is blocked by the slices' collision circles. The only ways
   up are the ramp pieces (foLedgeRamp: a walkable gap in the middle) — or around the chain's sunken ends, which the maps hide in
   woods. Cave exits = foLedgeCave (warp in front of the mouth). ?forest=0 = the old Aztec configs.
   ===================================================================== */
(function(){
const Q=new URLSearchParams(location.search);if(Q.get('forest')==='0')return;
const M=window.VK_MAPS;if(!M)return;
const NOAO=Q.get('isoao')==='0';
const F=window.ISO_FACE||{};
const TREES=['foOakL','foTreeM','foTreeClump','foBeech','foOakXL','foTreeM','foFir','foOakL'];
const BORDER=['foOakL','foTreeM','foTreeClump','foOakXL','foBeech','foFir'];
const R2=v=>[Math.round(v[0]),Math.round(v[1])];
/* a chain of face pieces, west → east, starting at P0 = the left end of the first piece's foot; v = scale.
   Returns land (the slices), J (the joints) and the marks: ramp foot / top, cave mouth / warp spot, big falls water. */
const chain=(P0,names,v)=>{v=v||1;let x=P0[0],y=P0[1];const land=[],J=[[Math.round(x),Math.round(y)]],mk={};
  names.forEach(n=>{const f=F[n];if(!f){console.warn('iso-forest: no face piece',n);return;}
    for(const s of f.s)land.push({n:s[0],x:Math.round(x+s[1]*v),y:Math.round(y+s[2]*v),v});
    if(n==='foLedgeRamp'){mk.foot=R2([x+86*v,y+40*v]);mk.top=R2([x+86*v,y-110*v]);}
    if(n==='foLedgeCave'){mk.cave=R2([x+71*v,y]);mk.warp=R2([x+71*v,y+55*v]);}
    if(n==='foFallsBig')mk.water=R2([x+158*v,y+55*v]);
    x+=f.R[0]*v;y+=f.R[1]*v;J.push([Math.round(x),Math.round(y)]);});
  return {land,J,mk};};
/* the same chain placed so that piece i has its left foot point at P */
const chainAt=(names,i,P,v)=>{v=v||1;let x=P[0],y=P[1];for(let k=0;k<i;k++){const f=F[names[k]];if(f){x-=f.R[0]*v;y-=f.R[1]*v;}}return chain([x,y],names,v);};
/* a long bridge across the river at point c, square to the river's direction t (map px) in GROUND space; hl = half length */
const bridge=(c,t,hl,w)=>{const g=[t[0],t[1]/.62],l=Math.hypot(g[0],g[1]),u=[g[1]/l,-g[0]/l];
  return {a:R2([c[0]-u[0]*hl,c[1]-u[1]*hl*.62]),b:R2([c[0]+u[0]*hl,c[1]+u[1]*hl*.62]),w:w||104,T:9};};
/* a point along a polyline: t = distance along it, off = sideways in map px (+ = right of the flow); dirAt = that segment's direction */
const along=(P,t,off)=>{off=off||0;for(let i=1;i<P.length;i++){const dx=P[i][0]-P[i-1][0],dy=P[i][1]-P[i-1][1],l=Math.hypot(dx,dy);
  if(t<=l||i===P.length-1){const f=Math.min(t/l,1);return [Math.round(P[i-1][0]+dx*f-dy/l*off),Math.round(P[i-1][1]+dy*f+dx/l*off)];}t-=l;}};
const dirAt=(P,t)=>{for(let i=1;i<P.length;i++){const dx=P[i][0]-P[i-1][0],dy=P[i][1]-P[i-1][1],l=Math.hypot(dx,dy);if(t<=l||i===P.length-1)return [dx,dy];t-=l;}};
const at=(n,P)=>({n,x:P[0],y:P[1]});
/* a continuous wall of den pieces (pieces overlap by 16 % of their widths) */
const WALLW={foDWallW:263.3,foDWallN:114.5,foDRootPillar:164.1,foDCornerIn:265,foDCornerOut:253.9,foDMound:122.1,foDTunnel:238};
const wall=(x0,names,ys)=>{const o=[];let x=x0;names.forEach((n,i)=>{if(i)x+=(WALLW[names[i-1]]+WALLW[n])/2*.84;o.push({n,x:Math.round(x),y:ys[i%ys.length]});});return o;};
/* everything every forest map shares: the meadow maps' grounding, light and placement rules with the forest kit */
const base=o=>Object.assign({theme:'capital',mood:'sun',ground:'foFloor',W:7200,H:5400,_scaled:1,_pretty:1,colorMatch:0,baseAO:0,pool:0,lit:1,noDetails:1,
  camZoom:.8,camZoomMob:.75,isoAO:NOAO?null:{a:.5,line:.6,col:'30,44,40',tree:.25},sun:NOAO?null:{a:.82},
  trailKind:'trample',pathTex:'foTrail',dirtTex:'foTrail',lakeTex:'foStream',streamTex:'foStream',trailW:84,noPrints:1,
  texScale:{foFloor:.3,foLeaves:.32,foTrail:.26,foStream:.34,foMossStone:.3,foDFloor:.3,glGrass:.3,glMeadow:.32,glPath:.24},
  border:{set:BORDER,band:300},groves:{set:TREES,thr:.68,dens:.85},openTrees:.05,
  open:[],clearClean:1,decorOpen:0,
  edge:['foFern','foBush','foBerryBush','foGrass','foFern','foBush'],edgeN:.06,
  under:['foFern','foBush','foGrass'],
  _decor:['foFern','foBush','foGrass','foBluebell','foYellowFlower'],
  meadow:['foBluebell','foYellowFlower','foGrass','foBluebell','foFern'],meadowPatch:'glMeadow',
  treeLitter:{set:['glMushroom','glMushroom','foShroomGlow'],p:.06,v:[.7,.95]},decals:[],grass:[],
  lakeSet:['glLily','glLily'],lakeBanks:{bankW:16,face:12,bank:'foTrail',tex:'foStream'},
  lakeBank:{set:['foFern','foIrises','foGrass','foBush','foIrises','foAlder'],sp:120,skip:.3,off:[8,26]},
  lakeEdge:{set:['foIrises'],sp:210,skip:.35,off:[-30,-12],gap:50}},o);
/* composed groups that fit every forest map (open ground, forest edges); maps add their own */
const VG=[
  {main:['foOakL','foTreeM'],set:['foBush','foFern','foGrass','foBerryBush'],k:[2,4],r:100,open:.12},
  {main:['foBeech'],set:['foBluebell','foBluebell','foFern','foGrass'],k:[3,5],r:95,open:.1},
  {main:['glBoulder'],set:['glRocks','foFern','foGrass'],k:[2,3],r:90,open:.06},
  {main:['foShroomRed','foShroomBrown'],set:['glMushroom','foFern','foGrass'],k:[2,3],r:90,forest:[.02,.16]},
  {main:['glLog'],set:['glStump','glMushroom','foFern','foGrass'],k:[2,4],r:90,forest:[.02,.16]},
  {main:['glStump'],set:['glMushroom','foFern','foGrass'],k:[2,3],r:70,forest:[.02,.16]},
  {main:['foBerryBush'],set:['foBush','foFern','foGrass','foYellowFlower'],k:[2,4],r:80,forest:[.02,.16]}];
/* the four exits of a field: 180 px in from each edge, on the side world.js gives them */
const EX={N:{id:'gN',x:3600,y:180},S:{id:'gS',x:3600,y:5220},W:{id:'gW',x:180,y:2700},E:{id:'gE',x:7020,y:2700}};
const ex=(sides,mv)=>sides.map(s=>Object.assign({to:'capT',at:'toS',label:''},EX[s],(mv||{})[s]||{}));
/* face chains used below: a long terrace with a convex front (C) and inner corners (In), a ramp in the middle; a hillside cave */
const TER=['foLedgeA0','foLedgeA','foLedgeIn','foLedgeB','foLedgeC','foLedgeA','foLedgeRamp','foLedgeB','foLedgeC','foLedgeA','foLedgeIn','foLedgeB','foLedgeB1'];
const CAVE=['foLedgeB0','foLedgeB','foLedgeCave','foLedgeA','foLedgeA1'];

/* ---------- 2A Forest Edge (Lv 11–12): the meadow ends at a raised forest terrace with roots in its earth face; the path climbs a
   stone ramp through a root arch into the forest above (north exit to the next town). A woodcutter's camp, a forest pond. ---------- */
const A_TER=['foLedgeB0','foLedgeB','foLedgeC','foLedgeA','foLedgeA','foLedgeIn','foLedgeB','foLedgeB','foLedgeC','foLedgeA','foLedgeIn','foLedgeB',
  'foLedgeRamp','foLedgeB','foLedgeC','foLedgeA','foLedgeA','foLedgeIn','foLedgeB','foLedgeB','foLedgeC','foLedgeA','foLedgeA1'];
const A_CH=chainAt(A_TER,12,[3514,1860]),A_POND={x:5400,y:3900,rx:420,ry:250};
M.aztF3=base({name:'ชายป่า Forest Edge',lv:'11–12',seed:9510,
  patches:[{tex:'glGrass',scale:900,thr:-9,soft:.1,a:.95,near:[[3600,4500,4300,1350]]},
    {tex:'glMeadow',scale:760,thr:.56,a:.85,near:[[3600,4500,4000,1200]]},
    {tex:'foLeaves',scale:520,thr:.5,soft:.08,a:.9,near:[[3600,1100,2300,700]]},
    {tex:'foTrail',scale:200,thr:-9,soft:.1,a:.85,near:[[1790,3360,300,150]]},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[3600,1985,180,75],[3600,1650,150,70]]}],
  woods:[{p:[0,0,1900,0,1950,900,1750,1400,1650,1700,1700,2000,1500,2250,900,2350,0,2300],m:180},
         {p:[7200,0,5300,0,5250,900,5250,1400,5300,1700,5250,2000,5700,2250,6300,2350,7200,2300],m:180},
         {p:[1900,0,3350,0,3300,500,2800,800,2200,900,1950,900],m:160},{p:[3850,0,5300,0,5250,900,4700,850,4200,600,3900,450],m:160},
         {p:[0,3600,800,3500,1400,3800,1700,4400,2300,5400,0,5400],m:180},{p:[6000,3300,7200,3100,7200,5400,5600,5400,6200,4600],m:180}],
  lakes:[A_POND],
  vign:{n:44,sp:520,strict:1,sets:[...VG,
    {main:['foIrises'],set:['foIrises','foGrass','foFern'],k:[2,4],r:80,zone:[[A_POND.x,A_POND.y,A_POND.rx+170,A_POND.ry+130]]}]},
  trails:[[A_CH.mk.top,[3580,1400],[3620,1100],[3600,700],[3600,180]],
          [[3600,5220],[3700,4500],[3520,3700],[3640,2900],[3600,2300],A_CH.mk.foot],
          [[3600,2700],[2800,2780],[2000,2640],[1100,2760],[180,2700]],
          [[3600,2700],[4400,2630],[5200,2780],[6100,2640],[7020,2700]],
          [[1960,2660],[1940,3000],[1780,3290]],
          [[5200,2780],[5330,3250],[5320,3580]],
          [[3590,1400],[3150,1310],[2860,1270]],[[3610,1250],[4100,1300],[4480,1300]]],
  land:[...A_CH.land,
    /* the way up: mossy stones at the ramp foot, a root arch on the forest ground above it, a totem by the north exit */
    {n:'foRootArch',x:3600,y:1630},{n:'foTotem',x:3420,y:420},
    {n:'foFairyRing',x:2700,y:1250},{n:'foLeafGlade',x:4650,y:1300},{n:'foSpirit',x:4660,y:1240},
    /* the woodcutter's camp: the hut, its fire ring in the yard on the door side, logs to sit on */
    {n:'foHut',x:1600,y:3200},{n:'foClearing',x:1840,y:3400},{n:'glStump',x:2010,y:3340},{n:'glStump',x:1700,y:3480},{n:'glLog',x:2070,y:3480},
    {n:'foShelfLog',x:1380,y:3420},{n:'glSign',x:1880,y:2600},{n:'glSign',x:3480,y:2610},
    /* the forest pond: a fish trap at the edge, alders with their roots in the water, a drift log */
    {n:'foFishTrap',x:5030,y:3960},{n:'foAlder',x:5790,y:3800},{n:'foAlder',x:5020,y:3780},{n:'foDriftLog',x:5650,y:4080},
    {n:'foGiantLog',x:1250,y:2450},{n:'glBoulder',x:4250,y:3350},{n:'glRocks',x:4330,y:3390}],
  clearings:[[3600,1830,170],[3600,1600,140],[3600,420,200],[1790,3330,330],[4650,1270,220],[2700,1260,210],[3600,2700,200],[1250,2460,170]],
  warps:ex(['N','E','S','W'])});

/* ---------- 2B Oak Forest (Lv 13–14): big oaks everywhere; in the north-east an old grove on raised ground (a ramp through a root
   arch) with the great hollow tree and a spirit house. Glades with a brook, ferns and a fallen giant. ---------- */
const B_CH=chainAt(TER,6,[5214,1910]);
M.aztF1=base({name:'ป่าโอ๊ก Oak Forest',lv:'13–14',seed:9520,mood:'jungle',
  patches:[{tex:'foLeaves',scale:600,thr:.52,soft:.08,a:.9},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[5300,2010,180,75],[5300,1690,150,70]]}],
  woods:[{p:[0,0,3300,0,3250,700,2700,1100,1900,1300,1000,1200,0,1500],m:180},
         {p:[3700,0,4450,0,4400,800,4450,1500,4500,2150,4250,2350,3800,2250],m:160},
         {p:[6300,0,7200,0,7200,2350,6650,2400,6250,2150,6200,1400],m:160},
         {p:[0,3200,1400,3000,2200,3400,2400,4300,1900,5400,0,5400],m:180},
         {p:[4600,3700,5600,3300,6600,3500,7200,3300,7200,5400,4200,5400],m:180}],
  vign:{n:40,sp:520,strict:1,sets:[...VG]},
  trails:[[B_CH.mk.top,[5300,1500],[5420,1350],[5560,1250]],
          [[3600,180],[3480,900],[3660,1700],[3520,2400],[3600,2700]],
          [[3600,2700],[3720,3500],[3500,4300],[3600,5220]],
          [[3600,2700],[2700,2620],[1800,2780],[900,2650],[180,2700]],
          [[3600,2700],[4500,2780],[5300,2600],[6200,2760],[7020,2700]],
          [[5300,2600],[5240,2250],B_CH.mk.foot],
          [[5300,1500],[5050,1420],[4950,1380]],
          [[3560,2150],[3000,1950],[2560,1900]],
          [[2700,2620],[2400,3200],[2160,3600]]],
  land:[...B_CH.land,
    {n:'foRootArch',x:5300,y:1690},{n:'foHollowXL',x:5650,y:1060},{n:'foLeafGlade',x:4930,y:1350},{n:'foSpirit',x:4940,y:1290},
    {n:'foTotem',x:6000,y:1480},{n:'foFerns',x:5800,y:1500},
    {n:'foBrook',x:2560,y:1860},{n:'foFerns',x:2150,y:3640},{n:'foGiantLog',x:1500,y:2420},{n:'foShelfLog',x:4400,y:3350},
    {n:'glSign',x:3480,y:2600},{n:'glBoulder',x:3000,y:3350},{n:'glRocks',x:3070,y:3390}],
  clearings:[[5300,1880,170],[5300,1650,140],[5560,1180,280],[4930,1350,200],[3600,2700,200],[2560,1880,230],[2150,3650,220],[1500,2430,170],[4400,3380,150]],
  warps:ex(['N','E','S','W'])});

/* ---------- 2C Mushroom Forest (Lv 15–16): giant mushrooms grow among the trees; a fairy ring glade, a hermit's hut by a little
   pool. The west exit is a cave in a mushroom-topped hillside (down into the Beast Den). ---------- */
const C_CH=chain([330,2620],CAVE);
M.aztF6=base({name:'ป่าเห็ด Mushroom Forest',lv:'15–16',seed:9530,mood:'cloud',
  groves:{set:['foShroomRed','foTreeM','foShroomBrown','foOakL','foShroomOrange','foTreeClump','foShroomRed','foBeech'],thr:.66,dens:.85},
  border:{set:['foOakL','foShroomBrown','foTreeClump','foShroomRed','foBeech','foTreeM'],band:300},
  treeLitter:{set:['foShroomGlow','glMushroom','foShroomGlow'],p:.09,v:[.7,.95]},
  edge:['foFern','foShroomGlow','foBush','foGrass','foShroomGlow','foBerryBush'],
  patches:[{tex:'foLeaves',scale:560,thr:.58,soft:.08,a:.85},
    {tex:'foTrail',scale:200,thr:-9,soft:.1,a:.85,near:[[5230,1620,260,130]]}],
  woods:[{p:[0,1850,1300,1900,1420,2250,1300,2520,1000,2540,720,2565,420,2590,0,2610],m:110},
         {p:[0,0,3300,0,3250,600,2600,950,1700,1050,800,1000,0,1100],m:180},
         {p:[3950,0,7200,0,7200,1150,6400,1100,5800,900,4700,800,4200,600],m:180},
         {p:[4200,4100,5400,3700,6600,3800,7200,3600,7200,5400,4100,5400],m:180},
         {p:[0,3200,1300,3150,2300,3500,2850,4300,2700,5400,0,5400],m:180}],
  lakes:[{x:5700,y:1760,rx:190,ry:110}],
  lakeBank:{set:['foFern','foIrises','foGrass','foShroomGlow','foIrises'],sp:110,skip:.3,off:[8,24]},
  vign:{n:44,sp:500,strict:1,sets:[...VG,
    {main:['foShroomOrange','foShroomBrown'],set:['foShroomGlow','glMushroom','foFern'],k:[2,4],r:95,open:.12},
    {main:['foShroomGlow'],set:['foShroomGlow','glMushroom','foFern'],k:[3,5],r:80,forest:[.02,.16]},
    {main:['foShroomFlat'],set:['foShroomGlow','foFern','foGrass'],k:[2,3],r:100,open:.06}]},
  trails:[[[3600,180],[3480,900],[3680,1700],[3540,2500],[3600,2900]],
          [[3600,2900],[3720,3700],[3480,4500],[3600,5220]],
          [[3600,2900],[4500,2820],[5400,2960],[6300,2780],[7020,2700]],
          [[3600,2900],[2700,2820],[1900,2900],[1250,2790],[C_CH.mk.warp[0],C_CH.mk.warp[1]+14]],
          [[4500,2820],[4900,2200],[5270,1690]],
          [[2700,2820],[2600,2300],[2520,1960]]],
  land:[...C_CH.land,
    /* the hillside over the cave: a red mushroom and trees on top of it */
    {n:'foShroomRed',x:600,y:2505},{n:'foTreeM',x:900,y:2495},{n:'foOakL',x:300,y:2520},{n:'foFern',x:1080,y:2660},{n:'foShroomGlow',x:470,y:2680},
    {n:'foFairyRing',x:2500,y:1850},{n:'foShroomFlat',x:2930,y:1640},{n:'foShroomGlow',x:2250,y:1760},
    /* the hermit's hut, its yard on the door side, a little pool with glowing mushrooms */
    {n:'foHut',x:5050,y:1480},{n:'foShroomGlow',x:5580,y:1620},{n:'foShroomGlow',x:5860,y:1890},{n:'glStump',x:5330,y:1700},{n:'glLog',x:5420,y:1580},
    {n:'foShelfLog',x:2000,y:3600},{n:'foShelfLog',x:5600,y:3900},{n:'glSign',x:3480,y:2820}],
  clearings:[[C_CH.mk.warp[0],C_CH.mk.warp[1]+20,200],[2500,1870,240],[5230,1600,290],[3600,2900,200],[2000,3620,160]],
  warps:ex(['N','E','S','W'],{W:{x:C_CH.mk.warp[0],y:C_CH.mk.warp[1]}})});

/* ---------- 2D Forest Falls (Lv 17–18): a waterfall comes down from the high forest in the north-west; its stream winds south and
   west out of the map. Two long plank bridges cross to a fisher's hut on the far bank. The north exit climbs a ramp onto the high
   forest (to Elderroot); the south exit is a cave in a hillside (down into the Beast Den). ---------- */
const D_FALLS=chain([1400,1000],['foFallsBig']),D_TER=chainAt(TER,6,[4514,1560]),D_CAVE=chain([3400,4760],CAVE);
const RV=[[1540,980],[1565,1300],[1470,1700],[1560,2100],[1820,2450],[1930,2850],[1800,3250],[1500,3600],[1100,3900],[650,4120],[200,4260],[-250,4380]];
const D_B1=bridge(along(RV,1350),dirAt(RV,1350),185,100),D_B2=bridge(along(RV,2630),dirAt(RV,2630),185,100);
M.aztF2=base({name:'น้ำตกกลางป่า Forest Falls',lv:'17–18',seed:9540,mood:'jungle',
  river:{p:RV,w:170,wv:.15,bankW:18,face:12,tex:'foStream',bank:'foTrail'},
  bridges:[D_B1,D_B2],
  patches:[{tex:'foLeaves',scale:600,thr:.6,soft:.08,a:.85},
    {tex:'foTrail',scale:200,thr:-9,soft:.1,a:.85,near:[[960,2440,250,120]]},
    {tex:'foMossStone',scale:200,thr:-9,soft:.1,a:.9,near:[[4600,1650,180,75],[1840,1240,200,90]]}],
  woods:[{p:[0,0,1560,0,1560,820,1400,960,1150,1100,700,1130,300,1080,0,1150],m:120},
         {p:[1440,0,3800,0,3800,1850,3350,1700,2900,1350,2400,1180,1950,1100,1650,960,1440,820],m:130},
         {p:[5500,0,7200,0,7200,2300,6500,2350,5900,2000,5600,1750,5480,1200],m:160},
         {p:[3100,4250,4450,4230,4520,4520,4250,4720,4000,4745,3800,4700,3500,4745,3250,4720,3080,4520],m:110},
         {p:[0,4550,1200,4350,2400,4300,2950,4650,2900,5400,0,5400],m:150},
         {p:[5200,3950,6300,3650,7200,3450,7200,5400,4750,5400,4950,4650],m:160}],
  vign:{n:40,sp:520,strict:1,sets:[...VG,
    {main:['foIrises'],set:['foIrises','foGrass','foFern'],k:[2,4],r:80,zone:RV.slice(1,-2).map(p=>[p[0],p[1],260,200])}]},
  trails:[[D_TER.mk.top,[4560,1100],[4680,700],[4600,180]],
          [[7020,2700],[6200,2820],[5300,2640],[4400,2800]],
          [[4400,2800],[4560,2250],D_TER.mk.foot],
          [[4400,2800],[4650,3500],[4760,4200],[4600,4790],[4150,4885],[D_CAVE.mk.warp[0],D_CAVE.mk.warp[1]+14]],
          [[4400,2800],[3500,2720],[2700,2600],[2150,2380],[D_B1.b[0]+60,D_B1.b[1]],D_B1.b],
          [D_B1.a,[D_B1.a[0]-60,D_B1.a[1]+10],[1250,2470],[1060,2760],[1100,3050],[1260,3300],[D_B2.a[0]-60,D_B2.a[1]],D_B2.a],
          [[2700,2600],[2450,3100],[2150,3420],[D_B2.b[0]+60,D_B2.b[1]],D_B2.b],
          [[2700,2600],[2300,1800],[1840,1240]]],
  land:[...D_FALLS.land,...D_TER.land,...D_CAVE.land,
    /* trees either side of the falls hide its sides; ferns at its foot */
    {n:'foOakXL',x:1290,y:1030},{n:'foTreeClump',x:1730,y:1015},{n:'foFern',x:1665,y:1070},{n:'foFern',x:1385,y:1075},
    {n:'foRootArch',x:4600,y:1340},
    /* the far bank: the fisher's hut, his fish trap, boat and fishing spot; alders and irises along the stream */
    {n:'foHut',x:800,y:2320},{n:'glStump',x:1000,y:2470},{n:'glLog',x:1080,y:2400},
    at('foFishTrap',along(RV,1700,45)),at('glFishing',along(RV,1880,150)),at('glRowboat',along(RV,2040,170)),
    ...[[800,1],[2300,-1],[3350,1],[3900,-1]].map(([t,sd])=>at('foAlder',along(RV,t,sd*175))),
    ...[[500,1],[1150,-1],[2150,1],[3500,-1]].map(([t,sd])=>at('foRiverRocks',along(RV,t,sd*24))),
    ...[[620,-1],[1500,1],[1950,-1],[2800,1],[3150,-1],[3700,1]].map(([t,sd])=>at('foIrises',along(RV,t,sd*108))),
    at('foDriftLog',along(RV,3050,-130)),
    {n:'brSign',x:D_B1.b[0]+70,y:D_B1.b[1]-40},{n:'brCoil',x:D_B1.a[0]-60,y:D_B1.a[1]+36},{n:'brSign',x:D_B2.b[0]+60,y:D_B2.b[1]-36},
    /* the hillside over the south cave */
    {n:'foOakL',x:3600,y:4640},{n:'foTreeM',x:3950,y:4655},{n:'foShroomRed',x:3780,y:4630},
    {n:'glSign',x:4290,y:2700}],
  clearings:[[4600,1530,170],[4600,1330,130],[4600,420,200],[D_CAVE.mk.warp[0],D_CAVE.mk.warp[1]+20,200],[1840,1230,230],[2150,1580,170],[950,2440,240],[4400,2800,200]],
  warps:ex(['N','E','S'],{N:{x:4600,y:180},S:{x:D_CAVE.mk.warp[0],y:D_CAVE.mk.warp[1]}})});

/* ---------- 2E Deep Forest (Lv 19–20): dark old woods, fireflies; paths from the four exits meet in a glade with an old stone floor
   (the Ahuizotl's lair: its pools open round it). A hollow-tree glade through a root arch, a spirit house in the south-east. ---------- */
M.aztH1=base({name:'ป่าลึก Deep Forest',lv:'19–20',seed:9550,mood:'dark',
  groves:{set:['foOakXL','foOakL','foTreeClump','foFir','foOakL','foTreeClump','foBeech','foOakXL'],thr:.75,dens:.9},
  treeLitter:{set:['foShroomGlow','foShroomGlow','glMushroom'],p:.1,v:[.7,.95]},
  edge:['foFern','foShroomGlow','foBush','foFern','foShroomGlow','foGrass'],
  patches:[{tex:'foLeaves',scale:560,thr:.5,soft:.08,a:.9},
    {tex:'foMossStone',scale:240,thr:-9,soft:.1,a:.9,near:[[3600,2700,330,200]]}],
  woods:[{p:[0,0,3050,0,3000,800,2800,1600,2500,2000,1800,2150,900,2200,0,2150],m:160},
         {p:[4150,0,7200,0,7200,2150,6300,2200,5400,2150,4700,2000,4400,1600,4200,800],m:160},
         {p:[0,3250,900,3200,1800,3250,2600,3400,2850,3800,3050,4500,3100,5400,0,5400],m:160},
         {p:[4100,5400,4150,4500,4350,3800,4600,3400,5400,3250,6300,3200,7200,3250,7200,5400],m:160}],
  vign:{n:36,sp:520,strict:1,sets:[...VG,
    {main:['foShroomGlow'],set:['foShroomGlow','glMushroom','foFern'],k:[3,5],r:80,forest:[.02,.16]}]},
  trails:[[[180,2700],[1000,2620],[1900,2780],[2700,2650],[3600,2700]],
          [[3600,2700],[3500,1800],[3650,900],[3600,180]],
          [[3600,2700],[4500,2780],[5400,2630],[6300,2750],[7020,2700]],
          [[3600,2700],[3700,3600],[3520,4500],[3600,5220]],
          [[1900,2780],[1750,2100],[1600,1500]],
          [[5400,2630],[5550,3300],[5600,3950]]],
  land:[{n:'foTotem',x:3020,y:2530},{n:'foTotem',x:3020,y:2870},
    {n:'foRootArch',x:1650,y:1700},{n:'foHollowXL',x:1560,y:1260},{n:'foFerns',x:1300,y:1500},
    {n:'foLeafGlade',x:5600,y:4050},{n:'foSpirit',x:5610,y:3990},
    {n:'foGiantLog',x:5000,y:2450},{n:'foShelfLog',x:2300,y:3000},{n:'glSign',x:420,y:2600}],
  clearings:[[3600,2700,560],[3540,1450,300],[3600,950,240],[1580,1360,300],[1650,1700,210],[1720,2000,230],[1820,2380,230],[5600,4030,290],[5560,3600,230],[5470,3220,220],[5000,2470,160]],
  warps:ex(['N','E','S','W'])});

/* ---------- 2F Beast Den (Lv 18–20): earth and root walls, straw beds, gnawed bones, claw-marked rocks; tunnels out to Forest Falls
   (north) and the Mushroom Forest (east), stairs down to the Forest King's Lair. ---------- */
const DUN=o=>base(Object.assign({mood:'cave',ground:'foDFloor',W:5000,H:3700,monDens:22,
  border:{set:['foDWallW','foDWallN','foDWallW','foDRootPillar','foDWallW','foDMound'],band:300},
  groves:{set:['foDWallW','foDWallN','foDRootPillar','foDMound','foDWallW','foDCornerIn','foDCornerOut','foDWallN'],thr:.64,dens:.9},openTrees:0,
  edge:['foDShrooms','foDRubble','foDRoots','foDStraw','foDBones','foDShrooms','foDRubble'],edgeN:.06,
  under:['foDRubble','foDStraw','foDRoots'],_decor:[],meadow:[],meadowPatch:null,treeLitter:null,lakes:[],lakeSet:null,lakeBank:null,
  isoAO:NOAO?null:{a:.6,line:.6,col:'30,20,12',tree:.25},sun:NOAO?null:{a:.6},flies:0},o));
M.aztD1a=DUN({name:'ถ้ำสัตว์อสูร Beast Den',lv:'18–20',seed:9560,
  vign:{n:30,sp:460,strict:1,sets:[
    {main:['foDStraw'],set:['foDStraw','foDBones','foDRubble'],k:[2,4],r:90,open:.05},
    {main:['foDShrooms'],set:['foDShrooms','foDRoots','foDRubble'],k:[2,3],r:90,open:.04},
    {main:['foDClawRock'],set:['foDRubble','foDBones','foDStraw'],k:[2,3],r:100,open:.05},
    {main:['foDBones'],set:['foDBones','foDStraw','foDRubble'],k:[2,3],r:90,open:.05}]},
  trails:[],
  land:[
    /* the way out north and east: tunnels in the earth wall, torches either side */
    {n:'foDTunnel',x:2500,y:370},{n:'foDTorch',x:2350,y:440},{n:'foDTorch',x:2650,y:440},
    {n:'foDTunnel',x:4640,y:1740},{n:'foDTorch',x:4490,y:1810},{n:'foDTorch',x:4790,y:1800},
    /* the stairs down to the lair, a horned skull as a warning */
    {n:'glDStairs',x:880,y:3060},{n:'foDTorch',x:760,y:3130},{n:'foDTorch',x:1000,y:3130},{n:'foDSkull',x:1220,y:3060},
    /* the dens: straw beds, eggs, bones, claw-marked rocks, roots through the ceiling */
    {n:'foDRootArch',x:2500,y:2250},{n:'foDEggs',x:3800,y:2900},{n:'foDStraw',x:3700,y:2960},{n:'foDStraw',x:3900,y:2990},
    {n:'foDClawRock',x:1500,y:1300},{n:'foDBones',x:1650,y:1380},{n:'foDRoots',x:3400,y:1200},{n:'foDShrooms',x:3550,y:1260},
    {n:'foDMound',x:2150,y:1700},{n:'foDMound',x:2880,y:1720},{n:'foDBones',x:2500,y:1600},
    /* light in the dark: torches at the root arch, glowing mushrooms by the dens */
    {n:'foDTorch',x:2330,y:2310},{n:'foDTorch',x:2670,y:2310},
    {n:'foDShrooms',x:1400,y:2420},{n:'foDShrooms',x:3300,y:2050},{n:'foDShrooms',x:3950,y:1150},{n:'foDShrooms',x:1750,y:1020},{n:'foDShrooms',x:4100,y:2950}],
  clearings:[[2500,520,250],[4560,1880,250],[880,3200,260],[2500,1800,420],[2500,2600,250],[3800,2950,200]],
  start:[2500,1900],
  warps:[{id:'gN',x:2500,y:470,to:'aztF2',at:'gS',label:''},{id:'gE',x:4600,y:1860,to:'aztF6',at:'gW',label:''},
         {id:'down',x:880,y:3200,to:'aztD1b',at:'up',label:'ชั้น 2'}]});

/* ---------- 2X Forest King's Lair (boss room, Lv 20): a great nest at the head of the hall, root pillars, bones and a horned skull ---------- */
M.aztD1b=DUN({name:'รังราชาแห่งป่า Forest King\'s Lair',lv:'20',seed:9570,W:3600,H:2700,monDens:14,
  groves:{set:['foDWallW','foDWallN','foDRootPillar'],thr:.8,dens:.9},
  vign:{n:10,sp:420,strict:1,sets:[
    {main:['foDStraw'],set:['foDStraw','foDBones'],k:[2,3],r:80,open:.04},
    {main:['foDShrooms'],set:['foDShrooms','foDRubble'],k:[2,3],r:80,open:.04}]},
  trails:[],
  land:[...wall(1310,['foDWallW','foDRootPillar','foDWallW'],[520,535,520]),
    {n:'foDNest',x:1800,y:720},{n:'foDSkull',x:1320,y:860},{n:'foDEggs',x:2290,y:830},{n:'foDStraw',x:1600,y:950},{n:'foDStraw',x:2050,y:960},
    {n:'foDRootPillar',x:1150,y:1300},{n:'foDRootPillar',x:2450,y:1300},{n:'foDRootPillar',x:1150,y:1950},{n:'foDRootPillar',x:2450,y:1950},
    {n:'foDBones',x:1050,y:1150},{n:'foDBones',x:2560,y:1060},{n:'foDBones',x:1400,y:2050},{n:'foDBones',x:2300,y:2120},
    {n:'foDClawRock',x:880,y:1700},{n:'foDClawRock',x:2720,y:1620},{n:'foDRoots',x:620,y:1250},{n:'foDRoots',x:3000,y:1700},
    {n:'glDStairs',x:1800,y:2330},
    {n:'foDTorch',x:1100,y:1560},{n:'foDTorch',x:2500,y:1560},{n:'foDTorch',x:1640,y:2400},{n:'foDTorch',x:1960,y:2400}],
  clearings:[[1800,1450,520],[1800,2420,240],[1800,840,330]],
  start:[1800,2200],
  warps:[{id:'up',x:1800,y:2440,to:'aztD1a',at:'down',label:'ชั้น 1'}]});
})();
