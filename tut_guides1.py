# How-to guides, part 1: PDF, image, video and audio tools. GU registers a guide.
def _g(slug, title, track, mins, summary, tool, steps, fix, faq=None, level="Beginner"):
    GU(slug, title, track, level, mins, summary,
       ["What the tool does and when to use it", "The exact steps, start to finish", "How to fix the common problems"],
       steps, fix=fix, faq=faq or [],
       done="Open the tool: [%s](%s). More in the [how-to guides](/guides/)." % (tool[0], tool[1]))

PDF, IMG, VID = "PDF tools", "Image tools", "Video and audio"

_g("how-to-merge-pdf-files", "How to merge PDF files into one (free, private)", PDF, 3,
   "Combine several PDFs into one document in the order you choose, without uploading anything.", ("Merge PDF", "/merge-pdf/"),
   [("Open the tool and add your files", "Go to the [Merge PDF tool](/merge-pdf/) and add all the PDFs you want to combine. You can pick several at once or add them one by one. Everything happens in your browser, so the files never leave your device."),
    ("Put them in the right order", "The final document follows the order of the list, so move files up or down until the order is right. Check the list twice, because it is easier than fixing the output."),
    ("Merge and download", "Click the merge button and download the combined PDF. Open it and scroll through to confirm every file is in place. Keep the originals until you are sure.")],
   [("A file will not add or merge", "Password-protected or damaged PDFs often fail. Remove the password in the app that created the file, or re-export the PDF, then try again."),
    ("The merged file is very large", "Merging does not shrink anything. Run the result through [Compress PDF](/guides/how-to-compress-a-pdf/) afterwards.")],
   [("Is there a page or file limit?", "The limit is your device's memory, not the site. Very large files may be slow on a phone.")])

_g("how-to-split-a-pdf", "How to split a PDF or extract pages", PDF, 3,
   "Pull chosen pages out into a new PDF, or save every page as its own file.", ("Split PDF", "/split-pdf/"),
   [("Choose the PDF", "Open the [Split PDF tool](/split-pdf/) and add your file. It shows the page count so you know what range to use."),
    ("Write the page range", "Type the pages you want, for example `1-3,5,8-`. A dash between numbers means a range, commas separate parts, and a trailing dash means \"to the end\". Choose whether you want **one PDF with these pages** or **a separate PDF per page**."),
    ("Download", "Click Go and download the result. A per-page split gives you several files at once, so check your browser's download prompt.")],
   [("Nothing happens", "Check the range for typos, like a letter or a page number above the page count."),
    ("I need the pages in a different order", "Extract them first, then use [Reorder PDF pages](/guides/how-to-reorder-pdf-pages/).")])

_g("how-to-compress-a-pdf", "How to compress a PDF to make it smaller", PDF, 4,
   "Shrink large PDFs, like scans and photo-heavy files, so they fit email and upload limits.", ("Compress PDF", "/compress-pdf/"),
   [("Know what it works on", "The [Compress PDF tool](/compress-pdf/) shrinks large PDFs by re-encoding pages as optimized images. That works well for **scans and photo-heavy** documents. Text-only PDFs are often small already, so they may not shrink much, and re-encoded pages may no longer have selectable text."),
    ("Pick a level", "Choose **Light** for best quality, **Medium** as a balance, or **Strong** for the smallest file. Start with Medium. If the file is still too big, try Strong. If it looks too rough, go back to Light."),
    ("Check the result", "Download and open it. Zoom into small text and photos to see whether the quality is acceptable. Keep the original in case you need it for printing.")],
   [("The file barely got smaller", "It is probably mostly text or already compressed. Try Strong, or split it and send in parts with [Split PDF](/guides/how-to-split-a-pdf/)."),
    ("The text became blurry", "Use Light, since stronger levels lower the image quality.")],
   [("Is compression lossless?", "No. Re-encoding pages as images is lossy, so image quality drops as the level goes up.")])

