const {abrir}=require('./teste.cjs')
const fs=require('fs')
async function run(){
 let [b,p]=await abrir()
 const input={};let path=[]
 for(let i=0;i<920;i++){
 let t=i/30,st=await p.evaluate(()=>stats())
 let keys=t>1&&st.z>-7?['w']:[]
 if(st.near&&st.z<5.04&&st.z>4.7&&!st.doors[0]||st.near&&st.z< -4&&!st.doors[1])keys.push('e')
 for(let k of ['e','w'])if(input[k]!=keys.includes(k)){if(input[k]=keys.includes(k))await p.keyboard.down(k);else await p.keyboard.up(k)}
 let shot=i%45===0
 let a=await p.evaluate(([t,x,shot])=>{turnTo(t<4?-.077:0,.051+Math.min(1,t/7)*.113);return play(1/30,shot)},[t,st.x,shot]);path.push(a)
 if(i%30===0)console.log(t,...[a.x,a.y,a.z,a.speed,a.back,a.inside,a.collision,...a.doors].map(k=>k.toFixed(2)),a.near||'')
 if(shot){await p.screenshot({path:'testes/t'+i/45+'.jpg',quality:87})}
 }
 fs.writeFileSync('testes/rota.json',JSON.stringify(path))
 console.log('colisões',path.filter(v=>v.inside||v.collision).length)
 await b.close()
}
run().catch(e=>{console.log(e);process.exit(1)})
