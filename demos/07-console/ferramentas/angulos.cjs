const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({args:['--no-sandbox','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
try{
const p=await browser.newPage({viewport:{width:1280,height:720}});
p.on('pageerror',e=>console.error(e));
await p.goto('http://127.0.0.1:8107/');await p.waitForTimeout(250);
for(let n of [9,18,25,33,45,58,70,85,100]){
 await p.evaluate(n=>scrollTo(0,innerHeight*2*n/100),n);await p.waitForTimeout(630);
 await p.screenshot({path:'revisao/p'+n+'.png'});
}
}finally{await browser.close()}
})()
