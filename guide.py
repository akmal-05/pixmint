from html import escape
guides=[line.split('|') for line in Path('guides.txt').read_text().splitlines()]
assert len(guides)==len(pages)
def buildguide(i):
 heading,x,y,z,example,q1,a1,q2,a2,links=guides[i]
 slug,name,short,title,desc,question,tip=pages[i]
 related=[int(j) for j in links.split()]
 assert len(set(related))==3 and i not in related
 more=''.join(f'<a href="/{pages[j][0]}/">{pages[j][1]} <span aria-hidden="true">↗</span><small>{pages[j][2]}</small></a>' for j in related)
 steps=''.join('<li>'+escape(t)+'</li>' for t in (x,y,z))
 faq=''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in [(q1,a1),(q2,a2)])
 test='<div class="tagtest"><div><b>Before</b>Camera image<br>GPS coordinates and capture time in EXIF</div><div><b>After</b>New PNG<br>Source EXIF block omitted</div></div>' if i==26 else '''<div id="demoPair"><figure><figcaption>Before</figcaption><canvas id="demoA" aria-label="Original sample"></canvas><small id="aStats"></small></figure><figure><figcaption>After</figcaption><canvas id="demoB" aria-label="Edited sample"></canvas><small id="bStats"></small></figure></div><small id="demoNote">Sample artwork · Results vary by image and browser.</small>'''
 return f'''<article class="guide" id="guide"><small class="eyebrow">HOW TO USE PIXMINT</small><h2>{escape(heading)}</h2><ol>{steps}</ol>
 <section class="worked"><h3>Before and after</h3><p>{escape(example)}</p>{test}</section>
 <section class="hint"><h3>{escape(question) if i<6 else 'Getting the best result'}</h3><p>{escape(tip)}</p></section>
 <h3>Frequently asked questions</h3>{faq}{extra_answer(i)}<h3>Related tools</h3><div class="nextTools">{more}</div></article>'''
titles="""Compress photos to JPEG with adjustable quality
Resize images by pixel width or height
Image converter for JPG, PNG and WebP
Compress an image to a custom KB limit
Passport photo cropper for 35 × 45 mm and 2 × 2 inches
HEIC to JPG converter for iPhone photos
Crop images to square, portrait or widescreen ratios
Rotate photos 90°, 180° or 270° clockwise
Flip images horizontally or vertically
Add a solid color border to a photo
Round image corners and save a transparent PNG
Circle crop photos for profile pictures
Add a text watermark to photos in batches
Add a caption below a photo
Convert color photos to grayscale
Sepia photo filter with adjustable strength
Invert image colors and create a negative
Blur a whole image with a custom radius
Adjust photo brightness with a live preview
Adjust image contrast for photos and scans
Adjust color saturation in photos
Hue slider for changing image colors
Pixelate photos with adjustable mosaic blocks
Sharpen photos and improve edge contrast
Add a background color to transparent images
Batch thumbnail maker with a maximum edge size
Remove EXIF metadata from photos
Posterize photos with fewer color levels
Duotone photo editor with custom colors
Compress a signature or image to 20 KB
Compress a photo to 50 KB for online forms
Compress a scan or image to 100 KB
Compress photos to 200 KB for the web""".splitlines()
assert len(titles)==len(guides)
