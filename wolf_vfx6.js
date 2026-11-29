/* Wolf effects v6 (owner 2026-11-29 'สกิลพวกนี้ใช้ vfx svg ทำได้ไหม แบบสกิล blizzard' → 'ต่อ'):
   the five skills that played the owner's flat video clips are drawn BY CODE now, in the Blizzard (CStorm) way:
   solid glowing shapes, gradient bodies, particles, ground half / top half so characters stand inside.
     Tempest Field      S6Tempest  dark storm floor + rune ring + crawling floor arcs + storm-cloud canopy with flashes + cloud-to-ground bolts
     Ragnarok's Judgment S6Ragna   frost floor + big rune ring + a turning cloud vortex with a glowing eye (Mjolnir falls from it) + snow spiral + crystals
     Mjolnir landing    mjolnir()  sky bolt + white dome + stone crater (VK.groundBreak cold) + crystal ring + ground lightning forks + shards / smoke
     Ice Prison         S6Prison   frost floor + ice ring band + a cage of crystal pillars (each its own sorted piece) + falling snow; shatters when the prison ends
     Shatter Pulse      shatterWave() flash + rings + frost floor wave + crystals bursting outward + shards
   Hooks are the same wV3.* functions the clips used, so gameplay (damage, timing, the per-hit strikes) is untouched.
   ?wclip=1 = the owner's old clips again. Uses the shared kit window.VK of wolf_vfx3.js. */
(()=>{
if(typeof CHAR==='undefined'||CHAR!=='wolf'||/[?&]wclip=1/.test(location.search)||!window.VK||!window.wV3)return;
const {G,sys,tx,crys,eOut,cl,R_,CRing,groundBreak}=window.VK,W3=window.wV3,TAU=Math.PI*2;
const rnd01=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x);};
/* jagged line points between two screen points */
const jag=(ax,ay,bx,by,n,amp)=>{const p=[[ax,ay]],dx=bx-ax,dy=by-ay,L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;for(let i=1;i<n;i++){const q=i/n,o=(Math.random()-.5)*2*amp*Math.sin(Math.PI*q);p.push([ax+dx*q+nx*o,ay+dy*q+ny*o]);}p.push([bx,by]);return p;};
const line=(p)=>{ctx.beginPath();p.forEach((q,i)=>i?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]));};
/* a bolt: wide additive glow, coloured body, white core */
const boltDraw=(p,w,a,col)=>{ctx.save();ctx.lineCap='round';ctx.lineJoin='round';ctx.globalCompositeOperation='lighter';
  ctx.globalAlpha=a*.35;ctx.strokeStyle=col;ctx.lineWidth=w*4;line(p);ctx.stroke();ctx.globalAlpha=a*.9;ctx.lineWidth=w*1.6;line(p);ctx.stroke();
  ctx.globalAlpha=a;ctx.strokeStyle='#ffffff';ctx.lineWidth=w*.7;line(p);ctx.stroke();ctx.restore();};
/* small angular rune glyphs (no letters): a stem + 1–2 strokes, seeded */
const GLY=Array.from({length:16},(_,i)=>{const s=[[0,-1,0,1]],n=1+(rnd01(i)>.5?1:0);for(let k=0;k<n;k++){const y0=-1+rnd01(i*3+k)*1.2,sd=rnd01(i*7+k)>.5?1:-1;s.push([0,y0,sd*.7,y0+.55*(rnd01(i*5+k)>.5?1:-1)]);}if(rnd01(i*11)>.6)s.push([-.55,.2,.55,.2]);return s;});
const runeRing=(x,y,R,rot,a,col,n,glyR)=>{const [cx,cy]=P(x,y,0);ctx.save();ctx.translate(cx,cy);ctx.scale(1,K);ctx.globalCompositeOperation='lighter';ctx.lineCap='round';
  for(const [r,w,al] of [[R,9,.18],[R,3,.8],[R*.8,2,.55]]){ctx.globalAlpha=a*al;ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();ctx.arc(0,0,r,0,TAU);ctx.stroke();}
  ctx.globalAlpha=a*.9;ctx.strokeStyle='#ffffff';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(0,0,R,0,TAU);ctx.stroke();
  const gr=glyR||R*.9,gs=Math.max(5,R*.055);for(let i=0;i<n;i++){const an=rot+i/n*TAU;ctx.save();ctx.rotate(an);ctx.translate(gr,0);ctx.rotate(Math.PI/2);
    ctx.globalAlpha=a*.35;ctx.strokeStyle=col;ctx.lineWidth=5;for(const s of GLY[i%16]){ctx.beginPath();ctx.moveTo(s[0]*gs,s[1]*gs);ctx.lineTo(s[2]*gs,s[3]*gs);ctx.stroke();}
    ctx.globalAlpha=a;ctx.strokeStyle='#eaf8ff';ctx.lineWidth=1.8;for(const s of GLY[i%16]){ctx.beginPath();ctx.moveTo(s[0]*gs,s[1]*gs);ctx.lineTo(s[2]*gs,s[3]*gs);ctx.stroke();}ctx.restore();}
  ctx.restore();};
