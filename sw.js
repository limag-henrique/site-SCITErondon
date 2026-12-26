const CACHE = 'painel-territorial-v2';
const ASSETS = [
  './',
  'index.html',
  'styles.css',
  'data.js',
  'app.js',
  'manifest.webmanifest'
];
self.addEventListener('install', (e) =>
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS)))
);
self.addEventListener('activate', (e) =>
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k.startsWith('painel-territorial-') && k !== CACHE).map((k) => caches.delete(k)))
    )
  )
);
// Cache only the public site and aggregate research files opened by the reader.
self.addEventListener('fetch', (e) => {
  const scope = self.registration.scope;
  if (e.request.method !== 'GET' || !e.request.url.startsWith(scope)) return;
  const path = e.request.url.slice(scope.length);
  const research = path.startsWith('research/');
  if (!research && path && !ASSETS.includes(path)) return;
  e.respondWith(caches.open(CACHE).then(async cache => {
    if (!research) return (await cache.match(e.request)) || fetch(e.request);
    try {
      const response = await fetch(e.request);
      if (response.status === 200) await cache.put(e.request, response.clone()).catch(() => {});
      return response;
    } catch {
      return (await cache.match(e.request)) || new Response('Conecte-se à internet para abrir este arquivo pela primeira vez.', { status: 503 });
    }
  }));
});
