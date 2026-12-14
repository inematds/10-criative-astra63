const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({args:['--no-sandbox','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
try{
const p=await browser.newPage({viewport:{width:1600,height:900}});
p.on('pageerror',e=>console.error(e));p.on('console',e=>console.log(e.text()));
await p.goto('http://127.0.0.1:8107/');await p.waitForTimeout(650);
async function capt(nome){await p.screenshot({path:'revisao/'+nome+'.png'})}
await capt('inicial');
await p.evaluate(()=>scrollTo(0,innerHeight*2));await p.waitForTimeout(340);await capt('meio');await p.waitForTimeout(600);await capt('aberto');
await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(880);await p.locator('.jogo').last().click();await p.waitForTimeout(230);await capt('segundo');
for(let [w,h] of [[390,844],[1024,768],[1366,768]]){
 await p.setViewportSize({width:w,height:h});await p.waitForTimeout(240);await capt('inicial'+w);
 if(w===390){await p.evaluate(()=>scrollTo(0,innerHeight*2));await p.waitForTimeout(800);await capt('aberto'+w);await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(800)}
}
}finally{await browser.close()}
})()