_g("how-to-delete-pages-from-a-pdf", "How to delete pages from a PDF", PDF, 3,
   "Remove blank, duplicate or private pages from a PDF and save a clean copy.", ("Delete PDF Pages", "/delete-pdf-pages/"),
   [("Open the PDF", "Go to [Delete PDF pages](/delete-pdf-pages/) and add the file. Note the page numbers you want to remove by checking the document first."),
    ("Select the pages to remove", "Enter the pages to delete, using the same style as ranges: `2,4-6` removes page 2 and pages 4 to 6."),
    ("Download the new PDF", "Save the result and scroll through it. The original is not changed, so you can try again if a page is wrong.")],
   [("I removed the wrong page", "Open the original again and repeat with the right numbers."),
    ("Page numbers do not match the printed numbers", "The tool counts physical pages from 1, not the numbers printed on them.")])

_g("how-to-rotate-pdf-pages", "How to rotate PDF pages permanently", PDF, 2,
   "Fix sideways scans by rotating pages and saving the PDF.", ("Rotate PDF", "/rotate-pdf/"),
   [("Add the PDF", "Open [Rotate PDF](/rotate-pdf/) and choose your file."),
    ("Rotate", "Pick 90°, 180° or 270°, and the pages to rotate if the tool lets you choose. Preview to check the direction."),
    ("Download", "Save the PDF. The rotation is stored in the new file, so it will look right in any viewer.")],
   [("Only some pages are sideways", "Rotate only those pages if the tool offers a page selection, or split them out first."),
    ("It rotates the wrong direction", "Use the opposite direction, or rotate 270° instead of 90°.")])

_g("how-to-reorder-pdf-pages", "How to reorder the pages of a PDF", PDF, 3,
   "Move pages around so a scanned or combined document reads in the right order.", ("Reorder PDF Pages", "/reorder-pdf-pages/"),
   [("Open the PDF", "Go to [Reorder PDF pages](/reorder-pdf-pages/) and add your document."),
    ("Set the new order", "Move pages to their correct places, or enter the new order if the tool asks for numbers. For double-sided scans that came out as fronts then backs, you need to interleave them."),
    ("Save and check", "Download and flip through the new file from start to end before you delete the original.")],
   [("Two-sided scan is in the wrong order", "Scan fronts and backs separately, then place them in the order 1, 2, 3 and so on by moving each page, or reverse the backs first."),
    ("A page is missing", "You may have deleted it. Start again from the original.")])

_g("how-to-sign-a-pdf-for-free", "How to sign a PDF for free without uploading it", PDF, 3,
   "Draw your signature and place it on any page of a PDF.", ("Sign PDF", "/sign-pdf/"),
   [("Draw your signature", "Open [Sign PDF](/sign-pdf/) and add your document. Draw your signature in the box with your mouse, trackpad or finger. Use **Clear** to try again."),
    ("Place it", "Choose the page number and a position such as bottom right, bottom left, bottom center or center, and set the size of the signature. Check the preview if one is shown."),
    ("Download", "Save the signed PDF and open it to make sure the signature is where you want it.")],
   [("The signature looks shaky", "Sign slowly, and use a stylus or finger on a touchscreen. Clear and try again."),
    ("Is it a legally binding signature?", "The tool places an image of your signature. Whether that is accepted depends on who requires it and your country's rules. Some contracts need a certified digital signature, so check before you send.")],
   [("Does my signature get uploaded?", "No. Everything runs in your browser.")])

_g("how-to-add-a-watermark-to-a-pdf", "How to add a watermark to a PDF", PDF, 3,
   "Stamp text such as DRAFT or CONFIDENTIAL on every page.", ("Watermark PDF", "/watermark-pdf/"),
   [("Add the PDF", "Open [Watermark PDF](/watermark-pdf/) and choose your file."),
    ("Set the text and style", "Type the watermark text (DRAFT, CONFIDENTIAL, your name) and adjust the settings the tool offers, such as size, opacity and position. A light, semi-transparent mark keeps the page readable."),
    ("Download and check", "Open the result and look at a page with a lot of text to make sure it is still easy to read.")],
   [("The watermark covers the text", "Lower the opacity or reduce the size."),
    ("Can someone remove it?", "A watermark is a visual deterrent only. Do not rely on it to protect secrets.")])

