from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
from xml.etree import ElementTree
class Scan(HTMLParser):
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='meta' and d.get('name')=='description':self.desc=d['content']
  if tag=='link' and d.get('rel')=='canonical':self.url=d['href']
  if tag=='script':assert d.get('src','').startswith('/')
  for k in ('src','href'):
   ref=d.get(k,'')
   if ref.startswith('/'):
    path=Path('dist')/ref[1:]
    assert (path/'index.html' if ref.endswith('/') else path).is_file(),ref
urls=set()
descs=set()
titles=set()
for path in Path('dist').rglob('index.html'):
 html=path.read_text()
 scan=Scan();scan.feed(html)
 assert html.count('<h1>')==1
 assert 'adsbygoogle' not in html
 assert path==Path('dist')/urlparse(scan.url).path.strip('/')/'index.html'
 urls.add(scan.url);descs.add(scan.desc);titles.add(html.split('<title>')[1].split('</title>')[0])
assert len(urls)==len(descs)==len(titles)==38
assert urls=={e.text for e in ElementTree.parse('dist/sitemap.xml').iter() if e.tag.endswith('loc')}
print('38 unique titles, descriptions, canonicals and H1 pages. All local links resolve. No ad scripts.')
import re
docs=[f.read_text() for f in Path('dist').glob('*/index.html') if '<article class="guide"' in f.read_text()]
assert len(docs)==33
questions=set()
for doc in docs:
 article=doc.split('<article class="guide"')[1].split('</article>')[0]
 assert article.count('<li>')==3 and article.count('<details>')==2 and article.count('<a href=')==3
 assert 'demoPair' in article or 'tagtest' in article
 questions.update(re.findall('<summary>(.*?)</summary>',article))
assert len(questions)==66
print('33 guides, 66 distinct questions and 99 related links verified')
destinations={'/'+p.parent.name+'/' for p in Path('dist').glob('*/index.html')}
assert len(destinations)==37
for page in Path('dist').rglob('index.html'):
 html=page.read_text()
 assert html.count('<footer')==1
 foot=html.split('<footer')[1].split('</footer>')[0]
 links=re.findall('href="(/[^"]+/)"',foot)
 assert len(links)==37 and set(links)==destinations and foot.count('<section>')==6
print('All 38 footers contain every tool and policy destination exactly once')
