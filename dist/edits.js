const field=(name,id,items)=>'<label>'+name+'<select id="'+id+'">'+items.split('|').map(x=>'<option>'+x+'</option>').join('')+'</select></label>'
const colorField=(name='Color',id='ink',value='#ed532d')=>'<label>'+name+'<input type=color id="'+id+'" value="'+value+'"></label>'
const slide=(name,min,max,n,id='amount')=>'<label>'+name+'<output>'+n+'</output><input type=range id="'+id+'" min="'+min+'" max="'+max+'" value="'+n+'" oninput="this.previousElementSibling.value=this.value"></label>'
const textBox='<label>Your text<input id=words maxlength=100 value="Pixmint"></label>'
const panels=[
field('Aspect ratio','ratio','1:1|4:3|3:2|16:9|9:16|4:5')+slide('Horizontal',0,100,50,'leftPos')+slide('Vertical',0,100,50,'topPos'),
field('Clockwise rotation','angle','90|180|270'),
field('Flip direction','axis','Horizontal|Vertical'),
slide('Border width (px)',1,240,20)+colorField(),
slide('Radius (%)',1,50,15),'Centered circle with transparent corners',
textBox+colorField('Text color','ink','#ffffff')+slide('Opacity (%)',10,100,75)+field('Placement','positionText','Bottom right|Center|Top left'),
textBox+colorField('Strip color','ink','#232320'),
...['Grayscale','Sepia','Inversion','Blur radius (px)','Brightness','Contrast','Saturation','Hue shift (°)','Block size (px)','Sharpness'].map((x,j)=>slide(x,[0,0,0,1,10,0,0,0,2,1][j],[100,100,100,60,200,240,300,360,120,100][j],[100,75,100,8,125,135,150,90,18,40][j])),
colorField('Background color','ink','#fff0d4'),slide('Longest side (px)',32,2000,400),'EXIF tags are discarded when re-encoding the pixels.',slide('Levels per channel',2,32,4),colorField('Shadows','ink','#152452')+colorField('Highlights','high','#ffb17e')]
function sizeFor(src,i,el=document.getElementById.bind(document)){
 const val=id=>Number(el(id).value)
 let a=src.width,b=src.height
 if(i===6){const [x,y]=el('ratio').value.split(':').map(Number);a=Math.min(a,b*x/y);b=a*y/x}
 if(i===7&&val('angle')!==180)[a,b]=[b,a]
 if(i===9){a+=2*val('amount');b+=2*val('amount')}
 if(i===11)a=b=Math.min(a,b)
 if(i===13)b+=Math.max(12,Math.round(a*.12))
 if(i===25){let k=Math.min(1,val('amount')/Math.max(a,b));a*=k;b*=k}
 return [a,b].map(x=>Math.max(1,Math.round(x)))
}
function renderEdit(ctx,src,w,h,i,el=document.getElementById.bind(document)){
 const val=id=>Number(el(id).value)
 const [A,B]=sizeFor(src,i,el),s=w/A,x=src.width*s,y=src.height*s,n=Number(el('amount')?.value),color=el('ink')?.value
 ctx.save()
 const draw=()=>ctx.drawImage(src,0,0,w,h)
 if(i===6||i===11){
 if(i===11){ctx.beginPath();ctx.arc(w/2,h/2,w/2,0,Math.PI*2);ctx.clip()}
 ctx.drawImage(src,(src.width-A)*(i===6?val('leftPos')/100:.5),(src.height-B)*(i===6?val('topPos')/100:.5),A,B,0,0,w,h)
 }else if(i===7){ctx.translate(w/2,h/2);ctx.rotate(val('angle')*Math.PI/180);ctx.drawImage(src,-x/2,-y/2,x,y)}
 else if(i===8){let horizontal=el('axis').value==='Horizontal';ctx.translate(horizontal?w:0,horizontal?0:h);ctx.scale(horizontal?-1:1,horizontal?1:-1);draw()}
 else if(i===9){ctx.fillStyle=color;ctx.fillRect(0,0,w,h);ctx.clearRect(n*s,n*s,x,y);ctx.drawImage(src,n*s,n*s,x,y)}
 else if(i===10){ctx.beginPath();ctx.roundRect(0,0,w,h,Math.min(w,h)*n/100);ctx.clip();draw()}
 else if(i===12||i===13){
 ctx.drawImage(src,0,0,x,y);let t=el('words').value
 ctx.textBaseline='middle';ctx.textAlign='center'
 if(i===13){ctx.fillStyle=color;ctx.fillRect(0,y,w,h-y);ctx.fillStyle='#fff';ctx.font='bold '+(h-y)*.48+'px sans-serif';ctx.fillText(t,w/2,(h+y)/2,w*.94)}
 else{let p=el('positionText').selectedIndex;ctx.font='bold '+Math.min(w*.055,h*.13)+'px sans-serif';ctx.fillStyle=color;ctx.globalAlpha=n/100;ctx.shadowBlur=w*.004;ctx.shadowColor='#222';ctx.textAlign=['right','center','left'][p];ctx.fillText(t,[.96,.5,.04][p]*w,[.89,.5,.11][p]*h,w*.92)}
 }else if(i>=14&&i<=21){
 const filter=['grayscale','sepia','invert','blur','brightness','contrast','saturate','hue-rotate'][i-14]
 ctx.filter=filter+'('+(i===17?n*s+'px':i===21?n+'deg':n+'%')+')';draw()
 }else if(i===22){
 let tmp=document.createElement('canvas');tmp.width=Math.max(1,Math.round(A/n));tmp.height=Math.max(1,Math.round(B/n))
 tmp.getContext('2d').drawImage(src,0,0,tmp.width,tmp.height);ctx.imageSmoothingEnabled=false;ctx.drawImage(tmp,0,0,w,h)
 }else if([23,27,28].includes(i)){
 draw();const frame=ctx.getImageData(0,0,w,h),pixels=frame.data,orig=i===23?pixels.slice():null
 const rgb=c=>c.slice(1).match(/../g).map(z=>parseInt(z,16)),dark=i===28?rgb(color):[],light=i===28?rgb(el('high').value):[]
 for(let j=0;j<pixels.length;j+=4){
 const lum=(pixels[j]*.213+pixels[j+1]*.715+pixels[j+2]*.072)/255
 for(let k=0;k<3;k++){
 let m=j+k
 if(i===27)pixels[m]=Math.round(pixels[m]*(n-1)/255)*255/(n-1)
 if(i===28)pixels[m]=dark[k]+(light[k]-dark[k])*lum
 if(i===23&&j>=w*4&&j<pixels.length-w*4&&j%(w*4)!==0&&j%(w*4)!==4*(w-1))pixels[m]=orig[m]+n/100*(4*orig[m]-orig[m-4]-orig[m+4]-orig[m-4*w]-orig[m+4*w])
 }}
 ctx.putImageData(frame,0,0)
 }else{if(i===24){ctx.fillStyle=color;ctx.fillRect(0,0,w,h)}draw()}
 ctx.restore()
}
const catalogButtons=[...document.querySelectorAll('#library button')]
function filterCards(){
 const target=catalogButtons.find(x=>x.getAttribute('aria-pressed')==='true').textContent
 const query=findTool.value.trim().toLowerCase()
 let hits=0
 for(const card of tools.children){
 card.hidden=(target!=='All'&&card.dataset.group!==target)||!card.textContent.toLowerCase().includes(query)
 if(!card.hidden)hits++
 }
 noMatch.hidden=!!hits
}
catalogButtons.forEach(b=>b.onclick=()=>{catalogButtons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));filterCards()})
findTool.oninput=filterCards
split.oninput=()=>stage.style.setProperty('--split',split.value+'%')
async function showCompare(file,href,blob,a,b){
 let src
 try{
 src=await decode(file)
 const scale=Math.min(1,1800/Math.max(src.width,src.height))
 beforeView.width=Math.max(1,Math.round(src.width*scale));beforeView.height=Math.max(1,Math.round(src.height*scale))
 beforeView.getContext('2d').drawImage(src,0,0,beforeView.width,beforeView.height)
 origStats.textContent='Before · '+src.width+' × '+src.height+' · '+fmt(file.size)
 newStats.textContent='After · '+a+' × '+b+' · '+fmt(blob.size)
 afterView.src=href;await afterView.decode()
 split.value=50;split.oninput();el('compare').showModal()
 }catch{notice.textContent='Preview unavailable. Download to inspect the result.'}finally{src?.close()}
}
