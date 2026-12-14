const {abrir}=require('./teste.cjs')
;(async()=>{
 const [b,p]=await abrir()
 const r=await p.evaluate(()=>{
 let trace=[],n=0
 const key=(code,on)=>dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}))
 key('KeyW',true)
 for(let i=0;i<870;i++){
 let a=play(1/30,false)
 if(a.near===['porta da sala','porta do mar'][n]&&a.dist<1.14&&a.doors[n]===0&&n<2){
 key('KeyE',true);key('KeyE',false);n++
 }
 if(i%45===0)trace.push([i,a.x.toFixed(3),a.z.toFixed(3),a.doors[1]])
 }
 return trace
 })
 await b.close();console.log(r);if(r.at(-1)[2]>-7.5)process.exitCode=1
})().catch(e=>{console.log(e);process.exit(1)})
