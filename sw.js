// 설치형 PWA 자격을 위한 최소 서비스워커 — 캐시하지 않음(항상 네트워크 최신본)
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => { /* passthrough: 브라우저 기본 네트워크 요청, 캐시 없음 */ });
