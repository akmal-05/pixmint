from html import escape
def footer_link(j):
 slug,name=pages[j][:2]
 if j>=29:name='Compress to '+name.split(' to ')[1]
 return f'<li><a href="/{slug}/">{escape(name)}</a></li>'
columns_html=''.join(f'<section><h2>{escape(category)}</h2><ul>'+''.join(footer_link(j) for j in ids)+'</ul></section>' for category,ids in categories)
company_links=''.join(f'<a href="/{slug}/">{slug.title()}</a>' for slug in sections+['guides'])
footer=f'''<footer class="pmFooter">
<div class="pmFootInner">
<nav class="pmDirectory" aria-label="Image tools by category">{columns_html}</nav>
<div class="pmFootBase">
<a class="pmFootBrand" href="/"><img width="29" height="29" src="/pixmint.png" alt="">Pixmint</a>
<nav class="pmFootLinks" aria-label="Company and policies">{company_links}</nav>
<small>© Pixmint 2026 · Online Image Editor</small>
</div>
<div class="pmCredits"><a href="https://github.com/hoppergee/heic-to">heic-to</a> · <a href="/heic-to-LICENSE.txt">heic-to license</a> · <a href="/fflate-LICENSE.txt">fflate license</a></div>
</div></footer>'''
for page in Path('dist').rglob('index.html'):
 doc=page.read_text()
 assert doc.count('<footer>')==1 and '</footer></main>' in doc
 doc=re.sub(r'<footer>.*?</footer></main>',lambda _: '</main>'+footer,doc,flags=re.S)
 doc=doc.replace('<link rel="stylesheet" href="/navbar.css">','<link rel="stylesheet" href="/navbar.css"><link rel="stylesheet" href="/footer.css">')
 page.write_text(doc)
