// A partida usa os controles do jogo. Cada linha tem instante inicial e final, comando ou ângulos do mouse.
const movimentos=[[.84,14.75,'w'],[9.87,9.98,'e'],[14.75,15.63,'w'],[18.66,20.71,'w'],[20.96,21.1,'e'],[23.59,31.11,'w'],[29.46,30.89,'a'],[26.64,26.82,'e']]
const giros=[[0,-.062,.031],[1,-.086,.046],[3.69,-.081,.138],[4.63,0,.153],[6.78,0,.208],[8.84,0,.172],[10.5,0,.146],[13.44,0,.159],[14.13,.46,.174],[15.58,1.49,.232],[16.32,1.4,.201],[17.42,.645,.218],[18.10,.457,.212],[19.25,-.88,.155],[19.93,-1.662,.137],[22.13,-1.874,.108],[23.12,-1.062,.135],[23.97,.212,.179],[24.94,.154,.155],[26.91,0,.125],[30.16,0,.143],[31.96,.727,.131],[33.33,.734,.096],[35,.687,.073],[38,.643,.043]]
const len=38*30
let input={}
async function frame(p,i,render){
 let t=i/30
 let keys=movimentos.filter(([a,b,k])=>a<=t&&t<b).map(q=>q[2])
 for(let k of ['w','a','s','d','e'])if(!!input[k]!==keys.includes(k)){if(input[k]=keys.includes(k))await p.keyboard.down(k);else await p.keyboard.up(k)}
 let j=giros.findIndex(([a])=>a>t)
 if(j===-1)j=giros.length-1
 let [a,h,v]=giros[j-1],[b,g,r]=giros[j],f=Math.min(1,(t-a)/(b-a));f=f*f*(3-2*f)
 return await p.evaluate(([h,v,r])=>{turnTo(h,v);let status=play(1/30,!!r);return {status,data:r===2?window.snap():null}},[h+(g-h)*f,v+(r-v)*f,render])
}
module.exports={frame,len}
if(require.main===module)(async()=>{
 const fs=require('fs')
 let [b,p]=await require('./teste.cjs').abrir(960,540)
 let log=[]
 for(let i=0;i<len;i++){
 let shot=i%30===0
 let {status:a}=await frame(p,i,shot?1:0);log.push(a)
 if(shot){console.log(i/30,...[a.x,a.y,a.z,a.yaw,a.speed,a.back,a.inside,a.collision,...a.doors].map(k=>k.toFixed(2)),a.near||'')
 if(!process.env.RAPIDO)await p.screenshot({path:'testes/p'+i/30+'.jpg',quality:92})}
 }
 fs.writeFileSync('testes/passeio.json',JSON.stringify(log))
 console.log('colisões',log.filter(v=>v.inside||v.collision).length)
 await b.close()
})().catch(e=>{console.error(e);process.exit(1)})
