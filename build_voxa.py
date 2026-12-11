import re
import subprocess
import os

print("Building Voxa classroom edition...")

with open("netlify-site/index.html", "r") as f:
    html = f.read()

meta_csp = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\' https://*.vapi.ai https://*.daily.co; script-src \'self\' \'unsafe-inline\' \'unsafe-eval\' blob: https://cdn.jsdelivr.net https://esm.sh https://unpkg.com https://*.vapi.ai https://api.vapi.ai https://*.daily.co; connect-src \'self\' blob: data: https://api.vapi.ai https://*.vapi.ai wss://*.vapi.ai https://*.daily.co wss://*.daily.co https://cdn.jsdelivr.net https://esm.sh https://unpkg.com https://*.ingest.sentry.io; media-src \'self\' blob: data: mediastream: https://*.daily.co https://*.vapi.ai; worker-src \'self\' blob:; child-src \'self\' blob: https://*.daily.co; frame-src \'self\' https://*.daily.co https://*.vapi.ai; img-src \'self\' data: blob: https://api.qrserver.com; style-src \'self\' \'unsafe-inline\' https://fonts.googleapis.com; font-src \'self\' data: https://fonts.gstatic.com">'

if "Content-Security-Policy" not in html:
    head_idx = html.find("<head>")
    if head_idx != -1:
        html = html[:head_idx+6] + "\n" + meta_csp + html[head_idx+6:]

headers_content = """/*
  Permissions-Policy: microphone=(self)
  Content-Security-Policy: default-src 'self' https://*.vapi.ai https://*.daily.co; script-src 'self' 'unsafe-inline' 'unsafe-eval' blob: https://cdn.jsdelivr.net https://esm.sh https://unpkg.com https://*.vapi.ai https://api.vapi.ai https://*.daily.co; connect-src 'self' blob: data: https://api.vapi.ai https://*.vapi.ai wss://*.vapi.ai https://*.daily.co wss://*.daily.co https://cdn.jsdelivr.net https://esm.sh https://unpkg.com https://*.ingest.sentry.io; media-src 'self' blob: data: mediastream: https://*.daily.co https://*.vapi.ai; worker-src 'self' blob:; child-src 'self' blob: https://*.daily.co; frame-src 'self' https://*.daily.co https://*.vapi.ai; img-src 'self' data: blob: https://api.qrserver.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com
"""
with open("netlify-site/_headers", "w") as f:
    f.write(headers_content)

sw_content = """self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.map(key => caches.delete(key))
    )).then(() => self.registration.unregister())
  );
});
"""
with open("netlify-site/sw.js", "w") as f:
    f.write(sw_content)

with open("netlify-site/index.html", "w") as f:
    f.write(html)

print("Base files updated successfully.")
