import re,os
R='/home/claude/sehomeservices/site/'
s=open('/home/claude/rev/alt.svg').read()
P=[m.group(0) for m in re.finditer(r'<path d="M(?:282\.05|335\.11|351\.42|361\.63|369\.77) [^>]*fill="#1F1F1F"/>',s)];assert len(P)==5
LOGO='<svg viewBox="274 64.2 101 19.6" role="img" aria-label="Google Maps">'+''.join(P)+'</svg>'
star="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 1.800l3.100 6.500 7.100.900-5.200 4.900 1.300 7.100L12 17.700l-6.300 3.500L7 14.100 1.800 9.200l7.100-.900z'/%3E%3C/svg%3E\")"
CSS=':root{--sm:'+star+'}'+open('/home/claude/rev/card.css').read()
GR='https://g.page/r/CTKYm4VzV8LOEBE'
CARD=f'<div class="gc" id="gc" role="group" aria-label="Customer reviews on Google"><div class="gc-a"><b class="gc-n">4.9</b><div class="gc-s"><span>out of 5 on Google</span><small>81 customer reviews, as of 24 Dec 2026</small></div><div class="gc-l" hidden translate="no">{LOGO}</div></div><ul class="gc-r" hidden tabindex="0" aria-label="Reviews"></ul><div class="gc-f"><a class="k wh" href="{GR}" target="_blank" rel="noopener">Read all our reviews</a><small hidden>Google picks these and puts the most relevant first.</small></div></div>'
def put(h):
    def w(a,b):
        nonlocal h
        assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
    w('</style>',CSS+'[hidden]{display:none!important}</style>') if h.count('</style>')==1 else None
    if '.gc{' not in h: i=h.index('</style>');h=h[:i]+CSS+'[hidden]{display:none!important}'+h[i:]
    m=re.search(r'<a href="[^"]*g\.page[^"]*"[^>]*>4\.9 out of 5 on Google, 77 reviews</a>',h);h=h.replace(m.group(0),'')
    w('<div class="und">',CARD+'<div class="und">')
    i=h.index('<section class="sec"><div class="w"><div class="rvh">');j=h.index('</section>',i)+10;h=h[:i]+h[j:]
    i=h.index("<script>\n// Google's live");j=h.index('</script>',i)+9;h=h[:i]+'<script>\n'+open('/home/claude/rev/card.js').read()+'</script>'+h[j:]
    return h
if __name__=='__main__':
    # live pages: rating only, no single reviews (Tony, 24 Dec). Run after build_live.py. The preview is made from the untouched homepage.
    raw=open(R+'home/index.html').read();live=('home','book-online')
    if 'id="gc"' in raw: raise SystemExit('already added: run build_live.py first')
    for d in live:
        x=put(open(R+d+'/index.html').read());a='<script>\n// Live Google rating';assert x.count(a)==1
        x=x.replace(a,'<script>window.gcPlain=true;\n// Live Google rating');open(R+d+'/index.html','w').write(x)
    h=put(raw)
    # private preview on GitHub Pages: not listed, no tracking, no cookies, pictures from the live site
    S='https://www.sehomeservices.co.uk'
    h=re.sub(r'<script src="/(consent|track)\.js[^>]*></script>','',h);h=h.replace('index, follow','noindex, nofollow').replace('<!--BUSINESS_SCHEMA-->','')
    h=re.sub(r'<link rel="canonical"[^>]*>','',h);h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    i=h.index('<script>\n// Google Analytics');h=h[:i]+h[h.index('</script>',i)+9:]
    h=re.sub(r'(href|src)="/(?!/)',lambda m:m.group(1)+'="'+S+'/',h);h=h.replace("'/book-online/","'"+S+"/book-online/")
    h=h.replace('<title>','<title>PREVIEW ',1)
    h=re.sub(r'(<body[^>]*>)',r'\1<p style="background:#ffe08a;color:#3a2a00;padding:9px 16px;font-size:14px;text-align:center">Private preview of the review card. Please don’t book from this page.</p>',h,1)
    h=h.replace('<head>','<head><script>window.gcPlain=/[?&]plain/.test(location.search)</script>',1)
    os.makedirs(R+'review-preview',exist_ok=True);open(R+'review-preview/index.html','w').write(h);print(len(h))
