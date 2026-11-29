/* 2.5D Nine-Tail Miko kitsune extra poses (owner 2026-11-29: her ChatGPT sheets from KITSUNE25_POSE_PROMPTS_TH.md, Drive folder
   'Ninetail'). Atlas states in assets_kitsune25.js (cut by `python -X utf8 -I tools/sheet_state.py tools/clips/kitsune25_<pose>.json`):
     hop 6 (① fox hop backward) · throw 4 (② spell sent forward) · plant 4 (③ staff struck into the ground) · tails 4 (④ nine tails
     flung open) · sky 4 (⑤ sky call) · charm 4 (⑥ prayer with a paper charm) · hurt (⑦ one picture per view, replaces the clip-made
     flinch row, the engine plays it by itself) · ko (⑧ one picture per view, shown while the play-mode death window is open).
   Every skill but the normal attack is kCast → buffAct (char_kitsune.js): tP = a.windup = the release, the action ends at
   a.dur = tP + .15 s (Nine-Tailed Inferno: the whole clip, its 9 beams run to the end). Each skill keeps its action EXACTLY: the
   same seq total, windup, dur and events — only the frames shown change (a NEW seq array). The normal attack (kStaff) keeps the
   clip's staff thrust.
   The sheets are ONE view (front three-quarter facing right = SE, the engine mirrors SW / W), so a skill uses them only while
   she faces S / SE / E / SW / W (SE or SW by the horizontal side); facing N / NE / NW keeps the clip frames (the raised staff).
   ?kitpose=0 (or ?kipose=0) = the clip frames only (this file does nothing). */
(function(){
if(typeof CHAR==='undefined'||CHAR!=='kitsune'||!window.KIT_ART||/[?&]kit?pose=0/.test(location.search))return;
if(typeof SPR_META==='undefined'||!SPR_META.states||!SPR_META.states.throw||!SPR_META.states.hop)return;   // atlas without the poses
const HAS=s=>!!SPR_META.states[s];
function side(){const d=player.dir;if(d==='N'||d==='NE'||d==='NW')return null;return Math.cos(player.phi)>=0?'SE':'SW';}
/* parts [[state, frame, seconds | null], ...] -> entries summing to exactly T s (null parts share what is left) */
function build(parts,d,T){T=Math.max(0,T);const fixed=parts.reduce((a,p)=>a+(p[2]==null?0:Math.max(0,p[2])),0),nf=parts.filter(p=>p[2]==null).length;
  let k=1,fill=0;if(nf){fill=Math.max(0,T-fixed)/nf;if(fixed>T)k=T/fixed;}else if(fixed>0)k=T/fixed;
  const o=parts.map(p=>({st:p[0],d,f:p[1],ms:1000*(p[2]==null?fill:Math.max(0,p[2])*k)})).filter(e=>e.ms>.01);
  const sum=o.reduce((a,e)=>a+e.ms,0);if(o.length)o[o.length-1].ms+=T*1000-sum;   // float dust onto the last entry
  return o;}
const ON={};
/* wrap SKILLS[k].make: fn(tP, V, T) returns the parts list; V = the visible time after the release (a.dur − tP), T = the seq total */
function swap(k,st,fn){const S=SKILLS[k];if(!S||!S.make||!HAS(st))return;const mk=S.make;ON[k]=st;
  S.make=function(c){const a=mk.apply(this,arguments);if(!a||!a.seq||!a.seq.length)return a;
    try{const d=side();if(d){const T=seqTotal(a.seq),tP=Math.min(a.windup||0,T),V=Math.max(0,Math.min(T,a.dur||T)-tP),s=build(fn(tP,V,T),d,T);
        if(s.length){const T2=seqTotal(s);if(Math.abs(T2-T)>1e-6)console.warn('kitsune pose: seq total changed',k,T,T2);a.seq=s;a._kitPose=st;}}}catch(e){console.warn('kitsune pose',k,e);}
    return a;};}

/* ① Fox Step (warp backward at tP, then she turns to the nearest foe): crouch · take-off · rising · top of the hop before the warp;
   she lands crouched where the warp puts her, then stands. The air frames are drawn a little off the ground (no player.z: the
   warp stays a warp). */
swap('knStep','hop',(tP,V)=>[['hop',0,.3*tP],['hop',1,.25*tP],['hop',2,.25*tP],['hop',3,.2*tP],['hop',4,Math.max(.6*V,.08)],['hop',5,null]]);
/* ② spells sent forward (orbs, beams, crescent, stars, wheel, disc, Tsukuyomi): standing · staff swung back over the shoulder ·
   swept forward with the palm pushed out at the release · held · recovering */
for(const k of ['kaOrb','kbBeam','kbCrescent','kbStar','kcWheel','kcDisc','kcTsukuyomi'])
  swap(k,'throw',(tP,V)=>[['throw',3,.2*tP],['throw',0,.8*tP],['throw',1,Math.max(.4*V,.05)],['throw',2,Math.max(.6*V,.06)],['throw',3,null]]);
/* ③ spells set on the ground (pillar, wisp rain, Yata mirror, lunar circle, torii, Tamamo's sun): standing · staff lifted high ·
   the bottom driven into the ground at the release · held · standing up */
for(const k of ['kaPillar','kaRain','kbMirror','kbCircle','knTorii','kcTamamo'])
  swap(k,'plant',(tP,V)=>[['plant',3,.15*tP],['plant',0,.85*tP],['plant',1,Math.max(.5*V,.06)],['plant',2,Math.max(.5*V,.06)],['plant',3,null]]);
/* ④ bursts of the tails (Tail Burst, Foxfire Veil, Fox Lantern Trail, Nine-Tail Awakening): tails wrapped round her, gathering ·
   flung wide at the release · held · settling */
for(const k of ['kaBurst','kaVeil','kaLantern','kcAwaken'])
  swap(k,'tails',(tP,V)=>[['tails',0,tP],['tails',1,Math.max(.4*V,.05)],['tails',2,Math.max(.6*V,.06)],['tails',3,null]]);
/* ⑤ the ultimates (Nine-Tailed Inferno, Tsukuyomi's Night): looking up · staff raised to the sky and held to the release · swung
   down to point ahead (Inferno: while its 9 beams fly) · standing again for the last moment */
for(const k of ['kaInferno','kbNight'])
  swap(k,'sky',(tP,V,T)=>[['sky',0,.35*tP],['sky',1,.35*tP],['sky',2,.3*tP],['sky',3,null],['throw',3,Math.min(.18,.3*Math.max(0,T-tP))]]);
/* ⑥ wards / heals / buffs (Ofuda Ward, Inari's Blessing, Moonlight Form, Inari's Grace): the paper charm raised · praying, eyes
   closed, up to the release · the charm let go over the open palm */
for(const k of ['knWard','knBless','kbMoonlight','kcGrace'])
  swap(k,'charm',(tP,V)=>[['charm',0,.35*tP],['charm',1,.35*tP],['charm',2,.3*tP],['charm',3,null]]);

/* ⑧ knocked out: while the play-mode death window is open she lies in the KO pose of her view */
if(HAS('ko')){let OVE;const OV=()=>{if(!OVE&&(OVE===undefined||document.readyState!=='complete'))OVE=document.getElementById('deathov')||null;return !!OVE&&OVE.style.display==='flex';};const PF=window.playerFrame;
  window.playerFrame=playerFrame=function(){if(OV()&&!player.action)return {st:'ko',d:player.dir,f:0};return PF.apply(this,arguments);};}
window.KITPOSE={side,build,swap,ON};
})();
