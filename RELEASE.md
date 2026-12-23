# Pixmint publishing

Run python pages.py from this repository to regenerate the static HTML, sitemap and robots file. Set base in pages.py to the final site origin before a domain change. Keep the JavaScript, CSS, licenses and local sample file in dist. Run python verify.py on the default ad-free build.

## AdSense

Keep all variables unset for private review. After public launch, use the verified account value for ADSENSE_PUBLISHER (pub- followed by 16 digits) and regenerate to include account verification metadata and ads.txt. Confirm the seller entry against the one in AdSense. Submit the public site for review and check crawl access and the sitemap.

Before serving ads, configure the consent provider and regional choices including withdrawal, verify privacy disclosures against the enabled features, and disable automatic placements that could interfere with editing or downloads. Where applicable use a Google-certified CMP. Configure the provider integration to dispatch the pixmint-ads-allowed window event only after the slot listener is registered and the consent state permits requests. Manage consent changes with the provider. No event means no ad script loads.

Set ADSENSE_SLOT to the approved responsive display unit’s numeric ID and CONSENT_CONFIGURED to yes alongside the publisher value, regenerate and deploy. Only the home and editor pages include the manual slot, after the content. Verify on mobile and desktop. Remove the variables and rebuild to disable. Google controls approval.
