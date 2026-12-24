// SE Home Services visit tracking (v7, 24 Dec 2026). Tells ClearRound which source each enquiry came from.
// Nothing is stored on the visitor's device: no cookies, no local storage. A visit lasts as long as the page is open.
// Visits and steps are only sent when window.seConsent is true (they said yes to cookies). Without a yes, nothing is sent until the
// person books or sends a form, and then only where they came from. WhatsApp messages carry it in the reference. A visit
// is handed to the next page in the link (#v=...) when a full page load happens.
// Separately, seCount adds 1 to anonymous daily totals (which screens get used, how people arrived). Those carry no visit id, reference or
// device (only the source letter), are never joined to a visit, and stop when somebody presses "Don't count me" (window.seCounting, set in consent.js).
(function () {
  if (window.seTrack) return;
  var URL_ = 'https://uetdrzzgydintdscvckn.supabase.co/functions/v1/web-track', WA = '447587997284';
  var q = new URLSearchParams(location.search), A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  var get = function (k) { return (q.get(k) || '').trim().slice(0, 80); };
  var rnd = function (n) { var a = new Uint8Array(n), s = ''; crypto.getRandomValues(a); for (var i = 0; i < n; i++) s += A[a[i] % 32]; return s; };
  var uuid = function () { if (crypto.randomUUID) return crypto.randomUUID(); var a = crypto.getRandomValues(new Uint8Array(16)); a[6] = a[6] & 15 | 64; a[8] = a[8] & 63 | 128; var h = Array.from(a, function (x) { return (x + 256).toString(16).slice(1); }).join(''); return [h.slice(0, 8), h.slice(8, 12), h.slice(12, 16), h.slice(16, 20), h.slice(20)].join('-'); };
  var host = ''; try { host = new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, ''); } catch (e) { }
  // One letter per source. The same letters are in the ClearRound table enquiry_sources.
  function source() {
    var f = (get('from') || get('utm_source')).toLowerCase(), m = get('utm_medium').toLowerCase(), c = get('utm_campaign').toLowerCase();
    if (q.get('gclid') || q.get('gbraid') || q.get('wbraid')) return ['A'];
    if (f) {
      if (/gbp|gmb|google.?(business|profile|my)/.test(f) || /google/.test(f) && /gbp|gmb|profile|business/.test(m + c)) return ['P'];
      if (/google/.test(f)) return [/cpc|ppc|paid/.test(m) ? 'A' : 'G'];
      var t = [[/nextdoor/, 'N'], [/facebook|^fb$/, 'F'], [/instagram|^ig$/, 'I'], [/leaflet|flyer/, 'L'], [/^van$/, 'V'], [/friend|recommend|referral/, 'R'], [/christmas|^text$|sms/, 'M'], [/email|newsletter|invoice/, 'E'], [/bing|yahoo|duckduckgo|ecosia/, 'B'], [/chatgpt|openai|perplexity|claude|gemini|copilot/, 'C']];
      for (var i = 0; i < t.length; i++) if (t[i][0].test(f)) return [t[i][1]];
      return ['X', f];
    }
    if (q.get('fbclid')) return [/instagram/.test(host) ? 'I' : 'F'];
    if (q.get('msclkid')) return ['B', 'Bing ad'];
    if (!host || /(^|\.)sehomeservices\.co\.uk$|stripe\.com$/.test(host)) return ['D'];
    if (/chatgpt\.com|openai\.com|perplexity\.ai|claude\.ai|gemini\.google|copilot\.microsoft/.test(host)) return ['C', host];
    if (/^mail\.|outlook\./.test(host)) return ['E'];
    if (/(^|\.)google\./.test(host)) return ['G'];
    if (/(^|\.)(bing|duckduckgo|yahoo|ecosia|brave|qwant|startpage)\./.test(host)) return ['B', host];
    if (/nextdoor\./.test(host)) return ['N'];
    if (/facebook\.|^fb\./.test(host)) return ['F'];
    if (/instagram\./.test(host)) return ['I'];
    return ['W', host];
  }
  var src = source(), on = location.hash.match(/^#v=([0-9a-f-]{36})\.([A-Z][A-HJ-NP-Z2-9]{4})$/), back = q.get('b'); // ?b= means they are back from the card page: same visit, already counted
  var V = on ? { v: on[1], ref: on[2], source: on[2][0] } : { v: uuid(), ref: src[0] + rnd(4), source: src[0] };
  if (on) history.replaceState(history.state, '', location.pathname + location.search);
  var tags = {}; ['from', 'utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { if (get(k)) tags[k] = get(k); });
  if (q.get('gclid') || q.get('gbraid') || q.get('wbraid')) tags.click = 'google ad';
  var base = { v: V.v, ref: V.ref, source: V.source, detail: on ? null : src[1], landing: location.pathname, referrer: host, tags: tags, device: innerWidth < 760 ? 'phone' : 'computer', test: !!q.get('k') };
  var list = [], timer = 0, seen = {}, person = false, told = false, yes = function () { return window.seConsent === true || base.test; };
  function post(b) { try { fetch(URL_, { method: 'POST', keepalive: true, headers: { 'content-type': 'text/plain' }, body: JSON.stringify(b) }).catch(function () { }); } catch (e) { } }
  function flush() { clearTimeout(timer); timer = 0; tflush(); if (!person) return; if (!yes()) { list = []; seen = {}; return; } if (!list.length || back) { list = []; return; } var b = Object.assign({}, base, { events: list.splice(0, 30) }); post(b); if (list.length) flush(); }
  // Read by the form and the booking page at the moment they send: that is when the source is passed on
  Object.defineProperty(window, 'seVisit', { get: function () { if (back) return null; if (!told) { told = true; post(Object.assign({}, base, { events: [] })); } return V.v; } });
  window.seSource = V.source;
  var tot = [], cs = {}, SRCK = { page: 'visit', open: 'open', price: 'price', whatsapp: 'whatsapp', phone: 'phone', email: 'email', form_sent: 'form' };
  function tflush() { if (!person || !tot.length) return; var n = tot.splice(0, 40); if (window.seCounting) post({ n: n, c: window.seFrom || V.source, test: base.test }); }
  window.seCount = function (k, s, d, now) { var id = k + '|' + s + '|' + d; if (!window.seCounting || cs[id]) return; cs[id] = 1; tot.push({ k: k, s: s || '', d: d }); if (now) { person = true; tflush(); } else if (person) setTimeout(tflush, 600); };
  window.seTrack = function (k, d, now) { if (SRCK[k] && !back && !(k === 'page' && on)) window.seCount('src', '', SRCK[k], now); var p = location.pathname, id = k + p + (d || ''); if (seen[id] || !yes()) return; seen[id] = 1; list.push({ k: k, p: p, d: d ? String(d).slice(0, 40) : null }); if (now) { person = true; flush(); } else if (!timer) timer = setTimeout(flush, 600); };
  window.seSaid = function (code, booking) { post(booking ? { booking: booking, said: code } : Object.assign({}, base, { said: code, events: [] })); };
  // The WhatsApp message starts with what they were looking at, and ends with a short reference that ties it to this visit
  function hello() { var p = location.pathname, a = window.seAbout || (/gutter/.test(p) ? 'gutter cleaning' : /pressure/.test(p) ? 'pressure washing' : /commercial/.test(p) ? 'commercial window cleaning' : /^\/window/.test(p) ? 'window cleaning' : ''); return a ? 'Hi, I’d like to ask about ' + a + '.' : 'Hi, I have a question.'; }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null; if (!a) return;
    var h = a.getAttribute('href') || '';
    if (/^tel:/i.test(h)) return window.seTrack('phone', null, 1);
    if (/^mailto:/i.test(h)) return window.seTrack('email', null, 1);
    if (h.indexOf(WA) > -1) { if (!back) a.setAttribute('href', 'https://wa.me/' + WA + '?text=' + encodeURIComponent((a.getAttribute('data-wa') || hello()) + ' Ref: ' + V.ref)); return window.seTrack('whatsapp', null, 1); }
    if ((window.seStatic || /^\/(privacy|book-online)/.test(h)) && !back && /^\/(?!\/)/.test(h) && h.indexOf('#') < 0) a.setAttribute('href', h + '#v=' + V.v + '.' + V.ref);
  }, true);
  ['pointermove', 'pointerdown', 'touchstart', 'wheel', 'keydown'].forEach(function (n) { addEventListener(n, function () { if (!person) { person = true; flush(); } }, { capture: true, passive: true, once: true }); });
  addEventListener('pagehide', flush); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') flush(); });
  ['pushState', 'replaceState'].forEach(function (n) { var o = history[n]; history[n] = function () { var r = o.apply(this, arguments); window.seTrack('page'); return r; }; });
  addEventListener('popstate', function () { window.seTrack('page'); });
  window.seTrack('page');
})();
