const data=[
['Compress image','Reduce file size','ffe6db','db4c23','M3 9H9V3M9 9L2 2M21 15H15V21M15 15L22 22'],
['Resize image','Change pixel dimensions','e6edff','426ad9','M14 3H21V10M21 3L14 10M10 21H3V14M3 21L10 14'],
['Convert image','Switch JPG, PNG or WebP','e2f5e9','18865b','M3 8H21L16 3M21 16H3L8 21'],
['Target file size','Fit a specific KB limit','eee6ff','8351c4','M14 2H5V22H19V7L14 2V8H19M9 12H15M9 16H13'],
['Passport photo','Crop to standard sizes','fff0ce','b9760a','M2 4H22V20H2Z M6 16Q9 11 12 16M9 8A2 2 0 1 0 9.01 8M15 10H19M15 14H19'],['HEIC to JPG','Convert iPhone photos','dff3f7','167894','M4 2H20V22H4Z M4 17L10 10L15 15L20 10 M14 6H16']]
let img,urls=[],files=[],version=0,busy=false
const el=id=>document.getElementById(id),val=id=>+el(id).value,fmt=b=>(b/1000).toFixed(2)+' KB'
const symbols=['M5 2V19H22M2 5H19V22','M4 5V11H10M4 11A8 8 0 1 1 6 18','M12 2V22M8 6L2 18H8ZM16 6L22 18H16Z','M3 3H21V21H3ZM7 7H17V17H7Z','M4 20V11Q4 4 11 4H20','M12 3A9 9 0 1 1 11.99 3','M4 6V3H20V6M12 3V21M8 21H16','M3 4H21V20H3ZM3 15H21','M12 2V22M12 4A8 8 0 1 1 11.99 4','M4 19L19 4M5 4H9V8H5ZM15 15H19V19H15Z','M3 6H21M3 12H21M3 18H21M7 4V8M16 10V14M9 16V20']
for(let j=0;j<panels.length;j++){
 const link=tools.children[j+6]
 data.push([link.querySelector('span').textContent,'',...data[j%6].slice(2,4),symbols[j%symbols.length]])
}
data.forEach(([name,desc,b,c,d],i)=>{
mode.add(new Option(name,i))
let btn=tools.children[i]
btn.insertAdjacentHTML('afterbegin','<svg viewBox="0 0 24 24" fill="none" stroke="#'+c+'" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="background:#'+b+'"><path d="'+d+'"/></svg>')})
for(let j=data.length;j<tools.children.length;j++)tools.children[j].prepend(tools.children[0].querySelector('svg').cloneNode(true))
mode.value=document.querySelector('main').dataset.tool
function clearOutput(){version++;notice.textContent='';urls.forEach(u=>URL.revokeObjectURL(u));urls=[];result.replaceChildren();go.hidden=false;go.disabled=false}
function setup(){
clearOutput()
let i=+mode.value
Array.from(tools.children).forEach((x,j)=>x.classList.toggle('active',i===j))
mode.options[4].disabled=files.length>1;go.textContent=files.length>1?'Process '+files.length+' images':'Create image'
if(!img)return
settings.innerHTML=i>=6?panels[i-6]+'<p><small>PNG output · Preview of first image</small></p>':[
'<label>Quality <output id=pct>75%</output><input id=q type=range min=5 max=100 value=75></label>Exports JPEG. Transparent areas become white.',
'<label>Width (px)<input type=number id=w value="'+img.width+'"></label><label>Height (px)<input type=number id=h value="'+img.height+'"></label><label><input id=lock type=checkbox checked> Keep proportions</label> · PNG output',
'<label>Output format<select id=format><option>PNG</option><option>JPEG</option><option>WebP</option></select></label>JPEG replaces transparency with white.',
'<label>Maximum size in KB<input type=number id=kb min=1 value=100></label>JPEG · Reduces dimensions if needed. 1 KB = 1,000 bytes.',
'<label>Photo size<select id=shape><option value=413>35 × 45 mm · 413 × 531 px</option><option value=600>2 × 2 in · 600 × 600 px</option></select></label>'+['Zoom','Horizontal','Vertical'].map((n,j)=>'<label>'+n+'<input type=range id=r'+j+' min='+(j?0:100)+' max='+(j?100:300)+' value='+(j?50:100)+'></label>').join('')+'JPEG · Print at 300 pixels per inch. Check your issuing authority’s photo rules.'][i===5?2:i]
if(i===3)el('kb').value=document.querySelector('main').dataset.kb
if(i===5)el('format').value='JPEG'
preparePanel()
preview()}
mode.onchange=setup
settings.oninput=e=>{clearOutput();if(+mode.value===0)pct.textContent=q.value+'%'
if(+mode.value===1&&lock.checked){if(e.target===h)w.value=Math.round(val('h')*img.width/img.height);else h.value=Math.round(val('w')*img.height/img.width)}
preview()}
function paint(canvas,W,H,white,source=img){
canvas.width=W;canvas.height=H
let ctx=canvas.getContext('2d')
if(white){ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H)}
if(+mode.value>=6)return renderEdit(ctx,source,W,H,+mode.value)
let a=img.width,b=img.height
if(+mode.value===4){let scale=Math.min(a/W,b/H)*100/val('r0');a=W*scale;b=H*scale;ctx.drawImage(img,(img.width-a)*val('r1')/100,(img.height-b)*val('r2')/100,a,b,0,0,W,H)}
else ctx.drawImage(source,0,0,W,H)}
function dims(){if(+mode.value>=6)return sizeFor(img,+mode.value);return +mode.value===4?[val('shape'),val('shape')===600?600:531]:+mode.value===1?[val('w'),val('h')]:[img.width,img.height]}
function preview(){updatePicture()}
file.onchange=()=>read([...file.files])
drop.ondragover=e=>{e.preventDefault();drop.classList.add('over')}
drop.ondragleave=()=>drop.classList.remove('over')
drop.ondrop=e=>{e.preventDefault();drop.classList.remove('over');read([...e.dataTransfer.files])}
function isHEIC(f){return /[.](heic|heif)$/i.test(f.name)||/^image\/hei[cf]/.test(f.type)}
async function decode(f){
 if(isHEIC(f)){
  const {heicTo}=await import('/heic.js')
  return heicTo({blob:f,type:'bitmap'})
 }
 if(!['image/jpeg','image/png','image/webp'].includes(f.type))throw Error('format')
 return createImageBitmap(f)
}
function loading(on){
 busy=on;edit.setAttribute('aria-busy',on)
 document.querySelectorAll('button,input,select').forEach(x=>x.disabled=on)
 if(img&&!on)mark()
}
async function read(list){
 if(busy||!list.length)return
 file.value=''
 if(list.length>20||list.some(f=>f.size>25e6)||list.reduce((n,f)=>n+f.size,0)>100e6){notice.textContent='Select up to 20 images, 25 MB each and 100 MB total.';return}
 if(+mode.value===4&&list.length>1){notice.textContent='Please select one portrait at a time.';return}
 loading(true);notice.textContent='Reading images…'
 try{
 for(let j=0;j<list.length;j++){
 let next
 try{next=await decode(list[j])}catch{continue}
 img?.close();img=next;files=list;files.unshift(...files.splice(j,1));drop.hidden=true;edit.hidden=false
 info.textContent=(files.length>1?'Preview 1 of '+files.length+' · ':'')+img.width+' × '+img.height+' px · '+fmt(files[0].size)
 notice.textContent='';setup();edit.scrollIntoView({block:'nearest'});return
 }
 notice.textContent='Unable to decode this selection. Try standard JPG, PNG, WebP or HEIC photos.'
 }finally{loading(false)}
}
async function encodeOne(source){
 const v=version,i=+mode.value
let [a,b]=dims(),type=['jpeg','png',(i===2||i===5)?format.value.toLowerCase():'','jpeg','jpeg',i===5?el('format').value.toLowerCase():''][i],limit=i===3?val('kb')*1000:Infinity
if(i>=6){[a,b]=sizeFor(source,i);type='png'}
else if(i===1&&lock.checked)b=Math.round(a*source.height/source.width)
else if(i!==1&&i!==4){a=source.width;b=source.height}
if(![a,b].every(x=>Number.isInteger(x)&&x>0&&x<=16384)||a*b>40000000||limit<1000){throw Error('limits')}

return encodeFrame(a,b,type,limit,i===0?val('q')/100:.94,(canvas,w,h)=>paint(canvas,w,h,type==='jpeg',source),()=>v===version)
}
async function encodeFrame(a,b,type,limit,qualitySetting,drawFrame,active){
let canvas=document.createElement('canvas'),blob
const encode=quality=>new Promise((resolve,reject)=>canvas.toBlob(x=>x&&x.type==='image/'+type&&active()?resolve(x):reject(),'image/'+type,quality))
while(true){
drawFrame(canvas,a,b)
if(limit===Infinity){blob=await encode(qualitySetting);break}
let lo=.28,hi=1
blob=await encode(lo)
if(blob.size<=limit){for(let j=0;j<8;j++){let mid=(lo+hi)/2,x=await encode(mid);if(x.size<=limit){lo=mid;blob=x}else hi=mid}break}
if(a===1&&b===1)throw Error()
let scale=Math.min(.85,Math.sqrt(limit/blob.size)*.95)
a=Math.max(1,Math.floor(a*scale));b=Math.max(1,Math.floor(b*scale))}
canvas.width=1
return {blob,a,b,type}}
function download(blob,name,label){
 const link=document.createElement('a')
 link.download=name;link.href=URL.createObjectURL(blob);urls.push(link.href);link.textContent=label
 return link
}
go.onclick=async()=>{
 if(busy)return
 clearOutput();loading(true)
 const createLabel=go.textContent
 const done=[]
 try{
 for(let j=0;j<files.length;j++){
 const f=files[j],row=document.createElement('div')
 go.textContent='Processing '+(j+1)+' of '+files.length
 result.append(row)
 let source
 try{
 source=j?await decode(f):img
 const {blob,a,b,type}=await encodeOne(source)
 const name=(j+1)+'-'+f.name.replace(/\.[^.]+$/,'').replace(/[^a-zA-Z0-9_-]/g,'_').slice(0,90)+'.'+(type==='jpeg'?'jpg':type)
 row.textContent=f.name+' · '+a+' × '+b+' px · '+fmt(blob.size)
 row.append(download(blob,name,'Download '+type.toUpperCase()))
 const inspect=document.createElement('button'),href=row.querySelector('a').href
 inspect.textContent='Compare';inspect.onclick=()=>showCompare(f,href,blob,a,b);row.append(inspect)
 done.push({name,blob})
 }catch(e){row.textContent=f.name+(e.message==='limits'?' — Check dimensions (40 MP max) and file size limit (1 KB minimum).':' — Could not process. Try a different format or smaller file.')}
 finally{if(j)source?.close()}
 }
 if(!done.length) notice.textContent='No images ready. Check the details below.'
 // Promote the completed export into the Create button's position.
 if(done.length===1) result.prepend(result.querySelector('a[download]'))
 if(done.length>1){
 const zip=document.createElement('button');zip.textContent='Download all as ZIP'
 zip.onclick=async()=>{
 loading(true);zip.textContent='Creating ZIP…'
 try{
 await import('/zip.js')
 const items={}
 for(const x of done)items[x.name]=new Uint8Array(await x.blob.arrayBuffer())
 const link=download(new Blob([fflate.zipSync(items,{level:0})],{type:'application/zip'}),'pixmint.zip','Download ZIP again')
 zip.replaceWith(link);link.click()
 }catch{zip.textContent='ZIP failed — retry or download separately'}
 finally{loading(false)}
 }
 result.prepend(zip)
 }
 if(done.length){
   go.hidden=true
   result.firstElementChild.focus({preventScroll:true})
 }
 }finally{go.textContent=createLabel;loading(false)}
}
sample.onclick=async e=>{
 e.stopPropagation()
 try{
 const photo=new File([await (await fetch('/sunset.heic')).blob()],'sunset.heic',{type:'image/heic'})
 if(+mode.value===4)return read([photo])
 const svg=document.querySelector('.art').cloneNode(true)
 svg.setAttribute('width',1720);svg.setAttribute('height',1120)
 const image=new Image()
 image.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(svg))
 await image.decode()
 const c=document.createElement('canvas');c.width=1720;c.height=1120
 const ctx=c.getContext('2d');ctx.fillStyle='#fff1e7';ctx.fillRect(0,0,1720,1120);ctx.drawImage(image,0,0)
 c.toBlob(b=>read([photo,new File([b],'landscape.png',{type:'image/png'})]))
 }catch{notice.textContent='Sample unavailable. Choose a local photo instead.'}
}
