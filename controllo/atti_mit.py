# Elenca gli atti del Ministero (link /normativa/...) di una pagina HTML: «MIT: titolo | indirizzo».
import re, html, sys
x = open(sys.argv[1], encoding='utf-8', errors='ignore').read()
visti = set()
for href, testo in re.findall(r'href="((?:https://www\.mit\.gov\.it)?/(?:index\.php/)?normativa/[^"?#]+)"[^>]*>(.*?)</a>', x, re.S):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', testo))).strip()
    slug = href.split('/normativa/')[1]
    if not t or slug in visti:
        continue
    visti.add(slug)
    print('MIT: %s | https://www.mit.gov.it/normativa/%s' % (t, slug))