/* flat soft disc on the floor */
const floorDisc=(x,y,R,stops,a)=>{const [cx,cy]=P(x,y,0);ctx.save();ctx.globalAlpha=a;ctx.translate(cx,cy);ctx.scale(1,K);const g=ctx.createRadialGradient(0,0,0,0,0,R);stops.forEach(s=>g.addColorStop(s[0],s[1]));ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,R,0,TAU);ctx.fill();ctx.restore();};
const sprite=(im,x,y,z,w,a,add,rot)=>{const [px,py]=P(x,y,z),h=w*im.height/im.width;ctx.save();ctx.globalAlpha=Math.max(0,Math.min(1,a));if(add)ctx.globalCompositeOperation='lighter';ctx.translate(px,py);if(rot)ctx.rotate(rot);ctx.drawImage(im,-w/2,-h/2,w,h);ctx.restore();};
const fadeIO=(t,life,fi,fo)=>Math.max(0,Math.min(1,t/fi,(life-t)/fo));
const emit=(o,key,rate,dt,f)=>{o[key]=(o[key]||0)+dt*rate;while(o[key]>=1){o[key]--;f();}};

/* ============ Tempest Field ============ */
class S6Tempest{constructor(o){Object.assign(this,{t:0,life:4,R:180,H:175,front:0},o);this.layer=this.front?'top':'ground';
    if(!this.front){this.arcs=[];this.flash=[];this.bolts=[];this.pf=Array.from({length:15},(_,i)=>({a:i/15*TAU+R_(-.2,.2),r:R_(.45,1.02),z:R_(-12,12),s:R_(.5,.72),v:i%4,ph:R_(0,6)}));
      const f=new S6Tempest(Object.assign({},o,{front:1}));f.m=this;addFx(f);}}
  update(dt){this.t+=dt;if(this.front)return this.t<this.life;const X=this.x,Y=this.y,R=this.R,live=this.t<this.life-.4;
    if(!this.gs){this.gs=sys('ground');this.ts=sys('top');G.flare(this.ts,X,Y,20,R*1.4,'#7fc4ff',.35);G.ring(this.gs,X,Y,R*.2,R*1.15,'#9fd8ff',.45);}
    this.gs.keep=this.ts.keep=this.t+.2;
    for(const a of this.arcs){a.t+=dt;a.k+=dt;if(a.k>.05){a.k=0;a.p=jag(a.ax,a.ay,a.bx,a.by,7,a.amp);}}this.arcs=this.arcs.filter(a=>a.t<a.life);
    for(const f of this.flash)f.t+=dt;this.flash=this.flash.filter(f=>f.t<f.life);
    for(const b of this.bolts){b.t+=dt;b.k+=dt;if(b.k>.04){b.k=0;b.p=jag(b.ax,b.ay,b.bx,b.by,9,22);}}this.bolts=this.bolts.filter(b=>b.t<b.life);
    if(live){
      emit(this,'ea',9,dt,()=>{const a1=R_(0,TAU),a2=a1+R_(.5,1.6),r1=R*R_(.15,.95),r2=R*R_(.15,.95),[ax,ay]=P(X+Math.cos(a1)*r1,Y+Math.sin(a1)*r1,0),[bx,by]=P(X+Math.cos(a2)*r2,Y+Math.sin(a2)*r2,0);this.arcs.push({ax,ay,bx,by,amp:R_(6,14),t:0,k:1,life:R_(.12,.22),w:R_(1,1.8),p:jag(ax,ay,bx,by,7,10)});});
      emit(this,'ef',4,dt,()=>{const p=this.pf[(Math.random()*this.pf.length)|0];this.flash.push({p,t:0,life:R_(.15,.3),s:R_(.7,1.2)});});
      emit(this,'eb',1.3,dt,()=>{const an=R_(0,TAU),d=R*Math.sqrt(R_(.05,.8)),gx=X+Math.cos(an)*d,gy=Y+Math.sin(an)*d,[bx,by]=P(gx,gy,0),[ax,ay]=P(gx+R_(-30,30),gy+R_(-20,20),this.H);
        this.bolts.push({ax,ay,bx,by,t:0,k:1,life:.18,p:jag(ax,ay,bx,by,9,22)});G.flare(this.ts,gx,gy,6,R*.55,'#8fd0ff',.22);G.sparks(this.ts,gx,gy,4,7,'#cfefff',200,140,.35);});
      emit(this,'ew',36,dt,()=>{const an=R_(0,TAU);this.ts.add({im:tx('core','#8fd0ff'),orb:1,cx:X,cy:Y,ang:an,r:R*R_(.35,1),va:R_(2.2,3.6),vr2:0,z:R_(6,this.H*.8),vz:R_(5,20),s0:R_(4,7),s1:2,life:R_(.35,.6),add:1,str:2.6,fo:.5,a0:.8});});
      emit(this,'ed',6,dt,()=>{const an=R_(0,TAU),d=R*R_(.7,1.05);this.gs.add({im:tx('smoke','#93a6d6|#2b335e',(Math.random()*4)|0),orb:1,cx:X,cy:Y,ang:an,r:d,va:R_(.4,.8),vr2:R_(4,12),z:0,vz:R_(4,10),s0:R*.3,s1:R*.55,life:R_(.9,1.3),fi:.2,fo:.6,a0:.45,rot:R_(0,6)});});}
    return this.t<this.life;}
  draw(){const m=this.front?this.m:this,t=this.t,a=fadeIO(t,this.life,.3,.45),X=this.x,Y=this.y,R=this.R*(.7+.3*eOut(cl(t/.35,0,1)));
    if(!this.front){
      floorDisc(X,Y,R*1.1,[[0,'rgba(6,10,34,.78)'],[.65,'rgba(14,24,72,.6)'],[.92,'rgba(40,90,200,.3)'],[1,'rgba(40,90,200,0)']],a);
      floorDisc(X,Y,R*.55,[[0,'rgba(110,190,255,.3)'],[1,'rgba(110,190,255,0)']],a*(.7+.3*Math.sin(t*9)));
      runeRing(X,Y,R,t*.7,a,'#4aa8ff',14);
      ctx.save();for(const r of m.arcs)boltDraw(r.p,r.w,a*(1-r.t/r.life),'#5fb8ff');ctx.restore();
      for(const b of m.bolts){const k=b.t/b.life;floorDisc(0,0,0,[[0,'#000'],[1,'#000']],0);const [bx,by]=[b.bx,b.by];ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=a*(1-k)*.8;ctx.translate(bx,by);ctx.scale(1,K);
        const g=ctx.createRadialGradient(0,0,0,0,0,40);g.addColorStop(0,'rgba(220,245,255,.9)');g.addColorStop(1,'rgba(80,160,255,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,40,0,TAU);ctx.fill();ctx.restore();}
      return;}
    /* top: the bolts (from the canopy to the floor), then the cloud canopy over everybody's head */
    for(const b of m.bolts)boltDraw(b.p,2.6,a*(1-b.t/b.life),'#6cbcff');
    const H=this.H,rot=t*.28,list=m.pf.map(p=>({p,an:p.a+rot,})).sort((u,v)=>Math.sin(u.an)-Math.sin(v.an));
    for(const q of list){const p=q.p,r=this.R*p.r,px=X+Math.cos(q.an)*r,py=Y+Math.sin(q.an)*r,z=H+p.z+Math.sin(t*1.6+p.ph)*5,w=this.R*p.s*(1+.05*Math.sin(t*2+p.ph));
      sprite(tx('smoke','#56628c|#0f1228',p.v),px,py,z,w,a*1,0,Math.sin(t*.5+p.ph)*.2);}
    for(const f of m.flash){const p=f.p,an=p.a+rot,r=this.R*p.r,k=f.t/f.life;sprite(tx('glow','#a9dcff'),X+Math.cos(an)*r,Y+Math.sin(an)*r,H+p.z,this.R*.7*f.s,a*(1-k)*.9,1);}}}

/* ============ Ragnarok's Judgment ============ */
class S6Ragna{constructor(o){Object.assign(this,{t:0,life:4.3,R:250,H:235,front:0},o);this.layer=this.front?'top':'ground';
    if(!this.front){this.arcs=[];this.flash=[];this.vx=[];for(let arm=0;arm<3;arm++)for(let j=0;j<9;j++)this.vx.push({arm,j,v:(arm*9+j)%4,ph:R_(0,6)});
      const f=new S6Ragna(Object.assign({},o,{front:1}));f.m=this;addFx(f);}}
  update(dt){this.t+=dt;if(this.front)return this.t<this.life;const X=this.x,Y=this.y,R=this.R,H=this.H,live=this.t<this.life-.4;
    if(!this.gs){this.gs=sys('ground');this.ts=sys('top');G.ring(this.gs,X,Y,R*.2,R*1.2,'#bfeeff',.55);G.smoke(this.gs,X,Y,0,10,'#ffffff|#8cc0e8',R*.6,R*.9,1,10);}
    this.gs.keep=this.ts.keep=this.t+.2;
    for(const a of this.arcs){a.t+=dt;a.k+=dt;if(a.k>.05){a.k=0;a.p=jag(a.ax,a.ay,a.bx,a.by,7,a.amp);}}this.arcs=this.arcs.filter(a=>a.t<a.life);
    for(const f of this.flash)f.t+=dt;this.flash=this.flash.filter(f=>f.t<f.life);
    if(live){
      emit(this,'ef',6,dt,()=>{this.flash.push({q:this.vx[(Math.random()*this.vx.length)|0],t:0,life:R_(.15,.3),s:R_(.8,1.4)});});
      emit(this,'ea',5,dt,()=>{/* lightning crawling between two clouds of the vortex */const A=this.vpos(this.vx[(Math.random()*this.vx.length)|0]),B=this.vpos(this.vx[(Math.random()*this.vx.length)|0]),[ax,ay]=P(A[0],A[1],A[2]),[bx,by]=P(B[0],B[1],B[2]);
        if(Math.hypot(bx-ax,by-ay)<R*1.1)this.arcs.push({ax,ay,bx,by,amp:R_(10,22),t:0,k:1,life:R_(.12,.22),w:R_(1.4,2.4),p:jag(ax,ay,bx,by,7,14)});});
      emit(this,'es',80,dt,()=>{const an=R_(0,TAU);this.ts.add({im:tx('flake'),orb:1,cx:X,cy:Y,ang:an,r:R*R_(.5,1.1),va:R_(2.2,3.8),vr2:-R*R_(.25,.5),z:R_(20,H*.85),vz:R_(-30,10),s0:R_(5,10),s1:R_(4,7),life:R_(.8,1.4),fi:.15,fo:.4,rot:R_(0,6),vr:R_(-6,6)});});
      emit(this,'ew',30,dt,()=>{const an=R_(0,TAU);this.ts.add({im:tx('core','#9fdcff'),orb:1,cx:X,cy:Y,ang:an,r:R*R_(.4,1),va:R_(3,5),vr2:-R*.3,z:R_(10,H*.7),vz:R_(5,25),s0:R_(4,7),s1:2,life:R_(.35,.6),add:1,str:2.6,fo:.5,a0:.85});});
      emit(this,'ec',2.4,dt,()=>{const an=R_(0,TAU),d=R*R_(.78,.98);crys({x:X+Math.cos(an)*d,y:Y+Math.sin(an)*d,w:R*R_(.2,.3),v:(Math.random()*4)|0,life:R_(.8,1.1),fx:Math.random()<.5});});
      emit(this,'em',8,dt,()=>{const an=R_(0,TAU),d=R*R_(.85,1.1);this.gs.add({im:tx('smoke','#ffffff|#86bde6',(Math.random()*4)|0),orb:1,cx:X,cy:Y,ang:an,r:d,va:R_(.5,1),vr2:R_(2,10),z:0,vz:R_(4,12),s0:R*.3,s1:R*.5,life:R_(1,1.4),fi:.2,fo:.6,a0:.55,rot:R_(0,6)});});}
    return this.t<this.life;}
  vpos(q){const R=this.R,t=this.t,u=q.j/8,r=R*(.18+.85*u),an=q.arm*TAU/3+u*2.4+t*.75,z=this.H+18*(1-u)+Math.sin(t*1.4+q.ph)*5;return [this.x+Math.cos(an)*r,this.y+Math.sin(an)*r,z,an,u];}
  draw(){const m=this.front?this.m:this,t=this.t,a=fadeIO(t,this.life,.35,.4),X=this.x,Y=this.y,gI=eOut(cl(t/.45,0,1)),R=this.R*(.65+.35*gI);
    if(!this.front){
      floorDisc(X,Y,R*1.12,[[0,'rgba(230,248,255,.55)'],[.4,'rgba(150,210,250,.4)'],[.85,'rgba(40,100,190,.32)'],[1,'rgba(40,100,190,0)']],a);
      const fl=tx('floor',null,1),[cx,cy]=P(X,Y,0);ctx.save();ctx.globalAlpha=a*.7;ctx.translate(cx,cy);ctx.scale(1,K);ctx.rotate(t*.15);ctx.drawImage(fl,-R,-R,R*2,R*2);ctx.restore();
      runeRing(X,Y,R*1.02,-t*.4,a,'#69c4ff',18,R*.9);runeRing(X,Y,R*.5,t*.9,a*.7,'#9fe0ff',8,R*.42);
      /* the eye's light pool on the floor (Mjolnir comes down here) */
      floorDisc(X,Y,R*.42,[[0,'rgba(255,255,255,.75)'],[.5,'rgba(160,225,255,.35)'],[1,'rgba(160,225,255,0)']],a*(.5+.5*Math.min(1,t/(this.life*.9))));
      return;}
    /* top: the cloud vortex with its glowing eye, lightning in the clouds */
    const vs=m.vx.map(q=>{const p=m.vpos(q);return {q,p};}).sort((u,v)=>Math.sin(u.p[3])-Math.sin(v.p[3]));
    const eye=.55+.45*Math.min(1,t/(this.life*.85)),[ex,ey]=P(X,Y,this.H+14);
    ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=a*eye;const g=ctx.createRadialGradient(ex,ey,0,ex,ey,R*.55);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.3,'rgba(170,225,255,.6)');g.addColorStop(1,'rgba(60,120,255,0)');
    ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(ex,ey,R*.55,R*.55*K,0,0,TAU);ctx.fill();ctx.restore();
    for(const {q,p} of vs){const w=this.R*(.32+.42*p[4])*(1+.06*Math.sin(t*2+q.ph));sprite(tx('smoke','#7787bb|#141937',q.v),p[0],p[1],p[2],w,a*.9*(.75+.25*p[4]),0,p[3]*.3);}
    for(const f of m.flash){const p=m.vpos(f.q);sprite(tx('glow','#b4e2ff'),p[0],p[1],p[2],this.R*.45*f.s,a*(1-f.t/f.life),1);}
    for(const r of m.arcs)boltDraw(r.p,r.w,a*(1-r.t/r.life),'#7ccaff');
    /* light shaft from the eye to the floor, stronger as the hammer gets close */
    const [fx,fy]=P(X,Y,0),k=Math.max(0,(t-this.life*.55)/(this.life*.45));if(k>0){ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=a*k*.55;const lg=ctx.createLinearGradient(0,ey,0,fy);lg.addColorStop(0,'rgba(200,240,255,.9)');lg.addColorStop(1,'rgba(120,200,255,.15)');
      ctx.fillStyle=lg;const w0=R*.22,w1=R*.36;ctx.beginPath();ctx.moveTo(ex-w0,ey);ctx.lineTo(ex+w0,ey);ctx.lineTo(fx+w1,fy);ctx.lineTo(fx-w1,fy);ctx.closePath();ctx.fill();ctx.restore();}}}

/* white dome + lightning forks along the floor (Mjolnir landing) */
class S6Forks{constructor(o){Object.assign(this,{t:0,life:.55,layer:'ground',R:180,n:9},o);this.f=Array.from({length:this.n},(_,i)=>({an:i/this.n*TAU+R_(-.25,.25),l:R_(.75,1.15)}));this.k=1;}
  update(dt){this.t+=dt;this.k+=dt;if(this.k>.045){this.k=0;const [cx,cy]=P(this.x,this.y,0);this.p=this.f.map(f=>{const L=this.R*f.l,[bx,by]=P(this.x+Math.cos(f.an)*L,this.y+Math.sin(f.an)*L,0);return jag(cx,cy,bx,by,8,16);});}return this.t<this.life;}
  draw(){const k=this.t/this.life,a=1-k,g=eOut(cl(this.t/.12,0,1));if(!this.p)return;for(const p of this.p){const n=Math.max(2,Math.round(p.length*g));boltDraw(p.slice(0,n),2.2,a,'#6fc6ff');}}}
class S6Dome{constructor(o){Object.assign(this,{t:0,life:.4,layer:'top',R:160},o);}update(dt){this.t+=dt;return this.t<this.life;}
  draw(){const k=this.t/this.life,r=this.R*(.35+.85*eOut(k)),[cx,cy]=P(this.x,this.y,0);ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=(1-k)*(this.a||.85);
    const g=ctx.createRadialGradient(cx,cy-r*.3,0,cx,cy-r*.2,r);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.45,'rgba(190,235,255,.6)');g.addColorStop(1,'rgba(80,160,255,0)');ctx.fillStyle=g;
    ctx.beginPath();ctx.ellipse(cx,cy,r,r*.9,0,Math.PI,0);ctx.ellipse(cx,cy,r,r*K,0,0,Math.PI);ctx.fill();ctx.restore();}}

