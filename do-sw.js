/* offline copy of do.html: newest version when online, saved copy when not */
const C='do-v1';
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('message',e=>{if(e.data&&e.data.save)e.waitUntil(caches.open(C).then(c=>c.add(e.data.save)))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||r.mode!=='navigate')return;
 const key=r.url.split(/[?#]/)[0];
 e.respondWith(fetch(r).then(res=>{if(res.ok){const copy=res.clone();e.waitUntil(caches.open(C).then(c=>c.put(key,copy)))}return res})
  .catch(()=>caches.open(C).then(c=>c.match(key)).then(x=>x||Response.error())))});
