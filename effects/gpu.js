/* GPU effect layer (owner 2026-12-20: keep the web game, give every hero's effects the graphics card).
   Loaded after <hero>/hero.js on every effect page and in cine.html (the battle). The 2D engine still draws the frame and its
   glow buffer; this file shows that frame through WebGL instead and adds:
     · soft bloom in three widths, blurred on the GPU from the engine's glow buffer (replaces the blocky 2D bloom)
     · shock-wave distortion: every fxShock / fxRing / cineImpact bends the picture around its ring
     · RGB split on heavy impacts (cineImpact, impactFrame, crits)
   No screen shake is added. Off: ?gpu=0 in the address, localStorage vfx_gpu="0", or a device without WebGL — then the
   page draws exactly as before. Tuning: P.gpuBloom, P.gpuWarp, P.gpuSplit (sliders in the page's panel, "GPU" section). */
(function(){
"use strict";
if(typeof render!=="function"||typeof cv==="undefined"||typeof gcv==="undefined") return;
let off=/[?&]gpu=0\b/.test(location.search); try{ if(localStorage.getItem("vfx_gpu")==="0") off=true; }catch(e){}
if(off) return;

const glc=document.createElement("canvas");
glc.style.cssText="position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;display:block";
let TEST=/[?&]gputest=1\b/.test(location.search); try{ if(localStorage.getItem("vfx_gpu")==="test") TEST=true; }catch(e){}   // tests: keep the drawing buffer for screenshots, never fall back for speed
const gl=glc.getContext("webgl",{premultipliedAlpha:true,alpha:true,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:TEST});
if(!gl) return;
// software graphics (no real graphics card): the layer would only slow the page down
if(!TEST){ try{ const di=gl.getExtension("WEBGL_debug_renderer_info"), rn=di?String(gl.getParameter(di.UNMASKED_RENDERER_WEBGL)):""; if(/swiftshader|llvmpipe|software|basic render/i.test(rn)) return; }catch(e){} }

/* ---- shaders ---- */
const VS="attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}";
const BLUR="precision mediump float;varying vec2 v;uniform sampler2D t;uniform vec2 d;"+
  "void main(){vec4 c=texture2D(t,v)*.227027;c+=texture2D(t,v+d*1.384615)*.316216;c+=texture2D(t,v-d*1.384615)*.316216;"+
  "c+=texture2D(t,v+d*3.230769)*.070270;c+=texture2D(t,v-d*3.230769)*.070270;gl_FragColor=c;}";
const COPY="precision mediump float;varying vec2 v;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,v);}";
const NR=8;
const FINAL="precision highp float;varying vec2 v;uniform sampler2D s,g0,g1,g2,g3;uniform vec2 res;uniform vec4 rip["+NR+"];uniform float ripA["+NR+"];"+
  "uniform float bloom,split,full;"+
  "void main(){vec2 uv=vec2(v.x,1.-v.y);vec2 px=uv*res;vec2 off=vec2(0.);"+
  "for(int i=0;i<"+NR+";i++){vec4 r=rip[i];if(ripA[i]>0.){vec2 dv=px-r.xy;float dd=length(dv);float x=(dd-r.z)/r.w;float f=exp(-x*x)*x;off+=(dd>.5?dv/dd:vec2(0.))*f*ripA[i];}}"+
  "vec2 o=off/res;"+
  "vec3 bl=texture2D(g0,uv+o).rgb*.35+texture2D(g1,uv+o).rgb*.75+texture2D(g2,uv).rgb*.9+texture2D(g3,uv).rgb*1.1;bl*=bloom;"+
  "bl=bl/(1.+max(bl.r,max(bl.g,bl.b))*.35);"+
  "if(full<.5){gl_FragColor=vec4(bl,clamp(max(bl.r,max(bl.g,bl.b)),0.,1.));return;}"+
  "float sp=length(off)*.012+split;vec2 sd=(uv-.5)*sp*.02+o*sp*.6;"+
  "vec4 c=texture2D(s,uv+o);float r=texture2D(s,uv+o+sd).r;float b=texture2D(s,uv+o-sd).b;c.r=mix(c.r,r,clamp(sp*2.,0.,1.));c.b=mix(c.b,b,clamp(sp*2.,0.,1.));"+
  "gl_FragColor=vec4(c.rgb+bl*(1.-c.rgb*.5),c.a);}";
function sh(type,src){ const s=gl.createShader(type); gl.shaderSource(s,src); gl.compileShader(s); if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
function prog(fs){ const p=gl.createProgram(); gl.attachShader(p,sh(gl.VERTEX_SHADER,VS)); gl.attachShader(p,sh(gl.FRAGMENT_SHADER,fs)); gl.bindAttribLocation(p,0,"p"); gl.linkProgram(p);
  if(!gl.getProgramParameter(p,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u={}; return {p,u:n=>u[n]!==undefined?u[n]:(u[n]=gl.getUniformLocation(p,n))}; }
let PB,PC,PF;
try{ PB=prog(BLUR); PC=prog(COPY); PF=prog(FINAL); }catch(e){ console.warn("gpu.js off:",e.message); return; }
const qb=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,qb); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
function tex(){ const t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); return t; }
function target(w,h){ const t=tex(); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null); const f=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,f);
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0); return {t,f,w,h}; }
const tScene=tex(), tGlow=tex();
let L=null, LW=0, LH=0;   // blur levels: [ [a,b] at glow size, /2, /4 ]
function levels(w,h){ if(L&&LW===w&&LH===h) return; LW=w; LH=h; if(L) L.flat().forEach(r=>{ gl.deleteTexture(r.t); gl.deleteFramebuffer(r.f); });
  L=[0,1,2].map(i=>{ const W=Math.max(2,Math.ceil(w/(1<<i))), H=Math.max(2,Math.ceil(h/(1<<i))); return [target(W,H),target(W,H)]; }); }