/* ============ Ice Prison: a cage of crystal pillars ============ */
class S6Pillar{constructor(o){Object.assign(this,{t:0,layer:'sorted',w:50,delay:0,v:0,fx:0},o);this.t=-this.delay;this.im=tx('crystal',null,this.v);}
  get sy(){return this.y+1;}
  update(dt){this.t+=dt;const c=this.c;if(c.end&&!this.gone){this.gone=c.t;}return !this.gone||c.t-this.gone<.32;}
  draw(){if(this.t<=0)return;const c=this.c,t=this.t,rise=.16,up=eOut(cl(t/rise,0,1))*(1+.18*Math.max(0,1-(t-rise)/.12)),sink=this.gone?cl((c.t-this.gone)/.3,0,1):0,[x,y]=P(this.x,this.y,0),w=this.w,h=w*this.im.height/this.im.width;
    ctx.save();ctx.beginPath();ctx.rect(x-w,y-h*1.6,w*2,h*1.6+3);ctx.clip();ctx.translate(x,y);if(this.lean)ctx.rotate(this.lean);if(this.fx)ctx.scale(-1,1);ctx.globalAlpha=(1-sink)*.95;ctx.drawImage(this.im,-w/2,-h*up,w,h*up);
    /* shimmer: a light band sliding up the crystal */const s=(t*.6+this.ph)%1.6;if(s<1){ctx.globalCompositeOperation='lighter';ctx.globalAlpha=(1-sink)*.35*Math.sin(Math.PI*s);ctx.drawImage(this.im,-w/2,-h*up,w,h*up);}
    if(t<.12){ctx.globalCompositeOperation='lighter';ctx.globalAlpha=1-t/.12;ctx.drawImage(this.im,-w/2,-h*up,w,h*up);}ctx.restore();}}
