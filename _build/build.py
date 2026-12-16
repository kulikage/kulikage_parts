"""Run python3 _build/build.py after editing products.json or templates."""
from pathlib import Path
import os,json,re
from html import escape
from urllib.parse import quote
here=Path(__file__).resolve().parent
os.chdir(here.parent)
def read(p): return (here/p).read_text()
kits=json.loads(Path('products.json').read_text())
languages='en fr de ro pl it'.split()
rows=[x.split('|') for x in read('copy.txt').splitlines()]
assert all(len(x)==6 for x in rows)
base='https://kulikage.parts/'
phone='+1 448 451 6839'
number=phone.replace(' ','')
wa='https://wa.me/'+number[1:]
mail='sales@kulikage.parts'
photo='assets/blue_seal_rings.jpg'
urls=[]
def url(page,l):
    return ('' if l=='en' else l+'-')+page+'.html'
def path(page):return url(page,lang)
def translate(s):
    return re.sub('|'.join(map(re.escape,sorted(words,key=len,reverse=True))),lambda m:words[m[0]],s)
def page(name,title,desc,body,data=None,local=True,hide=False,preview=photo):
    f=path(name)
    canonical=base+('' if f=='index.html' else f)
    links=''.join(f'<link rel="alternate" hreflang="{l}" href="{base+url(name,l) if l!="en" or name!="index" else base}">' for l in languages) if local else ''
    langs=''.join(f'<a class="language" lang="{l}" hreflang="{l}" href="{url(name if local else "index",l)}">{l.upper()}</a>' for l in languages)
    header=translate(read('header.tpl')).replace('href="#','href="index.html#').replace('index.html',path('index')).replace('order.html',path('order')).replace('@LANGS',langs)
    if name!='order': header=re.sub('<label class="sr-only" for="region".*?</select>','',header,flags=re.S)
    foot=f"""<footer class="site-footer"><div class="container footer-grid">
    <div><img class="footer-brand" src="assets/img/kulikage-parts.svg" width="180" height="24" alt="Kulikage Parts">Kulicage Dynamics LLC<br>Charlotte, NC, USA<a href="mailto:{mail}">{mail}</a><a href="{wa}">WhatsApp {phone}</a></div>
    <div><strong>{t('Catalogue')}</strong><a href="{path('index')}#fix">{t('Seal kits')}</a><a href="{path('order')}?trade=1">{t('Trade')}</a><a href="assets/WholesalePilotCatalog.pdf">PDF · {t('Catalogue')} (EN)</a></div>
    <div><strong>Support · EN</strong><a href="guides.html">Owner guides</a><a href="shipping.html">{t('Shipping & returns')}</a><a href="story.html">Our story &amp; field notes</a><a href="product-equinox-intake.html">R&amp;D Lab</a><a href="privacy.html">Privacy</a></div></div></footer>"""
    schema=json.dumps(data,ensure_ascii=False) if data else ''
    if schema:schema=f'<script type="application/ld+json">{schema}</script>'
    if not hide:urls.append(canonical)
    robots='<meta name="robots" content="noindex">' if hide else ''
    Path(f).write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · Kulikage Parts</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}">{links}{robots}
