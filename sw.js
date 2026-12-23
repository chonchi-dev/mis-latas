/* Service Worker offline-first — generado automáticamente por scripts/build_catalog.py */
const CACHE_NAME = 'mis-latas-v202612231143';
const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./css/styles.css",
  "./js/visual-match.js",
  "./js/db.js",
  "./js/sync.js",
  "./js/gemini.js",
  "./js/app.js",
  "./data/catalog.json",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/apple-touch-icon.png",
  "./images/cans/lata-001.jpg",
  "./images/cans/lata-002.jpg",
  "./images/cans/lata-003.jpg",
  "./images/cans/lata-004.jpg",
  "./images/cans/lata-005.jpg",
  "./images/cans/lata-006.jpg",
  "./images/cans/lata-007.jpg",
  "./images/cans/lata-008.jpg",
  "./images/cans/lata-009.jpg",
  "./images/cans/lata-010.jpg",
  "./images/cans/lata-011.jpg",
  "./images/cans/lata-012.jpg",
  "./images/cans/lata-013.jpg",
  "./images/cans/lata-014.jpg",
  "./images/cans/lata-015.jpg",
  "./images/cans/lata-016.jpg",
  "./images/cans/lata-017.jpg",
  "./images/cans/lata-018.jpg",
  "./images/cans/lata-019.jpg",
  "./images/cans/lata-020.jpg",
  "./images/cans/lata-021.jpg",
  "./images/cans/lata-022.jpg",
  "./images/cans/lata-023.jpg",
  "./images/cans/lata-024.jpg",
  "./images/cans/lata-025.jpg",
  "./images/cans/lata-026.jpg",
  "./images/cans/lata-027.jpg",
  "./images/cans/lata-028.jpg",
  "./images/cans/lata-029.jpg",
  "./images/cans/lata-030.jpg",
  "./images/cans/lata-031.jpg",
  "./images/cans/lata-032.jpg",
  "./images/cans/lata-033.jpg",
  "./images/cans/lata-034.jpg",
  "./images/cans/lata-035.jpg",
  "./images/cans/lata-036.jpg",
  "./images/cans/lata-037.jpg",
  "./images/cans/lata-038.jpg",
  "./images/cans/lata-039.jpg",
  "./images/cans/lata-040.jpg",
  "./images/cans/lata-041.jpg",
  "./images/cans/lata-042.jpg",
  "./images/cans/lata-043.jpg",
  "./images/cans/lata-044.jpg",
  "./images/cans/lata-045.jpg",
  "./images/cans/lata-046.jpg",
  "./images/cans/lata-047.jpg",
  "./images/cans/lata-048.jpg",
  "./images/cans/lata-049.jpg",
  "./images/cans/lata-050.jpg",
  "./images/cans/lata-051.jpg",
  "./images/cans/lata-052.jpg",
  "./images/cans/lata-053.jpg",
  "./images/cans/lata-054.jpg",
  "./images/cans/lata-055.jpg",
  "./images/cans/lata-056.jpg",
  "./images/cans/lata-057.jpg",
  "./images/cans/lata-058.jpg",
  "./images/cans/lata-059.jpg",
  "./images/cans/lata-060.jpg",
  "./images/cans/lata-061.jpg",
  "./images/cans/lata-062.jpg",
  "./images/cans/lata-063.jpg",
  "./images/cans/lata-064.jpg",
  "./images/cans/lata-065.jpg",
  "./images/cans/lata-066.jpg",
  "./images/cans/lata-067.jpg",
  "./images/cans/lata-068.jpg",
  "./images/cans/lata-069.jpg",
  "./images/cans/lata-070.jpg",
  "./images/cans/lata-071.jpg",
  "./images/cans/lata-072.jpg",
  "./images/cans/lata-073.jpg",
  "./images/cans/lata-074.jpg",
  "./images/cans/lata-075.jpg",
  "./images/cans/lata-076.jpg",
  "./images/cans/lata-077.jpg",
  "./images/cans/lata-078.jpg",
  "./images/cans/lata-079.jpg",
  "./images/cans/lata-080.jpg",
  "./images/cans/lata-081.jpg",
  "./images/cans/lata-082.jpg",
  "./images/cans/lata-083.jpg",
  "./images/cans/lata-084.jpg",
  "./images/cans/lata-085.jpg",
  "./images/cans/lata-086.jpg",
  "./images/cans/lata-087.jpg",
  "./images/cans/lata-088.jpg",
  "./images/cans/lata-089.jpg",
  "./images/cans/lata-090.jpg",
  "./images/cans/lata-091.jpg",
  "./images/cans/lata-092.jpg",
  "./images/cans/lata-093.jpg",
  "./images/cans/lata-094.jpg",
  "./images/cans/lata-095.jpg",
  "./images/cans/lata-096.jpg",
  "./images/cans/lata-097.jpg",
  "./images/cans/lata-098.jpg",
  "./images/cans/lata-099.jpg",
  "./images/cans/lata-100.jpg",
  "./images/cans/lata-101.jpg",
  "./images/cans/lata-102.jpg",
  "./images/cans/lata-103.jpg",
  "./images/cans/lata-104.jpg",
  "./images/cans/lata-105.jpg",
  "./images/cans/lata-106.jpg",
  "./images/cans/lata-107.jpg",
  "./images/cans/lata-108.jpg",
  "./images/cans/lata-109.jpg",
  "./images/cans/lata-110.jpg",
  "./images/cans/lata-111.jpg",
  "./images/cans/lata-112.jpg",
  "./images/cans/lata-114.jpg",
  "./images/cans/lata-115.jpg",
  "./images/cans/lata-116.jpg",
  "./images/cans/lata-117.jpg",
  "./images/cans/lata-118.jpg",
  "./images/cans/lata-119.jpg",
  "./images/cans/lata-120.jpg",
  "./images/cans/lata-121.jpg",
  "./images/cans/lata-122.jpg",
  "./images/cans/lata-123.jpg",
  "./images/cans/lata-124.jpg",
  "./images/cans/lata-125.jpg",
  "./images/cans/lata-126.jpg",
  "./images/cans/lata-127.jpg",
  "./images/cans/lata-128.jpg",
  "./images/cans/lata-129.jpg"
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    const batchSize = 20;
    for (let i = 0; i < PRECACHE_URLS.length; i += batchSize) {
      const slice = PRECACHE_URLS.slice(i, i + batchSize);
      await Promise.allSettled(slice.map((u) => cache.add(u)));
    }
    self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE_NAME && k.startsWith('mis-latas-')).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Nunca interceptar APIs externas (GitHub Sync, Gemini API, CDNs)
  if (url.origin !== self.location.origin) return;

  // Para catalog.json e index.html: network-first rápido con fallback inmediato a caché offline
  const isDynamicMeta = url.pathname.endsWith('/data/catalog.json') || url.pathname.endsWith('/index.html') || url.pathname.endsWith('/');
  if (isDynamicMeta) {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME);
      try {
        const fresh = await fetch(req);
        if (fresh && fresh.ok) cache.put(req, fresh.clone());
        return fresh;
      } catch {
        return (await cache.match(req)) || (await cache.match('./index.html'));
      }
    })());
    return;
  }

  // Para imágenes, JS, CSS e iconos: cache-first ultrarrápido
  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const hit = await cache.match(req);
    if (hit) return hit;
    try {
      const resp = await fetch(req);
      if (resp && resp.ok) cache.put(req, resp.clone());
      return resp;
    } catch {
      return new Response('', { status: 503, statusText: 'Offline' });
    }
  })());
});