function pass(pr,src,dst,setU){ gl.bindFramebuffer(gl.FRAMEBUFFER,dst?dst.f:null); gl.viewport(0,0,dst?dst.w:glc.width,dst?dst.h:glc.height); gl.useProgram(pr.p);
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,src); gl.uniform1i(pr.u("t"),0); setU&&setU(pr); gl.drawArrays(gl.TRIANGLE_STRIP,0,4); }

/* ---- ripples and RGB split, fed by the engine's own impact helpers ---- */
const RIP=[]; let SPLIT=0;
const T=()=>clock.wt;
function addRip(x,y,r,life,amp){ if(RIP.length>=NR) RIP.shift(); RIP.push({x,y,r,life,amp,t0:T()}); }
const wrap=(name,fn)=>{ const f0=window[name]; if(typeof f0!=="function") return; window[name]=function(){ try{ fn.apply(null,arguments); }catch(e){} return f0.apply(this,arguments); }; };
wrap("fxShock",(x,y,o={})=>{ if((o.sq??1)<.6) return; addRip(x,y,o.r??300,o.life??.55,1); });
wrap("fxRing",(x,y,r0,r1,life)=>{ if(r1>r0&&r1>=80) addRip(x,y,r1,life,.55); });
wrap("cineImpact",(x,y,o={})=>{ SPLIT=Math.max(SPLIT,o.soft?.25:.7); addRip(x,y,(o.r??320)*1.15,.6,1.6); });
wrap("impactFrame",(x,y,o={})=>{ if(!o.soft) SPLIT=Math.max(SPLIT,.55); });
wrap("hit",(e,base,o={})=>{ if(o.crit) SPLIT=Math.max(SPLIT,.22); });
// functions the engine calls by name are global bindings: re-point them so the engine uses the wrapped versions
["fxShock","fxRing","cineImpact","impactFrame","hit"].forEach(n=>{ try{ eval(n+"=window."+n); }catch(e){} });

/* ---- tuning (shown in the page's panel) ---- */
const GDEF={gpuBloom:1,gpuWarp:1,gpuSplit:1};
for(const k in GDEF) if(typeof P[k]!=="number") P[k]=GDEF[k];
setTimeout(()=>{ const root=document.getElementById("controls"); if(!root||root.querySelector(".gpuSec")) return;
  const d=document.createElement("div"); d.className="sec gpuSec"; d.innerHTML="<h3>GPU</h3><div class=\"rows\"></div>"; d.querySelector("h3").onclick=()=>d.classList.toggle("fold");
  [["gpuBloom","GPU bloom",0,2.5,.05],["gpuWarp","Shock-wave bend",0,3,.05],["gpuSplit","RGB split",0,3,.05]].forEach(([k,l,a,b,st])=>{
    const r=document.createElement("label"); r.className="row"; r.innerHTML=`<span>${l}</span><span class="v"></span><input type="range" min="${a}" max="${b}" step="${st}">`;
    const i=r.querySelector("input"), vv=r.querySelector(".v"), show=()=>vv.textContent=(+P[k]).toFixed(2); i.value=P[k]; show(); i.oninput=()=>{ P[k]=+i.value; show(); try{ saveP(); }catch(e){} }; d.querySelector(".rows").appendChild(r); });
  const g=root.querySelector(".sec"); g&&g.nextSibling?root.insertBefore(d,g.nextSibling):root.appendChild(d); },0);

/* ---- put the GPU canvas over the 2D one ---- */
cv.parentNode.insertBefore(glc,cv.nextSibling);
const BLEND=(window.CSS&&CSS.supports&&CSS.supports("mix-blend-mode","plus-lighter"))?"plus-lighter":"screen";
let MODE=""; function mode(m){ if(m===MODE) return; MODE=m; if(m==="full"){ cv.style.opacity="0"; glc.style.mixBlendMode="normal"; } else { cv.style.opacity="1"; glc.style.mixBlendMode=BLEND; } }
mode("light");
let lost=false;
glc.addEventListener("webglcontextlost",e=>{ e.preventDefault(); lost=true; cv.style.opacity="1"; glc.style.display="none"; });
const hiddenFrame=()=>{ try{ const f=window.frameElement; return !!(f&&f.style.visibility==="hidden"); }catch(e){ return false; } };

