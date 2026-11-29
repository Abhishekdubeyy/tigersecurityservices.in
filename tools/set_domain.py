import sys
d=sys.argv[1].rstrip('/')
for f in ['index.html','robots.txt','sitemap.xml']:
    s=open(f).read().replace('https://www.YOURDOMAIN.com',d); open(f,'w').write(s)
print('Domain set to',d)
