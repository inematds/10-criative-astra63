const {abrir}=require('./teste.cjs')
;(async()=>{
 const [b,p]=await abrir()
 let result=await p.evaluate(()=>{
 let ins=0,hits=0,steps=0,problems=[],nearby=[]
 const key=(code,on)=>dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}))
 function loop(count,turn=false,from=0){
 for(let i=0;i<count;i++){
 if(turn)turnTo(from+Math.PI*2*i/count,.35*Math.sin(i*.047)+.14)
 let state=play(1/30,false)
 steps++
 if(state.collision)hits++
 if(state.inside)ins++
 if(state.collision||state.inside)if(problems.length<1)problems.push(state)
 }}
 const all=()=>{let cur=stats();nearby.push([cur.x.toFixed(2),cur.z.toFixed(2)]);loop(160,true,cur.yaw)}
 function walk(yaw,n){turnTo(yaw,.16);loop(28);key('KeyW',true);loop(n);key('KeyW',false);loop(19)}
 function door(){key('KeyE',true);loop(30);key('KeyE',false)}
 all();walk(0,80);all();walk(0,80);all();walk(0,180);all();door();walk(0,46);all();walk(0,61);all();walk(Math.PI/2,70);all();walk(-Math.PI/2,76);all();walk(0,55);all();walk(0,104);all();door();walk(0,150);all()
 return {steps,ins,hits,nearby,problems}
 })
 console.log(result);await b.close()
 if(result.ins||result.hits)process.exitCode=1
})().catch(e=>{console.error(e);process.exit(1)})
