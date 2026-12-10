import os
from PIL import Image

icon_path = "netlify-site/icon-512.png"
if not os.path.exists(icon_path):
    # create a fallback base image if not present
    img = Image.new("RGBA", (512, 512), (79, 70, 229, 255))
    img.save(icon_path)

img = Image.open(icon_path).convert("RGBA")

# Mipmap densities and sizes for legacy launcher icon
mipmap_sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxhdpi": 192,
    "mipmap-xxxhdpi": 192
}

# Correct folder mapping: vxhdpi is 192
densities = [
    ("mipmap-mdpi", 48),
    ("mipmap-hdpi", 72),
    ("mipmap-xhdpi", 96),
    ("mipmap-xxhdpi", 144),
    ("mipmap-xxxhdpi", 192)
]

base_res = "android/app/src/main/res"

# 1. Generate standard ic_launcher.png and ic_launcher_round.png
for folder, size in densities:
    d_dir = os.path.join(base_res, folder)
    os.makedirs(d_dir, exist_ok=True)
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    resized.save(os.path.join(d_dir, "ic_launcher.png"))
    resized.save(os.path.join(d_dir, "ic_launcher_round.png"))

# 2. Generate adaptive icon foreground ic_launcher_foreground.png
# Adaptive icon size guidelines: total canvas is 108dp, but often rendered at larger px (e.g. 108, 162, 216, 324, 432)
# Logo should be centered at ~65% scale inside the safe zone (diameter 72dp out of 108dp -> 66.6%)
adaptive_sizes = [
    ("mipmap-mdpi", 108, 72),
    ("mipmap-hdpi", 162, 108),
    ("mipmap-xhdpi", 216, 144),
    ("mipmap-xxhdpi", 324, 216),
    ("mipmap-xxxhdpi", 432, 288)
]

for folder, canvas_size, logo_size in adaptive_sizes:
    d_dir = os.path.join(base_res, folder)
    os.makedirs(d_dir, exist_ok=True)

    # Create transparent canvas
    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    # Resize logo to logo_size
    logo_resized = img.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

    # Paste centered
    offset = (canvas_size - logo_size) // 2
    canvas.paste(logo_resized, (offset, offset), logo_resized)
    canvas.save(os.path.join(d_dir, "ic_launcher_foreground.png"))

print("Icons generated successfully.")
