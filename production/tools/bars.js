// Faith Lab info bars: ink label panel with gold rays (slanted like the transition), cream paper body, optional QR.
// Usage: node bars.js <outdir>   (needs base.html and qr.json next to this file)
const {chromium}=require('playwright');const fs=require('fs');
const QR=JSON.parse(fs.readFileSync(__dirname+'/qr.json','utf8'));
const OUT=process.argv[2];
const qr=k=>QR[k].replace(/width="[^"]+" height="[^"]+"/,'width="100%" height="100%"').replace('<path ','<path fill="#2a2110" ');
const SKEW=18; // same angle as the gold transition
const bar=({label,kick,main,sub,q})=>`
<div style="position:absolute;left:100px;bottom:86px;height:210px;display:flex;filter:drop-shadow(0 16px 36px rgba(0,0,0,.38))">
 <!-- ink label panel -->
 <div style="position:relative;width:470px;height:210px;clip-path:polygon(0 0,100% 0,calc(100% - 68px) 100%,0 100%);
   background:radial-gradient(ellipse 90% 120% at 30% 0%,#4a3815 0%,#241b0b 55%,#150f06 100%)">
  <div style="position:absolute;inset:-40%;background:repeating-conic-gradient(from 0deg at 30% 0%,rgba(228,199,126,.11) 0deg 3deg,transparent 3deg 9deg)"></div>
  <div style="position:absolute;left:46px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
   <div class="ui" style="font-size:19px;font-weight:800;letter-spacing:.34em;text-transform:uppercase;color:#e4c77e">${kick}</div>
   <div class="serif" style="font-size:70px;line-height:1.02;font-style:italic;margin-top:6px;white-space:nowrap" ><span class="goldtxt" style="padding-right:8px">${label}</span></div>
  </div>
 </div>
 <!-- cream paper body, tucked under the slant -->
 <div style="position:relative;margin-left:-68px;height:210px;padding:0 ${q?'34px':'70px'} 0 118px;display:flex;align-items:center;gap:46px;
   clip-path:polygon(68px 0,100% 0,100% 100%,0 100%);background:linear-gradient(180deg,#fffdf7,#fbf1da)">
  <div style="position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,#8a6a16,#e4c77e 40%,#c9a13b)"></div>
  <div style="display:flex;flex-direction:column;gap:10px">
   <div class="serif" style="font-size:62px;line-height:1.02;color:#2a2110;white-space:nowrap">${main}</div>
   <div class="ui" style="font-size:21px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:#7d6e4c;white-space:nowrap">${sub}</div>
  </div>
  ${q?`<div style="flex:none;display:flex;flex-direction:column;align-items:center;gap:5px;margin-top:8px">
    <div style="width:140px;height:140px;padding:9px;background:#fff;border:2px solid #c9a13b;border-radius:14px">${qr(q)}</div>
    <div class="ui" style="font-size:13px;font-weight:800;letter-spacing:.3em;color:#8a6a16">SCAN ME</div></div>`:''}
  <div class="script" style="position:absolute;right:${q?'230px':'40px'};top:10px;font-size:38px;line-height:1;color:rgba(201,161,59,.6)">Faith Lab</div>
 </div>
</div>`;
const dot='<span style="color:#c9a13b"> · </span>';
const gold=s=>`<span style="color:#a8811f;font-style:italic">${s}</span>`;
const items=[
 ['bar-study-notes',{kick:'Free PDF',label:'Study Notes',main:`Comment ${gold('“LAB”')} and I’ll send them`,sub:`Every Scripture we read${dot}NIV${dot}link in the description`}],
 ['bar-follow-instagram',{kick:'Instagram',label:'Follow',main:`@demetricemwilliams`,sub:`Prayers${dot}Reels${dot}Scripture every week`,q:'ig'}],
 ['bar-subscribe',{kick:'YouTube',label:'Subscribe',main:`New Faith Lab ${gold('every first Thursday')}`,sub:`7 PM ET${dot}turn on notifications`}],
 ['bar-prayer',{kick:'By name',label:'Prayer',main:`Type ${gold('one word')} in the chat`,sub:`I will pray over every one`}],
 ['bar-next-episode-feb4',{kick:'Faith Lab',label:'Next Month',main:`Where Is God ${gold('When It Hurts?')}`,sub:`Thursday, Feb 4${dot}7 PM ET${dot}YouTube`}],
 ['bar-next-episode-mar4',{kick:'Faith Lab',label:'Next Month',main:`Who Is Jesus? ${gold('Part 1 of 2')}`,sub:`Thursday, Mar 4${dot}7 PM ET${dot}YouTube`}],
 ['bar-help-988',{kick:'24/7 · Free',label:'Need Help?',main:`Call or text ${gold('988')}`,sub:`Suicide &amp; Crisis Lifeline${dot}confidential`,q:'988'}],
 ['bar-help-domestic-violence',{kick:'24/7 · Free',label:'Not Safe?',main:`Call ${gold('1-800-799-7233')}`,sub:`National Domestic Violence Hotline${dot}thehotline.org`,q:'dv'}],
  ['bar-connect',{kick:'Stay connected',label:'Connect',main:`@demetricemwilliams`,sub:`Instagram${dot}Faith Lab on YouTube${dot}1st Thursday, 7 PM ET`,q:'ig'}],
  ['bar-salvation',{kick:'Romans 10:9',label:'Say Yes',main:`Ready to follow ${gold('Jesus')}? Pray with me.`,sub:`Then comment “YES”${dot}I’ll send your next steps`}],
];
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
 await pg.goto('file://'+__dirname+'/base.html');await pg.evaluate(()=>document.fonts.ready);
 for(const [n,o] of items){
  await pg.evaluate(h=>{const r=document.getElementById('root');r.className='f';r.style.width='1920px';r.style.height='1080px';r.innerHTML=h;return document.fonts.ready},bar(o));
  const w=await pg.evaluate(()=>document.querySelector('#root>div').getBoundingClientRect().right);
  if(w>1820)console.warn('TOO WIDE',n,w);
  await pg.screenshot({path:`${OUT}/${n}.png`,omitBackground:true});}
 await br.close();console.log(items.length)})();
