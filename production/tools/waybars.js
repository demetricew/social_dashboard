// Two-tier "ways to…" bars (Giving, Connect). Fill in links.json, then: node waybars.js <outdir>
// Empty values are left off the strip automatically. QR codes are made from links.json too (needs: pip install qrcode).
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const OUT=process.argv[2];const C=JSON.parse(fs.readFileSync(process.argv[3]||__dirname+'/links.json','utf8'));
const qrSvg=url=>execFileSync('python3',['-c',`import sys,qrcode,qrcode.image.svg as s
q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=0,image_factory=s.SvgPathImage);q.add_data(sys.argv[1]);q.make(fit=True)
print(q.make_image().to_string().decode())`,url]).toString().replace(/width="[^"]+" height="[^"]+"/,'width="100%" height="100%"').replace('<path ','<path fill="#2a2110" ');
const B=s=>`<b style="color:#2a2110;font-weight:800">${s}</b>`;
const sep='<span style="color:#c9a13b;padding:0 14px">|</span>';
const bar=({title,ways,qr,sig=true})=>`
<div style="position:absolute;left:96px;right:96px;bottom:74px;height:236px;filter:drop-shadow(0 16px 36px rgba(0,0,0,.4))">
 ${qr?`<div style="position:absolute;left:0;top:0;width:236px;height:236px;background:#fffcf4;border:3px solid #c9a13b;border-radius:20px;padding:16px;display:flex;flex-direction:column;align-items:center;gap:4px">
   <div style="width:182px;height:182px">${qrSvg(qr)}</div><div class="ui" style="font-size:13px;font-weight:800;letter-spacing:.32em;color:#8a6a16">SCAN ME</div></div>`:''}
 <div style="position:absolute;left:${qr?262:0}px;right:0;top:0;height:150px;overflow:hidden;clip-path:polygon(0 0,100% 0,calc(100% - 46px) 100%,0 100%);
   background:radial-gradient(ellipse 70% 160% at 20% 0%,#4a3815 0%,#241b0b 50%,#140f06 100%)">
  <div style="position:absolute;inset:-60%;background:repeating-conic-gradient(from 0deg at 25% 0%,rgba(228,199,126,.10) 0deg 3deg,transparent 3deg 9deg)"></div>
  <div style="position:absolute;left:44px;right:90px;top:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:30px">
   <div class="serif" style="font-size:88px;line-height:1;color:#fffcf4;white-space:nowrap">${title}</div>
   ${sig?`<div style="display:flex;align-items:baseline;gap:12px;white-space:nowrap"><span class="ui" style="font-size:22px;font-weight:600;color:#e4c77e">with</span><span class="script goldtxt" style="font-size:70px;line-height:.9;padding:0 14px">Demetrice Williams</span></div>`:''}
  </div></div>
 <div style="position:absolute;left:${qr?262:0}px;right:46px;top:158px;height:78px;background:linear-gradient(180deg,#fffdf7,#fbf1da);border-top:4px solid #c9a13b;
   display:flex;align-items:center;padding:0 36px;overflow:hidden">
  <div class="ui" style="font-size:28px;font-weight:600;color:#5c4f32;white-space:nowrap;letter-spacing:.01em" data-fit>${ways}</div></div>
</div>`;
const g=C.giving||{},s=C.social||{};const items=[];
{const w=[];if(g.qr)w.push('SCAN THE CODE');if(g.text_keyword&&g.text_number)w.push(`${B('TEXT')} “${g.text_keyword}” TO ${g.text_number}`);
 if(g.website)w.push(`${B('VISIT')} ${g.website.toUpperCase()}`);for(const x of g.apps||[])w.push(`${B(x.name.toUpperCase())} ${x.handle}`);
 if(w.length)items.push(['bar-giving',{title:'Ways to <span style="font-style:italic;color:#e4c77e">Give</span>',ways:w.join(sep),qr:g.qr,sig:false}]);}
{const w=[];if(s.website)w.push(`${B('WEB')} ${s.website}`);for(const x of s.networks||[])w.push(`${B(x.name.toUpperCase())} ${x.handle}`);
 if(w.length)items.push(['bar-connect-two-tier',{title:'Stay <span style="font-style:italic;color:#e4c77e">Connected</span>',ways:w.join(sep),qr:s.qr}]);}
items.push(['bar-salvation-two-tier',{title:'Say Yes to <span style="font-style:italic;color:#e4c77e">Jesus</span>',ways:`${B('ROMANS 10:9')}${sep}PRAY WITH ME${sep}THEN COMMENT ${B('“YES”')} AND I’LL SEND YOUR NEXT STEPS`,sig:false}]);
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
 await pg.goto('file://'+__dirname+'/base.html');await pg.evaluate(()=>document.fonts.ready);
 for(const [n,o] of items){
  await pg.evaluate(h=>{const r=document.getElementById('root');r.className='f';r.style.width='1920px';r.style.height='1080px';r.innerHTML=h;return document.fonts.ready},bar(o));
  await pg.evaluate(()=>{const e=document.querySelector('[data-fit]');let z=28;while(e.scrollWidth>e.parentElement.clientWidth-72&&z>16){z--;e.style.fontSize=z+'px'}});
  await pg.screenshot({path:`${OUT}/${n}.png`,omitBackground:true});console.log(n);}
 await br.close()})();
