const V="monitori-v200";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.all(["./","./index.html","./bilanci.html","./arritjet.html","./privatesia.html","./mbeshtetja.html","./manifest.webmanifest","./ikona/ikona.svg","./ikona/ikona-192.png","../data/renditjet-rajoni.json","../data/observations.json","../data/series.json","../data/levizjet.json","./kerkimi/meta.json"].map(u=>c.add(u).catch(()=>{})))))});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// Rrjeti së pari (përmbajtja është gjithmonë e freskët kur ka internet); cache vetëm si rezervë pa rrjet.
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET"||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request).then(m=>m||(e.request.mode==="navigate"?caches.match("./index.html"):undefined))))
});
