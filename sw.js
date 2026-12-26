// 4.51 (W12): service worker của FC Sale. Trang và file của app: lấy mạng trước, mất mạng thì dùng bản đã lưu.
// Font Google: lưu lại dùng tiếp. Không đụng tới Supabase (số liệu luôn lấy trực tiếp) và ver.json (kiểm tra bản mới).
const C = 'fc-hcm-v1';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k !== C) await caches.delete(k); await self.clients.claim(); })()));
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.origin === self.location.origin){
    if (u.pathname.endsWith('/ver.json') || u.pathname.endsWith('/sw.js')) return;
    e.respondWith(fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; })
      .catch(() => caches.match(r).then(m => m || (r.mode === 'navigate' ? caches.match('./') : Response.error()))));
    return;
  }
  if (u.host === 'fonts.googleapis.com' || u.host === 'fonts.gstatic.com'){
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); return res; })));
  }
});
// 4.89: nhắc nộp FC (web push). Luôn hiện thông báo khi có push (iPhone bắt buộc), bấm vào thì mở app
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) {}
  e.waitUntil(self.registration.showNotification(d.title || 'FC Sale Team HCM', {body: d.body || 'Mở app để xem.', tag: d.tag || 'fc', renotify: true, icon: 'icons/icon-192.png', badge: 'icons/icon-192.png', lang: 'vi'}));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil((async () => { const l = await self.clients.matchAll({type: 'window', includeUncontrolled: true}); const w = l.find(c => c.url.startsWith(self.registration.scope)); if (w) return w.focus(); return self.clients.openWindow('./'); })());
});
