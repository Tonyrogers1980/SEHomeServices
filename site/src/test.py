import json,re,sys
from playwright.sync_api import sync_playwright
R='/home/claude/sehomeservices/site'
T0=json.loads(re.search(r'window\.seT=(\{.*?\});window',open(R+'/book-online/index.html').read()).group(1))
T={**T0,'on':['window','gutter','pressure']};sent=[];books=[];closed=[False]
def route(rt):
    u=rt.request.url;m=re.match(r'https://www\.sehomeservices\.co\.uk(/[^?#]*)',u)
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if m:
        p=m.group(1)
        if p=='/':p='/home/index.html'
        if p.strip('/') in('book-online','privacy'):p='/'+p.strip('/')+'/index.html'
        try:return rt.fulfill(path=R+p)
        except Exception:return rt.fulfill(status=200,content_type='text/html',body='<script src="/consent.js"></script><script src="/track.js"></script>other page')
    if rt.request.method=='OPTIONS':return rt.fulfill(status=204,headers=H)
    if 'web-track' in u:
        sent.append(json.loads(rt.request.post_data));return rt.fulfill(status=204,headers=H)
    if 'web-book' in u:
        b=json.loads(rt.request.post_data);books.append(b);a=b['action'];j=lambda o:rt.fulfill(json=o,headers=H)
        if closed[0]:return j({'ok':False,'error':'closed'})
        if a=='prices':return j({'ok':True,'table':T,'test':bool(b['k'])})
        if a=='options':
            if 'answers' not in b:return j({'ok':True,'edge':False,'table':T,'near':'2026-12-30','postcode':b['postcode'],'test':bool(b['k'])})
            return j({'ok':True,'edge':False,'manual':'gutter','limit':250,'tomorrow':None,'days':[],'prices':{'one':120},'first':{'one':120},'gutter':None,'minutes':60})
        if a=='addresses':return j({'ok':True,'list':[{'a':'1 Example Road','u':'1'}]})
        if a=='start':return j({'ok':True,'token':'11111111-1111-4111-8111-111111111111','state':'awaiting_card','url':'https://www.sehomeservices.co.uk/book-online?b=11111111-1111-4111-8111-111111111111'})
        if a=='status':return j({'ok':True,'state':'needs_tony','card':True,'first_name':'Sam','day':None,'freq':'one','price':120,'first_price':120,'address':'1 Example Road','svc':'gutter','power':'out','prefs':'Saturday','ask':True})
        return j({'ok':True})
    return rt.abort()