_g("how-to-resize-an-image", "How to resize an image without losing quality", IMG, 3,
   "Change an image's width and height for web, email or a profile photo.", ("Image Resizer", "/image-resizer/"),
   [("Open the image", "Go to the [Image Resizer](/image-resizer/) and add your photo. Note its current size so you know whether you are shrinking or enlarging."),
    ("Set the new size", "Enter the width or height you need and keep the **aspect ratio** locked so the picture is not stretched. For the web, 1200 to 2000 pixels wide is plenty for most photos. Use the [aspect ratio calculator](/aspect-ratio-calculator/) to work out a size that fits a given shape."),
    ("Save", "Download the resized image. Pick JPG for photos, PNG for graphics with sharp edges or transparency.")],
   [("The image looks blurry", "Making an image bigger cannot add detail. Start from the largest original you have, and only shrink."),
    ("The proportions look wrong", "Turn on aspect ratio locking, or crop with [Crop Image](/guides/how-to-crop-an-image/) first.")])

_g("how-to-compress-an-image", "How to compress JPG, PNG and WebP images", IMG, 3,
   "Make images smaller for websites and email while keeping them sharp.", ("Image Compressor", "/image-compressor/"),
   [("Add the image", "Open the [Image Compressor](/image-compressor/) and choose your JPG, PNG or WebP files."),
    ("Choose the format and quality", "Pick **JPG** for photos, **WebP** for the best size on modern browsers, **PNG** for sharp graphics and transparency. Lower the quality a little at a time and watch the preview: 70 to 85 is usually a good balance for photos."),
    ("Compare and download", "Compare the file sizes before and after. Download the smaller one if the quality still looks good.")],
   [("PNG did not get much smaller", "PNG is lossless. Convert photos to WebP or JPG instead."),
    ("Transparency turned black or white", "JPG has no transparency. Use PNG or WebP if you need it.")],
   [("Does it upload my photos?", "No. Compression runs in your browser.")])

_g("how-to-crop-an-image", "How to crop an image online", IMG, 2,
   "Cut an image down to the part you want, or to a set shape.", ("Crop Image", "/crop-image/"),
   [("Open the picture", "Go to [Crop Image](/crop-image/) and add your file."),
    ("Select the area", "Drag the crop box over the part to keep, or choose a fixed shape such as square for profile pictures. Resize the box by its corners."),
    ("Save the crop", "Download the cropped image. If you need an exact pixel size afterwards, use [Resize image](/guides/how-to-resize-an-image/).")],
   [("The crop is too small and blurry", "A tight crop of a small photo has few pixels. Use a larger original."),
    ("I need a circle", "Crop to a square here, since a circle is a display shape. Your site or app can round it with CSS.")])

_g("how-to-blur-part-of-an-image", "How to blur an image or hide private details", IMG, 3,
   "Blur faces, number plates or private text before you share a picture.", ("Blur Image", "/blur-image/"),
   [("Add the image", "Open [Blur Image](/blur-image/) and choose the picture."),
    ("Apply the blur", "Set the blur strength and apply it to the area or the whole image, depending on what the tool offers. Stronger blur hides more."),
    ("Check and save", "Zoom in on the blurred area. If you can still read it, increase the strength or use a solid box. Then download.")],
   [("The text is still readable", "Light blur can be reversed or guessed. For private data, cover it with a solid colour instead of a soft blur."),
    ("The metadata still shows my location", "Blurring does not remove hidden data. Use [Remove EXIF data](/guides/how-to-remove-exif-data-from-photos/) as well.")])

_g("how-to-remove-exif-data-from-photos", "How to remove EXIF and GPS data from a photo", IMG, 3,
   "See what hidden data a photo contains and save a clean copy before you share it.", ("Remove EXIF Data", "/remove-exif-data/"),
   [("Why bother", "Photos from phones and cameras can contain EXIF metadata: the camera model, the date and time, and sometimes the **GPS location** where it was taken. Many social sites strip it, but email, forums and direct file sharing often do not."),
    ("Check and clean", "Open [Remove EXIF Data](/remove-exif-data/) and add the photo. The tool shows whether it contains camera details or GPS. Then save a clean copy without any embedded metadata. It runs locally."),
    ("Verify", "Run the new copy through the tool again. It should report no metadata.")],
   [("The clean copy looks different", "Saving may re-encode the image. Quality should be close to the original. Compare both at 100% zoom."),
    ("My phone adds the location again", "Turn off location tagging in your camera settings for new photos.")])

