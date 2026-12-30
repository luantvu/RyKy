const V='goc-choi-648d289f',F=["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "font-0.woff2", "font-1.woff2", "font-2.woff2"];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('goc-choi-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
// Trang: lấy bản mới khi có mạng, mất mạng thì dùng bản đã lưu
// Giọng thu sẵn nằm ở kho riêng để cập nhật game không phải tải lại
const vo=async(q,u)=>{const c=await caches.open('ryky-voice');if(u.endsWith('.json')){try{const r=await fetch(q);if(r.ok)await c.put(q,r.clone());return r}catch(e){return (await c.match(q))||Response.error()}}
 const h=await c.match(q);if(h)return h;const r=await fetch(q);if(r.ok){for(const k of await c.keys())if(k.url.endsWith('.mp3'))await c.delete(k);await c.put(q,r.clone())}return r};
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 if(/\/voice[^/]*\.(json|mp3)$/.test(u.pathname)){e.respondWith(vo(e.request,u.pathname));return}
 e.respondWith(e.request.mode==='navigate'?fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put('./',c))}return r}).catch(()=>caches.match('./')):caches.match(e.request).then(r=>r||fetch(e.request)))});
