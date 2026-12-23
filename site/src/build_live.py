import re,json,os,shutil,subprocess
os.chdir('/home/claude/home2')
src=open('build.py').read()
def r(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
# --- page script: real API, real days, tracking
i=src.index("i=js.index('async function api(b,raw)')");j=src.index("r(\"if(d.k==='home'")
src=src[:i]+src[j:]
src=r(src,"""r("IMG='book/'","IMG=''")""","""r("IMG='book/'","IMG='/book-online/'")""")
src=r(src,"we’re near you on '+dfmt(window.seDays[Object.keys(AREA).indexOf(S.out)%3])","we’re near you on '+dfmt(S.near)")
src=r(src,"${S.svc==='window'?'we’re near","${S.svc==='window'&&S.near?'we’re near")
src=r(src,"js=js[:i]+'''let direct=false;window.seBook=(s,o,d)=>{P=window.seT;","js=js[:i]+'''let direct=false;window.seBook=(s,o,d)=>{P=P||window.seT;window.seTrack?.('open',s||'list');")
src=r(src,"pickS('');draw();\n}\n'''","""pickS('');draw();
// Back from the card page: ?b=<booking>, plus cancelled=1 if they pressed back there
const B=Q.get('b');window.seReturn=B?()=>{S.tok=B;if(Q.get('cancelled')){S.step='retry';draw(1)}else check(B)}:null;window.seStart=CODE[Q.get('s')]?Q.get('s'):'';
addEventListener('pageshow',e=>{if(e.persisted){const v=store.get();if(v?.t){S.tok=v.t;S.step='retry';draw(1)}}});
// Prices on the page come from ClearRound once online booking is on. Until then, and if it can't be reached, the figures typed below are shown.
(window.requestIdleCallback||setTimeout)(async()=>{const o=await api({action:'prices'});if(o.ok){TEST=!!o.test;P=window.seT=TEST?{...o.table,on:['window','gutter','pressure']}:o.table;window.dispatchEvent(new Event('seprices'))}},{timeout:1500});
}
'''""")
P='<p class="fine">How we use your details: <a href="/privacy" target="_blank" style="color:inherit">privacy notice</a></p>'
src=r(src,"i=js.rindex('// Back from Stripe:')","r(\"'Check my booking'}</button></form>\",\"'Check my booking'}</button>"+P.replace('"','\\"')+"</form>\")\nr(\"<li>Public liability insured</li></ul>`\",\"<li>Public liability insured</li></ul>"+P.replace('"','\\"')+"`\")\ni=js.rindex('// Back from Stripe:')")
# --- page
src=r(src,'<title>Homepage preview</title>','<title>Window, gutter and driveway cleaning in South East London | SE Home Services</title><meta name="robots" content="noindex, nofollow"><meta name="description" content="See your price and book window cleaning, gutter cleaning or pressure washing online with SE Home Services."><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2"><meta name="theme-color" content="#1b294b"><script src="/consent.js?v=1"></script><script src="/track.js?v=4"></script>')
src=re.sub(r'<meta name="claude:search"[^>]*>\n','',src)
src=re.sub(r'<div class="h-note">.*?</div>\n','',src)
src=r(src,"{open('home.css').read()}</style>","{open('home.css').read()}{LIVECSS}</style>")
nav="[('Window Cleaning','prices'),('Commercial','commercial'),('Gutter Cleaning','gutters'),('Pressure Washing','pressure'),('Areas','areas'),('About','how'),('Contact','ft')]"
src=r(src,"f'<a href=\"#{h}\">{t}</a>' for t,h in "+nav,"f'<a href=\"/{h}\">{t}</a>' for t,h in [('Window Cleaning','window-cleaning'),('Commercial','commercial-window-cleaning'),('Gutter Cleaning','gutter-cleaning'),('Pressure Washing','pressure-washing'),('Areas','areas'),('About','about'),('Contact','contact')]")
src=r(src,'<a href="#top"><img src="logo.png"','<a href="#top"><img src="/book-online/logo.png"')
src=r(src,'src="{im}.jpg" alt="" loading="lazy"','src="/book-online/{im}.jpg" alt="" decoding="async"')
for x in ('before','after','gutterjob','van'): src=r(src,f'src="{x}.jpg"',f'src="/book-online/{x}.jpg"')
src=r(src,"""{''.join(f'<a href="#areas">{n} {c}</a>' for c,n in A)}<a href="#areas">Parts of Bromley BR1 to BR7</a></div>""","""{''.join(f'<a href="/window-cleaning-{WL[c]}">{n} {c}</a>' for c,n in A)}<a href="/window-cleaning-bromley-br">Bromley BR1 to BR7</a></div><details class="more"><summary>Gutter cleaning near you</summary><div class="ar">{''.join(f'<a href="/gutter-cleaning-{u}">{n}</a>' for u,n in GL)}</div></details>""")
src=r(src,'<a class="k wh" href="#commercial">','<a class="k wh" href="/commercial-window-cleaning">')
src=r(src,'<a href="#commercial">Commercial</a><a href="#ft">My Account</a>','<a href="/commercial-window-cleaning">Commercial</a><a href="/areas">Areas we cover</a><a href="/blog">Blog and advice</a><a href="/about">About us</a><a href="/contact">Contact</a><a href="/my-account">My Account</a><a href="/privacy">Privacy notice</a><a href="#cookies" data-cookies>Cookie choice</a>')
for a,b in (('prices','window-cleaning'),('gutters','gutter-cleaning'),('pressure','pressure-washing')): src=r(src,f'<div><b>Services</b>' if 0 else f'<a href="#{a}">',f'<a href="/{b}">')
src=r(src,"6 bedrooms or more, or extra glass like a conservatory? We’ll price those as you book.</p></div></div></div>","6 bedrooms or more, or extra glass like a conservatory? We’ll price those as you book.</p></div></div><details class=\"more\"><summary>See every window price</summary><table class=\"pt\"><caption>Price per visit, every 4 weeks</caption><thead><tr><th scope=\"col\">Home</th><th scope=\"col\">Front only</th><th scope=\"col\">Whole house</th></tr></thead><tbody id=\"ptb\">{ROWS}</tbody></table><p class=\"s2\">Every 8 weeks is 1.25 times the 4-weekly price, every 12 weeks 1.5 times, and a one-off clean twice. A first clean can cost more if it’s been over a year or you’ve had building work. You’ll see your exact price before you book.</p></details></div>")
src=r(src,'<div id="test" hidden></div>','<div id="test" hidden>Test link. Bookings here are marked as a test, but they go in the diary and the card is really saved.</div>')
src=r(src,"window.seDays=['2026-12-30','2027-01-05','2027-01-06','2027-01-08'];window.seWA='{WA}';","window.seStatic=1;")
src=r(src,"{open('home.js').read()}</script></body></html>'''","{HOME}</script>{RATE}{GA}</body></html>'''")
src=r(src,"open('index.html','w').write(html)","open('/home/claude/sehomeservices/site/book-online/index.html','w').write(html)")
pre='''
WL={'SE2':'se2','SE3':'blackheath-se3','SE6':'se6','SE7':'se7','SE9':'eltham-se9','SE10':'greenwich-se10','SE12':'lee-se12','SE13':'se13','SE18':'woolwich-se18','SE28':'se28','DA14':'da14','DA15':'da15','BR7':'chislehurst-br7'}
GL=[('eltham-se9','Eltham SE9'),('blackheath-se3','Blackheath SE3'),('lee-se12','Lee SE12'),('greenwich-se10','Greenwich SE10'),('woolwich-se18','Woolwich SE18'),('charlton-se7','Charlton SE7'),('sidcup-da14-da15','Sidcup DA14 and DA15'),('chislehurst-br7','Chislehurst BR7'),('catford-se6','Catford SE6'),('lewisham-se13','Lewisham SE13'),('abbey-wood-thamesmead-se2-se28','Abbey Wood and Thamesmead')]
gp=lambda n:'£'+(f'{n:.2f}' if n%1 else str(int(n)))
ROWS=f'<tr><th scope="row">Flat</th><td colspan="2">{gp(T["flat"])}</td></tr>'+''.join(f'<tr><th scope="row">{b} bedroom{"s" if b>1 else ""}</th><td>{gp(T["front"][str(b)])}</td><td>{gp(T["both"][str(b)])}</td></tr>' for b in range(1,6))
LIVECSS=open('/home/claude/site/live.css').read()
HOME=open('home.js').read()
def h(a,b):
    global HOME
    assert HOME.count(a)==1,(HOME.count(a),a);HOME=HOME.replace(a,b)
h("T=window.seT,AREA","AREA");h("T[H.side][H.beds]","window.seT[H.side][H.beds]")
h("$('#sb').onclick=()=>open('');$('#hb').onclick=()=>open('');","""$('#sb').onclick=()=>open('');$('#hb').onclick=()=>open('');
// live prices, once online booking is on
window.addEventListener('seprices',e=>{const T=window.seT;price();$('#ptb').innerHTML=`<tr><th scope="row">Flat</th><td colspan="2">${g(+T.flat)}</td></tr>`+[1,2,3,4,5].map(b=>`<tr><th scope="row">${b} bedroom${b>1?'s':''}</th><td>${g(+T.front[b])}</td><td>${g(+T.both[b])}</td></tr>`).join('');const F={window:g(Math.min(...Object.values(T.front)))+' a visit',gutter:g(+T.gut.terraced),pressure:g(+T.pw.s),repair:g(+T.repair.call)};for(const k in F)$(`.gal [data-b=${k}] small`).textContent='From '+F[k];const on=T.on||[],W={gutter:['Book my gutters','Price my gutters'],pressure:['Book my driveway','Price my driveway']};for(const k in W)$(`.gal [data-b=${k}] em`).textContent=W[k][on.includes(k)?0:1];$('#pressure .tx2>p:last-of-type').textContent=(on.includes('pressure')?'Tap your size to book.':'Tap your size to get started.')+' Patios, paths and decking too.';$$('.cz button').forEach(b=>b.querySelector('b').textContent=g(+T.pw[b.dataset.size]))});
if(window.seReturn){bk.classList.add('up');bk.showModal();document.documentElement.style.overflow='hidden';window.seReturn()}else if(window.seStart)open(window.seStart);""")
bh=open('/home/claude/sehomeservices/book.html').read();gs=bh[bh.index("// Google's live"):];gs=gs[:gs.index('</script>')]
a="(async()=>{try{if(document.querySelector('#hd').hidden)return;";assert a in gs
gs=gs.replace(a,"const showRating=async()=>{try{").rstrip();assert gs.endswith("}catch{}})();");gs=gs[:-len("}catch{}})();")]+"}catch{}};\\n// only fetched when the reviews are about to come into view, and only after a yes to cookies\\nlet seen=0,ran=0;const tryR=()=>{if(seen&&!ran&&window.seConsent===true){ran=1;showRating()}};window.addEventListener('seconsent',tryR);\\nnew IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();seen=1;tryR()}},{rootMargin:'300px'}).observe(document.querySelector('#grate'));"
RATE='<script>\\n'+gs+'\\n</script>'
GA="""<script>
// Google Analytics, same as the rest of the site: only after a yes to cookies. Not loaded on test links.
if(!/[?&]k=/.test(location.search)){window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config','G-2D315D39SJ');let on=0;window.loadAnalytics=()=>{if(on)return;on=1;const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-2D315D39SJ';document.head.append(s)};if(window.seConsent===true)addEventListener('load',()=>setTimeout(window.loadAnalytics,1200));
const t=window.seTrack;if(t)window.seTrack=(k,d,n)=>{const m={booked:'online_booking',sent:'booking_request'}[k];if(m)gtag('event','generate_lead',{method:m,service:d});t(k,d,n)};
document.addEventListener('click',e=>{const h=e.target.closest?.('a[href]')?.getAttribute('href')||'',m=/^tel:/.test(h)?'phone':/^mailto:/.test(h)?'email':/wa\\\\.me/.test(h)?'whatsapp':'';if(m)gtag('event','generate_lead',{method:m,page_location:location.href,transport_type:'beacon'})},true)}
</script>"""
'''
src=r(src,"html=f'''<!DOCTYPE html>",pre+"html=f'''<!DOCTYPE html>")
out='/home/claude/sehomeservices/site/book-online';os.makedirs(out,exist_ok=True)
exec(compile(src,'live','exec'))
from PIL import Image
for x in 'window gutter after before repair roof gutterjob van'.split():
    im=Image.open(x+'.jpg').convert('RGB')
    if os.path.getsize(x+'.jpg')>110000: im.thumbnail((1100,1100));im.save(f'{out}/{x}.jpg',quality=76,progressive=True)
    else: shutil.copy(x+'.jpg',out)
shutil.copy('logo.png',out);shutil.copy('/home/claude/site/consent.js','/home/claude/sehomeservices/site/consent.js');shutil.copy('/home/claude/site/track.js','/home/claude/sehomeservices/site/track.js')

# --- the same page as the real homepage: listed by Google, with the search title, description and structured data
import json as J
h=open(out+'/index.html').read()
def w(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a);h=h.replace(a,c)
TI='Window Cleaning South East London | From £16.50';D="Window cleaning across South East London from £16.50. Gutter cleaning and pressure washing too. See your price and book online. Fully insured, pure water system, 30+ years' experience."
U='https://www.sehomeservices.co.uk/'
w('<title>Window, gutter and driveway cleaning in South East London | SE Home Services</title><meta name="robots" content="noindex, nofollow"><meta name="description" content="See your price and book window cleaning, gutter cleaning or pressure washing online with SE Home Services.">',
 f'<title>{TI}</title><meta name="robots" content="index, follow"><meta name="description" content="{D}"><link rel="canonical" href="{U}"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
 +''.join(f'<meta property="og:{k}" content="{v}">' for k,v in (('type','website'),('site_name','SE Home Services'),('title',TI),('description',D),('url',U),('image',U+'opengraph.jpg'),('locale','en_GB')))
 +''.join(f'<meta name="twitter:{k}" content="{v}">' for k,v in (('card','summary_large_image'),('title',TI),('description',D),('image',U+'opengraph.jpg')))
 +'<!--BUSINESS_SCHEMA--><script type="application/ld+json">'+J.dumps({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q_,'acceptedAnswer':{'@type':'Answer','text':a_}} for q_,a_ in FAQ]},ensure_ascii=False)+'</script>')
d='/home/claude/sehomeservices/site/home';os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(h)
