const V='goc-choi-10b97c9c',F=["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "font-0.woff2", "font-1.woff2", "font-2.woff2"];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('goc-choi-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
// Trang: lấy bản mới khi có mạng, mất mạng thì dùng bản đã lưu
addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
 e.respondWith(e.request.mode==='navigate'?fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put('./',c))}return r}).catch(()=>caches.match('./')):caches.match(e.request).then(r=>r||fetch(e.request)))});
