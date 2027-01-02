// Dossier de partenariat public (PDF), tiré de contenu.py : aucune négociation en cours, aucun montant.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const R=path.join(__dirname,'../../site/fiftha/assets/');
const T=JSON.parse(execFileSync('python3',['-B','-c','import json,sys;sys.path.insert(0,sys.argv[1]);from contenu import T;print(json.dumps(T))',__dirname]));
const logo='data:image/png;base64,'+fs.readFileSync(R+'img/logo.png').toString('base64');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const l of ['fr','en']){const t=T[l],h=t.accueil,o=t.pp;
 await p.setContent(`<meta charset="utf-8"><style>body{font-family:'Source Sans 3',Arial,sans-serif;color:#1C2A33;font-size:12.5px;line-height:1.45}h1{color:#0F2D3D;font-size:30px;margin:6px 0}h2{color:#3A6272;border-bottom:3px solid #FF7040;padding-bottom:4px;font-size:17px}img{height:110px}li{margin-bottom:5px}</style>
 <img src="${logo}"><h1>FIFTHA 2027 · ${o.titre}</h1><p><b>${h.dates} · ${h.lieu}</b><br>${h.theme}</p><p>${h.bref}</p>
 <h2>${h.t_pourquoi}</h2><ul>${h.pourquoi.map(([a,d])=>`<li><b>${a}.</b> ${d}</li>`).join('')}</ul>
 <h2>${o.t_offres}</h2><ul>${o.offres.map(([a,d])=>`<li><b>${a}.</b> ${d}</li>`).join('')}</ul><p><i>${o.montants}</i></p>
 <h2>${t.contact}</h2><p>${t.commissariat}<br>+225 07 07 65 06 45 / +225 07 68 26 01 68<br>info.fiftha@gmail.com<br>https://www.cecfp-tourisme.com/fiftha/</p>`);
 await p.pdf({path:`${R}kit/dossier-partenariat-${l}.pdf`,format:'A4',margin:{top:'16mm',bottom:'16mm',left:'16mm',right:'16mm'},printBackground:true});}
await b.close()})();
