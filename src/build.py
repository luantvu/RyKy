# Dựng bản app (PWA) từ index.html: python3 build.py <index.html> <font css> <thư mục ra>
import sys,re,subprocess,json,hashlib,os
src,css,out=sys.argv[1:4]; s=open(src).read(); f=open(css).read(); names={}
keep=[]
for name,b in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',f,re.S):
    if name=='devanagari': continue
    u=re.search(r'url\((.*?)\)',b)[1]
    if u not in names:
        names[u]=f'font-{len(names)}.woff2'
        subprocess.run(['curl','-sfo',os.path.join(out,names[u]),u],check=True)
    keep.append(b.replace(u,names[u]))
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&display=swap">','''<meta name="robots" content="noindex">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="RyKy"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#ffe9d6">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png?v=5"><link rel="icon" href="icon-180.png?v=5">''')
r('initial-scale=1">','initial-scale=1,maximum-scale=1,viewport-fit=cover">')
r('<style>\n','<style>\n'+'\n'.join(keep)+'\n')
r('--st:0px;--sb:0px;--sl:0px;--sr:0px;','--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px);--sl:env(safe-area-inset-left,0px);--sr:env(safe-area-inset-right,0px);')
r('</body>',"<script>if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){let up=0;const had=navigator.serviceWorker.controller,home=()=>['','#home'].includes(location.hash),rl=()=>{if(up&&(home()||document.hidden))location.reload()};navigator.serviceWorker.register('sw.js').then(r=>{document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{});rl()});setInterval(()=>{if(!document.hidden)r.update().catch(()=>{})},600000)}).catch(()=>{});navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had){up=1;rl()}});addEventListener('hashchange',rl)}</script>\n</body>")
open(out+'/index.html','w').write(s)
json.dump({"name":"RyKy","short_name":"RyKy","lang":"vi","start_url":"./","scope":"./","display":"standalone","background_color":"#ffe9d6","theme_color":"#ffe9d6","icons":[{"src":f"icon-{n}.png?v=5","sizes":f"{n}x{n}","type":"image/png"} for n in(192,512)]},open(out+'/manifest.webmanifest','w'),ensure_ascii=False)
v=hashlib.sha1(s.encode()).hexdigest()[:8]
files=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png']+list(names.values())
thu=sorted('thu1/'+x for x in os.listdir(os.path.join(out,'thu1')))
open(out+'/sw.js','w').write(f"""const V='goc-choi-{v}',F={json.dumps(files)},B='ryky-thu1',T={json.dumps(thu)};
// Thú nhồi bông để ở kho riêng, chỉ tải hình còn thiếu
addEventListener('install',e=>e.waitUntil(caches.open(B).then(async c=>{{for(const x of T)if(!await c.match(x))await c.add(x)}}).catch(()=>{{}}).then(()=>caches.open(V)).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>(x.startsWith('goc-choi-')&&x!==V)||(x.startsWith('ryky-thu')&&x!==B)).map(x=>caches.delete(x)))).then(()=>clients.claim())));
// Trang: lấy bản mới khi có mạng, mất mạng thì dùng bản đã lưu
// Giọng thu sẵn nằm ở kho riêng để cập nhật game không phải tải lại
const vo=async(q,u)=>{{const c=await caches.open('ryky-voice');if(u.endsWith('.json')){{try{{const r=await fetch(q);if(r.ok)await c.put(q,r.clone());return r}}catch(e){{return (await c.match(q))||Response.error()}}}}
 const h=await c.match(q);if(h)return h;if(q.headers.has('range'))return fetch(q);const r=await fetch(q);if(r.ok){{for(const k of await c.keys())if(k.url.endsWith('.mp3'))await c.delete(k);await c.put(q,r.clone())}}return r}};
addEventListener('fetch',e=>{{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 if(/\/voice[^/]*\.(json|mp3)$/.test(u.pathname)){{e.respondWith(vo(e.request,u.pathname));return}}
 e.respondWith(e.request.mode==='navigate'?fetch(e.request).then(r=>{{if(r.ok){{const c=r.clone();caches.open(V).then(x=>x.put('./',c))}}return r}}).catch(()=>caches.match('./')):caches.match(e.request).then(r=>r||fetch(e.request)))}});
""")
