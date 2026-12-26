from pathlib import Path
import re
base=Path('/mnt/data/portfolio_edit')
p=base/'index.html'
s=p.read_text()
# Better intro for work area
s=s.replace('<p class="work-intro"></p>', '<p class="work-intro">Explore each project to see its approach, key features, screenshots and live website where available.</p>')
# Insert screenshot gallery sections before each disclaimer (inside details-inner)
galleries={
'project-dreamwalk': '''<div class="project-gallery"><div class="gallery-heading"><span class="detail-label">PROJECT SCREENSHOTS</span><span class="gallery-hint">Add your own screenshots to the assets folder</span></div><div class="screenshot-grid"><figure class="screenshot-slot"><img src="assets/dreamwalk-homepage.jpg" alt="DreamWalk homepage screenshot"><figcaption>Homepage</figcaption></figure><figure class="screenshot-slot"><img src="assets/dreamwalk-collection.jpg" alt="DreamWalk collection page screenshot"><figcaption>Collection page</figcaption></figure><figure class="screenshot-slot"><img src="assets/dreamwalk-product.jpg" alt="DreamWalk product page screenshot"><figcaption>Product page</figcaption></figure><figure class="screenshot-slot"><img src="assets/dreamwalk-mobile.jpg" alt="DreamWalk mobile website screenshot"><figcaption>Mobile view</figcaption></figure></div></div>''',
'project-organic': '''<div class="project-gallery"><div class="gallery-heading"><span class="detail-label">PROJECT SCREENSHOTS</span><span class="gallery-hint">Add your own screenshots to the assets folder</span></div><div class="screenshot-grid"><figure class="screenshot-slot"><img src="assets/nethara-homepage.jpg" alt="Nethara Organics homepage screenshot"><figcaption>Homepage</figcaption></figure><figure class="screenshot-slot"><img src="assets/nethara-collection.jpg" alt="Nethara Organics collection screenshot"><figcaption>Product collection</figcaption></figure><figure class="screenshot-slot"><img src="assets/nethara-product.jpg" alt="Nethara Organics product page screenshot"><figcaption>Product page</figcaption></figure></div></div>''',
'project-hotel': '''<div class="project-gallery"><div class="gallery-heading"><span class="detail-label">PROJECT SCREENSHOTS</span><span class="gallery-hint">Add your own screenshots to the assets folder</span></div><div class="screenshot-grid"><figure class="screenshot-slot"><img src="assets/hotelsanda-homepage.jpg" alt="Hotel Sanda homepage screenshot"><figcaption>Homepage</figcaption></figure><figure class="screenshot-slot"><img src="assets/hotelsanda-rooms.jpg" alt="Hotel Sanda rooms or services page screenshot"><figcaption>Rooms / services</figcaption></figure><figure class="screenshot-slot"><img src="assets/hotelsanda-mobile.jpg" alt="Hotel Sanda mobile website screenshot"><figcaption>Mobile view</figcaption></figure></div></div>''',
'project-business': '''<div class="project-gallery"><div class="gallery-heading"><span class="detail-label">CONCEPT SCREENS</span><span class="gallery-hint">Use your own concept design images</span></div><div class="screenshot-grid"><figure class="screenshot-slot"><img src="assets/business-concept-home.jpg" alt="Business website concept homepage"><figcaption>Homepage concept</figcaption></figure><figure class="screenshot-slot"><img src="assets/business-concept-services.jpg" alt="Business website concept services page"><figcaption>Services concept</figcaption></figure></div></div>'''
}
# Each project article block: insert gallery before its disclaimer
for marker, gallery in galleries.items():
    start=s.index(f'<article class="project-card reveal" data-project>')
    # locate matching section based on known img filename after current cursor
    imgpos=s.index(f'assets/{marker}.svg')
    details_end=s.index('</div></div>', imgpos) if False else -1
    # Find disclaimer after this project image and insert directly before its paragraph
    disc=s.index('<p class="demo-disclaimer">', imgpos)
    s=s[:disc]+gallery+s[disc:]
# Replace the existing concept disclaimer text to keep it clear
s=s.replace('This is a concept preview only. It is not presented as completed client work.', 'This is a self-initiated concept preview, not completed client work. Keep this clearly labelled as a concept.')
# improve image alt labels for main demo visual (still clearly labelled)
s=s.replace('alt="Demo visual for a fashion footwear online store"','alt="Temporary visual preview for the DreamWalk footwear store"')
s=s.replace('alt="Demo visual for an organic products online store"','alt="Temporary visual preview for the Nethara Organics store"')
s=s.replace('alt="Demo visual for a hotel website"','alt="Temporary visual preview for the Hotel Sanda website"')
p.write_text(s)

