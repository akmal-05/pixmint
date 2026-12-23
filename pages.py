from pathlib import Path
import re,json
base='https://pixmint-image-studio.codedselfhoo-6506.chatgpt.site'
pages=[
('compress-image','Compress images','Reduce file size','Compress images to JPEG online','Adjust JPEG quality for one photo or a batch and download smaller copies.','Which quality should I choose?','Start at 75% for everyday photos. Increase quality for fine textures or small lettering. Compare the result with the original size before downloading. A very efficient original can be smaller than the new JPEG.'),
('resize-image','Resize images','Change pixel dimensions','Resize images online by pixels','Set a width and height or keep the original proportions. Save resized images as PNG.','How do I resize a mixed batch?','Keep proportions enabled and set a shared width, such as 1200 px. Each photo gets a height based on its own shape. Turn off the lock only if you want every image stretched to the same rectangle.'),
('convert-image','Convert images','Switch JPG, PNG or WebP','Image converter for JPG, PNG and WebP','Convert photos and graphics to JPG, PNG or WebP in your browser.','Which format should I use?','Choose PNG for screenshots and transparent logos, JPEG for photos and WebP for web graphics. Transparent pixels become white in JPEG. Converting a low-quality JPEG to PNG cannot restore lost detail.'),
('compress-image-to-kb','Target file size','Fit a specific KB limit','Compress images to 50 KB, 100 KB or 200 KB','Set a maximum JPEG file size in KB for each image in your batch.','How does the size limit work?','Enter 50 for a 50,000-byte upload limit. Pixmint checks the encoded JPEG size, adjusts quality and reduces dimensions if necessary. Check the final pixel dimensions if your application also requires a minimum resolution.'),
('passport-photo','Passport photo','Crop to standard sizes','Passport photo cropper for 35 × 45 mm and 2 × 2 inches','Position your portrait and crop it to a 35 × 45 mm or 2 × 2 inch print layout.','What should I check before printing?','Use the zoom and position sliders to frame one portrait at a time. At 300 pixels per inch, 413 × 531 pixels prints at approximately 35 × 45 mm. A square 600 px image prints at 2 inches. Check head placement, background and print settings yourself.'),
('heic-to-jpg','HEIC to JPG','Convert iPhone photos','HEIC to JPG converter for iPhone photos','Convert HEIC and HEIF photos to JPEG, PNG or WebP locally, including batches.','What happens to Live Photos?','Pixmint exports a still image. Motion, depth information and camera metadata are not preserved. Choose JPEG to share with older devices or PNG to avoid another lossy encoding step. Some HEIF codecs may be unsupported.')]
exec(Path('extra.py').read_text())
html=Path('template.html').read_text().replace('repeat(5,','repeat(3,').replace('#tools button','#tools a').replace('#tools a{background','#tools a{display:flex;gap:10px;background').replace('hidden type=file','hidden multiple type=file').replace('image/webp">','image/webp,image/heic,image/heif,.heic,.heif">').replace('Choose image','Choose images').replace('JPG, PNG or WebP &nbsp; · &nbsp; Up to 25 MB','JPG, PNG, WebP, HEIC · 25 MB each').replace('Try a sample image','Try a sample batch').replace('Replace image','Replace selection').replace('Choose one image or drop it','Choose up to 20 images (100 MB total) or drop them').replace('Create image','Process images').replace('<section id=edit','<div role=status id=notice></div><section id=edit').replace('src="app.js"','src="/app.js"').replace('Your original stays unchanged.','Download individual files or a ZIP archive. Portrait cropping works one photo at a time.').replace('Compress, resize and convert your images right in your browser.','Compress, resize and convert images in batches, right in your browser.')
html=html.replace('</style>','''#notice:not(:empty){margin:15px;color:#934123}#tools a{color:#24241f}article{text-align:left;max-width:800px;margin:35px auto}article p{font-size:16px}#result div{font-size:14px;margin:10px 0;border-top:1px solid #ddd;padding:8px 0}#result button{color:#c53f1c;margin:12px 0}#edit[aria-busy=true]{opacity:.8}footer a{font-size:12px}h1{overflow-wrap:anywhere}</style>''').replace('</footer>',' · <a href="https://github.com/hoppergee/heic-to">heic-to</a> <a href="/heic-to-LICENSE.txt">license</a> · <a href="/fflate-LICENSE.txt">fflate license</a></footer>')
groups=['Compress','Resize','Convert','Compress','Resize','Convert']+['Resize']*3+['Design']*5+['Effects']*10+['Design','Resize','Convert','Effects','Effects']+['Compress']*4
assert len(groups)==len(pages)
cards=''.join(f'<a href="/{r[0]}/" data-group="{groups[j]}"><span>{r[1]}</span><small>{r[2]}</small></a>' for j,r in enumerate(pages))
library='<div id=library>'+''.join(f'<button aria-pressed="{str(g=="All").lower()}">{g}</button>' for g in ['All','Compress','Resize','Convert','Design','Effects'])+'<input type=search id=findTool aria-label="Search image tools" placeholder="Search tools…"></div><p hidden id=noMatch>No matching tools. Try a different keyword.</p>'
html=html.replace('<div id=tools></div>',library+'<div id=tools>'+cards+'</div>').replace('href="#tools"','href="#catalog"').replace('<h2>All image tools','<h2 id=catalog>All image tools').replace('</style>','</style><link rel="stylesheet" href="/phase.css">')
html=html.replace('<footer>','<footer><div class=links>'+''.join(f'<a href="/{k}/">{k.capitalize()}</a>' for k in sections)+'</div>').replace('<script src="/app.js">','<dialog id=compare><div class=row><strong>Before &amp; after</strong><button onclick="this.closest(&quot;dialog&quot;).close()">Close ×</button></div><div id=stage style="--split:50%"><canvas id=beforeView></canvas><div id=afterLayer><img id=afterView alt="Exported image"></div><div id=bar></div></div><input type=range id=split aria-label="Before and after split" value=50><div class=row><span id=origStats></span><span id=newStats></span></div></dialog><script src="/edits.js"></script><script src="/app.js">')
if publisher:
 html=html.replace('<style>',f'<meta name="google-adsense-account" content="ca-{publisher}"><style>')