_g("how-to-extract-colors-from-an-image", "How to get a color palette from an image", IMG, 3,
   "Pull the main colors out of a photo or logo as HEX codes.", ("Extract Colors from Image", "/extract-colors-from-image/"),
   [("Add the image", "Open [Extract Colors from Image](/extract-colors-from-image/) and choose a photo, screenshot or logo."),
    ("Read the palette", "The tool lists the dominant colors with their codes. Click or copy a code. For one exact pixel use the [Image Color Picker](/image-color-picker/)."),
    ("Use the colors", "Paste the HEX codes into your design tool, CSS or game engine. Use the [Color Converter](/color-converter/) to switch between HEX, RGB and HSL, and the [contrast checker](/contrast-checker/) to make sure text stays readable.")],
   [("The colors look different in my design tool", "Screens and color profiles vary. Compare the codes, not how they look on two screens."),
    ("I need exactly five colors", "Use the [color palette generator](/color-palette-generator/) and start from the color you like best.")])

_g("how-to-rotate-or-flip-an-image", "How to rotate or flip an image", IMG, 2,
   "Fix a sideways photo or mirror an image.", ("Rotate & Flip Image", "/rotate-flip-image/"),
   [("Open the image", "Go to [Rotate & Flip Image](/rotate-flip-image/) and add your file."),
    ("Choose the change", "Rotate by 90°, 180° or 270°, or flip horizontally or vertically. Horizontal flip creates a mirror image."),
    ("Save", "Download the result. If a photo looks right on your phone but sideways elsewhere, saving a rotated copy fixes the orientation.")],
   [("Text is mirrored after flipping", "That is expected. Flip only photos, or flip back."),
    ("The picture is still sideways in some apps", "Some apps ignore the orientation tag. A saved rotated copy solves it.")])

_g("how-to-compare-two-images", "How to find the difference between two images", IMG, 3,
   "Spot changes between two screenshots, designs or photos.", ("Image Difference Checker", "/image-difference-checker/"),
   [("Add both images", "Open the [Image Difference Checker](/image-difference-checker/) and load the **before** and **after** image. Use images of the same size for the cleanest result."),
    ("Read the difference", "The tool highlights where the pixels differ. Look for the highlighted areas to find what changed, such as a moved button or a different color."),
    ("Use it", "Check a design handoff against the built page, compare two renders, or confirm that a compression did not change an image too much.")],
   [("Everything is highlighted", "The images have different sizes or one is shifted a pixel. Crop both to the same area and size first."),
    ("No difference is shown for a tiny change", "A very small color shift can fall under the tool's threshold. Compare at 100% zoom as well.")])

_g("how-to-make-a-favicon", "How to make a favicon for your website", IMG, 3,
   "Turn a logo or image into the small icon browsers show on tabs.", ("Favicon Generator", "/favicon-generator/"),
   [("Prepare a square image", "Start with a simple square logo, at least 256×256. Complex pictures become mush at 16 pixels, so use a bold shape or a letter."),
    ("Generate the icons", "Open the [Favicon Generator](/favicon-generator/), add the image and create the icon files."),
    ("Add them to your site", "Upload the files to your site's root and link them in the `<head>`:\n\n`<link rel=\"icon\" href=\"/favicon.ico\">`\n\nClear your browser cache and reload to see it. Browsers cache favicons for a long time.")],
   [("The old icon still shows", "Hard-reload, or open the site in a private window. Favicons are cached."),
    ("It looks blurry", "Use a simpler design with high contrast, and provide a PNG version as well as ICO.")])

