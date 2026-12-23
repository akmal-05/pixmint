# Pixmint

Pixmint is a collection of **29 browser-based image tools** for preparing photos for websites, social posts, and forms. Image processing runs locally on your device, so you can edit and download a photo without uploading it to a server.

## What you can do

| Goal | Tools |
| --- | --- |
| Meet an upload limit | Compress to a custom target or use a 20, 50, 100, or 200 KB preset |
| Prepare a photo for a form | Convert HEIC to JPG, crop a passport photo, resize, or strip metadata |
| Create a thumbnail | Crop, add a caption, apply a watermark, or add a border |
| Adjust the look | Change brightness, contrast, or saturation, sharpen details, or apply effects like duotone and sepia |

Each tool page includes a short guide, common questions, and links to related tools.

## Run locally

With Git and Python 3.10 or newer installed, run the following commands. No npm install is required.

```sh
git clone https://github.com/akmal-05/pixmint.git
cd pixmint
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [Pixmint locally](http://127.0.0.1:8000/). The site uses root-relative asset paths, so opening an HTML file directly will break some features. On Windows, use `py` in place of `python3`.

## How it works

JavaScript handles image editing in the browser. Python generates the static pages, so the deployed site needs only a static web host.

| Path | Purpose |
| --- | --- |
| `dist/` | Preview pages, JavaScript, styles, images, and third-party licenses |
| `pages.py`, `template.html`, `scene.html` | Page generation and shared layouts |
| `guides.txt`, `guide.py` | Tool instructions and FAQs |
| `settings.json`, `configure.py` | Domain, optional ad settings, and production build |
| `verify.py` | Checks page metadata, navigation, and local links in the ad-free `dist/` site |

## Build for deployment

1. In `settings.json`, replace `https://example.com` with your HTTPS domain without a path. Leave `mode` set to `off` for an ad-free build.
2. Run `python3 -X utf8 configure.py` from the repository root or use `Build-Windows.bat` on Windows.
3. Preview the result with `python3 -m http.server 8000 --bind 127.0.0.1 --directory publish` after stopping any previous server.
4. Deploy the **contents of `publish/`** to the root of your static host. Include all asset folders and license files.

The build replaces `publish/` each time. Keep edits in the source files. The bundled `dist/` pages still use the original preview domain for canonical links.

See [START-HERE.md](START-HERE.md) for hosting instructions and optional AdSense configuration.
