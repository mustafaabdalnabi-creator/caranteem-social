# CarAnteem brand kit (for the content assistant)

## Who we are
CarAnteem (كارانتيم): Jordanian app for original car parts and engine-oil packages.
Core promises: original parts, matched to the car's chassis number (VIN) before shipping,
cash on delivery, delivery to all 12 governorates, a team ready to answer on WhatsApp (0785040907).
App download link: caranteem.com/download.php?q=1  ·  Instagram account id (Windsor): 17841474348741895

## Look
- Colors: red #C8102E (accent variants #D0102C / #E0153A), black #0B0B0E / #111114, white, soft gray #8E8E96 and paper #F7F6F3.
- Font: Tajawal (weights 500/700/800/900), files in node_modules/@fontsource/tajawal/files.
- Logo: logo_w.png (white; on light backgrounds use the SVG filter in the templates to turn it black). App icon = emblem.png on a red rounded square — app-icon use only (e.g. a phone screen). Do NOT put the red square on end cards or covers: the real logo is never red; end cards use logo_w.png alone (Mustafa, 23/11).
- On white/light reels and covers the logo must be FULL solid black (Mustafa, 24/11): use the filter values "0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 3 0" (black + alpha x3), not the old soft-gray one.
- Care products (قسم العناية: brake fluid c_brakefluid, carb cleaner c_carb, ...): VIN matching does NOT apply to them. End with «اسألنا عنه أو اطلبه من التطبيق بقسم العناية» instead of «مطابق برقم الشاصي» (Mustafa, 7/12).
- Wording: say «فحمات البريك» / «فحمات», never «تيل» (Mustafa, 24/11).
- Rotate the dominant color daily: white -> red -> black -> white ... (check the last published post).
- Vertical 1080x1920 for reels; keep text inside the centre (y 285-1635) so the 4:5 feed crop never cuts it.

## Voice
Jordanian Arabic, short, confident, a little provocative, never insulting. Value before price.
Hooks that worked: questions to the driver, "مش لأي حدا", "كارانتيم مش صفحة فيسبوك", 3-question checklists, myth/fact.

## Templates (each is a page with window.TOTAL and frame(t); copy and change the scene list)
- ikea.html: kinetic typography, red/white cuts on the beat, echo words, flying products (owner's favourite style).
- investigation.html: white paper, typewriter, magnifying lens, red stamps.
- cinematic.html: dark premium, product spotlight shots, big statements.
- app_character.html (+ man2.js): ordinary guy next to a giant phone with real app screens (s1/car/cats/brk/done/s3/s5.jpg).
- motion_tips.html, questions_black.html: numbered tips on black.
Products (transparent PNG): o_tot (Totachi), o_shell (Shell Helix 1L, from Mustafa 29/11), sf (Senfineco), c_lm (Liqui Moly), o_kixx, o_valv, o_ofilt/o_afilt (filters), c_ak/c_ate/c_textar (brake pads), c_denso2/c_he/c_mobis (plugs), c_inj (injector cleaner), c_mos.
Never redraw or invent product packaging, logos or certifications; use these images as they are.

## Motion styles library (added at Mustafa's request, 27/12)
Six reusable styles, each a 9:16 demo page in CarAnteem identity (style_*.html, shared fx.css + fx.js: define SC=[[beats,fn(lt,t)],...], call FX.run(SC,BPM)).
Render/preview exactly like the reels (node shot.js / node render.js). Copy the file, change the scenes, keep text in y 285–1635, facts only from this file.
Rotate styles too: don't use the same style two posts in a row.
- 01 Kinetic Typography «جملة قوية» – style_kinetic.html: scrolling word-wall background, one word slammed per beat (colour flips), stacked statements. ikea.html is the older variant.
- 02 Bento Grid «مميّزات منتج» – style_bento.html: rounded tiles drop in staggered, counters count up, camera zooms into one tile at a time. Best for features / why-us / numbers.
- 03 Paper Collage «قصة براند» – style_collage.html: paper grain, torn-paper labels, cut-out product stickers with white border, tape, notes crossed out, red stamp. Best for brand story (real facts only, never invent a founding story).
- 04 Documentary Map «أرقام ومسافات» – style_map.html: dark documentary map of Jordan (stylised outline, always labelled «خريطة توضيحية»), routes drawn from Amman to the 12 governorates with a counter and a red name pill. Never print distances/times unless verified.
- 05 3D Glass «إبهار بصري» – style_glass.html (HTML, not SVG): frosted-glass cards in CSS 3D over moving red/white light blobs, product PNG pops out of the glass, cards fan out at the end. Best for packages / product hero.
- 06 Doodle Sketch «شرح أداة» – style_doodle.html: dotted paper, hand-drawn wobbly strokes that draw themselves, marker highlight, circles/arrows around app buttons. Best for how-to (ordering in the app, where to find the VIN...).

## Video engines (added at Mustafa's request, 27/12)
Main pipeline stays: page with frame(t) -> node render.js -> ffmpeg mux (fastest, all templates use it).
Optional engines, install per session with `bash engines/setup.sh` (uses Playwright's Chromium, no downloads outside npm):
- Remotion (React video): engines/remotion, edit src/index.jsx, render `node render.mjs out.mp4`. Use for data-driven/templated series.
- HyperFrames (HeyGen, HTML -> MP4): engines/hyperframes; `npx hyperframes init NAME --example blank --resolution portrait --non-interactive --skip-skills`, then `npx hyperframes render -o out.mp4` (set PUPPETEER_EXECUTABLE_PATH to the Chromium path). Has `beats` (beat detection) and `audio` (where hits land) for syncing cuts to music.
- FFmpeg: installed (cut, trim, mux, loudnorm, covers).
- Whisper (voice -> Arabic captions) and yt-dlp (download reference reels): NOT available here, the cloud network blocks huggingface.co / openaipublic.azureedge.net (Whisper models) and YouTube/Instagram (yt-dlp). Need those domains allowed in claude.ai Settings > Capabilities. Downloaded reels are references only: never reuse other accounts' footage, audio or designs.

## Music
Never reuse the previous reel's track. Generate a new one with python (numpy/scipy) by adapting one of
music_house.py, music_detective.py, music_dark_cinematic.py, music_pop.py (change BPM, key, cut times, seed).
Mux: ffmpeg -i silent.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5" -c:a aac -shortest out.mp4

## Facts you may use (verified)
15,000+ customers · 30,000+ orders delivered · 25,000+ cars saved in the app garage (updated by Mustafa, 25/11; replaces 3,400 / 5,000 / 15,800) · packages: Totachi 30.90 JD, Liqui Moly 44.90,
Senfineco 39.90, Shell 24.90, Valvoline 28.90, Kixx 29.90 (4L + oil filter + air filter + delivery). Oil change every ~5 months.
Black Friday offer (approved by Mustafa 25/11), valid 27/11 to 30/11 only:
- any oil package (all brands) -> free Senfineco (German) fuel injector cleaner as a gift (image: c_inj.png)
- 20% off all spark plugs · 20% off brakes (to confirm: all brake brands? automatic in app or a code?)
Do not invent any other number, price, discount or claim. Do not show competitor names or logos.

## Rules
- Never publish anything without Mustafa's explicit approval of that exact post.
- Never use customer names, phones, emails or screenshots without written consent.
- Render with: node render.js <page.html> silent.mp4 ; previews: node shot.js <page.html> 1 5 9 ...
