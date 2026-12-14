const {frame,len}=require('./rota.cjs')
const {abrir}=require('./teste.cjs')
const fs=require('node:fs')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const assert=require('node:assert/strict')
async function run(){
 let [b,p]=await abrir(1920,1080),log=[],start=Date.now()
 let dest=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-vcodec','mjpeg','-i','pipe:0','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','8','-preset','medium','-crf','18','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart','testes/partida.mp4'],{stdio:['pipe','ignore','inherit']})
 const closed=once(dest,'exit')
 try{
 for(let i=0;i<len;i++){
 let {data,status:a}=await frame(p,i,2);log.push(a)
 let buffer=Buffer.from(data,'base64')
 assert(buffer.length>56000,'Quadro vazio '+i)
 if(!dest.stdin.write(buffer))await once(dest.stdin,'drain')
 if(i%90===0){console.log(i,((Date.now()-start)/1000).toFixed(1),a.x,a.z);fs.writeFileSync('testes/bruto'+i+'.jpg',buffer)}
 }
 }finally{dest.stdin.end();await b.close()}
 fs.writeFileSync('testes/partida.json',JSON.stringify(log))
 assert.equal((await closed)[0],0)
 assert.equal(log.filter(a=>a.inside||a.collision).length,0)
 assert(log.at(-1).z< -7.5&&log.at(-1).doors.every(k=>k===1))
 console.log('Concluídos',log.length,'quadros')
}
run().catch(e=>{console.error(e);process.exit(1)})
