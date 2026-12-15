from lxml import html
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
import json
pages={p.name:html.parse(str(p)) for p in Path('.').glob('*.html')}
assets={'assets/img/logo.svg','assets/WholesalePilotCatalog.pdf','assets/blue_seal_rings.jpg','assets/clip.jpg'}
kits=json.loads(Path('products.json').read_text())
assets.update('assets/'+k['id']+'.jpg' for k in kits)
for f,doc in pages.items():
    ids=doc.xpath('//@id')
    assert len(ids)==len(set(ids)),f
    assert len(doc.xpath('//h1'))==1,f
    for raw in doc.xpath('//@href | //@src'):
        u=urlsplit(raw)
        if u.scheme or raw=='/':continue
        p=u.path or f
        assert p in pages or p in assets or Path(p).is_file(),(f,raw)
        if u.fragment:assert u.fragment in pages[p].xpath('//@id'),(f,raw)
        if 'sku' in parse_qs(u.query):assert parse_qs(u.query)['sku'][0] in pages[p].xpath('//select[@id="o-sku"]/option/@value'),(f,raw)
    for s in doc.xpath('//script[@type="application/ld+json"]/text()'):json.loads(s)
    for i in doc.xpath('//label/@for'):assert i in ids,(f,i)
    for a in doc.xpath('//a[@hreflang]'):assert pages[a.get('href')].xpath('/html/@lang')[0]==a.get('hreflang')
    if 'index.html' in f:
        assert len(doc.xpath('//@data-kit'))==5
        for a in doc.xpath('//a[@data-kit]'):
            pdp=pages[a.get('href')]
            assert a.get('data-cars')==pdp.xpath('//@data-cars')[0]
            assert a.get('data-kit')==pdp.xpath('//@data-sku')[0]
            assert len(pdp.xpath('//@data-pin'))==2*len(next(k['points'] for k in kits if k['sku']==a.get('data-kit')))
    assert not any(x in Path(f).read_text() for x in ('[PRICE]','[SKU','[NUMBER]','DRAFT','[VERIFY]'))
print(len(pages),'pages OK')
for name,doc in pages.items():
    if not name.endswith('index.html'):continue
    tile,=doc.xpath('//a[@data-upgrade]')
    target=pages[tile.get('href')]
    sku=tile.get('data-upgrade')
    assert target.xpath('//@data-sku')==[sku]
    assert target.xpath('//@data-cars')==[tile.get('data-cars')]
    assert target.xpath('//figure//img/@src')==['assets/img/cruise-installed.webp','assets/img/cruise-kit.webp']
    schema=json.loads(target.xpath('//script[@type="application/ld+json"]/text()')[0])
    assert schema['sku']==sku and 'offers' not in schema
    assert schema['image'][0]==target.xpath('//meta[@property="og:image"]/@content')[0]
    assert '14484516839' in target.xpath('//a[@data-chat]/@href')[0]
print('Cruise pages OK')
guides=pages['guides.html'].xpath('//main//a[contains(@class,"kit")]/@href')
assert len(set(guides))==8
for guide in guides:
    assert guide in Path('sitemap.xml').read_text()
    assert pages[guide].xpath('//article//h2')
    assert 'drive2.ru' not in Path(guide).read_text()
print('Guides OK')
