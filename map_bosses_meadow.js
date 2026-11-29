/* =====================================================================
   MEADOW MAP BOSS (World V1 biome 01) — script for map_boss_kit.js. Design: BOULDERPAW_TH.md.
   · Boulderpaw อุ้งผา — slot 1X 'Stone Shrine' (map cata2, behind the dungeon 1F), design Lv 10, the FIRST boss a new player meets
     (owner 2026-11-29 18:23 'ตัวใหม่ก็ได้'). The shrine's stone guardian bear woke up in pain when a shard of the Great Totem stuck
     in its back. It teaches the colour language one piece at a time:
       paw swipe (red cone, step aside) · ground slam (red circle round it, walk out) ·
       CHARGE (signature): a red line toward the hero → it rams along it. A standing stone (glows gold ◎ while it is in the line)
       between the hero and the bear takes the hit → the stone breaks and the bear is DIZZY 6 s (window: DEF 0, every hit lands);
       a wall → dizzy 3 s; the stone grows back after 18 s.
       Phase < 70 %: SHRINE ROAR — a gold cast bar 4 s (empty the KO gauge to break it) or stand in a sunbeam (blue ✓) when it ends.
       Phase < 40 %: CRYSTAL SPROUTS — 2 gold ◎ crystals grow out of the floor; break them before they are full (9 s) or the bear
       eats their light: heals and gets Stone Hide (DEF ×3) for 8 s.
   · Body = stand-in 'Runestone Golem' until the owner's 2.5D sheets arrive (prompts sent 2026-11-29, BOULDERPAW_TH.md §5);
     the room props are drawn by code until their pictures are cut (BP_ART below).
   ===================================================================== */
