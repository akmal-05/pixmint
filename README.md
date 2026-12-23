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

## Deploy to Vercel

1. [Import this GitHub repository](https://vercel.com/new/import?s=https://github.com/akmal-05/pixmint) and keep the repository root as the project root.
2. Select **Other** as the framework and leave build and output overrides off. [vercel.json](vercel.json) runs the Python generator and serves only `publish/`.
3. Keep Vercel's system environment variables enabled and click **Deploy**. Check the homepage, `/resize-image/`, and `/sitemap.xml`.

The default settings work without a custom domain. With the placeholder in `settings.json`, the build uses `VERCEL_PROJECT_PRODUCTION_URL` for canonical links and the sitemap, falling back to `VERCEL_URL`.

For a custom domain, connect it in Vercel, set `PIXMINT_SITE_URL` to the full HTTPS origin without a path in Production and Preview, then redeploy. This overrides `settings.json`. Ads remain off by default.

## Build manually for other hosts

1. In `settings.json`, replace `https://example.com` with your HTTPS domain without a path. Leave `mode` set to `off` for an ad-free build.
2. Run `python3 -X utf8 configure.py` from the repository root or use `Build-Windows.bat` on Windows.
3. Preview the result with `python3 -m http.server 8000 --bind 127.0.0.1 --directory publish` after stopping any previous server.
4. Deploy the **contents of `publish/`** to the root of your static host. Include all asset folders and license files.

The build replaces `publish/` each time. Keep edits in the source files. The bundled `dist/` pages still use the original preview domain for canonical links.

See [START-HERE.md](START-HERE.md) for hosting instructions and optional AdSense configuration.

## Test image downloads

Build `publish/` first using the steps above. From the repository root, run these commands in a Python virtual environment.

```sh
python3 -m pip install playwright Pillow
python3 -m playwright install chromium
python3 tests/downloads.py
```

The test serves the build on localhost and exercises all 29 tools and four compression presets with default settings. It clicks on desktop and taps in Chromium's Pixel 5 emulation. It uses the bundled HEIC photo for HEIC to JPG and the Pixmint PNG for other tools.

Each case checks button placement, downloads the file, decodes it with Pillow, and checks its format, extension, dimensions, and any selected KB limit. A failure produces a nonzero exit code. This checks the download flow, not the visual quality of each edit.

## Search and publication checks

The Vercel build generates 49 pages. The original preview in `dist/` predates the guides. Use `publish/` for release testing. Edit `lessons.txt` for the ten articles and `checks.txt` for tool-specific questions. Each checks row follows the order of the tools in the generator and starts with the zero-based article index.

1. Build with ads off and run `python3 verify.py publish`. Check the public homepage, `/guides/`, `/robots.txt` and `/sitemap.xml` in a signed-out browser. Confirm the support mailbox in `info.py` is monitored.
2. Choose one primary domain in Vercel. Redirect aliases to it and set `PIXMINT_SITE_URL` to its HTTPS origin. Check that the sitemap lists the same host.
3. In [Search Console](https://search.google.com/search-console), add a Domain property using the DNS TXT record Google provides. Alternatively add the exact HTTPS URL-prefix property, select HTML tag verification, and put only the tag's content value in the Vercel production variable `GOOGLE_SITE_VERIFICATION`. Redeploy, verify ownership and retain the tag.
4. Submit `sitemap.xml` under Sitemaps. Inspect the homepage, a tool and a guide with URL Inspection. Check the live test and Google's selected canonical separately. A successful live test does not guarantee indexing.
5. Review Page indexing and Core Web Vitals after Google collects data. Use [PageSpeed Insights](https://pagespeed.web.dev/) for lab diagnostics. Review privacy disclosures, consent settings and ad placements before activating ads.
