"""Static launch checks. These tests never contact the live webhook."""
import unittest, sys, tempfile, json, re, html
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.ld = [], [], []
        self._json = False
        self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag in ('a','link','script','img'):
            href=a.get('href') or a.get('src')
            if href: self.links.append(href)
        if tag=='script' and a.get('type')=='application/ld+json': self._json=True
    def handle_data(self,data):
        if self._json: self.ld.append(json.loads(data))
    def handle_endtag(self,tag):
        if tag=='script': self._json=False

class BuildChecks(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            old=build.OUT
            try:
                build.OUT=tmp
                build.build()
                root=Path(tmp)
                urls=ET.parse(root/'sitemap.xml').getroot()
                self.assertEqual(len(urls),5+len(build.PESTS)+len(build.GUIDES)+len(build.LOCAL)+1)
                self.assertEqual(len(build.LOCAL),len({l['slug'] for l in build.LOCAL}))
                self.assertIn('https://avlusa.se/for-saneringsforetag/',[x[0].text for x in urls])
                for page in root.rglob('*.html'):
                    parsed=Page(page)
                    self.assertEqual(len(parsed.ids),len(set(parsed.ids)),page)
                    for link in parsed.links:
                        url=urlparse(link)
                        if url.scheme or not url.path.startswith('/'): continue
                        if url.path.startswith('/assets/fonts/'): continue # downloaded by CI
                        dest=root/url.path.lstrip('/')
                        if dest.is_dir(): dest=dest/'index.html'
                        self.assertTrue(dest.exists(),f"{page}: {link}")
                        if url.fragment and dest.suffix=='.html':
                            self.assertIn(url.fragment,Page(dest).ids,f"{page}: {link}")
                    if page.name=='index.html' and 'id="lead"' in page.read_text():
                        self.assertNotIn("Vi bygger just nu vårt företagsnätverk",page.read_text())
                self.assertIn('Om vi inte hittar ett lämpligt företag kan förfrågan inte förmedlas.',(root/'index.html').read_text())
                self.assertGreater((root/'assets/images/madrassinspektion.webp').stat().st_size,10000)
                ident=(root/'kunskapsbank/identifiera-skadedjur/index.html').read_text()
                self.assertEqual(ident.count('class="species-photo"'),len(build.PHOTOS))
                for key, slug, name, latin, features, original, author, license_name, license_url, width, height in build.PHOTOS:
                    self.assertTrue((root/f'assets/images/skadedjur/{key}.webp').exists())
                    self.assertIn(license_url,ident)
                    self.assertIn(author,ident)
                    article=(root/f'kunskapsbank/{slug}/index.html').read_text()
                    self.assertIn(f'/assets/images/skadedjur/{key}.webp',article)
                for local in build.LOCAL:
                    slug=local['slug']
                    if slug in build.LOCAL_DETAIL:
                        t=" ".join(h+" "+re.sub(r"<[^>]+>"," ",v) for h,v in local['body']+build.LOCAL_DETAIL[slug])
                        self.assertGreaterEqual(len(html.unescape(t).split()),300,slug)
                self.assertIn('https://avlusa.se/kunskapsbank/skadedjur-pa-varen/',[x[0].text for x in urls])
                self.assertIn('/kunskapsbank/skadedjur-pa-varen/',(root/'kunskapsbank/getingar/index.html').read_text())
                self.assertIn('mailto:info@avlusa.se?subject=',(root/'for-saneringsforetag/index.html').read_text())
                self.assertIn('url=/integritet/',(root/'integritet.html').read_text())
            finally: build.OUT=old

if __name__=='__main__': unittest.main()

