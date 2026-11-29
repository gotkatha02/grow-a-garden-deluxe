/* 2.5D Golden Sheep extra poses (owner 2026-11-29: his ChatGPT sheets from SHEEP25_POSE_PROMPTS_TH.md, Drive folder 'Sheep').
   Atlas states in assets_sheep25.js (cut by `python -X utf8 -I tools/sheet_state.py tools/clips/sheep25_<pose>.json`):
     hop 6 (① lamb hop) · point 4 (② staff pointed forward) · plant 4 (③ staff planted in the ground) · sing 4 (④ singing) ·
     throw 4 (⑤ underarm throw, empty hand) · bless 4 (⑥ hug the staff, then arms open) · sky 4 (⑦ staff raised to the sky) ·
     hurt (⑧ one picture per view, replaces the clip-made flinch row, the engine plays it by itself) · ko (⑨ one picture per
     view, shown while the play-mode death window is open). Every frame has its orb socket (sheep_vfx.js crook() / tip()).
   Almost every active is sBurst → buffAct (char_sheep.js): tP = a.windup = the release, the action ends at a.dur = tP + .15 s.
   Each skill keeps its action EXACTLY: the same seq total, windup, dur and events — only the frames shown change (a NEW seq
   array). The sheets are ONE view (front three-quarter facing right = SE, the engine mirrors SW / W), so a skill uses them
   only while she faces S / SE / E / SW / W (SE or SW by the horizontal side); facing N / NE / NW keeps the clip frames.
   Unchanged (as the prompt doc planned): the basic swing (sSwing), Sun Chariot (three swings of the attack row), Woolly Cloud.
   ?shpose=0 = the clip frames only (this file does nothing). */
(function(){
if(typeof CHAR==='undefined'||CHAR!=='sheep'||!window.SHE25||/[?&]shpose=0/.test(location.search))return;
if(typeof SPR_META==='undefined'||!SPR_META.states||!SPR_META.states.point||!SPR_META.states.hop)return;   // atlas without the poses
const HAS=s=>!!SPR_META.states[s];
function side(){const d=player.dir;if(d==='N'||d==='NE'||d==='NW')return null;return Math.cos(player.phi)>=0?'SE':'SW';}
/* parts [[state, frame, seconds | null], ...] -> entries summing to exactly T s (null parts share what is left) */
function build(parts,d,T){T=Math.max(0,T);const fixed=parts.reduce((a,p)=>a+(p[2]==null?0:Math.max(0,p[2])),0),nf=parts.filter(p=>p[2]==null).length;
  let k=1,fill=0;if(nf){fill=Math.max(0,T-fixed)/nf;if(fixed>T)k=T/fixed;}else if(fixed>0)k=T/fixed;
  const o=parts.map(p=>({st:p[0],d,f:p[1],ms:1000*(p[2]==null?fill:Math.max(0,p[2])*k)})).filter(e=>e.ms>.01);
  const sum=o.reduce((a,e)=>a+e.ms,0);if(o.length)o[o.length-1].ms+=T*1000-sum;   // float dust onto the last entry
  return o;}
const ON={};
/* wrap SKILLS[k].make: fn(tP, V, a) returns the parts list; V = the visible time after the release (a.dur − tP) */
function swap(k,st,fn){const S=SKILLS[k];if(!S||!S.make||!HAS(st))return;const mk=S.make;ON[k]=st;
  S.make=function(c){const a=mk.apply(this,arguments);if(!a||!a.seq||!a.seq.length)return a;
    try{const d=side();if(d){const T=seqTotal(a.seq),tP=Math.min(a.windup||0,T),V=Math.max(0,Math.min(T,a.dur||T)-tP),s=build(fn(tP,V,a),d,T);
        if(s.length){const T2=seqTotal(s);if(Math.abs(T2-T)>1e-6)console.warn('sheep pose: seq total changed',k,T,T2);a.seq=s;a._shPose=st;}}}catch(e){console.warn('sheep pose',k,e);}
    return a;};}

/* ① Woolly Hop (walk row ×3 before, act dur .34 s; dashUpd lifts her by player.z over 0–.28 s): crouch · take-off · rising ·
   top of the hop · landing crouch as the arc ends · rising */
swap('snHop','hop',()=>[['hop',0,.03],['hop',1,.05],['hop',2,.08],['hop',3,.1],['hop',4,.07],['hop',5,null]]);
/* ② Light Ball (the buff peak held while it charges, then the attack tail): gathering held for the charge · the staff pointed at
   the release · held · recovering */
swap('snLight','point',tP=>[['point',0,tP],['point',1,.08],['point',2,.1],['point',3,null]]);
/* ② staff pointed at a target or line: gathering · pointing from just before the release · held */
for(const k of ['saSun','saEcho','sbThread','sbHex','sbRam','sbShatter'])
  swap(k,'point',(tP,V)=>[['point',0,.7*tP],['point',1,.3*tP+.5*V],['point',2,Math.max(.5*V,.05)],['point',3,null]]);
/* ③ circles on the ground: lifting the staff · planted at the release (eyes closed) · held */
for(const k of ['saSanct','saPurify','saRain','sbSleep','sbFate'])
  swap(k,'plant',(tP,V)=>[['plant',0,.65*tP],['plant',1,.35*tP+.5*V],['plant',2,Math.max(.5*V,.05)],['plant',3,null]]);
/* ④ songs: breathing in · singing into the release · singing on · the end of the song */
for(const k of ['saHymn','sbLullaby','sbSong','sbSiren','scCharm','scSirens'])
  swap(k,'sing',(tP,V)=>[['sing',0,.45*tP],['sing',1,.55*tP],['sing',2,Math.max(V,.08)],['sing',3,null]]);
/* ⑤ Medea's Cauldron: wind-up · the throw at the release · follow-through */
swap('sbCauldron','throw',(tP,V)=>[['throw',0,.75*tP],['throw',1,.25*tP+.4*V],['throw',2,Math.max(.6*V,.05)],['throw',3,null]]);
/* ⑥ heals / shields / buffs: hugging the staff, eyes closed · arms opened wide at the release (the blessing) · held */
for(const k of ['snChannel','saShield','saAegis','saHand','saHermes','scShearing'])
  swap(k,'bless',(tP,V)=>[['bless',0,tP],['bless',1,.5*V],['bless',2,Math.max(.5*V,.05)],['bless',3,null]]);
/* ⑦ the ults (Blessing of Olympus · Fleece of Colchis): looking up · the staff raised to the sky into the release · held */
for(const k of ['saOlympus','sbColchis'])
  swap(k,'sky',(tP,V)=>[['sky',0,.3*tP],['sky',1,.7*tP],['sky',2,Math.max(V,.1)],['sky',3,null]]);

/* ⑨ knocked out: while the play-mode death window is open she lies in the KO pose of her view */
if(HAS('ko')){let OVE;const OV=()=>{if(!OVE&&(OVE===undefined||document.readyState!=='complete'))OVE=document.getElementById('deathov')||null;return !!OVE&&OVE.style.display==='flex';};const PF=window.playerFrame;
  window.playerFrame=playerFrame=function(){if(OV()&&!player.action)return {st:'ko',d:player.dir,f:0};return PF.apply(this,arguments);};}
window.SHPOSE={side,build,swap,ON};
})();
