const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
module.exports = async function(gpu='default') {
let args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows'];
if(gpu!='default')args.push('--use-gl=angle','--use-angle='+gpu,'--enable-gpu');
if(gpu=='vulkan')args.push('--enable-features=Vulkan','--disable-vulkan-surface','--disable-features=VulkanFromANGLE');
const b=await chromium.launch({args});
const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on("pageerror",e=>console.error(e));p.on("console",x=>{if(x.type()!=='debug')console.log(x.text())});
console.log(gpu,await p.evaluate(()=>{let gl=document.createElement('canvas').getContext('webgl2');return gl&&gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}));
return {b,p}
}
if(require.main===module)(async()=>{for(const gpu of ['gl','vulkan']){let {b}=await module.exports(gpu);await b.close()}})();
