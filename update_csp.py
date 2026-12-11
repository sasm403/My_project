import subprocess
import os
import re

print("Updating meta CSP tag with exact provided policy...")

with open("netlify-site/index.html", "r") as f:
    html = f.read()

# Remove any existing Content-Security-Policy meta tags
html = re.sub(r'<meta\s+http-equiv="Content-Security-Policy"[^>]*>', '', html, flags=re.IGNORECASE)

exact_csp = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\' \'unsafe-eval\' blob: https://cdn.jsdelivr.net https://*.vapi.ai https://api.vapi.ai https://*.daily.co; connect-src \'self\' blob: data: https://api.vapi.ai https://*.vapi.ai wss://*.vapi.ai https://*.daily.co wss://*.daily.co https://cdn.jsdelivr.net; media-src \'self\' blob: mediastream: https://*.daily.co; worker-src \'self\' blob:; child-src \'self\' blob: https://*.daily.co; frame-src \'self\' blob: https://*.daily.co; img-src \'self\' data: blob:; style-src \'self\' \'unsafe-inline\' https://fonts.googleapis.com; font-src \'self\' data: https://fonts.gstatic.com;">'

head_idx = html.find("<head>")
if head_idx != -1:
    html = html[:head_idx+6] + "\n" + exact_csp + html[head_idx+6:]

# Also update _headers
headers_content = """/*
  Permissions-Policy: microphone=(self)
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' blob: https://cdn.jsdelivr.net https://*.vapi.ai https://api.vapi.ai https://*.daily.co; connect-src 'self' blob: data: https://api.vapi.ai https://*.vapi.ai wss://*.vapi.ai https://*.daily.co wss://*.daily.co https://cdn.jsdelivr.net; media-src 'self' blob: mediastream: https://*.daily.co; worker-src 'self' blob:; child-src 'self' blob: https://*.daily.co; frame-src 'self' blob: https://*.daily.co; img-src 'self' data: blob:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com
"""
with open("netlify-site/_headers", "w") as f:
    f.write(headers_content)

with open("netlify-site/index.html", "w") as f:
    f.write(html)

print("CSP updated successfully.")
