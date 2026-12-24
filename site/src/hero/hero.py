# Homepage hero, option B (Tony, 24 Dec 2026): "Book online" / "WhatsApp us" switch. Order: build_live.py, then card.py, then this.
import re
from urllib.parse import quote
R='/home/claude/sehomeservices/site/'
IC='<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.500 11.500a8.500 8.500 0 0 1-12.400 7.600L3.500 20.500l1.400-4.600A8.500 8.500 0 1 1 20.500 11.500z"/><path d="M8.500 10h7M8.500 13.500h4.500"/></svg>'
PH="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6.600 2.500 9.500 2l2 5-2.300 1.700a13 13 0 0 0 6.100 6.100L17 12.500l5 2-.500 2.900A3.500 3.500 0 0 1 18 20.500 14.500 14.500 0 0 1 3.500 6a3.500 3.500 0 0 1 3.100-3.500z'/%3E%3C/svg%3E\")"
wa=lambda t:f'href="https://wa.me/447587997284?text={quote(t)}" data-wa="{t}"'
ASK=(('I’d like to book','Tell us what you need and we’ll arrange it','Hi, I’d like to book a clean.'),('I’ve got a question','Prices, areas, anything at all','Hi, I have a question.'),('I’m already a customer','Move a visit, payments or feedback','Hi, I’m already a customer.'),('Send photos for a price','Gutters, roofs or driveways','Hi, I’d like a price. I’ll send some photos.'))
CSS=''':root{--ph:'''+PH+'''}.h-wa{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 14px;border-radius:9px;box-shadow:inset 0 0 0 2px var(--nv);color:var(--nv);font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap}.h-wa:hover{background:#eef3f9}.ic{width:22px;height:22px;flex:none}
@media(max-width:560px){.h-top .w{gap:10px}.h-top .ph{font-size:0;width:44px;height:44px;display:flex;align-items:center;justify-content:center;border-radius:9px;box-shadow:inset 0 0 0 2px var(--ln);margin-left:auto}.h-top .ph::before{content:"";width:21px;height:21px;background:var(--nv);-webkit-mask:var(--ph) center/contain no-repeat;mask:var(--ph) center/contain no-repeat}}
.sw{display:grid;grid-template-columns:1fr 1fr;gap:5px;background:#0d1730;border-radius:13px;padding:5px;margin-top:18px;max-width:560px}.sw button{display:flex;align-items:center;justify-content:center;gap:8px;min-height:54px;border:0;border-radius:9px;background:none;color:#fff;font:inherit;font-weight:600;font-size:17px;cursor:pointer}.sw button:hover{background:#ffffff14}.sw [aria-pressed=true]{background:#fff!important;color:var(--nv)}.sw :focus-visible,.ask :focus-visible,.h-wa:focus-visible{outline:3px solid #22c55e;outline-offset:2px}
.ask{display:grid;margin-top:18px;background:#fff;color:#0f172a;border-radius:16px;padding:20px;gap:10px}.ask h2{font-size:25px;font-weight:800;letter-spacing:-.025em;line-height:1.15}.ask p{color:var(--mu);font-size:16px;margin-bottom:4px}.ask a{display:flex;align-items:center;gap:12px;min-height:60px;padding:10px 16px;border:2px solid var(--ln);border-radius:11px;color:inherit;text-decoration:none;font-weight:600;font-size:17px;line-height:1.3}.ask a:hover{border-color:var(--nv)}.ask a small{display:block;font-weight:400;color:var(--mu);font-size:15px}.ask a .ic{color:#0f7a41;width:24px;height:24px}
@media(min-width:860px){.ask{grid-template-columns:1fr 1fr;padding:28px;gap:12px}.ask h2,.ask p{grid-column:1/-1}}'''
JS="<script>(()=>{const q=s=>document.querySelector(s),B=[...document.querySelectorAll('.sw button')];B.forEach((b,i)=>b.onclick=()=>{B.forEach(x=>x.setAttribute('aria-pressed',x===b));q('#ask').hidden=!i;q('.hero .gal').hidden=!!i})})()</script>"
def put(h):
    def w(a,b):
        nonlocal h
        assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
    w('<button class="k bk sm" id="hb">',f'<a class="h-wa" {wa("Hi, I have a question.")}>{IC}WhatsApp</a><button class="k bk sm" id="hb">')
    w('<a class="ph" href="tel:+442080583552">','<a class="ph" href="tel:+442080583552" aria-label="Call 020 8058 3552">')
    w('<p class="ld">Tap what you need. See your price and book it in a couple of minutes.</p>','<p class="ld">Book online in a couple of minutes, or message us and we’ll sort it for you.</p>'
      f'<div class="sw" role="group" aria-label="How would you like to get in touch?"><button type="button" aria-pressed="true">Book online</button><button type="button" aria-pressed="false">{IC}WhatsApp us</button></div>'
      '<div class="ask" id="ask" hidden><h2>What can we help with?</h2><p>Pick one and it opens WhatsApp with your message started.</p>'+''.join(f'<a {wa(m)}>{IC}<span>{t}<small>{s}</small></span></a>' for t,s,m in ASK)+'</div>')
    m=re.search(r'(<div class="und">.*?</div>)<p>Something else, or a question\?.*?</p>',h);assert m;h=h.replace(m.group(0),m.group(1))
    w('/track.js?v=4','/track.js?v=7')
    i=h.index('</style>');h=h[:i]+CSS+h[i:]
    i=h.rindex('</body>');return h[:i]+JS+h[i:]
if __name__=='__main__':
    for d in ('home','book-online'):
        f=R+d+'/index.html';x=open(f).read()
        if 'id="ask"' in x: raise SystemExit('already added')
        open(f,'w').write(put(x))
