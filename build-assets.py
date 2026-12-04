import os, re, shutil, subprocess, pathlib, sys
from PIL import Image, ImageDraw

root = pathlib.Path(__file__).parent
src = root / "assets" / "_src"
out = root / "assets"
out.mkdir(exist_ok=True)

CHROME = os.environ.get(
    "CHROME_PATH",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
)
if not pathlib.Path(CHROME).is_file():
    CHROME = shutil.which("chrome") or CHROME
if not pathlib.Path(CHROME).is_file():
    sys.exit("Chrome not found. Set CHROME_PATH to chrome.exe.")

SIZE = 192  # rendered at 192px, displayed at 26px in the signature

brand = {
    "whatsapp": "#25D366",
    "gmail": "#EA4335",
    "linkedin": "#0A66C2",
    "facebook": "#1877F2",
}

def glyph_path(name):
    text = (src / f"{name}.svg").read_text(encoding="utf-8")
    m = re.search(r'<path[^>]*\sd="([^"]+)"', text)
    if not m:
        sys.exit(f"no path found in {name}.svg")
    return m.group(1)

for name, color in brand.items():
    d = glyph_path(name)
    scale = 4.0                     # 24 unit icon box -> 96px
    off = (SIZE - 24 * scale) / 2   # centre it (48px)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">'
        f'<circle cx="{SIZE/2}" cy="{SIZE/2}" r="{SIZE/2}" fill="{color}"/>'
        f'<g transform="translate({off},{off}) scale({scale})"><path fill="#FFFFFF" d="{d}"/></g>'
        f'</svg>'
    )
    svg_file = src / f"icon-{name}.svg"
    svg_file.write_text(svg, encoding="utf-8")

    png = out / f"icon-{name}.png"
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--screenshot={png}", f"--window-size={SIZE},{SIZE}",
        "--default-background-color=00000000", "--force-device-scale-factor=1",
        svg_file.as_uri(),
    ], check=True, capture_output=True)
    im = Image.open(png)
    print(name, im.size, im.mode)

# ---- circular profile photo (transparent corners, no CSS radius needed) ----
photo_path = root / "Screenshot_1.jpg"
if not photo_path.is_file():
    sys.exit("Screenshot_1.jpg not found in the project root.")
photo = Image.open(photo_path).convert("RGB")
side = min(photo.size)
left = (photo.width - side) // 2
top = (photo.height - side) // 2
photo = photo.crop((left, top, left + side, top + side))

TARGET = 320
SS = 4  # supersample the mask for smooth edges
big = photo.resize((TARGET * SS, TARGET * SS), Image.LANCZOS)
mask = Image.new("L", (TARGET * SS, TARGET * SS), 0)
ImageDraw.Draw(mask).ellipse((0, 0, TARGET * SS - 1, TARGET * SS - 1), fill=255)
mask = mask.resize((TARGET, TARGET), Image.LANCZOS)

circle = Image.new("RGBA", (TARGET, TARGET), (0, 0, 0, 0))
circle.paste(photo.resize((TARGET, TARGET), Image.LANCZOS), (0, 0), mask)
# hairline ring, kept inside the circle so it never clips
ImageDraw.Draw(circle).ellipse((5, 5, TARGET - 6, TARGET - 6), outline=(226, 232, 240, 255), width=6)
circle.save(out / "profile-circle.png", optimize=True)
print("profile-circle.png", circle.size, circle.mode)
