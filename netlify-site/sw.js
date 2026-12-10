const CACHE_NAME = 'voxa-cache-v1';
const ASSETS = [
  '/',
  '/index.html',
  '/manifest.json'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.map(key => {
        if (key !== CACHE_NAME) return caches.delete(key);
      })
    ))
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);
  // Do not intercept or cache Vapi or Daily audio WebRTC / API traffic
  if (url.hostname.includes('vapi.ai') || url.hostname.includes('daily.co') || url.protocol === 'wss:') {
    return;
  }
  event.respondWith(
    caches.match(event.request).then(cached => {
      return cached || fetch(event.request).then(response => {
        return caches.open(CACHE_NAME).then(cache => {
          if (event.request.method === 'GET' && url.protocol === 'http:') {
            cache.put(event.request, response.clone());
          }
          return response;
        });
      }).catch(() => caches.match('/index.html'));
    })
  );
});
