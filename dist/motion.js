const reduced=matchMedia('(prefers-reduced-motion: reduce)')
function motionOff(off){
 document.body.classList.toggle('paused',off)
 pauseScene.textContent=off?'▶':'Ⅱ'
 pauseScene.title=off?'Play animation':'Pause animation'
 pauseScene.setAttribute('aria-label',pauseScene.title)
}
motionOff(reduced.matches)
reduced.onchange=()=>motionOff(reduced.matches)
pauseScene.onclick=()=>motionOff(!document.body.classList.contains('paused'))
Array.from(tools.children).forEach((card,j)=>card.style.animationDelay=(j%3)*45+'ms')
const inputs=()=>Array.from(settings.querySelectorAll('input,select'))
const capture=()=>JSON.stringify(inputs().map(f=>f.type==='checkbox'?f.checked:f.value))
let snapshots=[],cursor=0,timer,drawId=0
function mark(){
 undoEdit.disabled=busy||cursor===0
 redoEdit.disabled=busy||cursor===snapshots.length-1
 resetEdit.disabled=busy||capture()===snapshots[0]
 for(const btn of presets.children)btn.setAttribute('aria-pressed',el(btn.dataset.key).value===btn.dataset.preset)
 for(const f of inputs()){
 if(f.type==='range'){
 f.style.setProperty('--fill',100*(+f.value-Number(f.min))/(Number(f.max)-Number(f.min))+'%')
 const out=f.parentElement.querySelector('output')
 if(out)out.textContent=f.value+(f.id==='q'?'%':'')
 }
 }
}
function remember(){
 if(capture()!==snapshots[cursor]){
 snapshots.splice(cursor+1);snapshots.push(capture());cursor++
 if(cursor>60){snapshots.splice(1,1);cursor--}
 }
 mark()
}
function restore(state){
 JSON.parse(state).forEach((v,j)=>{const f=inputs()[j];if(f.type==='checkbox')f.checked=v;else f.value=v})
 clearOutput();preview();mark()
}
undoEdit.onclick=()=>{if(cursor>0)restore(snapshots[--cursor])}
redoEdit.onclick=()=>{if(cursor<snapshots.length-1)restore(snapshots[++cursor])}
resetEdit.onclick=()=>{restore(snapshots[0]);remember()}
settings.onchange=remember
function preparePanel(){
 snapshots=[capture()];cursor=0;presets.replaceChildren()
 let i=Number(mode.value),key,choices
 const first=settings.querySelector('select')
 if(i===0){key='q';choices=[['Smaller',40],['Balanced',75],['High quality',93]]}
 else if(i===1){key='w';choices=[25,50,75,100].map(n=>[n+'%',Math.max(1,Math.round(img.width*n/100))])}
 else if(i===3){key='kb';choices=[20,50,100,200].map(n=>[n+' KB',n])}
 else if(first){key=first.id;choices=Array.from(first.options,o=>[o.text.split(' · ')[0],o.value])}
 else if(el('amount')){key='amount';const f=el(key);choices=[.2,.5,.85].map((v,j)=>[['Low','Medium','High'][j],Math.round(+f.min+v*(+f.max-Number(f.min)))])}
 if(choices)for(const [label,n] of choices){
 const btn=document.createElement('button');btn.textContent=label;btn.dataset.key=key;btn.dataset.preset=n
 btn.onclick=()=>{
 if(i===1)el('lock').checked=true
 const f=el(key);f.value=n;f.dispatchEvent(new Event('input',{bubbles:true}));remember()
 }
 presets.append(btn)
 }
 board.classList.remove('zoom');zoomPic.textContent='Zoom in ＋'
 if(!reduced.matches)settings.animate([{opacity:.25,transform:'translateY(6px)'},{opacity:1,transform:'none'}],{duration:230})
}
function switchView(original){
 raw.setAttribute('aria-pressed',original);live.setAttribute('aria-pressed',!original)
}
raw.onclick=()=>{
 ++drawId;clearTimeout(timer);switchView(true)
 const scale=Math.min(1,1500/Math.max(img.width,img.height))
 pic.width=Math.max(1,Math.round(img.width*scale));pic.height=Math.max(1,Math.round(img.height*scale))
 pic.getContext('2d').drawImage(img,0,0,pic.width,pic.height)
 measure.textContent=img.width+' × '+img.height+' px · '+fmt(files[0].size)
}
live.onclick=()=>preview()
zoomPic.onclick=()=>{
 const zoom=board.classList.toggle('zoom')
 zoomPic.textContent=zoom?'Fit image':'Zoom in ＋'
 board.scrollLeft=board.clientWidth/2;board.scrollTop=board.clientHeight/2
}
function updatePicture(){
 const seq=++drawId,i=+mode.value
 clearTimeout(timer);switchView(false);mark()
 let [a,b]=dims(),scale=Math.min(1,1200/Math.max(a,b))
 if(a<=0||b<=0||!Number.isFinite(a+b)||a*b>40000000||Math.max(a,b)>16384){measure.textContent='Check output dimensions';return}
 paint(pic,Math.max(1,Math.round(a*scale)),Math.max(1,Math.round(b*scale)),[0,3,4].includes(i)||el('format')?.value==='JPEG')
 measure.textContent=a+' × '+b+' px · '+(i===0||i===3?'JPEG':el('format')?.value|| (i===4?'JPEG':'PNG'))
 if([0,2,3,5].includes(i)){
 if(i===3&&val('kb')<1){measure.textContent='Enter at least 1 KB';return}
 if(a*b>14000000){measure.textContent+=' · Size available on export';return}
 timer=setTimeout(async()=>{
 if(seq!==drawId||busy)return
 try{
 const {blob,a:w,b:h}=await encodeOne(img)
 if(seq!==drawId)return
 const decoded=await createImageBitmap(blob)
 if(seq!==drawId){decoded.close();return}
 const k=Math.min(1,1500/Math.max(w,h))
 pic.width=Math.max(1,Math.round(w*k));pic.height=Math.max(1,Math.round(h*k))
 pic.getContext('2d').drawImage(decoded,0,0,pic.width,pic.height);decoded.close()
 const delta=Math.round(100*(1-blob.size/files[0].size))
 measure.textContent=w+' × '+h+' px · '+fmt(blob.size)+(delta>0?' · '+delta+'% smaller':'')
 }catch{if(seq===drawId)measure.textContent='Check settings before export'}
 },270)
 }
}