ok=lambda n,c:print('PASS' if c else 'FAIL',n)
with sync_playwright() as p:
    br=p.chromium.launch()
    for w,h,t in((1360,860,'d'),(390,844,'m')):
        c=br.new_context(viewport={'width':w,'height':h});c.route('**/*',route);c.add_init_script("localStorage.setItem('se-cookies',JSON.stringify({a:'yes',t:Date.now()}))");g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
        def go(u,**k): sent.clear();books.clear();g.goto('https://www.sehomeservices.co.uk'+u,**k);g.wait_for_timeout(1000);ok('quiet until they move',not [s for s in sent if s.get('landing')!='/book-online' or len(s['events'])==1 and s['events'][0]['k']=='page']);g.mouse.move(5,5);g.mouse.move(9,9);g.wait_for_timeout(250)
        go('/book-online?from=nextdoor');v=sent[0];ok(t+' nextdoor source',v['source']=='N' and v['ref'][0]=='N');ok(t+' page event',v['events'][0]['k']=='page')
        g.screenshot(path=f'/tmp/live_{t}.png',full_page=True)
        g.click('.gal [data-b=gutter]');g.wait_for_timeout(600);g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);g.screenshot(path=f'/tmp/live_{t}_c.png')
        P=lambda k,x:(g.click(f'#bk [data-k={k}][data-v="{x}"]'),g.wait_for_timeout(350))
        P('home','semi');P('floors',2);g.click('#bk [data-go]');g.wait_for_timeout(300);g.click('#bk [data-m=over]');g.click('#bk [data-go]');g.wait_for_timeout(300);P('power','out');P('gacc','gate');g.wait_for_timeout(500)
        g.click('#bk [data-go]');g.wait_for_timeout(300);g.click('#bk [data-m=dSaturday]');P('soon','asap');g.wait_for_selector('#yf');g.select_option('#pick','0');g.fill('#f-name','Sam Lee');g.fill('#f-mob','07700900123');g.fill('#f-email','s@e.com');g.click('#yf .go');g.wait_for_timeout(900)
        K=[x['k'] for s in sent for x in s['events']];ok(t+' funnel '+','.join(dict.fromkeys(K)),all(k in K for k in('open','postcode','price','card')))
        ok(t+' same visit',len({s['v'] for s in sent})==1);vid=sent[0]['v'];sent.clear()
        g.click('#pay');g.wait_for_selector('#bk .hw2');g.wait_for_timeout(500);st=[b for b in books if b['action']=='start'][0];ok(t+' booking carries visit',st['visit']==vid)
        ok(t+' return adds no new visit',all(s.get('v')==vid for s in sent));sent.clear();g.locator('.hw2').scroll_into_view_if_needed();g.screenshot(path=f'/tmp/live_{t}_done.png');g.click('[data-how=R]');g.wait_for_timeout(300);ok(t+' said',sent and sent[0].get('booking') and sent[0]['said']=='R');ok(t+' thanks','that helps' in g.inner_text('.hw2'))
        # whatsapp from the panel
        go('/book-online',referer='https://www.google.com/');ok(t+' google',sent[0]['source']=='G')
        g.click('.gal [data-b=window]');g.wait_for_timeout(500);g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);ok(t+' near day','near you on Wednesday 30 December' in g.inner_text('#in') );print(g.inner_text('#in')[:90].replace('\n',' '))
        g.evaluate("document.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&/wa.me|tel:/.test(a.href)){window.lk=a.href;e.preventDefault()}})");g.click('#alt a');g.wait_for_timeout(300);print(' ',g.evaluate('decodeURIComponent(window.lk)'));ok(t+' wa event',any(x['k']=='whatsapp' for s in sent for x in s['events']))
        g.click('#shut');g.wait_for_timeout(500)
        if t=='d':g.click('.ph');g.wait_for_timeout(300);ok('phone tap',any(x['k']=='phone' for s in sent for x in s['events']))
        a=sent[0]['v'];sent.clear();g.locator('#areas a[href="/window-cleaning-se2"]').click();g.wait_for_timeout(900);g.mouse.move(3,3);g.mouse.move(30,30);g.wait_for_timeout(200);ok(t+' next page same visit',sent and sent[0]['v']==a and sent[0]['source']=='G' and '#' not in g.url)
        closed[0]=True;go('/book-online?gclid=x');ok(t+' ads',sent[0]['source']=='A');g.click('.gal [data-b=window]');g.wait_for_timeout(500);g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);ok(t+' closed shows whatsapp','isn’t open' in g.inner_text('#in'));closed[0]=False
        go('/book-online?k=abc');ok(t+' test link marked',sent[0]['test'] is True);ok(t+' no overflow',g.evaluate('document.documentElement.scrollWidth<=innerWidth'));ok(t+' stored nothing',g.evaluate('localStorage.length')==1 and not c.cookies());ok(t+' no errors '+str(e),not e)

    c=br.new_context();c.route('**/*',route);c.add_init_script("localStorage.setItem('se-cookies',JSON.stringify({a:'no',t:Date.now()}))");g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));sent.clear();ext=[];g.on('request',lambda r:ext.append(r.url) if re.search('google(tagmanager|apis.com/maps|.com/maps)|web-config',r.url) else None)
    g.goto('https://www.sehomeservices.co.uk/book-online',referer='https://www.google.com/');g.mouse.move(5,5);g.mouse.move(50,50);g.click('.gal [data-b=repair]');g.wait_for_timeout(1500);g.click('#shut');g.wait_for_timeout(500);g.locator('#grate').scroll_into_view_if_needed();g.wait_for_timeout(1500)
    ok('no yes: nothing sent',not sent);ok('no yes: no Google analytics or map '+str(ext),not ext)
    g.evaluate("document.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&/wa.me/.test(a.href)){window.lk=a.href;e.preventDefault()}})");g.click('.fin a');g.wait_for_timeout(300);ok('no yes: WhatsApp still has the source',re.search('Ref%3A%20G',g.evaluate('window.lk')) and not sent)
    v=g.evaluate('window.seVisit');g.evaluate('window.seVisit');g.wait_for_timeout(300);ok('no yes: source goes once, when they send',len(sent)==1 and sent[0]['v']==v and sent[0]['source']=='G' and sent[0]['events']==[]);ok('no errors',not e)

    # the bar itself
    for w,h,n in((1360,860,'d'),(390,844,'m'),(320,568,'s')):
        c=br.new_context(viewport={'width':w,'height':h});c.route('**/*',route);g=c.new_page();e=[];ga=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('request',lambda r:ga.append(r.url) if 'googletagmanager' in r.url or 'web-config' in r.url else None);sent.clear()
        c.add_cookies([{'name':'_ga','value':'x','domain':'.sehomeservices.co.uk','path':'/'},{'name':'_ga_2D315D39SJ','value':'x','domain':'.sehomeservices.co.uk','path':'/'}])
        g.goto('https://www.sehomeservices.co.uk/book-online',referer='https://www.google.com/');g.wait_for_timeout(600);ok(n+' bar shows',g.is_visible('#ckbar'));ok(n+' old analytics cookies cleared',not c.cookies());g.screenshot(path=f'/tmp/ck_{n}.png')
        b=g.evaluate("[...document.querySelectorAll('.gal button')].map(x=>x.getBoundingClientRect().bottom)");print(n,'bar top',g.evaluate("document.querySelector('#ckbar').getBoundingClientRect().top"),'tiles bottom',max(b))
        g.mouse.move(20,20);g.mouse.move(60,60);g.wait_for_timeout(300);ok(n+' nothing before an answer',not ga and not sent)
        g.click('text=No thanks');g.wait_for_timeout(200);ok(n+' no closes',not g.query_selector('#ckbar'));g.reload();g.wait_for_timeout(500);ok(n+' no remembered',not g.query_selector('#ckbar') and not ga)
        g.locator('footer [data-cookies]').click();g.wait_for_timeout(200);ok(n+' can reopen',g.is_visible('#ckbar'));g.screenshot(path=f'/tmp/ck_{n}_f.png');g.click('text=Yes, that');g.mouse.move(9,9);g.mouse.move(80,80);g.wait_for_timeout(900);ok(n+' yes starts analytics and visits',any('googletag' in x for x in ga) and sent and sent[0]['events'][0]['k']=='page')
        g.locator('#grate').scroll_into_view_if_needed();g.wait_for_timeout(500);ok(n+' panel asked for after yes',any('web-config' in x for x in ga))
        g.goto('https://www.sehomeservices.co.uk/privacy');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/pv_{n}.png',full_page=True);ok(n+' privacy no bar, no overflow',not g.query_selector('#ckbar') and g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        g.evaluate("localStorage.setItem('se-cookies',JSON.stringify({a:'yes',t:Date.now()-190*864e5}))");g.reload();g.wait_for_timeout(500);ok(n+' asks again after 6 months',g.is_visible('#ckbar'));ok(n+' errors '+str(e),not e)

    # windows only: gutters and pressure washing are sent as requests, no card
    T['on']=['window']
    for w,h,n in((1360,860,'d'),(390,844,'m')):
        c=br.new_context(viewport={'width':w,'height':h});c.route('**/*',route);c.add_init_script("localStorage.setItem('se-cookies',JSON.stringify({a:'no',t:Date.now()}))");g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));books.clear();sent.clear()
        g.goto('https://www.sehomeservices.co.uk/',referer='https://www.google.com/');g.wait_for_timeout(2500);ok(n+' tile wording',(n=='m' or 'Price my gutters' in g.inner_text('.gal')) and 'Book my windows' in g.inner_text('.gal') and 'Tap your size to get started' in g.inner_text('#pressure'));g.screenshot(path=f'/tmp/hm_{n}.png')
        P=lambda k,x:(g.click(f'#bk [data-k={k}][data-v="{x}"]'),g.wait_for_timeout(350))
        g.click('.gal [data-b=gutter]');g.wait_for_timeout(600);g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);P('home','semi');P('floors',2);g.click('#bk [data-go]');g.wait_for_timeout(300);g.click('#bk [data-m=over]');g.click('#bk [data-go]');g.wait_for_timeout(300);P('power','out');P('gacc','gate');g.wait_for_timeout(500)
        ok(n+' says no card','no card to add' in g.inner_text('#in'));g.screenshot(path=f'/tmp/rq_{n}.png');g.click('#bk [data-go]');g.wait_for_timeout(300);g.click('#bk [data-m=dSaturday]');P('soon','asap');g.wait_for_selector('#yf');g.select_option('#pick','0');g.fill('#f-name','Sam Lee');g.fill('#f-mob','07700900123');g.fill('#f-email','s@e.com');ok(n+' button says Send',g.inner_text('#yf .go')=='Send');g.click('#yf .go');g.wait_for_timeout(700)
        rq=[b for b in books if b['action']=='request'];ok(n+' sent as request, no card',len(rq)==1 and not [b for b in books if b['action']=='start']);print(' ',rq[0]['message']);ok(n+' source sent with it',rq[0]['visit'] and len(sent)==1 and sent[0]['source']=='G' and sent[0]['v']==rq[0]['visit']);ok(n+' next step','confirm the price and a day' in g.inner_text('#in'));ok(n+' errors '+str(e),not e)
        g.goto('https://www.sehomeservices.co.uk/book-online?k=t');g.wait_for_timeout(1200)
