// Wide "info bar" lower thirds (badge · big label · info lines · optional QR) for Faith Lab.
const {chromium}=require('playwright');const fs=require('fs');
const QR=JSON.parse(fs.readFileSync(__dirname+'/qr.json','utf8'));
const OUT=process.argv[2];
const qr=k=>QR[k].replace(/width="[^"]+" height="[^"]+"/,'width="100%" height="100%"').replace('<path ','<path fill="#1a1308" ');
const badge=`<div style="position:relative;width:210px;height:210px;flex:none">
 <svg viewBox="0 0 210 210" width="210" height="210" style="position:absolute;inset:0"><defs><path id="c" d="M105,105 m-82,0 a82,82 0 1,1 164,0 a82,82 0 1,1 -164,0"/></defs>
 <circle cx="105" cy="105" r="101" fill="none" stroke="#e9c987" stroke-width="2.5"/><circle cx="105" cy="105" r="62" fill="none" stroke="#e9c987" stroke-width="1.5" opacity=".7"/>
 <text font-family="Plus Jakarta Sans" font-weight="800" font-size="17.5" letter-spacing="4.2" fill="#f3dcae"><textPath href="#c">FAITH LAB · WITH DEMETRICE WILLIAMS ·</textPath></text></svg>
 <div class="serif" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:66px;color:#f3dcae;letter-spacing:-.02em">F<span style="font-style:italic;color:#e0b75a">L</span></div></div>`;
const veins=`<svg style="position:absolute;inset:0;width:100%;height:100%" preserveAspectRatio="none"><filter id="v" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency=".0016 .0042" numOctaves="6" seed="23"/>
 <feColorMatrix type="matrix" values="0 0 0 0 .89  0 0 0 0 .72  0 0 0 0 .33  1.6 0 0 0 -.3"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0"/></feComponentTransfer></filter>
 <rect width="100%" height="100%" filter="url(#v)" opacity=".6"/></svg>`;
const bar=(label,lines,qrKey,labelSize=128)=>`<div style="position:absolute;left:80px;right:80px;bottom:64px;height:270px;border-radius:34px;overflow:hidden;
  background:radial-gradient(ellipse 60% 120% at 25% 30%,#3b2d13 0%,#21190b 55%,#140f06 100%);box-shadow:0 18px 50px rgba(0,0,0,.45),inset 0 0 0 2px rgba(233,201,135,.35)">
 ${veins}
 <div style="position:absolute;inset:0;background:linear-gradient(100deg,rgba(255,240,200,.07) 0%,transparent 30%,transparent 70%,rgba(255,240,200,.05) 100%)"></div>
 <div style="position:absolute;inset:0;display:flex;align-items:center;gap:44px;padding:0 ${qrKey?'26px':'60px'} 0 38px">
  ${badge}
  <div class="cond" style="font-size:${labelSize}px;line-height:1;color:#f3dcae;white-space:nowrap;letter-spacing:.01em;text-shadow:0 2px 0 rgba(0,0,0,.25)">${label}</div>
  <div style="flex:1;display:flex;flex-direction:column;gap:6px;min-width:0">${lines.map((l,i)=>`<div class="cond" style="font-size:${i==0?60:50}px;line-height:1.12;color:#f3dcae;white-space:nowrap;text-shadow:0 2px 8px rgba(0,0,0,.6)">${l}</div>`).join('')}</div>
  ${qrKey?`<div style="flex:none;width:226px;height:226px;background:#fff;border-radius:22px;padding:18px;box-shadow:0 4px 14px rgba(0,0,0,.3)">${qr(qrKey)}</div>`:''}
 </div></div>`;
const u=s=>`<span style="border-bottom:5px solid #e0b75a;padding-bottom:2px">${s}</span>`;
const g=s=>`<span style="color:#e0b75a">${s}</span>`;
const sep=g(' | ');
const items=[
 ['bar-study-notes',bar('STUDY NOTES',[`COMMENT “${u('LAB')}” FOR THE FREE PDF`,`EVERY SCRIPTURE WE READ${sep}NIV`,`LINK IN THE DESCRIPTION`])],
 ['bar-follow-instagram',bar('FOLLOW',[`INSTAGRAM ${u('@DEMETRICEMWILLIAMS')}`,`PRAYERS${sep}REELS${sep}SCRIPTURE`,`NEW POSTS EVERY WEEK`],'ig',120)],
 ['bar-subscribe',bar('SUBSCRIBE',[`FAITH LAB ON ${u('YOUTUBE')}`,`FIRST THURSDAY${sep}7 PM ET`,`TURN ON NOTIFICATIONS`])],
 ['bar-prayer',bar('PRAYER',[`WANT PRAYER ${u('BY NAME')}?`,`TYPE ONE WORD IN THE CHAT`,`I WILL PRAY OVER EVERY ONE`])],
 ['bar-next-episode-feb4',bar('NEXT MONTH',[`WHERE IS GOD ${u('WHEN IT HURTS?')}`,`THURSDAY, FEB 4${sep}7 PM ET`,`FAITH LAB ON YOUTUBE`],null,110)],
 ['bar-next-episode-mar4',bar('NEXT MONTH',[`${u('WHO IS JESUS?')} PART 1 OF 2`,`THURSDAY, MAR 4${sep}7 PM ET`,`FAITH LAB ON YOUTUBE`],null,110)],
 ['bar-help-988',bar('NEED HELP?',[`CALL OR TEXT ${u('988')}`,`SUICIDE &amp; CRISIS LIFELINE${sep}24/7`,`FREE${sep}CONFIDENTIAL${sep}988LIFELINE.ORG`],'988',110)],
 ['bar-help-domestic-violence',bar('NOT SAFE?',[`CALL ${u('1-800-799-7233')}`,`NATIONAL DOMESTIC VIOLENCE HOTLINE`,`24/7${sep}THEHOTLINE.ORG`],'dv',110)],
];
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
 await pg.goto('file://'+__dirname+'/base.html');await pg.evaluate(()=>document.fonts.ready);
 for(const [n,h] of items){
  await pg.evaluate(h=>{const r=document.getElementById('root');r.className='f';r.style.width='1920px';r.style.height='1080px';r.innerHTML=h;return document.fonts.ready},h);
  // shrink the info lines if anything overflows
  await pg.evaluate(()=>{for(const col of document.querySelectorAll('.cond')){let s=parseFloat(col.style.fontSize);const p=col.parentElement;
    while(p.scrollWidth>p.clientWidth+1&&s>30){s-=2;for(const c of p.children)c.style.fontSize=(parseFloat(c.style.fontSize)-2)+'px'}}});
  await pg.screenshot({path:`${OUT}/${n}.png`,omitBackground:true});}
 await br.close();console.log(items.length)})();