# Append gallery and profile refinements to CSS
css=base/'style.css'
c=css.read_text()
c += '''\n\n/* Portfolio image and screenshot gallery improvements */\n.hero-profile {\n  width: 172px;\n  height: 188px;\n  max-width: 100%;\n  margin: 0 auto;\n  overflow: hidden;\n  border-radius: 5px;\n  border: 1px solid #b69cff55;\n  position: relative;\n  z-index: 2;\n  flex: 0 1 auto;\n}\n.hero-profile img {\n  width: 100%;\n  height: 100%;\n  display: block;\n  object-fit: cover;\n  object-position: center 25%;\n}\n.profile-placeholder { overflow: hidden; flex-shrink: 0; }\n.profile-placeholder img {\n  width: 100%; height: 100%; display: block;\n  object-fit: cover; object-position: center 25%;\n}\n.project-gallery { grid-column: 1 / -1; min-width: 0; margin-top: 8px; }\n.gallery-heading { display: flex; align-items: center; justify-content: space-between; gap: 14px; margin-bottom: 13px; }\n.gallery-hint { color: #77727e; font-size: 9px; text-align: right; }\n.screenshot-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 13px; }\n.screenshot-slot { min-width: 0; margin: 0; padding: 7px; background: #15151e; border: 1px solid rgba(255,255,255,.10); border-radius: 4px; }\n.screenshot-slot img { width: 100%; height: 190px; display: block; object-fit: cover; background: #201d29; border: 1px solid rgba(255,255,255,.06); }\n.screenshot-slot figcaption { padding: 8px 3px 2px; color: #aaa5b2; font-size: 10px; }\n.screenshot-slot.image-missing img { display: none; }\n.screenshot-slot.image-missing::before { content: "SCREENSHOT TO BE ADDED"; min-height: 190px; display: grid; place-items: center; padding: 15px; text-align: center; color: #8f879d; background: linear-gradient(135deg,#201d29,#15151e); border: 1px dashed rgba(182,156,255,.25); font-size: 9px; letter-spacing: .12em; }\n.detail-live { display: inline-flex; width: fit-content; align-items: center; gap: 8px; padding: 10px 13px; border: 1px solid rgba(182,156,255,.35); border-radius: 3px; }\n.detail-live:hover { background: rgba(182,156,255,.10); }\n@media (max-width: 700px) {\n  .hero-profile { width: 145px; height: 155px; }\n  .gallery-heading { align-items: flex-start; flex-direction: column; gap: 4px; }\n  .gallery-hint { text-align: left; }\n  .screenshot-grid { grid-template-columns: 1fr; gap: 10px; }\n  .screenshot-slot img, .screenshot-slot.image-missing::before { height: 190px; min-height: 190px; }\n}\n'''
css.write_text(c)

# Update JS with image fallback and safe project accordion
js=base/'script.js'
j=js.read_text()
j += '''\n\n// Show a styled placeholder when a portfolio screenshot has not been added yet.\ndocument.querySelectorAll(".screenshot-slot img").forEach((image) => {\n  image.addEventListener("error", () => {\n    image.closest(".screenshot-slot")?.classList.add("image-missing");\n  }, { once: true });\n});\n'''
js.write_text(j)

# README with precise screenshot filenames
readme='''PORTFOLIO UPDATE — SCREENSHOT SETUP\n\nReplace the contents of your website folder with the updated index.html, style.css, mediaqueries.css and script.js. Keep your existing assets folder.\n\nThe updated galleries are ready. Add your own screenshots into the assets folder using these exact filenames:\n\nDreamWalk.LK\n- dreamwalk-homepage.jpg\n- dreamwalk-collection.jpg\n- dreamwalk-product.jpg\n- dreamwalk-mobile.jpg\n\nNethara Organics\n- nethara-homepage.jpg\n- nethara-collection.jpg\n- nethara-product.jpg\n\nHotel Sanda\n- hotelsanda-homepage.jpg\n- hotelsanda-rooms.jpg\n- hotelsanda-mobile.jpg\n\nBusiness website concept\n- business-concept-home.jpg\n- business-concept-services.jpg\n\nScreenshot suggestions: capture the actual website at desktop width (around 1440 px) and use a separate mobile capture for the mobile view. Save as JPG or PNG, but if you use PNG, change the matching .jpg extension in index.html.\n\nUntil you add the images, the gallery displays a neat “SCREENSHOT TO BE ADDED” placeholder instead of a broken image. The existing demo preview images remain referenced in the project cards; keep your assets folder so those existing preview files and profile photos continue to load.\n\nLive links currently included: DreamWalk.LK and Hotel Sanda. Nethara has no live link added because a confirmed public URL was not supplied in the project files.\n'''
(base/'SCREENSHOT-SETUP.txt').write_text(readme)