class S6Prison{constructor(pr){this.pr=pr;this.x=pr.x;this.y=pr.y;this.R=pr.r;this.t=0;this.layer='ground';this.maxT=(pr.dur||4)+1.2;
    const N=9,R=this.R;for(let i=0;i<N;i++){const an=i/N*TAU+.2,d=R*R_(.88,1),px=this.x+Math.cos(an)*d,py=this.y+Math.sin(an)*d;
      addFx(new S6Pillar({c:this,x:px,y:py,w:R*R_(.5,.66)*(Math.sin(an)<0?1.05:.92),v:i%4,fx:i%2,delay:i*.025,ph:R_(0,1.6),lean:Math.cos(an)*.12}));}
    this.ts=sys('top');this.gs=sys('ground');G.flare(this.ts,this.x,this.y,30,R*1.8,'#9fe2ff',.35);G.ring(this.gs,this.x,this.y,R*.3,R*1.25,'#bfeeff',.45);G.smoke(this.ts,this.x,this.y,0,8,'#ffffff|#8cc0e8',R*.8,R,.9,15);G.shards(this.ts,this.x,this.y,12,14,R*1.6,260);}
  update(dt){this.t+=dt;const X=this.x,Y=this.y,R=this.R;if(!this.end&&(!this.pr.alive||this.t>this.maxT)){this.end=this.t;
      const pl=window.__S6SH&&gameTime-window.__S6SH<.3;if(!pl){G.flare(this.ts,X,Y,30,R*1.2,'#9fe0ff',.2);G.smoke(this.gs,X,Y,0,6,'#cfe8ff|#4f86c0',R*.6,R*.8,.7,16);}G.shards(this.ts,X,Y,30,30,R*2.2,320,1.1);G.glints(this.ts,X,Y,10,12,R);}
    if(this.ts)this.ts.keep=this.gs.keep=this.t+.2;
    if(!this.end){emit(this,'es',26,dt,()=>{const an=R_(0,TAU),d=R*Math.sqrt(Math.random())*.95;this.ts.add({im:tx('flake'),x:X+Math.cos(an)*d,y:Y+Math.sin(an)*d,z:R_(70,120),vz:R_(-55,-30),vx:R_(-8,8),s0:R_(5,9),s1:R_(4,6),life:R_(1.2,1.8),fi:.2,fo:.4,rot:R_(0,6),vr:R_(-3,3)});});
      emit(this,'eg',5,dt,()=>G.glints(this.ts,X,Y,20,1,R*.9));
      emit(this,'em',3,dt,()=>{const an=R_(0,TAU);this.gs.add({im:tx('smoke','#ffffff|#9cc8ee',(Math.random()*4)|0),x:X+Math.cos(an)*R*.9,y:Y+Math.sin(an)*R*.9,z:0,vx:R_(-6,6),vz:R_(3,9),s0:R*.4,s1:R*.7,life:R_(1.2,1.6),fi:.3,fo:.6,a0:.45,rot:R_(0,6)});});}
    return !this.end||this.t-this.end<.4;}
  draw(){const t=this.t,a=Math.min(1,t/.2)*(this.end?Math.max(0,1-(t-this.end)/.35):1),X=this.x,Y=this.y,R=this.R;
    floorDisc(X,Y,R*1.2,[[0,'rgba(235,250,255,.7)'],[.55,'rgba(160,215,250,.5)'],[.9,'rgba(60,130,210,.35)'],[1,'rgba(60,130,210,0)']],a);
    const fl=tx('floor',null,2),[cx,cy]=P(X,Y,0);ctx.save();ctx.globalAlpha=a*.75;ctx.translate(cx,cy);ctx.scale(1,K);ctx.rotate(t*.08);ctx.drawImage(fl,-R*1.05,-R*1.05,R*2.1,R*2.1);ctx.restore();
    /* ice band where the cage stands */ctx.save();ctx.translate(cx,cy);ctx.scale(1,K);ctx.globalCompositeOperation='lighter';for(const [w,al] of [[R*.18,.18],[4,.6]]){ctx.globalAlpha=a*al;ctx.strokeStyle='#bfeaff';ctx.lineWidth=w;ctx.beginPath();ctx.arc(0,0,R*.95,0,TAU);ctx.stroke();}ctx.restore();}}

