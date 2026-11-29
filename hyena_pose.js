/* 2.5D Rift Corsair hyena extra poses (owner 2026-11-29: his ChatGPT sheets from HYENA25_POSE_PROMPTS_TH.md, Drive folder 'Hyeena').
   Atlas states in assets_hyena25.js (cut by `python -X utf8 -I tools/sheet_state.py tools/clips/hyena25_<pose>.json`):
     flip 6 (① backflip: crouch · take-off · upside down · coming out · landing stab · rising) · dash 4 (② lean · stride · stab · skid)
     · bite 4 (③ wind-up · bite · hold · pull back) · fan 4 (④ arms crossed · fling · follow-through · catch) · throw 4 (⑤ wind-up ·
     throw · follow-through · recover) · brush 4 (⑥ reach across · sweep · end · flourish) · laugh 4 (⑦ breath in · cackle · cackle on ·
     wipe a tear) · steal 4 (⑧ finger frame stare · grab · pocket · gloat) · shadow 4 (⑨ crouch · palm on the ground · rising · presenting)
     · bow 4 (⑩ presenting · deep bow · bow held · rising) · hurt (⑪ one picture per view, replaces the clip row — the engine plays it)
     · ko (⑫ one picture per view, shown while the play-mode death window is open).
   Every skill keeps its action EXACTLY: same seq total, windup, dur and events — only the frames shown change (a NEW seq array).
   The normal attack keeps the clip's stiletto thrust. The sheets are ONE view (front three-quarter facing right = SE, the engine
   mirrors SW / W), so a skill uses them only while he faces S / SE / E / SW / W; facing N / NE / NW keeps the clip frames.
   ?hypose=0 = the clip frames only (this file does nothing). */