html=html.replace('Choose up to 20 images (100 MB total) or drop them into the box.', 'Choose up to 20 images (100 MB total) or drop them into the box.').replace('click Create image.', 'click Create image or Process images. Select Compare to move a divider across the original and exported copies.')
import random
rng=random.Random(74)
trees=''.join(f'<use href="#pine" transform="translate({x} 0) scale({k}) translate(0 -84)"/>' for x in range(0,242,6) for k in [round(rng.uniform(.3,.96)*(1-x/300),3)])
scene=Path('scene.html').read_text().replace('TREES',trees)
html=html.replace('</style>','</style><link rel="stylesheet" href="/motion.css">').replace('<svg class=art',scene+'<div class="uploadBox"><svg class=art').replace('</button></section>','</button></div></section>',1)
html=html.replace('<canvas id=pic></canvas>','<div class="toolrow"><strong>Preview</strong><div class="switch"><button id=raw>Original</button><button id=live aria-pressed="true">Edited</button></div></div><div id=board><canvas id=pic></canvas></div><div class="toolrow"><small id=measure></small><button id=zoomPic>Zoom in ＋</button></div>').replace('<div><select id=mode','<div class="controls"><div class="toolrow"><strong>Adjustments</strong><button id=resetEdit>↺ Reset</button></div><select id=mode').replace('<div id=settings>', '<div id=presets></div><div id=settings>').replace('<button id=go','<div class="toolrow" id=historyRow><button id=undoEdit>↶ Undo</button><button id=redoEdit>Redo ↷</button></div><button id=go')
html=html.replace('<script src="/app.js"></script>', '<script src="/app.js"></script><script src="/motion.js"></script>').replace('<button onclick="privacy.showModal()">Privacy</button>', '<button onclick="privacy.showModal()">Privacy</button><button id=pauseScene aria-label="Pause animation" title="Pause animation">Ⅱ</button>')
exec(Path('library.py').read_text())
exec(Path('guide.py').read_text())
urls=[]
for i,row in enumerate(pages+[('','Image tools','','Free image tools for JPG, PNG, WebP and HEIC','Resize, compress and convert batches of photos, crop passport photos and download individual files or a ZIP.','What stays on my device?','Image decoding, editing and ZIP creation happen in this tab. Select up to 20 files at once, with a maximum of 25 MB per file and 100 MB per selection. Use smaller batches for high-resolution photos on mobile devices.')]):
 slug,name,_,title,desc,q,a=row
 if slug:
  title=titles[i]
  meta=desc+' '+guides[i][1]
  if len(meta)>165:meta=desc
 else:meta=desc
 path='/'+slug+('/' if slug else '')
 urls.append(base+path)
 doc=re.sub('<title>.*?</title>.*?content="[^"]+">',f'<title>{title} | Pixmint</title><meta name="description" content="{meta}"><link rel="canonical" href="{base+path}">',html)
 if slug:
  first,last=name.rsplit(' ',1)
  doc=re.sub('<h1>.*?</p>',f'<h1>{first} <em>{last}</em></h1><p id=lead>{desc}</p>',doc)
 if i==4:doc=doc.replace('hidden multiple','hidden').replace('Choose images','Choose portrait').replace('Try a sample batch','Try a sample photo')
 tool=i if i<count else 3 if slug else 0
 kb=[20,50,100,200][i-count] if count<=i<count+4 else 100
 if slug:
  guide=buildguide(i)
  doc=doc.replace('<style>', '<link rel="stylesheet" href="/guides.css"><style>').replace('</html>', '<script src="/demo.js"></script></html>')
  doc=doc.replace('href="#catalog">All tools','href="#guide">Guide</a><a href="#catalog">All tools')
  doc=doc.replace('<h2 id=catalog>',guide+'<h2 id=catalog>')
 else:doc=doc.replace('<footer>',f'<article><p><a href="/guides/">Explore practical photo guides →</a></p><h2>{q}</h2><p>{a}</p></article><footer>')
 doc=doc.replace('<footer>',ads+'<footer>').replace('<main>',f'<main data-tool="{tool}" data-kb="{kb}">')
 dest=Path('dist')/slug;dest.mkdir(exist_ok=True);(dest/'index.html').write_text(doc)
exec(Path('info.py').read_text())
Path('dist/sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
Path('dist/robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
exec(Path('navbar.py').read_text())
exec(Path('footer.py').read_text())
