// banners do guia com os quadros reais das demos: node ferramentas/banners.cjs <pasta do playwright>
const {chromium}=require(process.argv[2]);const path=require('path'),fs=require('fs');const R=path.join(__dirname,'..');
const b64=f=>'data:image/jpeg;base64,'+fs.readFileSync(path.join(R,f)).toString('base64');
const css=`*{margin:0;box-sizing:border-box}body{width:1600px;height:900px;background:#0c0c10;color:#fff;font-family:Sora,Inter,sans-serif;padding:52px 60px 0;position:relative;overflow:hidden}
h1{font-size:104px;line-height:1;font-weight:800;letter-spacing:-.03em}h1 b{color:#FACC15}h2{font-size:36px;font-weight:600;margin-top:16px;color:#e7e7ea}
.g{display:grid;gap:16px;margin-top:34px}.c{position:relative;border-radius:14px;overflow:hidden;border:2px solid #34343c}.c img{width:100%;height:100%;object-fit:cover;display:block}
.c span{position:absolute;left:0;bottom:0;background:#FACC15;color:#0c0c10;font-weight:800;font-size:25px;padding:6px 14px;border-top-right-radius:12px}
.f{position:absolute;left:0;right:0;bottom:0;height:64px;background:#FACC15;color:#0c0c10;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center;letter-spacing:.06em}`;
const T={'':['Um texto vira <b>um mundo.</b>','GPT-6.3 Astra: jogo, filme e site feitos a partir de um texto',['Corrida','Massinha','Filme','Comédia','Site','Sala 3D','Console','Egito','Pixel art','Casa 3D'],'Do texto ao <b>resultado</b>',['1 · Você copia o pedido','2 · O Astra constrói','3 · Você confere e ajusta']],
'-en':['One text becomes <b>a world.</b>','GPT-6.3 Astra: a game, a film and a site made from text',['Race','Clay','Film','Comedy','Website','3D room','Console','Egypt','Pixel art','3D house'],'From text to <b>result</b>',['1 · You copy the prompt','2 · Astra builds it','3 · You check and adjust']],
'-es':['Un texto se vuelve <b>un mundo.</b>','GPT-6.3 Astra: juego, película y sitio hechos desde un texto',['Carrera','Plastilina','Película','Comedia','Sitio','Sala 3D','Consola','Egipto','Pixel art','Casa 3D'],'Del texto al <b>resultado</b>',['1 · Copias la instrucción','2 · Astra lo construye','3 · Revisas y ajustas']]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});
const tira=s=>s.replace(/</g,'&lt;');
for(const [k,t] of Object.entries(T)){
 const cards=t[2].map((r,i)=>`<div class=c><img src="${b64(`guia/assets/${String(i+1).padStart(2,'0')}.jpg`)}"><span>${r}</span></div>`).join('');
 await p.setContent(`<style>${css}</style><h1>${t[0]}</h1><h2>${t[1]}</h2><div class=g style="grid-template-columns:repeat(5,1fr);grid-auto-rows:268px;margin-top:30px">${cards}</div><div class=f>INEMA.CLUB</div>`);
 await p.waitForTimeout(400);await p.screenshot({path:path.join(R,`guia/assets/banner${k}.jpg`),quality:86,type:'jpeg'});
 const ped=tira(fs.readFileSync(path.join(R,'prompts/01-corrida.txt'),'utf8').slice(0,262));
 const g=[`<div style="padding:26px;font:500 25px/1.5 'JetBrains Mono',monospace;color:#d8d8de;background:#17171d;height:100%">${ped}…</div>`,`<img src="${b64('guia/assets/q/01-1.jpg')}">`,`<img src="${b64('guia/assets/q/01-3.jpg')}">`];
 await p.setContent(`<style>${css}.c span{font-size:29px}</style><h1>${t[3]}</h1><div class=g style="grid-template-columns:repeat(3,1fr);grid-auto-rows:540px;margin-top:44px">${g.map((x,i)=>`<div class=c>${x}<span>${t[4][i]}</span></div>`).join('')}</div><div class=f>INEMA.CLUB</div>`);
 await p.waitForTimeout(400);await p.screenshot({path:path.join(R,`guia/assets/banner-grade${k}.jpg`),quality:86,type:'jpeg'});}
await b.close()})()
