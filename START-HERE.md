# Pixmint | From ZIP to AdSense

This is a standalone export of Pixmint revision fe1c23d. It includes 29 tools, four KB presets, the homepage, About, Contact, Privacy and Terms. The original static site is in dist. The editable sources include Python page generators, guides.txt, template.html, scene.html, and the JavaScript, styles, images and licenses in dist. No npm install is needed. The original host binding and Git history are excluded.

## 1. Prepare the site
Extract the ZIP. Keep this folder on your computer. Install Python 3.10 or newer from https://www.python.org/downloads/ with the Windows Python launcher. In settings.json, change site to the HTTPS address you control, without a path. Use the same primary hostname everywhere. Leave mode as off. Run Build-Windows.bat or open a terminal here and run python -X utf8 configure.py (python3 on macOS/Linux).

The helper rebuilds the publish folder. Do not put original files there. Edit source files, then rebuild. Do not deploy dist directly, because its original canonical links still refer to the private preview. For a local preview, run python -m http.server 8000 --directory publish and visit http://localhost:8000/. Opening index.html directly will break absolute asset paths.

## 2. Publish
For Vercel, create a new private GitHub repository for the deployment only. Copy the CONTENTS of publish to its root (index.html at the top level), commit and push. Include every subfolder and all JS, CSS and license files. Import the repository at https://vercel.com/new. Use Other for the framework, root directory ./, no build command and output directory . (the repository root). Use a plan allowing commercial use. Add your primary domain in Settings > Domains and follow the displayed DNS instructions. Redirect any secondary hostname to the primary one. Ensure the live site is publicly accessible in a signed-out window. Use a commercial static host of your choice if preferred.

For each update, sync the new publish contents to the same repository, including removals, then commit and push. Do not overwrite the repository’s .git folder. Never commit any login credentials, financial information or private keys. Only the public publisher and slot IDs are used here.

## 3. Connect and verify
Open https://adsense.google.com/, complete your account details and add your site. Find your publisher ID under Account > Settings > Account information. In settings.json set mode to verify and publisher to the real pub- ID. Keep slot blank and both flags false. Build again. Before publishing, compare publish/ads.txt to the exact seller record Google gives you. If your account needs additional seller entries, maintain them in the generator in extra.py before rebuilding. This package assumes a single direct Google publisher.

Publish the updated files. Check https://YOUR-DOMAIN/ads.txt, /robots.txt and /sitemap.xml. In the homepage source, find google-adsense-account and your ca-pub- ID. Select Meta tag in AdSense, confirm placement, Verify, then Request review. Keep this version online during review. No ad script is loaded in verify mode. Google decides approval. You can also submit sitemap.xml through Google Search Console.

## 4. Configure Google Privacy & messaging
This helper's live mode is for Google's own messaging solution. Set up Privacy & messaging > European regulations in AdSense. Select your site, provide the public /privacy/ URL, set languages, configure consent, refusal and preference choices, review ad partners and publish the message. Configure other relevant regional privacy options too. Check current Google policies and your actual privacy obligations. Recheck the privacy page and consent withdrawal link on the deployed site. Do not use this mode if a different consent provider must gate the Google tag. The flags merely record your confirmation. They cannot configure or verify your account.

## 5. Enable manual ads after approval
Wait for Ready status. In Ads > By ad unit > Display ads create a responsive unit. Copy only the numeric data-ad-slot value. Keep Auto ads off to avoid unintended placements. Set mode to live, slot to the digits in quotes, approved to true and google_messages_published to true only when these things are complete. Keep the same site and publisher. Rebuild and deploy again.

The helper inserts the official Google loader so the Google privacy message can run. A responsive slot appears below the catalog on the home and 33 tool pages. The four information pages have no manual units. Check the ad disclosure at /privacy/, consent controls in applicable regions and mobile spacing. Never click your own ads or ask for clicks. Ad fill is not guaranteed.

To stop ad requests while keeping verification, switch to verify, rebuild and redeploy. To remove all Google ad integration, switch to off and make sure ads.txt also disappears on the server. RELEASE.md describes the original developer workflow for an external consent provider. Do not combine that workflow with this helper.

## Official references
- https://support.google.com/adsense/answer/7584263
- https://support.google.com/adsense/answer/12171612
- https://support.google.com/adsense/answer/13554116
- https://support.google.com/adsense/answer/10960768
- https://support.google.com/adsense/answer/9274025
- https://vercel.com/docs/builds/configure-a-build
- https://vercel.com/docs/domains/working-with-domains/add-a-domain
