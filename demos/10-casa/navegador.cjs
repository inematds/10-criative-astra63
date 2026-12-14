const {chromium}=require('playwright')
async function smoke(){
 const b=await chromium.launch({args:['--no-sandbox','--enable-gpu','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-dev-shm-usage']})
 let err=[]
 for(let [width,height,hasTouch] of [[1366,768,false],[390,844,true]]){
 const p=await b.newPage({viewport:{width,height},hasTouch})
 p.on('pageerror',e=>err.push(e.message))
 p.on('console',e=>{if(e.type()==='error')err.push(e.text())})
 p.on('response',e=>{if(e.status()>399)err.push(e.url())})
 await p.goto('http://127.0.0.1:8174/')
 await p.waitForFunction(()=>window.pronto)
 await p.waitForTimeout(700)
 await p.screenshot({path:'testes/tela'+width+'.jpg'})
 await p.keyboard.down('w')
 console.log(width,await p.evaluate(()=>new Promise(done=>{const start=performance.now();let n=0;function frame(t){n++;if(t-start>1800)done(Math.round(n*1000/(t-start)));else requestAnimationFrame(frame)}requestAnimationFrame(frame)})))
 await p.keyboard.up('w')
 await p.screenshot({path:'testes/andar'+width+'.jpg'})
 await p.close()
 }
 await b.close()
 console.log('Erros',err)
 process.exitCode=err.length>0?1:0
}
smoke().catch(e=>{console.log(e);process.exit(1)})
