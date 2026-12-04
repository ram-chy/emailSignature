# Email Signature — Ram Chowdhury

A clean HTML email signature that works in Gmail (and most other email
clients). The signature is pure HTML tables with hosted PNG images — no external
CSS or JavaScript — so Gmail keeps the layout when you paste it.

## Preview

**Live page:** https://ram-chy.github.io/emailSignature/

Or open [`email-signature.html`](email-signature.html) locally in Chrome.

## Files

| Path | Purpose |
| --- | --- |
| `email-signature.html` | The signature, ready to copy into Gmail |
| `assets/profile-circle.png` | 320 × 320 circular profile photo |
| `assets/icon-whatsapp.png` | WhatsApp icon (192 × 192) |
| `assets/icon-gmail.png` | Gmail icon (192 × 192) |
| `assets/icon-linkedin.png` | LinkedIn icon (192 × 192) |
| `assets/icon-facebook.png` | Facebook icon (192 × 192) |
| `assets/_src/` | SVG sources for the icons |
| `build-assets.py` | Rebuilds all PNG assets from the SVGs/photo |

The images in `email-signature.html` are loaded from this repository's public
raw URLs:

```
https://raw.githubusercontent.com/ram-chy/emailSignature/main/assets/...
```

Keep the repository **public**. If you rename the repo or move the images,
update the `src` URLs in the HTML.

## Add it to Gmail

1. Open the live page — https://ram-chy.github.io/emailSignature/ — in **Chrome**.
2. Select only the signature card — from **“Best Regards”** down to the icons.
   Do not include the white padding around it.
3. Copy it (`Ctrl+C`).
4. In Gmail, go to **Settings → See all settings → General → Signature**.
5. Create a signature, paste (`Ctrl+V`) into the editor, then scroll down and
   click **Save Changes**.
6. Send yourself a test email to confirm the photo and icons load.

> Gmail cannot read images from your local disk. That is why the images live in
> this repository — the HTML points to their public URLs, so the signature works
> on any computer once pasted.

## Updating the photo or icons

1. Replace `Screenshot_1.jpg` in the project root with the new square-ish photo
   (it is intentionally **not** committed to this public repo).
2. Make sure Google Chrome and Python with Pillow are installed:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run:
   ```powershell
   python build-assets.py
   ```
4. Commit and push the regenerated `assets/*.png` files. Gmail will pick up the
   new images from the same URLs (GitHub's raw cache may take a few minutes).

If Chrome is installed somewhere else, set `CHROME_PATH` before running:

```powershell
$env:CHROME_PATH = "C:\Path\To\chrome.exe"
python build-assets.py
```

## Credits

Social icon glyphs are from [Simple Icons](https://simpleicons.org/) (CC0 1.0).
