(()=>{
 const nav=document.querySelector('.pmNav')
 const hover=matchMedia('(hover:hover) and (pointer:fine)')
 let current,locked=false,timer
 function close(){
  clearTimeout(timer)
  if(current){current.firstElementChild.setAttribute('aria-expanded','false');current.lastElementChild.hidden=true}
  current=null;locked=false
 }
 function open(group,pin=false){
  close();current=group;locked=pin
  group.firstElementChild.setAttribute('aria-expanded','true')
  group.lastElementChild.hidden=false
 }
 for(const link of nav.querySelectorAll('a'))if(link.pathname===location.pathname)link.setAttribute('aria-current','page')
 for(const group of nav.querySelectorAll('.pmGroup')){
  const button=group.firstElementChild
  button.onclick=()=>current===group&&locked?close():open(group,true)
  group.onpointerenter=e=>{clearTimeout(timer);if(hover.matches&&e.pointerType==='mouse'&&current!==group)open(group)}
  group.onpointerleave=e=>{if(current===group&&!locked&&e.pointerType==='mouse')timer=setTimeout(close,160)}
  button.onkeydown=e=>{if(e.key==='ArrowDown'){e.preventDefault();open(group,true);group.lastElementChild.querySelector('a').focus()}}
 }
 document.addEventListener('pointerdown',e=>{if(current&&!current.contains(e.target))close()})
 document.addEventListener('focusin',e=>{if(current&&!current.contains(e.target))close()})
 document.addEventListener('keydown',e=>{if(current&&e.key==='Escape'){const trigger=current.firstElementChild;close();trigger.focus()}})
 nav.addEventListener('click',e=>{if(e.target.closest('a,.pmPanel button'))close()})
})()
