"""Build a separate, portable Pixmint deployment. Python 3.10+ standard library."""
import json,os,re,shutil,subprocess,sys,tempfile
from pathlib import Path
from urllib.parse import urlsplit
base_dir=Path(__file__).resolve().parent
os.chdir(base_dir)
cfg=json.loads(Path('settings.json').read_text(encoding='utf-8-sig'))
site = os.getenv('PIXMINT_SITE_URL') or cfg['site']
if site.strip().rstrip('/').lower() == 'https://example.com':
    # Keep canonical links stable across Vercel preview deployments.
    host = os.getenv('VERCEL_PROJECT_PRODUCTION_URL') or os.getenv('VERCEL_URL')
    if host:
        site = 'https://' + host
site = site.strip().rstrip('/').lower()
publisher=cfg['publisher'].strip().removeprefix('ca-')
slot=cfg['slot'].strip()
mode=cfg['mode']
if not re.fullmatch(r'https://(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}',site) or urlsplit(site).hostname in ('example.com','www.example.com'):
 sys.exit('Enter your real HTTPS domain in PIXMINT_SITE_URL or settings.json, with no path.')
if mode not in ('off','verify','live'):sys.exit('Use off, verify or live.')
if mode!='off' and not re.fullmatch(r'pub-[0-9]{16}',publisher):sys.exit('Use the publisher ID from AdSense, e.g. pub- followed by 16 digits.')
if mode=='live' and (not re.fullmatch(r'[0-9]+',slot) or cfg.get('approved') is not True or cfg.get('google_messages_published') is not True):
 sys.exit('Live mode needs a numeric slot, site approval and published Google consent settings.')
target=base_dir/'publish'
if target.exists() and not Path('.pixmint-generated').exists():sys.exit('Move your existing publish folder before the first build.')
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)
 for path in base_dir.iterdir():
  if path.suffix in ('.py','.html','.txt'):shutil.copy(path,root/path.name)
 shutil.copytree('dist',root/'dist')
 code=(root/'pages.py').read_text(encoding='utf8')
 code=re.sub(r'^base=.*$', 'base='+repr(site),code,count=1,flags=re.M)
 (root/'pages.py').write_text(code,encoding='utf8')
 env=dict(os.environ,ADSENSE_PUBLISHER=publisher if mode!='off' else '',ADSENSE_SLOT=slot if mode=='live' else '',CONSENT_CONFIGURED='yes' if mode=='live' else '')
 subprocess.run([sys.executable,'-X','utf8','pages.py'],cwd=root,env=env,check=True)
 out=root/'dist'
 files=list(out.rglob('index.html'))
 if len(files)!=49:sys.exit('Unexpected page count. Check the source files.')
 token = os.getenv('GOOGLE_SITE_VERIFICATION', '').strip()
 if token:
  if not re.fullmatch(r'[A-Za-z0-9_-]+', token):
   sys.exit('Use only the Google Search Console verification token.')
  home = out / 'index.html'
  home.write_text(home.read_text(encoding='utf8').replace('<style>',f'<meta name="google-site-verification" content="{token}"><style>',1), encoding='utf8')
 units=0
 for file in files:
  text=file.read_text(encoding='utf8')
  if mode=='live':
   # Only use with Google Privacy & messaging. Its own tag must load for consent UI.
   loader=f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{publisher}" crossorigin="anonymous"></script>'
   text=text.replace('<style>',loader+'<style>',1)
   if 'pixmint-ads-allowed' in text:
    start=text.index("<script>window.addEventListener('pixmint-ads-allowed'")
    end=text.index('</script>',start)+9
    text=text[:start]+'<script>(window.adsbygoogle=window.adsbygoogle||[]).push({});</script>'+text[end:]
    text=text.replace('<aside hidden id="advert">','<aside id="advert">')
    units+=1
   file.write_text(text,encoding='utf8')
  if f'rel="canonical" href="{site}/' not in text:sys.exit('Domain check failed')
  if ('google-adsense-account' in text)!=(mode!='off'):sys.exit('Verification metadata error')
  if ('pagead2.googlesyndication.com' in text)!=(mode=='live'):sys.exit('Ad script error')
 if mode=='live' and units!=34:sys.exit('Ad placement count error')
 if (out/'ads.txt').exists()!=(mode!='off'):sys.exit('ads.txt error')
 if target.exists():shutil.rmtree(target)
 shutil.copytree(out,target)
 Path('.pixmint-generated').touch()
 print(f'{mode}: {len(files)} pages built for {site}. {units} manual ad placements. Deploy only the contents of publish.')
