async function renderExample(){
 const root=document.querySelector('main'),i=Number(root.dataset.tool)
 const controls=document.createElement('div')
 if(i>=6)controls.innerHTML=panels[i-6]
 const fieldById=id=>controls.querySelector('#'+id)
 let source,input
 if(i===5){
 input=await (await fetch('/sunset.heic')).blob()
 source=await decode(new File([input],'example.heic',{type:'image/heic'}))
 }else{
 const art=document.querySelector('.art').cloneNode(true)
 art.setAttribute('width',1720);art.setAttribute('height',1120)
 const image=new Image()
 image.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(art))
 await image.decode()
 const original=document.createElement('canvas')
 original.width=1720;original.height=1120
 const ctx=original.getContext('2d')
 if(i!==24){ctx.fillStyle='#fff1e7';ctx.fillRect(0,0,1720,1120)}
 ctx.drawImage(image,0,0)
 input=await new Promise(resolve=>original.toBlob(resolve))
 source=await createImageBitmap(input)
 }
 const display=(canvas,label,bitmap,blob,format)=>{
 const s=Math.min(1,800/Math.max(bitmap.width,bitmap.height))
 canvas.width=Math.round(bitmap.width*s);canvas.height=Math.round(bitmap.height*s)
 canvas.getContext('2d').drawImage(bitmap,0,0,canvas.width,canvas.height)
 label.textContent=format+' · '+bitmap.width+' × '+bitmap.height+' px · '+fmt(blob.size)
 }
 display(demoA,aStats,source,input,i===5?'HEIC':'PNG')
 const [a,b]=i>=6?sizeFor(source,i,fieldById):i===1?[860,560]:i===4?[413,531]:[source.width,source.height]
 const type=i===2?'webp':i===1||i>=6?'png':'jpeg'
 const {blob}=await encodeFrame(a,b,type,i===3?Number(root.dataset.kb)*1000:Infinity,i===0?.75:.94,(c,w,h)=>{
 c.width=w;c.height=h
 const ctx=c.getContext('2d')
 if(i>=6)renderEdit(ctx,source,w,h,i,fieldById)
 else if(i===4){const width=source.height*w/h;ctx.drawImage(source,(source.width-width)/2,0,width,source.height,0,0,w,h)}
 else ctx.drawImage(source,0,0,w,h)
 },()=>true)
 const edited=await createImageBitmap(blob)
 display(demoB,bStats,edited,blob,type.toUpperCase())
 edited.close();source.close()
}
// Load the large HEIC decoder only when the example comes into view.
function rootMarginForDemo(){
 return document.querySelector('main').dataset.tool==='5' ? '0px' : '350px'
}
if(document.getElementById('demoPair')){
 const runDemo=()=>renderExample().catch(()=>{demoPair.hidden=true;demoNote.textContent='Preview unavailable here. Use the sample button above to try this tool.'})
 if('IntersectionObserver' in window){
 const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){observer.disconnect();runDemo()}},{rootMargin:rootMarginForDemo()})
 observer.observe(demoPair)
 }else runDemo()
}