_g("how-to-edit-photos-online-free", "How to edit photos online for free without an account", IMG, 5,
   "Crop, adjust and add effects to your photos in the browser.", ("Photo Editor", "/photo-editor/"),
   [("Open your photo", "Go to the [Photo Editor](/photo-editor/) and add an image. The editing happens in the browser tab."),
    ("Make your edits", "Crop and straighten first, then adjust brightness, contrast and color, and add text or effects last. Making changes in this order avoids redoing steps. For one job only (crop, resize, rotate), the specific tools are quicker."),
    ("Export", "Download the result as JPG or PNG. Keep your original in case you want to start again.")],
   [("The export is too large", "Run it through the [Image Compressor](/guides/how-to-compress-an-image/)."),
    ("My edits disappeared when I closed the tab", "The editor works in the browser. Export before you leave the page.")])

_g("how-to-make-a-meme", "How to make a meme online without a watermark", IMG, 3,
   "Add top and bottom text to any image and download it.", ("Meme Maker", "/meme-maker/"),
   [("Choose an image", "Open the [Meme Maker](/meme-maker/) and upload an image."),
    ("Add your text", "Type the top and bottom text. Short lines work best, and white text with a dark outline stays readable on busy pictures."),
    ("Download and share", "Save the image and post it. There is no watermark added.")],
   [("The text is too long", "Shorten it, or reduce the font size."),
    ("The image is huge", "Resize it first with [Resize image](/guides/how-to-resize-an-image/).")])

_g("how-to-draw-on-an-image", "How to draw or annotate on an image", IMG, 3,
   "Mark up a screenshot or photo with arrows, circles and handwriting.", ("Draw on Image", "/draw-on-image/"),
   [("Add the image", "Open [Draw on Image](/draw-on-image/) and load your picture."),
    ("Draw", "Pick a color and brush size and draw. Use bright colors like red or yellow so your marks stand out from the picture. Undo or clear if you make a mistake."),
    ("Save", "Download the annotated copy. This is a great way to mark a bug in a screenshot for a teammate.")],
   [("Lines look jagged", "Draw slower or use a bigger brush, and use a tablet or stylus if you have one."),
    ("I want to add text", "Use the [Photo Editor](/guides/how-to-edit-photos-online-free/) for text, or [Meme Maker](/guides/how-to-make-a-meme/) for captions.")])

_g("how-to-trim-a-video", "How to trim a video online for free (no upload, no watermark)", VID, 3,
   "Cut the start and end off a video and export the part you want.", ("Video Trimmer", "/video-trimmer/"),
   [("Open the video", "Go to the [Video Trimmer](/video-trimmer/) and add your file. Processing happens in your browser tab, so the video is not uploaded."),
    ("Set start and end", "Scrub through the video to the right moment, then set the start and end points. Scrub frame by frame if you need to cut precisely."),
    ("Export", "Click export and download the trimmed clip. Long or high-resolution videos take longer, and the tab must stay open until it is finished.")],
   [("It runs out of memory", "Large 4K files can exceed what a browser tab can handle. Close other tabs, or try a lower-resolution version of the video."),
    ("I need to cut a part from the middle", "Trim twice into two clips and join them with [Join Videos](/guides/how-to-join-videos/).")])

_g("how-to-change-video-speed", "How to speed up or slow down a video", VID, 3,
   "Make a clip faster for a timelapse or slower for slow motion.", ("Video Speed Changer", "/video-speed-changer/"),
   [("Add the video", "Open the [Video Speed Changer](/video-speed-changer/) and choose your video."),
    ("Choose a speed", "Pick a multiplier. Values above 1 speed the clip up (2× is twice as fast), and values below 1 slow it down (0.5× is half speed). The audio is affected too, so mute it if the voices sound odd."),
    ("Export", "Download the new video. Slow motion from a normal 30 fps clip can look choppy, because there are no extra frames to fill in.")],
   [("Slow motion looks jerky", "Shoot at a higher frame rate next time, such as 60 fps or more, if your camera allows it."),
    ("The sound is high-pitched or low", "Changing speed also changes pitch. [Mute the video](/guides/how-to-mute-a-video/) and add new audio.")])

