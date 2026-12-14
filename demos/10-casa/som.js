let ctx,master,sea,music,muted=false,songs={},wood=0,sand=0,boost=false,inside=-1
export const events=[]
const rec=new URLSearchParams(location.search).has('gravar')
function play(name,vol=1,loop=false){
 if(!ctx||!songs[name])return
 const src=ctx.createBufferSource(),out=ctx.createGain()
 src.buffer=songs[name];src.loop=loop;out.gain.value=vol
 src.connect(out);out.connect(master);src.start()
 return out
}
export const audio={
 async start(){
 if(rec)return
 if(ctx){if(ctx.state==='suspended')ctx.resume();return}
 ctx=new AudioContext();master=ctx.createGain();master.connect(ctx.destination);master.gain.value=.84
 await Promise.all(['ondas','cordas','areia0','areia1','piso0','piso1','piso2','porta'].map(async name=>{
 let bytes=await (await fetch('arte/'+name+'.ogg')).arrayBuffer()
 songs[name]=await ctx.decodeAudioData(bytes)
 }))
 sea=play('ondas',1,true);music=play('cordas',.62,true)
 },
 mute(){if(master){muted=!muted;master.gain.setTargetAtTime(muted?0:.84,ctx.currentTime,.05)}},
 radio(v){boost=v;if(music)music.gain.setTargetAtTime(v?1.35:.62,ctx.currentTime,.35)},
 foot(onWood,t){let name=onWood?'piso'+(wood++%3):'areia'+(sand++%2);play(name);events.push([name,t])},
 door(){play('porta')},
 zone(z){let state=(z<4&&z>-5)?1:0;if(state!==inside&&sea){inside=state;sea.gain.setTargetAtTime(state?.32:1,ctx.currentTime,.55)}}
}
