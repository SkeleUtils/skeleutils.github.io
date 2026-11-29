/* Service worker: network first for same-origin GETs (always fresh when online), cached copy when offline. */
const V = "uf-__BUILD__", B = "__PREFIX__";
const CORE = [B + "/", B + "/assets/ui.css", B + "/assets/ui.js", B + "/assets/features.js", B + "/assets/units.json", B + "/search-index.json"];
self.addEventListener("install", e => { e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("uf-") && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== self.location.origin || r.headers.has("range") || u.pathname.endsWith("/sw.js")) return;
  const key = u.search.includes("embed=1") ? r : new Request(u.origin + u.pathname);
  e.respondWith(caches.open(V).then(async c => {
    try {
      const res = await fetch(r, { cache: "no-cache" });
      if (res && res.ok) c.put(key, res.clone());
      return res;
    } catch (err) {
      const hit = await c.match(key);
      return hit || (await c.match(B + "/")) || new Response("Offline", { status: 503 });
    }
  }));
});
