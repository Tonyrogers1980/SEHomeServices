import re,html,sys,os
def page(date='23 December 2026',img='/book-online/logo.png',home='/',head='<script src="/consent.js?v=1"></script><script src="/track.js?v=4"></script><script>window.seStatic=1</script>'):
    inl=lambda t:re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2">\1</a>',re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(t,quote=False)))
    out=[]
    for bl in re.split(r'\n\n',open('/home/claude/site/privacy.md').read().strip()):
        ls=bl.split('\n')
        if ls[0].startswith('## '): out.append(f'<h2>{inl(ls[0][3:])}</h2>');ls=ls[1:]
        if not ls: continue
        if ls[0].startswith('- '): out.append('<ul>'+''.join(f'<li>{inl(l[2:])}</li>' for l in ls)+'</ul>')
        elif ls[0].startswith('|'):
            c=[[x.strip() for x in l.strip('|').split('|')] for l in ls]
            out.append('<table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in c[0])+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{inl(a)}</th><td>{inl(b)}</td></tr>' for a,b in c[1:])+'</tbody></table>')
        else: out.append('<p>'+inl(' '.join(ls))+'</p>')
    body='\n'.join(out).replace('{{DATE}}',date).replace('{{COOKIE}}','<button type="button" class="cc" data-cookies>Cookie choice</button>')
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>Privacy notice | SE Home Services</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="What SE Home Services does with your information, who we share it with, how long we keep it and your rights.">
<link rel="canonical" href="https://www.sehomeservices.co.uk/privacy"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2"><meta name="theme-color" content="#1b294b">{head}
<style>*{{box-sizing:border-box}}body{{margin:0;font:400 17px/1.6 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;color:#0f172a;background:#fff}}.w{{width:min(760px,100% - 32px);margin:0 auto}}header{{border-bottom:1px solid #dbe3ee}}header .w{{display:flex;justify-content:space-between;align-items:center;height:76px}}header img{{height:56px;width:auto;display:block}}header a{{color:inherit;text-decoration:none;font-weight:600;font-size:15px}}h1{{font-size:clamp(34px,6vw,48px);letter-spacing:-.03em;line-height:1.08;margin:44px 0 14px}}h2{{font-size:25px;letter-spacing:-.02em;line-height:1.2;margin:42px 0 10px}}p{{margin:0 0 14px}}ul{{margin:0 0 14px;padding-left:22px}}li{{margin:6px 0}}a{{color:#1b294b;text-underline-offset:3px}}table{{width:100%;border-collapse:collapse;margin:6px 0 18px}}th,td{{text-align:left;vertical-align:top;padding:11px 14px 11px 0;border-bottom:1px solid #dbe3ee;width:50%}}thead th{{color:#566480;font-size:15px;font-weight:500}}tbody th{{font-weight:600}}.cc{{font:inherit;font-weight:600;min-height:44px;padding:8px 18px;border:2px solid #1b294b;border-radius:8px;background:#fff;color:#1b294b;cursor:pointer}}footer{{background:#121d38;color:#c5d0e3;margin-top:60px;padding:28px 0 36px;font-size:15px}}footer a{{color:#fff;display:inline-block;padding:8px 18px 8px 0}}@media(max-width:560px){{table,tbody,tr,th,td{{display:block;width:auto}}thead{{display:none}}tbody tr{{border-bottom:1px solid #dbe3ee;padding:11px 0}}tbody th,tbody td{{border:0;padding:0}}tbody td{{color:#445270}}}}</style></head><body>
<header><div class="w"><a href="{home}"><img src="{img}" alt="SE Home Services home" width="52" height="56"></a><a href="tel:+442080583552">020 8058 3552</a></div></header>
<main class="w"><h1>Privacy notice</h1>
{body}</main>
<footer><div class="w"><a href="{home}">Home</a>{'<a href="/contact">Contact</a>' if home=='/' else ''}<div>SE Home Services, Eltham, London SE9</div></div></footer></body></html>'''
if __name__=='__main__':
    d='/home/claude/sehomeservices/site/privacy';os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(page(*sys.argv[1:2]))
