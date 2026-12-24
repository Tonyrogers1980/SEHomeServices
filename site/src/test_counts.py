import re
s=open('/home/claude/site/test.py').read();exec(s[:s.index("ok=lambda")])
nd=[False]
_r=route
def route(rt):
    u=rt.request.url
    if 'web-book' in u and rt.request.method=='POST':
        b=json.loads(rt.request.post_data);H={'access-control-allow-origin':'*'};j=lambda o:rt.fulfill(json=o,headers=H)
        if b['action']=='options':
            if b['postcode'].startswith('SW1'):return j({'ok':False,'error':'area'})
            if 'answers' in b and b['answers'].get('svc') is None:
                p={'4':20,'8':25,'12':30,'one':40}
                return j({'ok':True,'edge':False,'manual':'none_near' if nd[0] else None,'limit':250,'tomorrow':None,'days':[] if nd[0] else ['2026-12-30','2027-01-05'],'prices':p,'first':p,'gutter':None,'minutes':60})
        if b['action']=='request':return j({'ok':True})
    if 'google-reviews' in u:return rt.fulfill(json={'ok':False},headers={'access-control-allow-origin':'*'})
    return _r(rt)
bad=0
def ok(n,c):
    global bad
    print('PASS' if c else 'FAIL',n);bad+=not c