/* ============ install over the clip hooks ============ */
W3.tempest=(x,y,r,dur)=>{addFx(new S6Tempest({x,y,R:r,life:dur+.3}));return true;};
W3.ragnarok=(x,y,R,life)=>{addFx(new S6Ragna({x,y,R,life}));return true;};
W3.mjolnir=(x,y,R)=>{W3.bolt&&W3.bolt(x,y,320);addFx(new S6Dome({x,y,R:R*1.1}));addFx(new S6Forks({x,y,R:R*1.15}));groundBreak&&groundBreak(x,y,R/150,1);
  addFx(new CRing({x,y,r0:R*.2,r1:R*1.35,life:.5,col:'#dff6ff'}));addFx(new CRing({x,y,r0:R*.1,r1:R*.9,life:.38,col:'#9fdcff'}));
  for(let i=0;i<10;i++){const an=i/10*TAU+R_(-.15,.15),d=R*R_(.55,.85);crys({x:x+Math.cos(an)*d,y:y+Math.sin(an)*d,w:R*R_(.26,.38),v:i%4,delay:.03+i*.02,life:1.35,fx:i%2});}
  const S=sys('top'),Gs=sys('ground');G.flare(S,x,y,40,R*2.4,'#bfeaff',.4);G.shards(S,x,y,20,32,R*2.4,360,1.2);G.sparks(S,x,y,20,30,'#cff4ff',380,260,.55);G.smoke(S,x,y,4,12,'#ffffff|#8cc0e8',R*.8,R*1.2,1,25);G.glints(S,x,y,10,16,R);
  Gs.add({im:tx('floor',null,0),x,y,z:0,s0:R*.6,s1:R*2.6,life:1.6,fo:.5,flat:1,rot:R_(0,6)});typeof shake==='function'&&shake(6);return true;};
