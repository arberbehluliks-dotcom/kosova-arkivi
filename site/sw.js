const V="monitori-v276";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.all(["./","./index.html","./bilanci.html","./arritjet.html","./privatesia.html","./mbeshtetja.html","./manifest.webmanifest","./ikona/ikona.svg","./ikona/ikona-192.png","../data/renditjet-rajoni.json","../data/observations.json","../data/series.json","../data/levizjet.json","./kerkimi/meta.json"].map(u=>c.add(u).catch(()=>{})))))});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith("monitori-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// Rrjeti së pari (përmbajtja është gjithmonë e freskët kur ka internet); cache vetëm si rezervë pa rrjet.
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET"||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request).then(m=>m||(e.request.mode==="navigate"?caches.match("./index.html"):undefined))))
});
// Njoftimet: shfaqet vetëm teksti që dërgon serveri ynë; prekja hap «Të ndjekurat» brenda faqes sonë
self.addEventListener("push",e=>{let m={};try{m=e.data.json()||{}}catch(x){}
  e.waitUntil(self.registration.showNotification(String(m.t||"Pasqyra e Kosovës"),{body:String(m.b||""),icon:"./ikona/ikona-192.png",badge:"./ikona/ikona-mask-192.png",tag:String(m.g||"pasqyra"),lang:"sq",data:{u:/^#m-[a-z0-9~-]+$/.test(m.u)?m.u:"#m-fav"}}))});
self.addEventListener("notificationclick",e=>{e.notification.close();const u=new URL("./index.html"+((e.notification.data||{}).u||"#m-fav"),self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({type:"window",includeUncontrolled:true}).then(c=>{const f=c.find(x=>x.url.startsWith(self.registration.scope));return f?f.focus().then(x=>x.navigate(u)).catch(()=>self.clients.openWindow(u)):self.clients.openWindow(u)}))});