(function(){
if(typeof CHAR==='undefined'||CHAR!=='hyena'||!window.HYN_ART||/[?&]hypose=0/.test(location.search))return;
if(typeof SPR_META==='undefined'||!SPR_META.states||!SPR_META.states.flip||!SPR_META.states.dash)return;   // atlas without the poses
const HAS=s=>!!SPR_META.states[s];
function side(){const d=player.dir;if(d==='N'||d==='NE'||d==='NW')return null;return Math.cos(player.phi)>=0?'SE':'SW';}
/* parts [[state, frame, seconds | null], ...] -> entries summing to exactly T s (null parts share what is left) */
function build(parts,d,T){T=Math.max(0,T);const fixed=parts.reduce((a,p)=>a+(p[2]==null?0:Math.max(0,p[2])),0),nf=parts.filter(p=>p[2]==null).length;
  let k=1,fill=0;if(nf){fill=Math.max(0,T-fixed)/nf;if(fixed>T)k=T/fixed;}else if(fixed>0)k=T/fixed;
  const o=parts.map(p=>({st:p[0],d,f:p[1],ms:1000*(p[2]==null?fill:Math.max(0,p[2])*k)})).filter(e=>e.ms>.01);
  const sum=o.reduce((a,e)=>a+e.ms,0);if(o.length)o[o.length-1].ms+=T*1000-sum;   // float dust onto the last entry
  return o;}
const ON={};
/* wrap SKILLS[k].make: fn(tP, V, T, ev) returns the parts list; tP = the first hit / release (a.windup), V = a.dur − tP, T = the seq
   total, ev = the action's event times (stabs) */
function swap(k,st,fn){const S=SKILLS[k];if(!S||!S.make||!HAS(st))return;const mk=S.make;ON[k]=st;
  S.make=function(c){const a=mk.apply(this,arguments);if(!a||!a.seq||!a.seq.length)return a;
    try{const d=side();if(d){const T=seqTotal(a.seq),tP=Math.min(a.windup||0,T),V=Math.max(0,Math.min(T,a.dur||T)-tP),ev=(a.events||[]).map(e=>e.t).filter(t=>t>0&&t<=T).sort((x,y)=>x-y),s=build(fn(tP,V,T,ev),d,T);
        if(s.length){const T2=seqTotal(s);if(Math.abs(T2-T)>1e-6)console.warn('hyena pose: seq total changed',k,T,T2);a.seq=s;a._hyPose=st;}}}catch(e){console.warn('hyena pose',k,e);}
    return a;};}
/* strikes on the dash sheet: lean + stride up to the first stab, every stab on frame 3 and a short wind back (stride) between,
   the skid after the last */
const dashParts=(tP,V,T,ev)=>{const p=[['dash',0,.45*tP],['dash',1,.55*tP]];const E=ev.length?ev:[tP];
  for(let i=0;i<E.length;i++){const nx=i+1<E.length?E[i+1]:T,g=Math.max(0,nx-E[i]);if(i+1<E.length)p.push(['dash',2,.6*g],['dash',1,.4*g]);else p.push(['dash',2,Math.max(.4*g,.05)],['dash',3,null]);}return p;};
swap('yaMock','dash',dashParts);swap('yaExec','dash',dashParts);
/* ① Backflip Stab (+ Mirror Flip): crouch · take-off · flipping · coming out, then the landing stab on the hit and rising */
swap('yaFlip','flip',(tP,V)=>[['flip',0,.14*tP],['flip',1,.2*tP],['flip',2,.36*tP],['flip',3,.3*tP],['flip',4,Math.max(.55*V,.06)],['flip',5,null]]);
/* Switcheroo: the same jump, quick */
swap('ynSwitch','flip',(tP,V)=>[['flip',0,.3*tP],['flip',1,.3*tP],['flip',2,.4*tP],['flip',4,Math.max(.5*V,.05)],['flip',5,null]]);
/* ③ Bone-Crusher Bite */
swap('yaBite','bite',(tP,V)=>[['bite',0,tP],['bite',1,Math.max(.3*V,.05)],['bite',2,Math.max(.35*V,.06)],['bite',3,null]]);
/* ④ Knife Juggle */
swap('yaJuggle','fan',(tP,V)=>[['fan',0,tP],['fan',1,Math.max(.3*V,.05)],['fan',2,Math.max(.3*V,.05)],['fan',3,null]]);
/* ⑤ thrown things (paint pot, sleepy bomb, the troupe sent to a spot, pocket buttons that fly) */
const throwP=(tP,V)=>[['throw',0,tP],['throw',1,Math.max(.35*V,.05)],['throw',2,Math.max(.35*V,.05)],['throw',3,null]];
for(const k of ['ybScorn','ybSleep','ybFeint'])swap(k,'throw',throwP);
/* ⑥ brush sweeps (Weeping Mask, Thousand Faces) */
const brushP=(tP,V)=>[['brush',0,.55*tP],['brush',1,.45*tP],['brush',2,Math.max(.5*V,.05)],['brush',3,null]];
for(const k of ['ybWeep','yxFaces'])swap(k,'brush',brushP);
/* ⑦ the cackle (Hyena's Cackle, Voice Mimic, Killing Joke) */
const laughP=(tP,V)=>[['laugh',0,.4*tP],['laugh',1,.6*tP],['laugh',2,Math.max(.45*V,.05)],['laugh',3,null]];
for(const k of ['ynCackle','ynVoice','yxJoke'])swap(k,'laugh',laughP);
/* ⑧ staring / grabbing (Mimic holds the finger frame through the stare; Mirror Mask; Pack Encircle) */
swap('ybMimic','steal',(tP,V)=>[['steal',0,tP],['steal',1,Math.max(.25*V,.06)],['steal',2,Math.max(.3*V,.08)],['steal',3,null]]);
for(const k of ['ybMirror','yxPack'])swap(k,'steal',(tP,V)=>[['steal',0,.6*tP],['steal',1,.4*tP],['steal',3,null]]);
/* ⑨ his shadow (Shadow Troupe, Shadow Melt, Rift Carnival) */
const shadowP=(tP,V)=>[['shadow',0,.45*tP],['shadow',1,.55*tP],['shadow',2,Math.max(.5*V,.05)],['shadow',3,null]];
for(const k of ['ynTroupe','yaMelt','yxCarnival'])swap(k,'shadow',shadowP);
/* ⑩ the ultimates: Curtain Call = his shadow goes under (the dark stage) then the bite and the bow; Grand Medley = presenting the stage,
   gloating through the beats, the bow at the fireworks */
swap('yaUlt','shadow',(tP,V,T)=>[['shadow',0,tP],['shadow',1,null],['bite',1,.1*T],['bow',1,.16*T],['bow',3,.08*T]]);
if(HAS('bow'))swap('ybUlt','bow',(tP,V,T)=>[['bow',0,Math.max(tP,.12*T)],['steal',3,null],['bow',1,.14*T],['bow',2,.1*T],['bow',3,.06*T]]);
/* pocket buttons: thrown / swept like the B masks, a ring round himself = presenting, a heal = the gloat */
for(const k of ['ybP1','ybP2','ybP3','ybP4','ybP5','ybP6'])swap(k,'throw',(tP,V,T)=>{const P=window.hyPockets?hyPockets():[],i=+k.slice(3)-1,s=P[i]&&P[i].T.s;
  if(s==='self')return shadowP(tP,V);if(s==='heal')return [['steal',0,tP],['steal',3,null]];if(s==='cone')return brushP(tP,V);return throwP(tP,V);});

/* ⑫ knocked out: while the play-mode death window is open he lies in the KO pose of his view */
if(HAS('ko')){let OVE;const OV=()=>{if(!OVE&&(OVE===undefined||document.readyState!=='complete'))OVE=document.getElementById('deathov')||null;return !!OVE&&OVE.style.display==='flex';};const PF=window.playerFrame;
  window.playerFrame=playerFrame=function(){if(OV()&&!player.action)return {st:'ko',d:player.dir,f:0};return PF.apply(this,arguments);};}
window.HYPOSE={side,build,swap,ON};
})();
