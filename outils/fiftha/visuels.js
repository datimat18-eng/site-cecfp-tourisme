// Visuels officiels (affiche, carré, story, bannière, aperçus de partage) rendus à la charte.
const {chromium}=require('playwright'), fs=require('fs');
const R=require('path').join(__dirname,'../../site/fiftha/assets/');
const b64=(f,m)=>`data:${m};base64,`+fs.readFileSync(R+f).toString('base64');
const font=(n,f,w)=>`@font-face{font-family:${n};font-weight:${w};src:url(${b64('fonts/'+f,'font/woff2')})}`;
const css=font('S','saira-800.woff2',800)+font('S','saira-700.woff2',700)+font('T','sans-600.woff2',600)+
`*{margin:0;padding:0;box-sizing:border-box}body{background:#0F2D3D;color:#fff;font-family:T;overflow:hidden}
.p{position:relative;width:100vw;height:100vh;display:flex;align-items:center;justify-content:center;text-align:center;
background:radial-gradient(circle at 90% 8%,#3a9a8c66,transparent 45%),radial-gradient(circle at 5% 95%,#ff704055,transparent 45%),#0F2D3D}
.bande{position:absolute;left:0;right:0;bottom:0;height:2.2vmin;background:linear-gradient(90deg,#FF7040 33%,#3A9A8C 33% 66%,#578494 66%)}
.logo{background:#fff;border-radius:3vmin;padding:2.5vmin}.logo img{display:block;width:100%}
h1{font:800 15.5vmin/1 S}h1 em{font-style:normal;color:#FF7040}.d{font:700 7vmin S}.l{font-size:4vmin}.t{font-size:3.8vmin;line-height:1.35;color:#d9ecea}.u{font:700 3.2vmin S;color:#9fd3ca}`;
const tx={fr:{d:'27 – 29 MAI 2027',l:'Hôtel Président · Yamoussoukro',t:'Gastronomie et tourisme culturel africain,<br>leviers de développement et d’identité',s:'Forum International de la Formation<br>Touristique et Hôtelière en Afrique'},
 en:{d:'27 – 29 MAY 2027',l:'Hôtel Président · Yamoussoukro',t:'African gastronomy and cultural tourism,<br>drivers of development and identity',s:'International Forum on Tourism and<br>Hospitality Training in Africa'}};
const logo=b64('img/logo.png','image/png'), U='cecfp-tourisme.com/fiftha';
const col=(t,g,w)=>`<div style="display:flex;flex-direction:column;align-items:center;gap:${g}vh;padding:0 6vw"><div class="logo" style="width:${w}vmin"><img src="${logo}"></div><p class="t">${t.s}</p><h1>FIFTHA <em>2027</em></h1><p class="t">${t.t}</p><div><p class="d">${t.d}</p><p class="l">${t.l}</p></div><p class="u">${U}</p></div>`;
const img=(f)=>b64('img/'+f,'image/jpeg');
const flyer=(t,photo,haut)=>`<div style="position:absolute;inset:0;background:#fff;color:#0F2D3D;display:flex;flex-direction:column;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:3vw;padding:3vh 5vw;text-align:left"><img src="${logo}" style="height:15vh"><p style="font-size:3.4vmin;color:#3A6272">${t.s}</p></div>
<div style="text-align:center"><h1 style="font-size:13.5vmin">FIFTHA <em>2027</em></h1><p style="font-size:3.6vmin;line-height:1.35;padding:1vh 5vw 2vh">${t.t}</p></div>
<img src="${img(photo)}" style="width:100%;height:${haut}vh;object-fit:cover">
<div style="background:#0F2D3D;color:#fff;width:100%;text-align:center;padding:3vh 4vw 5vh"><p class="d">${t.d}</p><p class="l">${t.l}</p><p class="u">${U}</p></div></div>`;
const large=(t)=>`<div style="display:flex;align-items:center;gap:5vw"><div class="logo" style="width:52vmin"><img src="${logo}"></div><div style="text-align:left"><h1 style="font-size:19vmin">FIFTHA <em>2027</em></h1><p class="d" style="font-size:9vmin">${t.d}</p><p class="l" style="font-size:6vmin">${t.l}</p><p class="u" style="font-size:5vmin;margin-top:3vmin">${U}</p></div></div>`;
(async()=>{fs.mkdirSync(R+'kit',{recursive:true});const br=await chromium.launch(), pg=await br.newPage();
for(const [lang,t] of Object.entries(tx)){
 for(const [n,w,h,html,dir,ext] of [['afrique',1080,1350,flyer(t,'afrique.jpg',35),'kit','png'],['salle',1080,1350,flyer(t,'salle.jpg',25),'kit','png'],['affiche',1080,1350,col(t,2.2,30),'kit','png'],['carre',1080,1080,col(t,1.1,17),'kit','png'],['story',1080,1920,col(t,3.4,52),'kit','png'],['banniere',728,180,large(t),'kit','png'],['og',1200,630,large(t),'img','jpg']]){
  await pg.setViewportSize({width:w,height:h});
  await pg.setContent(`<style>${css}</style><div class="p">${html}<div class="bande"></div></div>`);
  await pg.evaluate(()=>document.fonts.ready);
  await pg.screenshot({path:`${R}${dir}/${n}-${lang}.${ext}`,...(ext=='jpg'?{quality:90}:{})});
 }}
await br.close()})();
