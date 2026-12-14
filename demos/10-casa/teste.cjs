const {chromium}=require('playwright')
const fs=require('fs')
async function abrir(w=1280,h=720,flag=""){
const b=await chromium.launch({args:['--no-sandbox','--enable-gpu','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-dev-shm-usage']})
const p=await b.newPage({viewport:{width:w,height:h}})
p.on('console',m=>console.log(m.type(),m.text().slice(0,1900)))
p.on('pageerror',e=>console.error(e.stack))
await p.goto('http://127.0.0.1:8174/?gravar&'+flag)
await p.waitForFunction(()=>window.pronto,null,{timeout:20000})
return [b,p]
}
module.exports={abrir}
if(require.main===module)(async()=>{const [b,p]=await abrir()
let points=JSON.parse(process.argv[2]||'[[-5.7,3.54,19,0,3.65,5],[0,2.6,13,0,3.34,5],[-11,3.5,8,-1,3.3,2],[0,4.3,3,0,3.85,-3],[1,4.1,-6,-10,4,-7]]')
for(let [i,pt] of points.entries()){
await p.evaluate(pt=>ver(...pt),pt)
await p.waitForTimeout(155)
await p.screenshot({path:'testes/v'+i+'.jpg',quality:91})}
await b.close()})().catch(e=>{console.error(e);process.exit(1)})