N=lambda:[(x['k'],s['c'] if x['k']=='src' else x['s'],x['d']) for s in sent for x in s.get('n',[])]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def new(w=390,h=844,store=None,u='/?from=nextdoor'):
        sent.clear();c=br.new_context(viewport={'width':w,'height':h});c.route('**/*',route)
        if store:c.add_init_script("if(!localStorage.getItem('se-cookies'))localStorage.setItem('se-cookies',JSON.stringify(Object.assign({t:Date.now()},%s)))"%json.dumps(store))
        g=c.new_page();g.set_default_timeout(6000);g.er=[];g.on('pageerror',lambda x:g.er.append(str(x)));g.goto('https://www.sehomeservices.co.uk'+u);g.wait_for_timeout(500);g.evaluate("document.addEventListener('click',e=>{if(e.target.closest('a[href*=\"wa.me\"]'))e.preventDefault()})");g.mouse.move(5,5);g.mouse.move(9,60);g.wait_for_timeout(700);return g
    def P(g,k,v):g.click(f'#bk [data-k={k}][data-v="{v}"]');g.wait_for_timeout(350)
    def nx(g):g.click('#bk [data-go]');g.wait_for_timeout(350)
    def win(g,pc='se91nr'):
        g.click('.gal [data-b=window]');g.wait_for_timeout(500);g.fill('#pc',pc);g.click('#pf .go');g.wait_for_timeout(450)
    def toprice(g):
        P(g,'home','semi');P(g,'beds',3);P(g,'floors',2);P(g,'side','both')
        if 'data-go' in g.inner_html('#in'):nx(g)
        for k in('access','trad','last'):
            q=g.locator(f'#bk [data-k={k}][aria-pressed=false]')
            if q.count():q.first.click();g.wait_for_timeout(350)
        g.wait_for_timeout(1000)
    # 1 before any answer: counted, no visit record, nothing identifying
    for w,h in((390,844),(1280,860)):
        g=new(w,h);ok('counts before an answer',('src','N','visit') in N() and all(set(s)=={'n','c','test'} for s in sent));g.screenshot(path=f'/home/claude/t/bar_{w}.png')
        ok('no cookies or storage',g.evaluate('localStorage.length')==0)
        g.click('text=No thanks');g.wait_for_timeout(200)
        win(g);toprice(g);T1=N();print(g.inner_text('#in h2'),[x for x in T1 if x[0]!='src'])
        r={d for k,s,d in T1 if k=='step'};ps={d for k,s,d in T1 if k=='pass'};ok('lost only on price',r-ps=={'wprice'})
        ok('still no visit record',all(set(s)=={'n','c','test'} for s in sent))
        g.click('#shut');g.wait_for_timeout(500);ok('asks once','what stopped you' in g.inner_text('#in'));g.screenshot(path=f'/home/claude/t/why_{w}.png')
        print(g.locator('#in .hwb button').all_inner_texts());g.click('#stay');g.wait_for_timeout(300);ok('back to price',g.locator('#in').inner_text()!='' and 'stopped' not in g.inner_text('#in'))
        g.click('#shut');g.wait_for_timeout(500);ok('second cross closes',not g.evaluate("document.querySelector('#bk').open"));ok('no errors '+str(g.er[:1]),not g.er)
        ok('no overflow',g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    # 2 answers a reason, then WhatsApp with price
    g=new(store={'a':'no','c':1});win(g);toprice(g);nx(g) if g.locator('#bk [data-go]').count() else None;g.wait_for_timeout(300);print(g.inner_text('#in h2'));g.keyboard.press('Escape');g.wait_for_timeout(400);print(g.locator('#in .hwb button').all_inner_texts());g.click('[data-why=price]');g.wait_for_timeout(300);ok('reason counted',('why','window','wday:price') in N());g.screenshot(path='/home/claude/t/why2.png')
    from urllib.parse import unquote
    g.click('#in a.wa');g.wait_for_timeout(300);print(unquote(g.locator('#in a.wa').get_attribute('href')));ok('question counted',('why','window','wday:question') in N() and ('src','N','whatsapp') in N())
    g.click('#shut');g.wait_for_timeout(500);ok('closes',not g.evaluate("document.querySelector('#bk').open"))
    g.click('.gal [data-b=window]');g.wait_for_timeout(500);ok('reopens on booking, not the question','stopped' not in g.inner_text('#in') and 'Thanks' not in g.inner_text('#in'))
    # 3 no day, refused area, form errors
    nd[0]=True;g=new(store={'a':'no','c':1});win(g,'sw1a1aa');ok('area counted',('area','window','SW1A') in N() and ('snag','window','area') in N());g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);toprice(g);nx(g);g.wait_for_timeout(700);ok('no day counted',('snag','window','noday') in N());nd[0]=False
    while not g.locator('#yf').count():nx(g) if g.locator('#bk [data-go]').count() else g.click('#in .go')
    g.wait_for_selector('#pick');g.click('#yf .go');g.select_option('#pick','0');g.fill('#f-name','A B');g.fill('#f-mob','123');g.click('#yf .go');g.wait_for_timeout(700);ok('form errors counted',{('snag','window','address'),('snag','window','mobile')}<=set(N()))
    g.fill('#f-mob','07700900123');g.fill('#f-email','a@b.co');g.click('#yf .go');g.wait_for_timeout(400);g.click('#pay');g.wait_for_timeout(1500);t=N();ok('paid through and booked',('pass','window','card') in t and any(k=='done' and d=='booked' for k,s,d in t) and all(s['c']=='N' for s in sent if 'n' in s));ok('visit counted once',t.count(('src','N','visit'))==1 and not any(k=='src' and d=='visit' and s!='N' for k,s,d in t));print([x for x in t if x[0] in('done','snag')])
    ok('not asked after booking',(g.click('#shut'),g.wait_for_timeout(400),not g.evaluate("document.querySelector('#bk').open"))[2]);ok('no errors '+str(g.er[:1]),not g.er)
    # 4 came back from card without saving
    g=new(store={'a':'no','c':1},u='/?b=11111111-1111-4111-8111-111111111111&cancelled=1');ok('card back counted',N()==[('snag','','cardback')]);g.click('#shut');g.wait_for_timeout(400);print(g.locator('#in .hwb button').all_inner_texts())
    # 5 opt out, old no, yes
    g=new();g.click('text=Don’t count me');sent.clear();win(g);toprice(g);g.click('#shut');g.wait_for_timeout(500);ok('opt out: nothing sent, not asked',not sent and not g.evaluate("document.querySelector('#bk').open"));g.locator('footer [data-cookies]').click();g.wait_for_timeout(200);ok('says off','not counting' in g.inner_text('#ckbar'));g.click('text=No thanks');ok('no keeps it off',g.evaluate('window.seCounting')==False);g.locator('footer [data-cookies]').click();g.click('text=Count them again');ok('back on',g.evaluate('window.seCounting')==True and g.evaluate('window.seConsent')==False)
    g=new(store={'a':'no'});ok('old no still means nothing',not sent)
    g=new(store={'a':'yes'});ok('yes: visit and counts, separate',any('v' in s for s in sent) and any('n' in s for s in sent) and not any('v' in s and 'n' in s for s in sent))
    g=new(u='/?k=abc');ok('test marked',all(s['test'] for s in sent) and N())
    # 6 request flow (repairs)
    g=new(store={'a':'no','c':1});g.click('.gal [data-b=other]') if g.locator('.gal [data-b=other]').count() else g.evaluate("window.seBook('other',{},true);document.querySelector('#bk').showModal()");g.wait_for_timeout(400);g.fill('#pc','se91nr');g.click('#pf .go');g.wait_for_timeout(400);g.fill('#msg','Clean my signs');nx(g);g.wait_for_selector('#pick');g.select_option('#pick','0');g.fill('#f-name','A B');g.fill('#f-mob','07700900123');g.fill('#f-email','a@b.co');g.click('#yf .go');g.wait_for_timeout(800);t=N();r={d for k,s,d in t if k=='step'};ps={d for k,s,d in t if k=='pass'};ok('request: nobody lost',r==ps and ('done','other','request') in t)
print('BAD',bad)
