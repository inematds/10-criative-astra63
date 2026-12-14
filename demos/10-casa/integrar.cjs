const {abrir}=require('./teste.cjs')
const assert=require('assert/strict')
;(async()=>{
 let [b,p]=await abrir()
 let tests=await p.evaluate(()=>{
 const fire=(code,on=true)=>window.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code}))
 const act=()=>{fire('KeyE');fire('KeyE',false)}
 const loop=(n)=>{let a;for(let i=0;i<n;i++){a=play(1/30,false);if(a.inside||a.collision)issues.push(a)}return a}
 const log=[],issues=[]
 function record(txt){let a=stats();log.push([txt,+a.x.toFixed(3),+a.z.toFixed(3),...a.doors.map(v=>+v.toFixed(3))])}
 function move(heading,axis,dir,target){
 turnTo(heading,.152);loop(26);fire('KeyW')
 for(let i=0;i<600;i++){let a=loop(1);if(a[axis]*dir>=target*dir)break}
 fire('KeyW',false);loop(18)
 }
 const z=n=>move(0,'z',-1,n),x=n=>move(-Math.PI/2,'x',1,n)
 z(4.13);record('barreira da entrada');act();loop(32);z(-.9);record('sala')
 x(1.67);record('quarto fechado');act();loop(32);x(3.56);record('quarto')
 turnTo(Math.PI,.7);loop(48);turnTo(0,-.26);loop(48)
 move(-3*Math.PI/2,'x',-1,.09);record('volta à sala')
 z(-5.24);record('saída fechada');act();loop(33);z(-8.17);record('guarda-corpo')
 move(Math.PI,'z',1,12);record('retorno à praia')
 return {log,errors:issues.length,first:issues[0]}
 })
 console.log(tests)
 await b.close()
 let z=i=>tests.log[i][2],x=i=>tests.log[i][1]
 assert(z(0)>4&&z(0)<4.8&&z(1)<0&&x(2)<1.65&&x(3)>3.35&&x(4)<.45&&z(5)>-5&&z(5)<-4&&z(6)<-7.8&&z(6)>-8.28&&z(7)>11.95)
 assert.equal(tests.errors,0)
})().catch(e=>{console.log(e);process.exit(1)})