(function(){
const M=window.MBK;if(!M)return;
const T2=Math.PI*2,G=M.g,lv=e=>M.lvOf(e);
const BP={pawR:135,pawHalf:.95,slamR:165,chL:560,chW:84,chV:600,stR:30,ring:250,nStone:4,regrow:18,safeR:60,cryN:2,cryGrow:9,hide:8};
/* painted props (assets/bosses/meadow/bp_<name>.webp, cut from the owner's props sheet) — list a name here once its picture exists */
const BP_ART={},BP_HAVE=window.BP_HAVE||[];
for(const n of BP_HAVE){const im=new Image();im.src=`assets/bosses/meadow/bp_${n}.webp`;BP_ART[n]=im;}
const art=n=>{const im=BP_ART[n];return im&&im.complete&&im.naturalWidth?im:null;};
const HINT='หลบวงแดง · เส้นแดง = มันจะพุ่ง: ยืนให้แท่นหินอยู่ระหว่างเรากับหมี → ชนหินแล้วมึน ตีได้เต็มที่';

/* ---------------- standing stones (solid props; the charge breaks on them) ---------------- */
function drawStone(q,x,y,t){const s=.35+.65*(q.grow<1?1-Math.pow(1-q.grow,3):1),hot=q.hot>0,pul=.5+.5*Math.sin(gameTime*10);
  G.shadow(x,y+2,34,.3);
  if(hot){ctx.save();ctx.translate(x,y);ctx.scale(1,K);ctx.lineWidth=4;ctx.strokeStyle=`rgba(255,200,60,${.6+.4*pul})`;ctx.beginPath();ctx.arc(0,0,BP.stR+10,0,T2);ctx.stroke();ctx.restore();G.glow(x,y-40*s,52,'#ffd23a',.3+.2*pul);}
  const im=art('stone');
  if(im){const h=96*s,w=h*im.naturalWidth/im.naturalHeight;ctx.drawImage(im,x-w/2,y-h*.94,w,h);}
  else{const H=82*s,W=22;
    G.ell(x,y,W+12,9,'#6f9a4e');                                                     /* moss ring */
    G.poly([[x-W,y],[x-W*1.05,y-H*.55],[x-W*.7,y-H*.92],[x+W*.1,y-H],[x+W*.8,y-H*.84],[x+W,y-H*.4],[x+W*.9,y]],'#93a2b6','#2e2a34',2.4);
    G.poly([[x+W*.1,y-H],[x+W*.8,y-H*.84],[x+W,y-H*.4],[x+W*.9,y],[x+W*.25,y]],'rgba(70,82,104,.45)');
    ctx.save();ctx.strokeStyle='rgba(216,180,90,.85)';ctx.lineWidth=2;ctx.beginPath();for(let i=0;i<26;i++){const a=i*.55,r=2+i*.42;ctx.lineTo(x-3+Math.cos(a)*r,y-H*.55+Math.sin(a)*r);}ctx.stroke();
    ctx.beginPath();ctx.moveTo(x-W*.6,y-H*.22);for(let i=1;i<6;i++)ctx.lineTo(x-W*.6+i*W*.24,y-H*.22+(i%2?-6:0));ctx.stroke();ctx.restore();
    for(let i=0;i<5;i++){const a=q.seed+i*1.3;G.ell(x+Math.cos(a)*(W+6),y+Math.sin(a)*5+1,2.6,2,'#fffbe8','#8a8070',.8);}}
  if(hot)G.text(x,y-96*s,'◎',16,'#ffd23a');}
function stone(e,x,y){return M.prop(e,{kind:'stone',x,y,r:BP.stR,solid:1,cover:1,layer:'sorted',grow:0,hot:0,seed:Math.random()*9,fadeT:.3,
  update(q,dt){q.grow=Math.min(1,q.grow+dt*1.4);if(q.hot>0)q.hot-=dt;},draw(q,x,y,t){drawStone(q,x,y,t);}});}
const free=(x,y,r)=>!curMap||![[0,0],[r,0],[-r,0],[0,r*.6],[0,-r*.6]].some(([dx,dy])=>mapBlockedW(x+dx,y+dy));
function placeStones(e){const h=e.mb.home;let n=0;
  for(let i=0;i<BP.nStone;i++){const a=Math.PI/4+i*Math.PI/2;for(const R of [BP.ring,BP.ring-40,BP.ring+40,BP.ring-80]){const x=h.x+Math.cos(a)*R,y=h.y+Math.sin(a)*R*.8;if(free(x,y,BP.stR+6)){stone(e,x,y).grow=1;n++;break;}}}
  return n;}
function rubble(x,y,col){for(let i=0;i<16;i++)emit({type:'ember',x:x+rnd(-12,12),y:y+rnd(-6,6),z:rnd(10,60),vx:rnd(-170,170),vy:rnd(-110,110),vz:rnd(90,250),drag:1.4,grav:560,life:rnd(.5,.95),size:rnd(2.4,4),size1:.8,color:col||(Math.random()<.6?'#93a2b6':'#6f9a4e')});
  if(typeof dustPuff==='function')dustPuff(x,y,12,'#b8b0a0',110,14);addFx(new GRing({x,y,r0:6,r1:80,w:9,color:'#e8e0cc',life:.38}));if(typeof shake==='function')shake(3);}
/* the first standing stone in the charge line (x,y,phi,len,w) */
function firstStone(e,s){let best=null,bu=1e9;const c=Math.cos(s.phi),n=Math.sin(s.phi);for(const q of M.props(e,'stone')){if(q.grow<.6)continue;const dx=q.x-s.x,dy=q.y-s.y,u=dx*c+dy*n,v=Math.abs(-dx*n+dy*c);
  if(u>0&&u<s.len+q.r&&v<s.w/2+q.r*.8&&u<bu){bu=u;best=q;}}return best;}

/* ---------------- moves ---------------- */
function pose(e,T){e.atk=T;e.face=player.x>=e.x?1:-1;}
function hitPose(e){e.atk=0;e._hitT=gameTime;}
function paw(e){const phi=M.angTo(e,player);pose(e,.8);
  M.act(e,{T:.9,start(e){M.strike(e,{shape:{k:'cone',x:e.x,y:e.y,r:BP.pawR,phi,half:BP.pawHalf},T:.75,mul:1.2,boomKind:'quiet',onFire(){hitPose(e);dustPuff(e.x+Math.cos(phi)*70,e.y+Math.sin(phi)*70,6,'#b8b0a0',70,10);}});}});}
function slam(e){pose(e,1.2);
  M.act(e,{name:'ทุบพื้น',T:1.35,start(e){M.strike(e,{shape:{k:'circle',x:e.x,y:e.y,r:BP.slamR},T:1.15,mul:1.8,push:70,boomCol:'#e8e0cc',onFire(){hitPose(e);rubble(e.x,e.y,'#93a2b6');}});}});}
function charge(e){const b=e.mb;let phi=M.angTo(e,player);const s={k:'rect',x:e.x,y:e.y,phi,len:BP.chL,w:BP.chW,off:0};
  if(!b.seenCh){b.seenCh=1;M.banner('พุ่งชน! ล่อให้ชนแท่นหิน','blue',2);}
  M.hint(e,'เส้นแดง = ทางพุ่ง — ให้แท่นหิน (◎ เรืองทอง) อยู่ระหว่างเรากับหมี');
  M.act(e,{name:'🐻 พุ่งชน',T:3,unstop:1,
    start(e,a){pose(e,1.3);a.w=M.strike(e,{shape:s,T:1.3,noHit:1,boom:0,
      track(w){if(w.t<.55){phi=M.angTo(e,player);s.phi=phi;s.x=e.x;s.y=e.y;e.face=Math.cos(phi)>=0?1:-1;}const q=firstStone(e,s);for(const p of M.props(e,'stone'))if(p===q)p.hot=.08;}});},
    step(e,a,dt){if(!a.go){if(a.t<a.w.life)return;a.go=1;a.d=0;a.phi=s.phi;e.atk=0;}
      const c=Math.cos(a.phi),n=Math.sin(a.phi),v=BP.chV*(b.enr?1.15:1),N=Math.max(1,Math.ceil(v*dt/12)),st=v*dt/N;
      for(let i=0;i<N;i++){const nx=e.x+c*st,ny=e.y+n*st;
        const q=M.props(e,'stone').find(q=>q.grow>=.6&&Math.hypot(nx-q.x,ny-q.y)<q.r+e.r*.8);
        if(q){crash(e,q);return;}
        if(curMap&&mapBlockedW(nx,ny)){wall(e);return;}
        e.x=nx;e.y=ny;a.d+=st;
        if(!a.hp&&player.hp>0&&Math.hypot(player.x-e.x,player.y-e.y)<e.r+30){a.hp=1;if(M.hit(e,2.2,{push:110,from:a.phi,cc:['air',.6]}))M.fail(e,'โดนพุ่งชน');}}
      if(Math.random()<.6)dustPuff(e.x,e.y,2,'#b8b0a0',70,9);
      if(a.d>=BP.chL){a.T=a.t;}},
    end(e){e.atk=0;M.hint(e,HINT);}});}
function crash(e,q){const b=e.mb;q.dead=1;rubble(q.x,q.y);(b.re=b.re||[]).push({x:q.x,y:q.y,t:BP.regrow});
  M.say(e,'ชนแท่นหิน! มึน','#ffe08a',20);M.window(e,6,'ชนหิน! หมีมึน');M.hint(e,HINT);}
function wall(e){rubble(e.x,e.y,'#8a8070');M.say(e,'ชนกำแพง!','#ffe08a',18);M.window(e,3,'ชนกำแพง');M.hint(e,HINT);}
/* phase 2: shrine roar — break it with KO, or stand in a sunbeam */
function roar(e){const b=e.mb,pts=[];
  for(let k=0;k<30&&pts.length<3;k++){const a=Math.random()*T2,R=rnd(150,300),x=b.home.x+Math.cos(a)*R,y=b.home.y+Math.sin(a)*R*.8;
    if(free(x,y,BP.safeR*.6)&&pts.every(p=>Math.hypot(p[0]-x,p[1]-y)>BP.safeR*2.4))pts.push([x,y]);}
  if(!b.seenRoar){b.seenRoar=1;M.banner('คำรามศาลเจ้า! เข้าแสงแดด ✓ หรือขัดด้วยเกจ KO','gold',2.4);}
  M.hint(e,'แถบทอง = ขัดได้ (ทำเกจ KO ให้หมด) · หรือยืนในวงฟ้า ✓ (แสงแดดจากหลังคา) ตอนแถบเต็ม');pose(e,4);
  M.act(e,{name:'🌞 คำรามศาลเจ้า',T:4,brk:Math.round(lv(e)*3),
    start(e,a){a.safe=pts.map(([x,y])=>{M.safe({k:'circle',x,y,r:BP.safeR},4);return beam(e,x,y,4.2);});},
    end(e,a){hitPose(e);const ok=pts.some(([x,y])=>Math.hypot(player.x-x,player.y-y)<=BP.safeR+10);
      addFx(new GRing({x:e.x,y:e.y,r0:20,r1:520,w:16,color:'#ffe9b0',life:.55}));if(typeof shake==='function')shake(4);
      if(!ok&&player.hp>0&&M.hit(e,2.4,{magic:1,cc:['stun',1.1]}))M.fail(e,'โดนคำรามศาลเจ้า');M.hint(e,HINT);},
    broken(e,a){for(const q of a.safe||[])q.dead=1;M.hint(e,HINT);},
    cancel(e,a){for(const q of a.safe||[])q.dead=1;e.atk=0;}});}
function beam(e,x,y,life){return M.prop(e,{kind:'beam',x,y,layer:'top',life,fadeT:.4,
  draw(q,x,y,t){const k=Math.min(1,t/.35),H=260,w=BP.safeR*1.05;ctx.save();ctx.globalCompositeOperation='lighter';
    const g=ctx.createLinearGradient(x,y-H,x,y);g.addColorStop(0,'rgba(255,240,190,0)');g.addColorStop(.6,`rgba(255,236,170,${.16*k})`);g.addColorStop(1,`rgba(255,246,210,${.3*k})`);
    ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(x-w*.55,y-H);ctx.lineTo(x+w*.55,y-H);ctx.lineTo(x+w,y);ctx.lineTo(x-w,y);ctx.closePath();ctx.fill();
    for(let i=0;i<3;i++){const py=y-((t*40+i*80)%H);G.ell(x+Math.sin(t*2+i)*w*.4,py,1.6,1.6,`rgba(255,250,220,${.7*k})`);}ctx.restore();}});}
/* phase 3: crystal sprouts (gold parts) */
function drawCrystal(p,x,y,t){const g=p.data.g||0,s=.35+.65*g,pul=.5+.5*Math.sin(t*(4+g*8));
  G.shadow(x,y+2,24*s,.28);G.glow(x,y-24*s,40*s,'#7fd8ff',.25+.25*g*pul);
  const im=art(g>=.6?'crystal':'sprout');
  if(im){const h=(g>=.6?70:42)*s,w=h*im.naturalWidth/im.naturalHeight;ctx.drawImage(im,x-w/2,y-h*.95,w,h);}
  else for(const [dx,dy,w,h] of [[-10,1,12,44],[8,2,11,58],[1,5,9,34],[-4,-2,8,26]]){const H=h*s,bx=x+dx*s,by=y+dy*.6;
    G.poly([[bx-w*.5,by],[bx-w*.6,by-H*.55],[bx,by-H],[bx+w*.6,by-H*.6],[bx+w*.5,by]],'#bfe9ff','#2a5a8a',2);
    G.poly([[bx,by-H],[bx+w*.6,by-H*.6],[bx+w*.5,by],[bx+w*.08,by]],'rgba(70,150,220,.45)');
    ctx.strokeStyle='rgba(255,255,255,.85)';ctx.lineWidth=1.4;ctx.beginPath();ctx.moveTo(bx-w*.25,by-H*.5);ctx.lineTo(bx-w*.05,by-H*.85);ctx.stroke();}
  /* growth ring: fills as it ripens */
  ctx.save();ctx.translate(x,y);ctx.scale(1,K);ctx.lineWidth=3;ctx.strokeStyle='rgba(20,40,70,.55)';ctx.beginPath();ctx.arc(0,0,30,0,T2);ctx.stroke();
  ctx.strokeStyle='#ff6a4a';ctx.beginPath();ctx.arc(0,0,30,-Math.PI/2,-Math.PI/2+T2*g);ctx.stroke();ctx.restore();}
function crystals(e){const b=e.mb,lvl=lv(e);pose(e,.9);M.say(e,'ผลึกงอก!','#9fe0ff',18);
  if(!b.seenCry){b.seenCry=1;M.banner('ผลึกงอกจากพื้น! ทุบ ◎ ก่อนมันโตเต็ม','gold',2.2);}
  M.hint(e,'ทุบผลึก ◎ ก่อนวงแดงรอบมันเต็ม — ถ้าโตเต็ม หมีจะกินแสง ฟื้นเลือด + หนังหิน');
  M.act(e,{name:'ผลึกงอก',T:.9,start(e){rubble(e.x,e.y,'#bfe9ff');
    let n=0;for(let k=0;k<30&&n<BP.cryN;k++){const a=Math.random()*T2,R=rnd(140,270),x=b.home.x+Math.cos(a)*R,y=b.home.y+Math.sin(a)*R*.8;if(!free(x,y,26))continue;
      if(M.parts(e,'crystal').some(p=>Math.hypot(p.x-x,p.y-y)<90))continue;
      M.part(e,{x,y,hp:Math.round(e.maxHp*.035),name:'Shrine Crystal',th:'ผลึกศาลเจ้า',kind:'crystal',r:22,h:62,el:'Earth 1',draw:drawCrystal,data:{g:0},
        onBreak(p){if(p.data.fed)return;rubble(p.x,p.y,'#bfe9ff');addFx(new DText({x:p.x,y:p.y,z:70,text:'ผลึกแตก!',color:'#bfe9ff',size:15,life:1.2}));}});
      rubble(x,y,'#bfe9ff');n++;}}});}
function feed(e,p){const b=e.mb;p.data.fed=1;M.breakPart(p);
  const h=Math.round(p.maxHp*2);e.hp=Math.min(e.maxHp,e.hp+h);if(typeof dmgNum==='function')dmgNum(e.x,e.y,MSPR_H(e)+16,h,'heal',{scale:.9});
  b.hide=BP.hide;b.defN=Math.round(b.def0*3);M.defNow(e);M.say(e,'กินแสงผลึก! หนังหิน','#9fe0ff',18);M.fail(e,'ปล่อยผลึกโตเต็ม');
  addFx(new GRing({x:p.x,y:p.y,r0:4,r1:60,w:6,color:'#bfe9ff',life:.35}));}

/* ---------------- the boss ---------------- */
M.def('boulderpaw',{R:520,see:320,spd:55,reach:90,hpMul:1.25,enrage:300,r:40,size:1.9,minH:120,spr:'Runestone Golem',
  cry:'กรรร… โฮก!!',intro:'อุ้งผา ผู้พิทักษ์วิหารศิลา — ล่อให้มันพุ่งชนแท่นหิน แล้วตีตอนมันมึน',
  cd0:{paw:1,slam:4,charge:6,roar:999,cry:999},phases:[.7,.4],
  setup(e,b){e.m=Object.assign({},e.m,{race:'Brute',el:'Earth 1'});b.def0=e.m.def;b.defN=Math.round(b.def0*1.4);M.defNow(e);b.re=[];b.hide=0;placeStones(e);M.hint(e,HINT);},
  phase(e,ph){if(ph===2){M.cd(e,'roar',3);M.banner('ผลึกบนหลังส่องแสง — ระวังคำราม','red',2);}
    if(ph===3){M.cd(e,'cry',2);M.cd(e,'roar',12);M.banner('เจ็บหนัก! ผลึกเริ่มงอกจากพื้น','red',2);}},
  think(e,dt,L){const b=e.mb,p2=b.phase>=2,p3=b.phase>=3;
    if(p3&&M.ready(e,'cry')){M.cd(e,'cry',17);crystals(e);return true;}
    if(p2&&M.ready(e,'roar')){M.cd(e,'roar',p3?20:24);roar(e);return true;}
    if(M.ready(e,'charge')&&L>90&&L<600){M.cd(e,'charge',p2?10:12);charge(e);return true;}
    if(M.ready(e,'slam')&&L<BP.slamR-15){M.cd(e,'slam',p2?6:8);slam(e);return true;}
    if(M.ready(e,'paw')&&L<BP.pawR){M.cd(e,'paw',2.4);paw(e);return true;}
    return false;},
  tick(e,dt){const b=e.mb;
    for(let i=(b.re||[]).length-1;i>=0;i--){const r=b.re[i];r.t-=dt;if(r.t>0)continue;
      if(Math.hypot(player.x-r.x,player.y-r.y)<BP.stR+30||Math.hypot(e.x-r.x,e.y-r.y)<BP.stR+e.r){r.t=1;continue;}
      b.re.splice(i,1);stone(e,r.x,r.y);if(typeof dustPuff==='function')dustPuff(r.x,r.y,8,'#b8b0a0',70,10);}
    for(const p of M.parts(e,'crystal')){p.data.g=Math.min(1,(p.data.g||0)+dt/BP.cryGrow);p.h=62*(.35+.65*p.data.g);if(p.data.g>=1&&b.win<=0)feed(e,p);}
    if(b.hide>0){b.hide-=dt;if(b.hide<=0){b.defN=Math.round(b.def0*1.4);M.defNow(e);}}},
  winEnd(e){M.hint(e,HINT);},
  reset(e){const b=e.mb;b.re=[];b.hide=0;},
  dead(e){if(typeof chatLog==='function')chatLog('sys','🐻 <b style="color:#9fe0ff">อุ้งผา</b> สงบลง — ผลึกโทเท็มหลุดออกจากหลังมัน แสงในตาดับลงอย่างสงบ');}});
})();
