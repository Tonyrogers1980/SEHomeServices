const CACHE = 'clearround-v126';
const PRECACHE = ['/SEHomeServices/', '/SEHomeServices/index.html', '/SEHomeServices/badge.png', '/SEHomeServices/icon-192.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(PRECACHE)));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys =>
    Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))
  ));
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  // Always go network-first for HTML so app always updates.
  // cache:'no-store' is essential here — without it, fetch() still honours the
  // browser's ordinary HTTP cache (GitHub Pages sends ~10min max-age), so
  // "network-first" was silently serving a stale disk-cached response instead
  // of actually hitting the network. no-store forces a real round-trip every time.
  // v1.0.283: every HTML page (tip.html and any future public page), not only index.html, goes network-first.
  // Before this, tip.html fell into the cache-first branch below, so anyone who had opened ClearRound in the
  // same browser kept seeing the first copy of the tip page they ever loaded.
  const isPage = e.request.mode === 'navigate' || /\.html(\?|$)/.test(new URL(e.request.url).pathname + '?');
  if (isPage || e.request.url.includes('index.html') || e.request.url.endsWith('/SEHomeServices/') || e.request.url.endsWith('/SEHomeServices')) {
    e.respondWith(
      fetch(e.request, { cache: 'no-store' }).then(r => {
        const clone = r.clone();
        caches.open(CACHE).then(c => c.put(e.request, clone));
        return r;
      }).catch(() => caches.match(e.request))
    );
    return;
  }
  // Network-first for Supabase/n8n API calls — never cache
  if (e.request.url.includes('supabase.co') || e.request.url.includes('n8n.cloud') || e.request.url.includes('open-meteo.com')) {
    return;
  }
  // Cache-first for static assets (logo, manifest)
  e.respondWith(
    caches.match(e.request).then(cached => cached || fetch(e.request))
  );
});

self.addEventListener('push', e => {
  let data = { title: 'ClearRound', body: '', url: '/SEHomeServices/', kind: '' };
  try { data = { ...data, ...e.data.json() }; } catch (err) { /* fall back to defaults */ }

  // Per-type presentation. `kind` is sent by the poller (escalation | new_lead | stale_response).
  const KINDS = {
    escalation:     { prefix: '🔴', vibrate: [200, 100, 200, 100, 200], requireInteraction: true },
    new_lead:       { prefix: '🟡', vibrate: [200, 100, 200] },
    stale_response: { prefix: '⏰', vibrate: [300, 150, 300] }
  };
  const style = KINDS[data.kind] || { prefix: '', vibrate: [200, 100, 200] };
  const title = style.prefix ? style.prefix + ' ' + data.title : data.title;

  // renotify:true is ONLY legal alongside a non-empty tag — setting it without one
  // makes showNotification() throw and nothing appears at all. Derive tag defensively.
  const tag = data.tag || data.conversation_id || '';
  const opts = {
    body: data.body,
    icon: '/SEHomeServices/icon-192.png',
    badge: '/SEHomeServices/badge.png',
    vibrate: style.vibrate,
    timestamp: Date.now(),
    requireInteraction: !!style.requireInteraction,
    data: { url: data.url || '/SEHomeServices/', kind: data.kind || '' },
    actions: [
      { action: 'open', title: 'Open' },
      { action: 'dismiss', title: 'Dismiss' }
    ]
  };
  if (tag) { opts.tag = tag; opts.renotify = true; }

  e.waitUntil(
    self.registration.showNotification(title, opts).catch(() => {
      // Never let a presentation option swallow the alert entirely — retry bare-bones.
      return self.registration.showNotification(title, {
        body: data.body,
        icon: '/SEHomeServices/icon-192.png',
        data: { url: data.url || '/SEHomeServices/' }
      });
    })
  );
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  if (e.action === 'dismiss') return;
  const targetUrl = e.notification.data && e.notification.data.url ? e.notification.data.url : '/SEHomeServices/';
  const convMatch = targetUrl.match(/#conv=([a-zA-Z0-9-]+)/);
  const conversationId = convMatch ? convMatch[1] : null;

  e.waitUntil(
    self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(clientList => {
      for (const client of clientList) {
        if (client.url.includes('/SEHomeServices/') && 'focus' in client) {
          // App is already open — focusing alone previously left it wherever the
          // user last had it, ignoring the notification's target entirely. Tell
          // the page (already loaded, so it won't re-read location.hash) which
          // conversation to jump to, then focus it.
          if (conversationId && 'postMessage' in client) {
            client.postMessage({ type: 'OPEN_CONVERSATION', conversationId });
          }
          return client.focus();
        }
      }
      // No open window — a fresh load will read the #conv= hash itself once
      // logged in (see consumeDeepLinkConvId in index.html).
      return self.clients.openWindow(targetUrl);
    })
  );
});