<meta property="og:title" content="{escape(title)} · Kulikage Parts"><meta property="og:type" content="website">
<meta property="og:url" content="{canonical}"><meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="{base+preview}">
{schema}{header}
<main data-miss="{t('No match. Ask us')}" data-thanks="{t('Thank you')}">{body}</main>
{foot}<script defer src="assets/js/main.js?v=4"></script></body></html>''')
def other(p):return 'product-'+('k9k-' if p['id']!='M9R' else '')+p['id'].lower()+'-seal-kit'
def diagram(p):
    pic='assets/'+p['id']+'.jpg'
    pins=buttons=''
    for n,(x,y) in enumerate(p['points'],1):
        label=t('Position')+' '+str(n)
        pins+=f'<button type="button" aria-label="{label}" data-pin="{n}" style="left:{x}%;top:{y}%">{n}</button>'
        buttons+=f'<button type="button" aria-label="{label}" data-pin="{n}">{n}</button>'
    return f"""<section class="drawing card card-pad stack" id="install"><div class="plate"><img src="{pic}" alt="{p['engine']} · {p['sku']}">{pins}</div>
    <p>{t('Select a number to identify a seal in this kit.')}</p><div class="numbers">{buttons}</div>
    <output aria-live="polite" data-label="{t('Position')}">{p['sku']}</output><a href="{pic}" target="_blank" rel="noopener">{t('Enlarge diagram')} ↗</a></section>"""
clips=['Pipe above valve cover','Throttle connection','Throttle body (2019+)','Lower intercooler pipe / turbo outlet']
extra={'SET-K9K858':'K9K 858 · 5 + 4 clips',**{'CLIP-'+c:'K9K 858 · '+c+' · '+v for c,v in zip('ABCD',clips)},'MIXED':'Mixed / multiple SKUs','CUSTOM':'Custom / other'}
for i,lang in enumerate(languages):
    words={r[0]:r[i] for r in rows}
    t=words.__getitem__
    home=path('index')
    order=path('order')
    ask=t('Request a quote')
    confirm=t('We confirm compatibility, stock and shipping by email before payment. Send a connector photo if unsure.')
    check=t('Match your diesel engine to the diagram before ordering.')
    heading=t('Fixes for known weak spots. Upgrades the factory left out.')
    cards=options=''
    for p in kits:
        engine,sku,code=p['engine'],p['sku'],p['id']
        model=('2.0' if code=='M9R' else '1.5')+' dCi · '+engine
        cars=', '.join(p['cars'])
        oem=' / '.join(p['oem'])
        count=str(len(p['points']))+' '+t('silicone seals')
        name=other(p)
        product=path(name)
        title=t('Intercooler seal kit')+' · '+model
        detail=f'{count} · {cars}. {sku}'+(' · OEM '+oem if oem else '')
        options+=f'<option value="{sku}">{engine} · {sku}</option>'
        cards+=f"""<a class="kit card" data-kit="{sku}" data-cars="{escape(json.dumps(p['cars']))}" data-oem="{' '.join(p['oem'])}" data-engine="{model}" href="{product}">
        <img loading="lazy" src="assets/{code}.jpg" alt=""><div class="stack"><small class="mono">{sku}</small><h3>{engine}</h3><p>{count}</p><p class="body-muted">{cars}</p><strong>{t('Catalogue')} →</strong></div></a>"""
        pins=diagram(p)
        addon=f'<label class="check"><input type="checkbox" id="addon">+ 4 clips · A–D</label><a href="vehicle-dacia-duster-ii-k9k-858.html#clips">Duster II · A–D (EN) →</a>' if code=='858' else ''
        schema={'@context':'https://schema.org','@type':'Product','name':title,'description':detail,'sku':sku,'brand':{'@type':'Brand','name':'Kulikage Parts'},'material':'Silicone','image':[base+'assets/'+code+'.jpg',base+photo],'url':base+product}
        page(name,title,detail,f"""<div class="container product"><a href="{home}#fix">← {t('Seal kits')}</a>
        <div class="pdp"><div class="stack">{pins}<details class="card card-pad"><summary>{t('Example of our seals')}</summary><img class="sample" loading="lazy" src="{photo}" alt="{t('Example of our seals')}"></details></div>
        <article class="stack info"><span class="eyebrow">FIX / {sku}</span><h1>{title}</h1><h2>{count}</h2><p class="chosen" data-cars="{escape(json.dumps(p['cars']))}" hidden></p>
        <p>{cars}</p><p class="mono">{'OEM · '+oem if oem else ''}</p><p>{check}</p><a href="seal-or-pipe.html" lang="en">When is a new seal enough? (EN) →</a><a href="diesel-fuel-savings.html#estimate" lang="en">Fuel &amp; CO₂ calculator (EN) →</a>
        <div class="card card-pad stack"><strong>{t('By request')}</strong>{addon}
        <label>{t('Quantity')} <input class="input" id="qty" type="number" min="1" value="1"></label>
        <div class="buy"><a class="btn btn-primary" data-order-link data-sku="{sku}" data-set-sku="SET-K9K858" href="{order}?sku={sku}">{ask}</a><a class="btn btn-dark" data-chat href="{wa}?text={sku}">WhatsApp</a></div>
        <p>{confirm}</p><a id="shipping" href="shipping.html">{t('Shipping & returns')} (EN) →</a></div></article></div></div>""",schema)
    cruise_copy=[row.split('|')[i] for row in read('cruise.txt').splitlines()]
    label,engine_label,short,installed,contents,parts,diesel,petrol,fit=cruise_copy
    sku='CRUISE-DUSTER2'
    slug='product-duster-cruise-control'
    cover='assets/img/cruise-installed.webp'
    kitpic='assets/img/cruise-kit.webp'
    vehicle='Renault Duster · 2021–2024'
    cars_json=escape(json.dumps(['Renault Duster','Dacia Duster II']))
    options+=f'<option value="{sku}">{short} · Duster · {sku}</option>'
    title=label+' · '+vehicle
    schema={'@context':'https://schema.org','@type':'Product','name':title,'description':diesel+' '+petrol,'sku':sku,'brand':{'@type':'Brand','name':'Kulikage Parts'},'image':[base+cover,base+kitpic],'url':base+path(slug)}
    page(slug,title,diesel+' '+petrol,f"""
    <div class="container product"><a href="{home}#upgrade">← Upgrade</a>
    <div class="pdp cruise">
      <figure><a href="{cover}" target="_blank" rel="noopener"><img src="{cover}" width="958" height="984" alt="{installed}"></a><figcaption>{installed} ↗</figcaption></figure>
      <article class="stack info"><span class="eyebrow">Upgrade / {sku}</span>
      <h1>{label}</h1><h2>{vehicle}</h2><p class="chosen" data-cars="{cars_json}" hidden></p>
      <p>{diesel}</p><p>{petrol}</p><a href="duster-cruise-guide.html" lang="en">Cruise control fitment guide (EN) →</a><a href="#contents">{contents} ↓</a>
      <div class="card card-pad stack"><strong>{t('By request')}</strong><p>{fit}</p>
      <label>{t('Quantity')} <input class="input" id="qty" type="number" min="1" value="1"></label>
      <div class="buy"><a class="btn btn-primary" data-order-link data-sku="{sku}" href="{order}?sku={sku}">{ask}</a><a class="btn btn-dark" data-chat href="{wa}?text={sku}">WhatsApp</a></div>
      <a href="shipping.html">{t('Shipping & returns')} (EN) →</a></div></article>
    </div>
    <section class="pdp cruise card card-pad" id="contents"><div class="stack"><span class="eyebrow">{sku}</span><h2>{contents}</h2><p>{parts}</p></div>
    <figure><a href="{kitpic}" target="_blank" rel="noopener"><img loading="lazy" width="821" height="1106" src="{kitpic}" alt="{parts}"></a></figure></section></div>""",schema,preview=cover)
    options+=''.join(f'<option value="{k}">{v}</option>' for k,v in extra.items())
    form=translate(read('order.tpl')).replace('@OPTIONS',options).replace('data-ajax',f'data-ajax data-ok="{t("Thank you")} ✓"')
    page('order',ask,confirm,f"""<div class="container product"><div class="pdp"><div class="stack info"><h1>{ask}</h1><p>{confirm}</p><a href="{wa}">WhatsApp · {phone}</a><a href="mailto:{mail}">{mail}</a><a href="shipping.html">{t('Shipping & returns')} (EN)</a><hr><h2>{t('Trade')}</h2><p>10 / 30 / 100+ · {t('Seal kits')}</p><a href="assets/WholesalePilotCatalog.pdf">{t('Catalogue')} (PDF · EN)</a></div>{form}</div></div>""",hide=True)
    finder=translate(read('finder.tpl')).replace('>'+t('Engine')+'<','>'+engine_label+'<')
    page('index',t('Seal kits')+' · Renault, Nissan & Dacia K9K / M9R',check+' '+confirm,f"""
    <section class="hero"><div class="container hero-inner"><div class="hero-copy">
    <span class="eyebrow">Dacia / Renault / Nissan</span><h1>{heading}</h1><p>{check}</p>
    <a href="#fix" class="feature"><img src="{photo}" alt="{t('Example of our seals')}"><span>{t('Seal kits')}<br><b>1.5 dCi · 2.0 dCi →</b></span></a><div class="hero-links"><a class="to-upgrade" href="{path(slug)}">{short} · Renault Duster →</a></div></div>{finder}</div></section>
    <div class="stats container"><div><b>≈ 3 000</b>{t('Kits supplied')}</div><div><b>10+</b>{t('Countries')}</div><div><b>2018</b>{t('Since')}</div></div>
    <section class="container section-tight" id="fix"><span class="eyebrow">FIX / K9K + M9R</span><h2>{t('Seal kits')}</h2><div class="catalog">{cards}
    <a class="kit card" href="vehicle-dacia-duster-ii-k9k-858.html#clips"><img loading="lazy" src="assets/clip.jpg" alt=""><div class="stack"><small class="mono">K9K 858</small><h3>Clips A–D</h3><p>Dacia Duster II</p><strong>EN →</strong></div></a></div></section>
    <div class="container catalog section-tight"><a class="card stack upgrade-tile" id="upgrade" data-upgrade="{sku}" data-cars="{cars_json}" data-engine="{short}" data-oem="DC2746" href="{path(slug)}"><img loading="lazy" src="{cover}" alt="{installed}"><div class="stack"><span class="eyebrow">UPGRADE</span><h2>{label} →</h2><p>{vehicle}</p><strong>{ask}</strong></div></a>
    <section class="card card-pad stack" id="how"><span class="eyebrow">Kulikage Parts</span><h2>Engineering</h2><a href="guides.html">Owner guides (EN) →</a><a href="story.html">Our story &amp; field notes (EN) →</a><a href="product-equinox-intake.html">R&amp;D Lab · Chevrolet (EN) →</a></section>
    <section class="card card-pad stack" id="trade"><span class="eyebrow">B2B</span><h2>{t('Trade')}</h2><a href="{order}?trade=1">10+ · {ask} →</a><a href="assets/WholesalePilotCatalog.pdf">{t('Catalogue')} (PDF · EN)</a></section></div>
    <section class="container section-tight" lang="en"><div class="guide-banner stack"><span class="eyebrow">Owner guides · English</span><h2>What changes after a boost leak repair?</h2><p>Find out when a seal can save a pipe assembly and compare diesel use before and after a repair.</p><div class="hero-links"><a href="duster-field-log.html">The first Duster repair →</a><a href="diesel-fuel-savings.html#estimate">Fuel &amp; CO₂ calculator →</a><a href="guides.html">All guides →</a></div></div></section>""",{'@context':'https://schema.org','@type':'Organization','name':'Kulikage Parts','legalName':'Kulicage Dynamics LLC','email':mail,'url':base,'telephone':number})
lang='en'
words={r[0]:r[0] for r in rows}
p=kits[0]
clips_html=''.join(f'<a class="part" href="order.html?sku=CLIP-{c}&amp;car=Dacia+Duster+II"><strong>{c} · {v}</strong><span>CLIP-{c} →</span></a>' for c,v in zip('ABCD',clips))
page('vehicle-dacia-duster-ii-k9k-858','Dacia Duster II · K9K 858','Compare charge-air seals, retaining clips and cruise control options for the Duster II.',f"""
<div class="container product"><a href="index.html#finder-card">← Change vehicle</a><h1>Dacia Duster II · 1.5 dCi K9K 858</h1>
<div class="pdp">{diagram(p)}
<div class="stack info"><h2>Charge-air repair</h2>
<a class="part" href="{path(other(p))}?car=Dacia+Duster+II"><strong>5 seals · positions 1–5</strong>{p['sku']} →</a>
<a class="part" href="order.html?sku=SET-K9K858&amp;car=Dacia+Duster+II"><strong>5 seals + 4 clips</strong>SET-K9K858 →</a>
<section id="clips" class="stack"><h2>Retaining clips</h2><img src="assets/clip.jpg" alt="Example retaining clip" width="120"><p>Reference shape only. Letters identify clips in this list. Numbers in the drawing identify seals. Send a photo to check the clip shape and model year.</p><a href="duster-retaining-clip.html">Why a pipe can come loose →</a>{clips_html}</section>
<section id="upgrade-parts" class="card card-pad stack"><span class="eyebrow">Upgrade</span><h2>Cruise control retrofit kit</h2><a href="product-duster-cruise-control.html?car=Dacia+Duster+II"><img class="cruise-thumb" src="{cover}" alt="Cruise control stalk installed in a Renault Duster"></a><p>Designed for Renault Duster 2021–2024. Please confirm Dacia compatibility before ordering.</p><a href="product-duster-cruise-control.html?car=Dacia+Duster+II">View kit and check fitment →</a></section></div></div></div>""",local=False)
def article(slug,title,desc,content,hide=False):
    page(slug,title,desc,f'<article class="container prose stack product"><span class="eyebrow">Kulikage Parts / Charlotte, NC</span><h1>{title}</h1><p class="lead">{desc}</p>{content}</article>',local=False,hide=hide)
article('shipping','Shipping, payment &amp; returns'.replace('&amp;','&'),'We ship from Charlotte, North Carolina. Request a delivered price before paying.',f"""
<h2>How to order</h2>
<ol><li>Select a kit and include your country, postal code and quantity.</li><li>We check the connectors and stock, then email the parts price, freight and estimated timing. We usually reply within 24 hours.</li><li>Review the quote and pay the invoice by PayPal or bank transfer if you wish to proceed.</li><li>We send tracking details after dispatch.</li></ol>
<h2>Delivery estimates</h2><p>For EU shipments, typical transit is 5–7 business days after dispatch. For the UK, US, Canada and other destinations, we confirm the route and timing individually. The quote depends on destination and parcel size. Import VAT, duties and carrier charges may be collected separately.</p>
<h2>Workshops and stores</h2><p>Mixed pilot orders start at 10 kits, with pricing tiers at 10, 30 and 100+. Allow 3–5 business days for pilot packing after confirmation, plus transit.</p>
<h2>Returns and warranty</h2><p>For a defective or incomplete kit we offer a replacement or refund. Email <a href="mailto:{mail}">{mail}</a> with your order number, SKU and a photo if available. Contact us before shipping a return for the correct address and postage instructions. Ask us for any product-specific warranty terms with your quote.</p><a class="btn btn-primary" href="order.html">Request a quote</a>""")
article('privacy','Privacy','Updated 15 December 2026 · Kulicage Dynamics LLC, Charlotte, North Carolina, USA.',f"""
<h2>Requests and orders</h2><p>We use the contact, vehicle, company and shipping information you provide to check fitment, prepare quotes, fulfil orders and handle support. VIN is optional. Please keep personal information out of vehicle photos. Never enter payment card details in our forms.</p>
<h2>Services</h2><p>GitHub Pages hosts the site and Google Fonts supplies fonts. These services receive connection data such as your IP address. Formspree delivers requests to our email inbox. WhatsApp handles messages if you choose that channel. Payment providers and carriers receive details needed for payment and delivery.</p>
<h2>Storage and choices</h2><p>The finder runs in your browser. Links may include your model, kit and quantity. We keep correspondence as needed for service and follow-up, and transaction records for accounting and applicable recordkeeping requirements. We ask separately before publishing customer feedback.</p>
<p>For access, corrections, deletion or questions, email <a href="mailto:{mail}">{mail}</a>.</p>""",True)
article('story','From a leaking joint to five seal kits','The first question was simple. Could a worn seal be replaced without buying a complete charge-air pipe?',f"""
<img class="sample" src="{photo}" alt="Blue silicone seals">
<h2>Development began in 2018</h2><p>We measured original connections, tried different materials and adjusted the seal profiles using feedback from owners and workshops. Today we supply labelled silicone seals with a drawing that matches each seal to its position.</p>
<a href="duster-field-log.html">Read the 2018–2019 Duster field log →</a><h2>Approximately 3,000 kits supplied</h2><p>Our estimate through November 2026 covers shipments to more than ten countries, including France, Germany, Romania, Italy, Poland, Ireland, Greece and the UK.</p>
<h2>Field note · Oil around a joint</h2><p>An owner asked about oil in the intercooler pipes. A thin film inside a pipe can come from crankcase vapour. A wet joint alone does not establish the cause of a fault. We asked for the fault code and photos of the affected connections before recommending a kit. The seals address leakage at those joints. They do not prevent oil mist entering the intake.</p>
<h2>Share your experience</h2><p>Tell us the engine code, kit number, mileage and what you observed before and after fitting. We ask permission before sharing a report.</p><a class="btn btn-dark" href="mailto:{mail}?subject=Kit%20feedback">Send a field report</a>""")
article('product-equinox-intake','R&D Lab · Chevrolet intake','An exploratory intake housing project for the 2018 Equinox. No product is offered for sale.',"""
<h2>Design question</h2><p>Can a serviceable filter housing keep the factory sensor mounting geometry and preserve the airflow profile at the mass airflow sensor?</p><h2>Proposed checks</h2><p>Compare the factory and proposed housings in CAD. Evaluate pressure drop and velocity distribution at the sensor using CFD. Compare measurements under matched conditions before making any performance claims.</p>
<h2>Scope</h2><p>Equinox 1.5T (LYX) and 2.0T (LTG) are separate study candidates. The 2021 Blazer is a possible future application. Commercial work is on hold. No release date, emissions approval or performance gain is claimed.</p><a href="index.html#fix">Browse seal kits →</a>""")
article('404','Page not found','The requested page could not be found.','<a href="https://kulikage.parts/">Find parts by engine or part number →</a>',True)
Path('404.html').write_text(Path('404.html').read_text().replace('<head>','<head><base href="/">'))

guide_cards=[]
for index,entry in enumerate(read('guides.txt').strip().split('\n---\n'),1):
    fields,copy=entry.split('\n',1)
    slug,topic,title,lead,image,link,action=fields.split('|')
    alt={'duster-field-log':'Oily patch around the charge-air connection on a 2016 Duster','duster-retaining-clip':'Retainer at the throttle body pipe connection','duster-ii-early-wear':'Contact marks on the exposed Duster II connection','oil-at-intercooler':'Darker area where the pipe enters the connector'}.get(slug,'')
    guide_cards.append(f"""<a class="kit card" href="{slug}.html"><img src="{image}" alt="" loading="lazy"><div class="stack"><span class="eyebrow">{index:02} / {topic}</span><h2>{escape(title)}</h2><p>{escape(lead)}</p><strong>Read guide →</strong></div></a>""")
    schema={'@context':'https://schema.org','@type':'Article','headline':title,'description':lead,'inLanguage':'en','author':{'@type':'Organization','name':'Kulikage Parts'},'image':base+image,'url':base+slug+'.html'}
    page(slug,title,lead,f"""<article class="container prose stack product guide"><a href="guides.html">← Owner guides</a>
    <span class="eyebrow">{topic}</span><h1>{escape(title)}</h1><p class="lead">{escape(lead)}</p>
    <img class="guide-img" alt="{alt}" src="{image}">{copy}
    <a class="btn btn-primary" href="{link}">{action} →</a><a href="guides.html">Browse all guides →</a></article>""",schema,local=False,preview=image)
page('guides','Owner guides','Intercooler seals, oil mist, underboost, diesel consumption and Duster cruise control.',
    f"""<section class="container product"><span class="eyebrow">Kulikage Parts / Field notes</span><h1>Owner guides</h1><p class="lead">Two diesel Dusters, four years of field notes and practical guides for owners.</p>
    <div class="hero-links"><a href="oil-at-intercooler.html">Oil at a joint →</a><a href="p0299-underboost.html">P0299 →</a><a href="diesel-fuel-savings.html#estimate">Fuel calculator →</a><a href="duster-cruise-guide.html">Cruise control →</a></div>
    <div class="catalog guides">{''.join(guide_cards)}</div></section>""",local=False)

Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
