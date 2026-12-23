from pathlib import Path
import sys
root = Path(sys.argv[1] if len(sys.argv)>1 else 'dist')
expanded = (root/'guides/index.html').exists()
total = 49 if expanded else 38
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
    path=root/ref[1:]
    assert (path/'index.html' if ref.endswith('/') else path).is_file(),ref
urls=set()
descs=set()
titles=set()
for path in root.rglob('index.html'):
 html=path.read_text()
 scan=Scan();scan.feed(html)
 assert html.count('<h1>')==1
 assert 'adsbygoogle' not in html
 assert path==root/urlparse(scan.url).path.strip('/')/'index.html'
 urls.add(scan.url);descs.add(scan.desc);titles.add(html.split('<title>')[1].split('</title>')[0])
assert len(urls)==len(descs)==len(titles)==total
assert urls=={e.text for e in ElementTree.parse(root/'sitemap.xml').iter() if e.tag.endswith('loc')}
print(f'{total} unique titles, descriptions, canonicals and H1 pages. All local links resolve. No ad scripts.')
import re
docs=[f.read_text() for f in root.glob('*/index.html') if '<article class="guide"' in f.read_text()]
assert len(docs)==33
questions=set()
for doc in docs:
 article=doc.split('<article class="guide"')[1].split('</article>')[0]
 assert article.count('<li>')==3 and article.count('<details>')==(3 if expanded else 2) and article.count('<a href=')==(4 if expanded else 3)
 assert 'demoPair' in article or 'tagtest' in article
 questions.update(re.findall('<summary>(.*?)</summary>',article))
assert len(questions)==(99 if expanded else 66)
print(f'33 guides, {len(questions)} distinct questions and 99 related links verified')
destinations={'/'+p.parent.name+'/' for p in root.glob('*/index.html')}
if expanded:
 directory=(root/'guides/index.html').read_text().split('<article>')[1].split('</article>')[0]
 readings=set(re.findall('<h2><a href="(/[^"]+/)"',directory))
 assert len(readings)==10 and readings <= destinations
 destinations-=readings
assert len(destinations)==(38 if expanded else 37)
for page in root.rglob('index.html'):
 html=page.read_text()
 assert html.count('<footer')==1
 foot=html.split('<footer')[1].split('</footer>')[0]
 links=re.findall('href="(/[^"]+/)"',foot)
 assert len(links)==len(destinations) and set(links)==destinations and foot.count('<section>')==6
print(f'All {total} footers contain every tool and policy destination exactly once')