const render0=render;
let fT=0, fN=0, fLast=0;
function slowGuard(){ if(TEST) return; const t=performance.now(); if(fLast){ const dt=t-fLast; if(dt<250){ fT+=dt; fN++; } } fLast=t;
  if(fT>2000){ const fps=fN*1000/fT; fT=0; fN=0; if(fps<24){ lost=true; cv.style.opacity="1"; glc.style.display="none"; window.__gpu.on=false; window.__gpu.why="slow "+fps.toFixed(0)+" fps"; } } }
const ripU=new Float32Array(NR*4), ripAU=new Float32Array(NR);
render=function(){
  if(lost) return render0();
  const b=P.bloom, useB=b>.01;
  if(useB) P.bloom=.011;          // keep the glow buffer filling, but stop the blocky 2D bloom from being added
  try{ render0(); } finally { P.bloom=b; }
  if(hiddenFrame()){ fLast=0; return; }
  slowGuard();
  const W=cv.width, H=cv.height;
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
  // the whole frame goes through the GPU only while a shock wave or RGB split is on screen (a few tenths of a second per impact);
  // the rest of the time the 2D canvas stays on screen and the GPU canvas only adds the bloom light over it (a small upload)
  { const now0=T(); for(let i=RIP.length-1;i>=0;i--){ const r=RIP[i], k=(now0-r.t0)/r.life; if(k>=1||k<0) RIP.splice(i,1); } }
  const full=RIP.length>0||SPLIT>.01;
  if(!full&&!useB){ mode("light"); gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); SPLIT=0; return; }
  mode(full?"full":"light");
  // bloom light alone is soft: draw it at half size and let the page stretch it (a quarter of the pixels)
  const GW=full?W:Math.ceil(W/2), GH=full?H:Math.ceil(H/2); if(glc.width!==GW||glc.height!==GH){ glc.width=GW; glc.height=GH; }
  if(full){ gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,tScene); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cv); }
  gl.disable(gl.BLEND);
  const gw=gcv.width, gh=gcv.height; levels(gw,gh);
  if(useB){
    gl.bindTexture(gl.TEXTURE_2D,tGlow); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,gcv);
    let src=tGlow;
    L.forEach(([a,bb],i)=>{ if(i>0) pass(PC,src,a); else pass(PC,src,a);
      const k=i===0?1:1.6; pass(PB,a.t,bb,pr=>gl.uniform2f(pr.u("d"),k/a.w,0)); pass(PB,bb.t,a,pr=>gl.uniform2f(pr.u("d"),0,k/a.h));
      if(i>0){ pass(PB,a.t,bb,pr=>gl.uniform2f(pr.u("d"),k*1.8/a.w,0)); pass(PB,bb.t,a,pr=>gl.uniform2f(pr.u("d"),0,k*1.8/a.h)); }
      src=a.t; });
  }
  // ripples → screen pixels
  const now=T(), warp=P.gpuWarp*(P.intensity||1); let n=0;
  for(let i=RIP.length-1;i>=0;i--){ const r=RIP[i], k=(now-r.t0)/r.life; if(k>=1||k<0){ RIP.splice(i,1); continue; } }
  RIP.forEach(r=>{ if(n>=NR) return; const k=Math.max(0,(now-r.t0)/r.life), e=1-Math.pow(1-k,3), p=w2s(r.x,r.y), q=w2s(r.x+r.r,r.y), R=Math.hypot(q[0]-p[0],q[1]-p[1]);
    ripU.set([p[0],p[1],Math.max(4,R*e),Math.max(10,R*.13)],n*4); ripAU[n]=r.amp*warp*Math.max(0,1-k)*(Math.min(W,H)/60); n++; });
  for(let i=n;i<NR;i++) ripAU[i]=0;
  SPLIT=Math.max(0,SPLIT-1/60*3.2);
  // final picture
  gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,GW,GH); gl.useProgram(PF.p);
  const bind=(unit,t,name)=>{ gl.activeTexture(gl.TEXTURE0+unit); gl.bindTexture(gl.TEXTURE_2D,t); gl.uniform1i(PF.u(name),unit); };
  bind(0,tScene,"s"); bind(1,useB?tGlow:tScene,"g0"); bind(2,L[0][0].t,"g1"); bind(3,L[1][0].t,"g2"); bind(4,L[2][0].t,"g3");
  gl.uniform2f(PF.u("res"),W,H); gl.uniform4fv(PF.u("rip"),ripU); gl.uniform1fv(PF.u("ripA"),ripAU);
  gl.uniform1f(PF.u("bloom"),useB?b*P.gpuBloom*.62:0); gl.uniform1f(PF.u("split"),SPLIT*P.gpuSplit*.5); gl.uniform1f(PF.u("full"),full?1:0);
  gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
};
window.__gpu={on:true,RIP,gl};
})();
