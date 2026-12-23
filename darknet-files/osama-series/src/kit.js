// storyboard shorthand shared by every episode of the series
import * as L from './lib.js';import IM from '../img/index.json';import {X} from './lib.js';
export * from './lib.js';
export const SY='Symbolic illustration',RC='Reconstruction',MP='Map: simplified, modern borders',DS='Summary card, made for this video',SL='Silhouette, no rights-cleared photograph';
export const R='#7a1f28',GO='#8a6a1f',GR='#1f6a40',BL='#2f4f8a',RD=t=>`<span style="color:#ff3a42">${t}</span>`;
export const G=(t,gl,dom,lb=SY,o={})=>({t,gl:typeof gl=='string'?[gl,{}]:gl,dom,lb,...o}),B=(t,bg,dom,lb='',o={})=>({t,bg,dom,lb,...o});
// close-up maps of Afghanistan and Pakistan get tinted countries, so a border is always in view
const CLOSE=o=>!o.st&&[o.c0,o.c1].some(c=>c[0]>60&&c[2]<=17)?{st:{Afghanistan:['#5a3a3f',null],Pakistan:['#2f5247',null]}}:{};
export const M=(t,o,dom,x={})=>G(t,['map',{sh:.17,...CLOSE(o),...o}],dom,MP,x);
export const slam=t=>({hits:[[t,'slam']]}),boom=t=>({hits:[[t,'boom']]}),pno=t=>({hits:[[t,'piano']]}),stp=t=>({hits:[[t,'stamp']]}),sho=t=>({hits:[[t,'shutter']]});
// full-frame photograph; falls back to a scene if the picture was not cleared
const ALT={obama:'sit',colehole:'cole',cole:'colehole',nairmem:'arlmem',wtc93:'wtc93b',wtc93b:'wtc93',muj2:'muj1',muj1:'muj2',sov3:'sov2',comp:'compair',tarnak:'tarnak2'};
export const WANT=(n,img,...r)=>L.WANT(n,IM[img]?img:null,...r);
export const P=(t,k,dom,alt,o={},img=IM[k]?k:ALT[k])=>IM[img]?{t,ph:{img,op:IM[img].op,small:IM[img].w<800||img=='arlmem',sh:o.sh,...(o.ph||{})},dom,lb:IM[img].cr,...o}:G(t,alt,dom,SY,o);
export const WHO={obl:['OSAMA BIN LADEN','Founder of al-Qaeda','x'],zaw:['AYMAN AL-ZAWAHIRI','Bin Laden\'s deputy','x'],ksm:['KHALID SHEIKH MOHAMMED','Accused 9/11 planner','x'],ksm22:['KHALID SHEIKH MOHAMMED','Guantanamo Bay, 2022','x'],zub:['ABU ZUBAYDAH','Held without charge','x'],zub24:['ABU ZUBAYDAH','Guantanamo Bay, 2024','x'],hamza:['HAMZA BIN LADEN','Son of Osama bin Laden','x'],omar:['MULLAH OMAR','Taliban leader, 1996-2013','x'],azzam:['ABDULLAH AZZAM','Preacher and recruiter','x'],bashir:['OMAR AL-BASHIR','Ruler of Sudan, 1989-2019','mil'],turabi:['HASSAN AL-TURABI','Islamist leader, Sudan','x'],mubarak:['HOSNI MUBARAK','President of Egypt','suit'],yousef:['RAMZI YOUSEF','Convicted, 1993 bombing','x'],kuw:['ABU AHMED AL-KUWAITI','The courier','x'],erwa:['ELFATIH ERWA','Sudanese official','suit'],fahd:['KING FAHD','Saudi Arabia, 1982-2005','x']};
WHO.bashir2=WHO.bashir;
export const CARD=(k,at,o={})=>{if(k=='bashir'&&!IM.bashir&&IM.bashir2)k='bashir2';const w=WHO[k],n=o.name||w[0],r=o.role||w[1];return IM[k]&&IM[k].face!==0?L.PIC(n,r,at,{img:k,op:IM[k].op,...(X.reel?{rs:1.05,ry:1095}:{}),...o}):L.SIL(n,r,w[2],at,{...(X.reel?{rs:1.22,ry:1095}:{sc:1.08}),...o})};
const LBL=k=>k=='bashir'&&!IM.bashir&&IM.bashir2?IM.bashir2.cr:IM[k]&&IM[k].face!==0?IM[k].cr:SL;
// portrait card over a moving scene or a plain ground
export const F=(t,bg,k,dom,c={},o={})=>{const d=()=>CARD(k,c.at??t+.08,c)+(dom?dom():'');return typeof bg=='string'?B(t,bg,d,LBL(k),o):G(t,bg,d,LBL(k),{sh:'c',...o})};
export const BT=(n,t,at)=>`<div class=btag style="opacity:${Math.min(1,Math.max(0,(performance.X-at)/.3))}">${n} of 5 - ${t}</div>`;
export const TI=(n,t,gl,o={})=>G(-3.2,gl,()=>L.TITLE(n,t,-3),o.lb||SY,{hits:[[-2.7,'boom']],...o});
export const TM=(n,t,m)=>M(-3.2,m,()=>L.TITLE(n,t,-3),{hits:[[-2.7,'boom']]});
export const FINR=(s,i,sub,gl)=>G(s(i),gl,()=>L.END(s(i)+.1,'SEE THE|WHOLE *FILE*',sub,{ry:240}),SY,{hits:[[s(i)+.2,'slam']]});
export const FIN=(s,i,gl)=>G(s(i)+.1,gl,()=>L.END(s(i)+.15,'SEE THE WHOLE *FILE*','Subscribe for the next file')+L.FRAMES(s(i)+.15)+L.SRC(s(i)+.9),'',{sh:'c',nocap:1,hits:[[s(i)+.3,'slam']]});
export const MAIN=(t,gl)=>G(t,gl,()=>L.MAINT(t),'',{sh:'c',nocap:1,fx:'flash',hits:[[t+.35,'slam'],[t+1.9,'stamp']]});
// cameras for the tall reel frame
export const RV={guest:{a:[.9,1.6,5.6,0,1.45,0,42],b:[.4,1.45,4.4,0,1.4,0,42]},pass:{a:[4.2,2.8,13,.4,2.0,-3,40],b:[2.6,2.4,10.4,.4,1.9,-3,40]},farm:{a:[.8,1.7,7.2,1.6,1.1,0,44],b:[1.4,1.5,5.4,1.9,1.05,0,44]},tarnak:{a:[-1.2,2.4,10.5,0,1.8,-4,46],b:[-.4,2.1,8,0,1.8,-4,46]},ledger:{a:[-.1,1.7,2.3,.2,.02,.05,40],b:[.15,1.3,1.8,.22,.03,.05,40]},chairfile:{a:[-.9,1.75,4.4,.1,.72,0,42],b:[-.4,1.55,3.6,.1,.74,0,42]},family:{a:[-.4,.95,2.9,.14,.5,0,40],b:[-.1,.8,2.3,.15,.52,0,40]},trash:{a:[-.6,1.6,5.6,.3,1.0,-.4,46],b:[-.1,1.45,4.6,.3,1.0,-.4,46]},balcony:{a:[-.7,1.75,5.2,.8,.95,-2,44],b:[-.1,1.6,4.2,.85,.98,-2,44]},gitmo:{a:[-.6,1.7,7.4,1.6,2.7,-5,48],b:[.2,1.6,5.8,1.8,2.8,-5,48]},wall:{a:[-1.2,1.4,3.6,.2,1.35,-1.6,44],b:[-.3,1.35,2.9,.3,1.35,-1.6,44]},letter:{a:[-.1,1.45,2.3,.15,.02,0,40],b:[.12,1.15,1.8,.18,.03,0,40]},ship:{a:[-2,2.4,16,0,3.2,-16,46],b:[-.6,2.2,13,0,3.3,-16,46]},bazaar:{a:[.3,1.7,6.6,0,1.9,-6,50],b:[0,1.65,4.8,0,1.95,-6,50]},trek:{a:[-1,1.4,8.4,.3,1.9,-8,46],b:[-.2,1.35,7.2,.3,2.0,-8,46]},compound:{a:[-1,3.2,12,.4,2.7,-5,46],b:[-.4,2.8,10,.6,2.8,-5,46]},cave:{a:[.4,1.5,7,0,1.6,-2,46],b:[.2,1.5,6,0,1.6,-2,46]},plane:{a:[1.4,-.9,11,0,.75,0,44],b:[.8,-.7,10,0,.9,0,44]}};
export const V=(n,o={})=>[n,{...(RV[n]||{}),...o}];
// map views [lon,lat,span,tilt]
export const VW={af:[67,33.2,15,1.05],afw:[66,31,24,1.08],pes:[70.6,34.1,13,1.0],east:[70,33.7,10.5,.95],kan:[65.6,31.6,14,1.0],kab:[68.2,34.2,17,1.0],reg:[60,29,34,1.08],gulf:[48,26,28,1.08],red:[39,19,24,1.06],sud:[31.5,15.8,16,1.04],afr:[41,8,40,1.08],eaf:[37.6,-3.4,12,1.0],wide:[52,24,54,1.1],abb:[72.6,33.9,4,.96],ade:[45,13.6,10,1.0]};
