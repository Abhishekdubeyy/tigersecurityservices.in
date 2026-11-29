import re,json,os,shutil,sys
src=sys.argv[1]; out=sys.argv[2]
D='https://www.tigersecurityservices.in'
t=open(src).read()
i=t.index('<svg width="0"') if '<svg width="0"' in t else t.index('</style>')+8
css=re.search(r'<style>.*?</style>',t,re.S).group(0)
fonts=re.search(r'<link rel="stylesheet" href="https://fonts[^>]+>',t).group(0)
body=t[t.index('</style>')+8:]
body=re.sub(r'<title>.*?</title>|<meta name="claude[^>]*>|<link rel="stylesheet" href="https://fonts[^>]+>','',body)
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
faq=[(strip(a),strip(b)) for a,b in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',t,re.S)]
states=["Maharashtra","Madhya Pradesh","Rajasthan","Uttar Pradesh","Karnataka","Delhi","Haryana","Punjab","Gujarat"]
svc=["Manned guarding","Event security and bouncers","Corporate security","Residential society security","Industrial and warehouse security","Patrol and response","CCTV and surveillance","Alarm and access control","Bodyguards and personal security","Armed guards","Cash vans","Trained guard dogs","Security audit"]
ld=[{"@context":"https://schema.org","@type":"LocalBusiness","name":"Tiger Security Services","url":D+"/","logo":D+"/images/logo.png","image":D+"/images/logo.png","foundingDate":"1985","telephone":"+91-22-29251303","email":"tigergroupcompany@gmail.com",
"contactPoint":{"@type":"ContactPoint","telephone":"+91-98707-00860","contactType":"customer service","areaServed":"IN"},
"address":{"@type":"PostalAddress","streetAddress":"Plot No. 92, Union Compound, Marol Maroshi Road, Marol, Andheri (East)","addressLocality":"Mumbai","addressRegion":"Maharashtra","postalCode":"400059","addressCountry":"IN"},
"areaServed":[{"@type":"State","name":s} for s in states],
"hasOfferCatalog":{"@type":"OfferCatalog","name":"Security services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s}} for s in svc]}},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
{"@context":"https://schema.org","@type":"WebSite","name":"Tiger Security Services","url":D+"/"}]
T="Security Guard Agency | Tiger Security Services"
DESC="Security guard agency since 1985, serving across India. Trained guards for offices, housing societies, factories, hospitals and events. Free site visit. Call 022 2925 1303."
head=f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{T}</title><meta name="description" content="{DESC}"><link rel="canonical" href="{D}/"><meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#7a0b13"><meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="Mumbai">
<meta property="og:type" content="website"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:url" content="{D}/"><meta property="og:image" content="{D}/images/logo.png">
<meta name="twitter:card" content="summary"><link rel="icon" href="/images/favicon.png" type="image/png">
{fonts}{css}
<script type="application/ld+json">{json.dumps(ld)}</script></head><body>'''
os.makedirs(out+'/images',exist_ok=True)
open(out+'/index.html','w').write(head+body+'\n</body></html>\n')
open(out+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {D}/sitemap.xml\n')
open(out+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{D}/</loc><changefreq>monthly</changefreq><priority>1.0</priority></url></urlset>\n')
a=os.path.dirname(os.path.abspath(__file__))+'/assets/'
import glob
for f in glob.glob(os.path.dirname(os.path.abspath(src))+'/img/*.jpg'): shutil.copy(f,out+'/images/')
shutil.copy(a+'logo-web.png',out+'/images/logo.png'); shutil.copy(a+'favicon-web.png',out+'/images/favicon.png')