_g("how-to-mute-a-video", "How to remove the sound from a video", VID, 2,
   "Strip the audio track so you can share a silent clip or add your own music.", ("Mute Video", "/mute-video/"),
   [("Add the video", "Open [Mute Video](/mute-video/) and choose the file."),
    ("Remove the audio", "Run the tool. It saves a copy of your video without the audio track."),
    ("Check", "Play the download to confirm it is silent. Add your own audio later in the [video editor](/video-editor/).")],
   [("Still hear sound", "You may have played the original file. Check the file name of the one you opened."),
    ("The video quality dropped", "Muting should not re-encode much, but compare at full screen. Keep the original.")])

_g("how-to-join-videos", "How to join multiple video clips into one", VID, 3,
   "Combine clips in order into a single video file.", ("Join Videos", "/join-videos/"),
   [("Add your clips", "Open [Join Videos](/join-videos/) and add the clips. Use clips with the same resolution and frame rate for the smoothest result."),
    ("Order them", "Arrange the clips in the order you want them to play."),
    ("Export", "Join and download the result, then watch the transitions between clips. For titles, transitions and audio, use the [video editor](/video-editor/).")],
   [("A clip appears stretched or has black bars", "Clips with different sizes or aspect ratios get fitted. Resize them to the same shape first."),
    ("It fails on a very large file", "Trim the clips first with the [Video Trimmer](/guides/how-to-trim-a-video/) to reduce their size.")])

_g("how-to-record-your-screen", "How to record your screen in the browser", VID, 4,
   "Record your whole screen, a window or a tab with audio, and download the video.", ("Screen Recorder", "/screen-recorder/"),
   [("Start the recorder", "Open the [Screen Recorder](/screen-recorder/) on a desktop browser and click start. Your browser asks what to share: the entire screen, a window or a browser tab. Choose one, and tick the audio box if you want sound from the tab."),
    ("Record", "Do what you want to show, then stop the recording with the stop button in the page or the browser's sharing bar. Keep clips short, because long recordings create big files."),
    ("Download", "Download the recording as WebM, or MP4 where your browser supports it. Trim it with the [Video Trimmer](/guides/how-to-trim-a-video/).")],
   [("There is no sound", "Choose a browser tab and tick **Share tab audio** in the picker. System audio is not available in every browser or operating system."),
    ("Screen sharing is not available", "Phones and some browsers do not support screen capture. Use a desktop version of Chrome, Edge or Firefox.")])

_g("how-to-record-your-voice-online", "How to record your voice or audio in the browser", VID, 3,
   "Record a voice memo, narration or sound effect with your microphone.", ("Voice Recorder", "/voice-recorder/"),
   [("Allow the microphone", "Open the [Voice Recorder](/voice-recorder/) and allow microphone access when your browser asks. Nothing is uploaded."),
    ("Record", "Click record, speak close to the microphone in a quiet room, and click stop. A soft pillow-lined space cuts echo."),
    ("Save", "Play it back to check the level and noise, then download it. For game audio, convert or trim it in your audio editor before importing.")],
   [("The browser says the microphone is blocked", "Click the lock icon in the address bar and allow the microphone for this site."),
    ("The recording is too quiet or distorted", "Move to about a hand-width from the microphone and avoid shouting. Turn the system input volume down if it clips.")])

_g("how-to-record-with-your-webcam", "How to record a video with your webcam", VID, 3,
   "Record a short video from your webcam without installing anything.", ("Webcam Recorder", "/webcam-recorder/"),
   [("Allow the camera", "Open the [Webcam Recorder](/webcam-recorder/) and allow camera and microphone access."),
    ("Frame and record", "Check your framing and lighting on the preview, with a light in front of you and not behind. Click record and stop when you are done."),
    ("Download", "Save the video, and trim it with the [Video Trimmer](/guides/how-to-trim-a-video/) if there is dead time at the start and end.")],
   [("Black preview", "Another app may be using the camera. Close it and reload the page."),
    ("No sound", "Allow the microphone as well, and choose the right input in your browser's permission settings.")])
