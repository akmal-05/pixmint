import os,re
extra="""crop-image|Crop image|Trim the edges|Choose a crop ratio, then move the frame horizontally or vertically.|For a landscape banner, select 16:9 and position the subject away from the edge. Cropping removes pixels outside the frame without enlarging the part you keep.
rotate-image|Rotate image|Turn by 90°, 180° or 270°|Turn sideways photos upright with clockwise quarter turns.|A quarter turn swaps the width and height. For a photo lying on its left side, start at 90° and check the preview before exporting.
flip-image|Flip image|Mirror horizontally or vertically|Reverse an image across its vertical or horizontal axis.|Horizontal flipping reverses lettering too. Check signs and logos before you use a mirrored portrait in a layout.
add-image-border|Add a border|Choose width and color|Extend an image with a solid frame without covering the edges.|A 12 px border adds 24 pixels to each dimension. For a 1000 px square output, start with a 976 px square.
round-image-corners|Round corners|Adjust the corner radius|Create transparent rounded corners for cards and avatars.|The radius scales with the shorter edge. Save the PNG and place it on a contrasting page to see the transparent corners.
circle-crop|Circle crop|Create a round avatar|Crop the center of your image to a transparent circular PNG.|Keep faces near the center. For an off-center subject, use Crop image first to make a square with the right framing.
watermark-image|Watermark image|Add a text signature|Place a translucent credit line over your photo.|Use a short name or website address. A lower opacity preserves texture but can make the credit hard to read on a busy background.
caption-image|Caption image|Add a text strip|Add a caption below a photo without covering the scene.|Keep labels short. Longer lines shrink to fit the width, so check readability at the size you plan to share.
grayscale-image|Grayscale image|Remove color gradually|Blend a photo toward black and white with adjustable strength.|A full grayscale preview helps check if two chart colors still look distinct when printed without color.
sepia-image|Sepia filter|Create warm brown tones|Give a portrait a warm vintage tint with a sepia adjustment.|Start near 40% for a subtle effect. Strong sepia can wash out highlights in a bright photo.
invert-image|Invert colors|Make a color negative|Reverse the brightness of each red, green and blue channel.|A full inversion turns black into white and blue into yellow. Transparent pixels remain transparent.
blur-image|Blur image|Soften the whole photo|Adjust the blur radius to soften backgrounds and textures.|The radius is measured in source pixels. Use a larger radius on high-resolution photos. Blur is unsuitable for securely hiding private data.
image-brightness|Adjust brightness|Lighten or darken|Change overall brightness with a percentage slider.|100% leaves brightness unchanged. Increase in small steps to avoid turning pale details into solid white.
image-contrast|Adjust contrast|Separate lights and darks|Increase or soften the contrast of a photo or scan.|Try 115% for pale handwriting. If thin strokes disappear, move the slider back toward 100%.
image-saturation|Adjust saturation|Control color intensity|Mute colors or increase their intensity across the image.|Raise saturation gently on portraits. Reds and oranges can become unnatural before sky or foliage looks too strong.
hue-rotate|Shift hue|Explore color variations|Rotate colors through a full spectrum while previewing the result.|Try a 180° shift to explore contrasting color schemes. Neutral grays stay neutral.
pixelate-image|Pixelate image|Make a mosaic|Turn photographs into a grid of colored blocks.|Block width is measured in source pixels. Choose larger blocks for high-resolution images. Do not rely on pixelation to redact sensitive details.
sharpen-image|Sharpen image|Enhance edge detail|Strengthen local contrast along edges in photos and scans.|Inspect fine lines in the comparison view. Reduce strength if you see bright halos around text. Sharpening cannot recover missing detail.
image-background|Fill transparency|Choose a background|Place a solid color behind the transparent areas of an image.|Start with a transparent PNG or WebP. Opaque backgrounds remain intact. Use a color that contrasts with the edges of the subject.
thumbnail-maker|Make thumbnails|Fit images in a box|Shrink photos to fit within a maximum width and height without distortion.|A 1600 × 900 photo fits inside a 400 px square as 400 × 225. Smaller originals keep their dimensions.
strip-metadata|Remove EXIF|Rebuild from pixels|Create a new PNG from the visible pixels without copying source EXIF tags.|Check the exported file before sharing. A photo may still reveal a location through street signs or other visible details.
posterize-image|Posterize image|Limit color levels|Reduce the number of shades per color channel to make graphic artwork.|Two levels per channel allow up to eight RGB colors. Increase the count if sky gradients show too much banding.
duotone-image|Duotone image|Map shadows and highlights|Choose two colors to remap the darkest and lightest parts of your image.|Pick colors with different brightness levels to keep facial detail visible. Swap them for a negative-style effect."""
for row in extra.splitlines():
 slug,name,short,desc,tip=row.split('|')
 pages.append((slug,name,short,name+' online for free',desc,'How to use this tool',tip))
count=len(pages)
for size,tip in [(20,'For a small signature, crop empty margins first. Inspect thin pen strokes at full size because strong compression can break them up.'),(50,'For an application portrait, crop to the requested aspect ratio first. Check that the final width and height still meet the form requirements.'),(100,'For a scanned receipt, trim the desk around the page before compressing. Inspect the smallest numbers and the total in the comparison view.'),(200,'For a portfolio photo, check fine textures and gradients after compression. The limit applies separately to each photo, not the ZIP file.')]:
 pages.append((f'compress-image-to-{size}kb',f'Compress image to {size} KB',f'Up to {size*1000:,} bytes',f'Compress image to {size} KB online | JPEG size reducer',f'Reduce JPG, PNG, WebP or HEIC photos to a maximum of {size} KB each. Compare and download JPEG copies.',f'How to stay under {size} KB',tip+f' Pixmint checks the JPEG against {size*1000:,} bytes, lowering quality before reducing dimensions. The result can be smaller than the limit.'))
sections=['about','contact','privacy','terms']
publisher=os.getenv('ADSENSE_PUBLISHER','')
slot=os.getenv('ADSENSE_SLOT','')
ads=''
adfile=Path('dist/ads.txt')
adfile.unlink(missing_ok=True)
if publisher:
 assert re.fullmatch('pub-[0-9]{16}',publisher)
 adfile.write_text(f'google.com, {publisher}, DIRECT, f08c47fec0942fa0\n')
if slot:
 assert publisher and slot.isdigit() and os.environ.get('CONSENT_CONFIGURED')=='yes'
 ads=f'''<aside hidden id="advert"><small>Advertisement</small><ins class="adsbygoogle" style="display:block" data-ad-client="ca-{publisher}" data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins></aside>
<script>window.addEventListener('pixmint-ads-allowed',()=>{{
document.querySelector('#advert').hidden=false
const s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{publisher}'
s.onload=()=> (window.adsbygoogle=window.adsbygoogle||[]).push({{}})
document.head.append(s)
}},{{once:true}})</script>'''
