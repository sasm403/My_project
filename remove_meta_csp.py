import subprocess
import os
import re

print("Removing meta http-equiv=Content-Security-Policy from index.html...")

with open("netlify-site/index.html", "r") as f:
    html = f.read()

# Remove meta CSP tag entirely to prevent policy conflicts
html = re.sub(r'<meta\s+http-equiv="Content-Security-Policy"[^>]*>', '', html, flags=re.IGNORECASE)

with open("netlify-site/index.html", "w") as f:
    f.write(html)

print("Meta CSP removed successfully from index.html. Headers in _headers / Netlify will take effect.")
