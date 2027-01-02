// Application installable : le réseau d'abord, la dernière copie si la connexion manque.
// Les pages dynamiques (formulaires, documents, direct) ne sont jamais mises en mémoire.
const CACHE = "fiftha-1";
self.addEventListener("activate", (e) => e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((n) => n !== CACHE).map((n) => caches.delete(n))))));
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin || !u.pathname.startsWith("/fiftha/")
      || /\/(api|documents|en-direct|reseau|espace)\//.test(u.pathname) || u.pathname.endsWith(".mp4")) return;
  e.respondWith(fetch(e.request).then((r) => {
    if (r.ok) { const copie = r.clone(); caches.open(CACHE).then((c) => c.put(e.request, copie)); }
    return r;
  }).catch(() => caches.match(e.request).then((r) => r || Response.error())));
});
