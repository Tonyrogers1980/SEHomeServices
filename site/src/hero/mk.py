import re,os
R='/home/claude/sehomeservices/site/';S='https://www.sehomeservices.co.uk'
h=open(R+'home/index.html').read()
def w(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
IC='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.500 11.500a8.500 8.500 0 0 1-12.400 7.600L3.500 20.500l1.400-4.600A8.500 8.500 0 1 1 20.500 11.500z"/><path d="M8.500 10h7M8.500 13.500h4.500"/></svg>'
from urllib.parse import quote
wa=lambda t:'https://wa.me/447587997284?text='+quote(t)
ph="--ph:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6.600 2.500 9.500 2l2 5-2.300 1.700a13 13 0 0 0 6.100 6.100L17 12.500l5 2-.500 2.900A3.500 3.500 0 0 1 18 20.500 14.500 14.500 0 0 1 3.500 6a3.500 3.500 0 0 1 3.100-3.500z'/%3E%3C/svg%3E\")"
w('</header>','</header>') 
w('<button class="k bk sm" id="hb">','<a class="h-wa" href="'+wa('Hi, I have a question.')+'">'+IC+'WhatsApp</a><button class="k bk sm" id="hb">')
w('<a class="ph" href="tel:+442080583552">','<a class="ph" href="tel:+442080583552" aria-label="Call 020 8058 3552">')
w('<p class="ld">Tap what you need. See your price and book it in a couple of minutes.</p>',
 '<p class="ld">Book online in a couple of minutes, or message us and we’ll sort it for you.</p>'
 '<div class="sw ob" role="tablist" aria-label="How would you like to book?"><button role="tab" aria-selected="true" data-t="">Book online</button><button role="tab" aria-selected="false" data-t="1">'+IC+'WhatsApp us</button></div>'
 '<div class="ask ob"><h2>What can we help with?</h2><p>Pick one and it opens WhatsApp with your message started.</p>'
 +''.join(f'<a href="{wa(m)}">{IC}<span>{t}<small>{s}</small></span></a>' for t,s,m in (
  ('I’d like to book','Tell us what you need and we’ll arrange it','Hi, I’d like to book a clean.'),
  ('I’ve got a question','Prices, areas, anything at all','Hi, I have a question.'),
  ('I’m already a customer','Move a visit, payments or feedback','Hi, I’m already a customer. '),
  ('Send photos for a price','Gutters, roofs or driveways','Hi, I’d like a price. I’ll send some photos.')))+'</div>'
 '<div class="cm oc"><p><b>Rather message us on WhatsApp?</b><span>We can book you in, answer questions or change a visit.</span></p><div>'
 +''.join(f'<a href="{wa(m)}">{IC if i==0 else ""}{t}</a>' for i,(t,m) in enumerate((('Book me in','Hi, I’d like to book a clean.'),('Ask a question','Hi, I have a question.'),('I’m a customer','Hi, I’m already a customer. '))))+'</div></div><p class="or2 oc">Or book online now. Tap what you need:</p>')
i=h.index('<div class="gal">');j=h.index('</div><div class="gc"',i)
h=h[:j]+f'<a class="wt oa" href="{wa("Hi, I’d like some help.")}">{IC}<div><b>WhatsApp us instead</b><small>Book, ask a question or change a visit</small></div><i>Open WhatsApp</i></a>'+h[j:]
k=h.index('</style>');h=h[:k]+':root{'+ph+'}'+open('o.css').read()+h[k:]
# private preview: as the review card preview
h=re.sub(r'<script src="/(consent|track)\.js[^>]*></script>','',h);w('index, follow','noindex, nofollow');w('<!--BUSINESS_SCHEMA-->','')
h=re.sub(r'<link rel="canonical"[^>]*>','',h);h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
i=h.index('<script>\n// Google Analytics');h=h[:i]+h[h.index('</script>',i)+9:]
h=re.sub(r'(href|src)="/(?!/)',lambda m:m.group(1)+'="'+S+'/',h).replace("'/book-online/","'"+S+"/book-online/").replace('<title>','<title>PREVIEW ',1)
bar='<div class="ow">Private preview. Please don’t book from this page.<div>'+''.join(f'<button data-o="{o}">Option {o.upper()}</button>' for o in 'abc')+'</div></div>'
js='''<script>(()=>{const B=document.body,set=o=>{B.classList.remove('oA','oB','oC','chat');B.classList.add('o'+o.toUpperCase());document.querySelectorAll('[data-o]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.o===o));tab('');try{history.replaceState(0,'','?o='+o)}catch{}},tab=t=>{B.classList.toggle('chat',!!t);document.querySelectorAll('.sw button').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===t))};document.addEventListener('click',e=>{const o=e.target.closest('[data-o]'),t=e.target.closest('.sw button');if(o){set(o.dataset.o);scrollTo(0,0)}if(t)tab(t.dataset.t)});set((new URLSearchParams(location.search).get('o')||'a').replace(/[^abc]/,'')||'a')})()</script>'''
h=re.sub(r'(<body[^>]*>)',lambda m:m.group(1)+bar,h,count=1);h=h.replace('</body>',js+'</body>')
d=R+'hero-options';os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(h)