W3.prison=pr=>{addFx(new S6Prison(pr));return true;};
W3.shatterWave=(x,y,r)=>{const S=sys('top'),Gs=sys('ground');window.__S6SH=gameTime;addFx(new S6Dome({x,y,R:r*.8,life:.22,a:.45}));addFx(new CRing({x,y,r0:r*.3,r1:r*1.6,life:.45,col:'#dff6ff'}));addFx(new CRing({x,y,r0:r*.2,r1:r*1.1,life:.35,col:'#9fdcff'}));
  Gs.add({im:tx('floor',null,1),x,y,z:0,s0:r*.6,s1:r*2.8,life:1.2,fo:.55,flat:1,rot:R_(0,6)});
  for(let i=0;i<12;i++){const an=i/12*TAU+R_(-.1,.1),d=r*R_(.9,1.25);crys({x:x+Math.cos(an)*d,y:y+Math.sin(an)*d,w:r*R_(.3,.45),v:i%4,rise:.06,life:.6,fo:.5,delay:i*.012,fx:i%2});}
  G.flare(S,x,y,30,r*1.1,'#7fd0ff',.18);G.shards(S,x,y,20,40,r*2.6,340,1.1);G.sparks(S,x,y,20,24,'#9fe0ff',320,220,.45);G.smoke(Gs,x,y,0,8,'#cfe8ff|#4f86c0',r*.6,r*.8,.7,18);G.glints(S,x,y,10,10,r*1.2);
  typeof shake==='function'&&shake(2.5);return true;};
window.WV6={S6Tempest,S6Ragna,S6Prison};
})();
