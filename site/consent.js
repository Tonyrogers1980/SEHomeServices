// SE Home Services cookie choice (v2, 24 Dec 2026). Google Analytics and step-by-step visit records wait for a yes.
// Anonymous totals run unless somebody presses "Don't count me".
// The answer is remembered on this device for 6 months. Anything with data-cookies opens the question again.
(function () {
  if (window.seCookies) return;
  var KEY = 'se-cookies', GA = 'G-2D315D39SJ', bar = null, back = null;
  // n:1 means "don't count me". A "No thanks" from before 24 Dec 2026 (no c) was given when no meant nothing at all, so it still does.
  function rec() { try { var v = JSON.parse(localStorage.getItem(KEY)); return v && Date.now() - v.t < 183 * 864e5 ? v : null; } catch (e) { return null; } }
  function counts(v) { return !(v && (v.n || !v.c && v.a !== 'yes')); }
  function clearGA() { document.cookie.split(';').forEach(function (c) { var n = c.split('=')[0].trim(); if (/^_ga(_|$)/.test(n)) ['', location.hostname, '.' + location.hostname.replace(/^www\./, '')].forEach(function (d) { document.cookie = n + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : ''); }); }); }
  function apply(yes) {
    window.seConsent = yes; window['ga-disable-' + GA] = !yes;
    if (!yes) return clearGA();
    if (window.loadAnalytics) window.loadAnalytics();
    if (window.seTrack) window.seTrack('page');
    window.dispatchEvent(new Event('seconsent'));
  }
  function size() { document.documentElement.style.setProperty('--ck', bar ? bar.offsetHeight + 'px' : '0px'); }
  function close() { if (!bar) return; bar.remove(); bar = null; size(); if (back && back.focus) back.focus(); back = null; }
  function choose(yes, off) { var o = off === undefined ? !window.seCounting : off; if (yes) o = false; try { localStorage.setItem(KEY, JSON.stringify({ a: yes ? 'yes' : 'no', t: Date.now(), c: 1, n: o ? 1 : 0 })); } catch (e) { } window.seCounting = !o; apply(yes); close(); }
  function show(from) {
    if (bar) return; back = from || null;
    bar = document.createElement('section'); bar.id = 'ckbar'; bar.setAttribute('aria-label', 'Cookie choice');
    bar.innerHTML = '<div><p><b>Can we use Google Analytics cookies?</b> They help us improve our site. ' + (window.seCounting ? 'We also count page and booking steps without knowing who you are. <button type="button" class="ckl" data-ck="off">Don’t count me</button>' : 'We’re not counting your visits. <button type="button" class="ckl" data-ck="on">Count them again</button>') + ' <a href="' + (window.sePrivacy || '/privacy') + '">Privacy notice</a></p><p class="ckb"><button type="button" data-ck="1">Yes, that’s fine</button><button type="button" data-ck="">No thanks</button></p></div>';
    document.body.appendChild(bar); size();
    bar.addEventListener('click', function (e) { var b = e.target.closest('[data-ck]'); if (!b) return; var k = b.dataset.ck; if (k === 'off') choose(false, true); else if (k === 'on') choose(window.seConsent === true, false); else choose(!!k); });
    if (from) bar.querySelector('.ckb button').focus();
  }
  window.seCookies = show;
  var v = rec(), a = v && v.a; window.seCounting = counts(v); window.seConsent = a === 'yes'; window['ga-disable-' + GA] = a !== 'yes';
  var css = document.createElement('style');
  css.textContent = '#ckbar{position:fixed;inset:auto 0 0;z-index:60;background:#fff;color:#0f172a;border-top:1px solid #c6d1e0;box-shadow:0 -8px 30px #0f172a1f;font:400 15px/1.45 inherit;font-family:inherit}#ckbar>div{width:min(1160px,100% - 32px);margin:0 auto;padding:14px 0 calc(14px + env(safe-area-inset-bottom));display:flex;align-items:center;gap:12px 28px}#ckbar p{margin:0;font-size:15px;line-height:1.45}#ckbar a{color:inherit;text-decoration:underline;text-underline-offset:3px}#ckbar .ckb{display:flex;gap:8px;flex:none}#ckbar .ckl{font:inherit;background:none;border:0;padding:5px 0;color:inherit;text-decoration:underline;text-underline-offset:3px;cursor:pointer}#ckbar .ckb button{font:inherit;font-weight:600;min-height:44px;padding:8px 20px;border-radius:8px;border:2px solid #1b294b;background:#fff;color:#1b294b;cursor:pointer;white-space:nowrap}#ckbar .ckb button:hover{background:#eef3f9}#ckbar :focus-visible{outline:3px solid #22c55e;outline-offset:2px}@media(max-width:759px){#ckbar>div{flex-direction:column;align-items:stretch;gap:9px;padding:10px 0 calc(10px + env(safe-area-inset-bottom))}#ckbar .ckb button{flex:1;padding-inline:10px}}body{padding-bottom:var(--ck,0px)}[data-testid=link-floating-whatsapp]{bottom:calc(var(--ck,0px) + 1.5rem)!important}.stick{bottom:var(--ck,0px)!important}';
  document.head.appendChild(css);
  document.addEventListener('click', function (e) { var b = e.target && e.target.closest ? e.target.closest('[data-cookies]') : null; if (b) { e.preventDefault(); show(b); } });
  addEventListener('resize', size);
  function start() { if (a !== 'yes') clearGA(); if (!a) show(); }
  if (document.readyState === 'complete') start(); else addEventListener('load', start);
})();
