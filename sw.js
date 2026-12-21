const CACHE="grimoire-v1",FILES=["./","index.html","mentions.html","manifest.json","icon-192.png","icon-512.png","fonts/YoungSerif-Regular.woff"];
self.addEventListener("install",e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))));
self.addEventListener("fetch",e=>{
  if(new URL(e.request.url).origin!==location.origin||e.request.method!=="GET")return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const copy=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copy))}return r}).catch(()=>caches.match(e.request)));
});
