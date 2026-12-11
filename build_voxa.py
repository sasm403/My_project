import subprocess
import os
import re

print("Restoring verified clean base from git tag clean-base...")
res = subprocess.run(["git", "show", "clean-base:netlify-site/index.html"], capture_output=True, text=True)
if res.returncode == 0:
    html = res.stdout
else:
    with open("netlify-site/index.html", "r") as f:
        html = f.read()

assert "<style>" in html, "Missing style tag"
print("Clean base loaded successfully. Size:", len(html))

os.makedirs("netlify-site", exist_ok=True)
with open("netlify-site/index.html", "w") as f:
    f.write(html)

# 1. Update CSP in HTML head and _headers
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

# 4. Service worker cache clear & unregister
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

# Check Android Manifest for RECORD_AUDIO and MODIFY_AUDIO_SETTINGS
manifest_path = "android/app/src/main/AndroidManifest.xml"
if os.path.exists(manifest_path):
    with open(manifest_path, "r") as f:
        manifest = f.read()
    perms = [
        '<uses-permission android:name="android.permission.INTERNET" />',
        '<uses-permission android:name="android.permission.RECORD_AUDIO" />',
        '<uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />'
    ]
    app_tag_idx = manifest.find("<application")
    if app_tag_idx != -1:
        for perm in perms:
            if perm not in manifest:
                manifest = manifest[:app_tag_idx] + "    " + perm + "\n" + manifest[app_tag_idx:]
        with open(manifest_path, "w") as f:
            f.write(manifest)
        print("Android Manifest permissions updated.")

with open("netlify-site/index.html", "w") as f:
    f.write(html)

print("Build script completed successfully.")
