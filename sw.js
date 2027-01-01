const CACHE = "study-os-cache-v8";
const ASSETS = [
  "./",
  "./index.html",
  "./styles.css",
  "./app.js",
  "./storage.js",
  "./manifest.webmanifest",
  "./assets/icon.svg",
  "./job-prep.html",
  "./job-prep.css",
  "./job-prep.js",
  "./src/job-exam-core.js",
  "./src/study-scheduler.js",
  "./src/resource-security.js",
  "./data/exams.json",
  "./data/resources.json",
  "./data/questions.json",
  "./data/questions.schema.json",
  "./src/mock-engine.js",
  "./src/spaced-repetition.js",
  "./src/flashcard-queue.js",
  "./src/question-seed.js",
  "./practice-lab.html",
  "./practice-lab.js",
  "./exam-library.html",
  "./circulars.html"
];

self.addEventListener("install", event => event.waitUntil(
  caches.open(CACHE).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting())
));

self.addEventListener("activate", event => event.waitUntil(
  caches.keys()
    .then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key))))
    .then(() => self.clients.claim())
));

self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  if (url.pathname.endsWith("/data/circulars/feed.json")) {
    event.respondWith(fetch(event.request, { cache: "no-store" }).then(response => {
      if (response.ok) {
        const copy = response.clone();
        caches.open(CACHE).then(cache => cache.put(event.request, copy));
      }
      return response;
    }).catch(() => caches.match(event.request)));
    return;
  }

  event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
    if (response.ok) {
      const copy = response.clone();
      caches.open(CACHE).then(cache => cache.put(event.request, copy));
    }
    return response;
  }).catch(() => {
    if (event.request.mode === "navigate") return caches.match("./index.html");
    return new Response("Offline resource unavailable", {
      status: 503,
      headers: { "Content-Type": "text/plain" }
    });
  })));
});
