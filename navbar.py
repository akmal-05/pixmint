from pathlib import Path
import re
categories=[('Optimize',[0,3,29,30,31,32]),('Resize & crop',[1,6,4,11,25,10]),('Convert & manage',[2,5,26,7,8]),('Design',[9,12,13,24,28]),('Adjust color',[18,19,20,21,14,15]),('Effects',[16,17,22,23,27])]
assert sorted(j for _,ids in categories for j in ids)==list(range(33))
colors=['#7bad53','#eb734c','#4181be','#a75a93','#8065bd','#378e91']
icons=['M3 9H9V3M9 9L2 2M21 15H15V21M15 15L22 22','M14 3H21V10M21 3L14 10M10 21H3V14M3 21L10 14','M3 8H21L16 3M21 16H3L8 21','M14 2H5V22H19V7L14 2V8H19M9 12H15M9 16H13','M2 4H22V20H2Z M6 16Q9 11 12 16M9 8A2 2 0 1 0 9.01 8M15 10H19M15 14H19','M4 2H20V22H4Z M4 17L10 10L15 15L20 10 M14 6H16','M5 2V19H22M2 5H19V22','M4 5V11H10M4 11A8 8 0 1 1 6 18','M12 2V22M8 6L2 18H8ZM16 6L22 18H16Z','M3 3H21V21H3ZM7 7H17V17H7Z','M4 20V11Q4 4 11 4H20','M12 3A9 9 0 1 1 11.99 3','M4 8V4H20V8M12 4V21M8 21H16','M3 4H21V20H3ZM3 15H21','M12 2V22M12 4A8 8 0 1 1 11.99 4','M5 12L12 3L19 12A7 7 0 1 1 5 12','M4 19L19 4M5 4H9V8H5ZM15 15H19V19H15Z','M4 6H20M7 10H17M4 14H20M7 18H17','M12 7A5 5 0 1 1 11.99 7M12 2V4M12 20V22M2 12H4M20 12H22','M12 3A9 9 0 1 1 11.99 3V21M16 8V16','M3 6H21M3 12H21M3 18H21M7 4V8M16 10V14M9 16V20','M4 12A8 8 0 1 0 12 4L15 7M12 4L15 1','M4 4H20V20H4ZM4 12H20M12 4V20','M12 2L22 21H2ZM12 2V21','M3 13L12 4L21 13L12 22ZM4 6L15 17','M3 3H21V21H3ZM3 13H11V21','M6 7H18L17 21H7ZM4 7H20M10 4H14','M2 19H9V13H15V7H22','M9 6A6 6 0 1 0 9.01 6M15 6A6 6 0 1 0 15.01 6']
def navitem(j,c):
 slug,name=pages[j][:2]
 if j>=29:name='Compress to '+name.split(' to ')[1]
 return f'<a href="/{slug}/"><svg aria-hidden="true" viewBox="0 0 24 24" style="background:{colors[c]}"><path d="{icons[j if j<29 else 3]}"/></svg>{name}</a>'
def columns(groups):
 return ''.join(f'<div><strong>{name}</strong>'+''.join(navitem(i,c) for i in ids)+'</div>' for c,(name,ids) in enumerate(groups))
def dropdown(key,label,body):
 return f'<div class="pmGroup {key}"><button type="button" class="pmTrigger" aria-expanded="false" aria-controls="{key}Panel" aria-label="{label}">{label if key!="pmMore" else "<i></i>"}</button><div hidden class="pmPanel" id="{key}Panel">{body}</div></div>'
def header(info,guide):
 conversion=dropdown('pmConvert','Convert image',columns([('Image formats',[2,5]),('Prepare for export',[0,1,24])]))
 alltools=dropdown('pmAll','All image tools',columns(categories))
 more=dropdown('pmMore','More options','<div><strong>Pixmint</strong><a href="/">Home</a><a href="/guides/">Photo guides</a>'+('<a href="#guide">Tool guide</a>' if guide else '')+('' if info else '<button onclick="document.getElementById(&quot;help&quot;).showModal()">How it works</button>')+''.join(f'<a href="/{s}/">{s.title()}</a>' for s in sections)+('' if info else '<button id="pauseScene" aria-label="Pause animation">Ⅱ</button>')+'</div>')
 right='<a href="/contact/">Help</a><a href="/" class="pmAction">Open tools</a>' if info else '''<button onclick="document.getElementById('help').showModal()">Help</button><button class="pmAction" onclick="document.getElementById('file').click()">Choose images</button>'''
 return f'''<nav class="pmNav" aria-label="Main navigation"><a class="pmQuick" href="/compress-image/">Compress image</a><a class="pmQuick" href="/resize-image/">Resize image</a><a class="pmQuick" href="/crop-image/">Crop image</a>{conversion}{alltools}<div class="pmRight">{right}</div>{more}</nav>'''
for page in Path('dist').rglob('index.html'):
 doc=page.read_text()
 info='class="reading"' in doc
 doc=re.sub(r'<nav>.*?</nav></header>',lambda _:header(info,'id="guide"' in doc)+'</header>',doc,count=1,flags=re.S)
 doc=doc.replace('<header>','<link rel="stylesheet" href="/navbar.css"><script defer src="/navbar.js"></script><header class="pmHeader">')
 page.write_text(doc)
