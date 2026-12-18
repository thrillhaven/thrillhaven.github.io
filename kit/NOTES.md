# Thrillhaven release-page art, v2 (2026-12-17)

Second pass at the GitHub release kit. v1 (`../release-assets-2026-12-18/`) is untouched. Nothing here is published, committed or uploaded, and no file went to an outside service. All rendering ran locally in headless Chrome.

## v2.2 final art pass (2026-12-17), changes vs v2.1. THESE TOP-LEVEL FILES ARE FINAL

`v2.1/` holds a full copy of the previous pass, and `v2.0/` the one before it. Neither backup folder is for publishing.

| Fix | v2.1 | v2.2 |
|---|---|---|
| In-game UI legibility (device cards) | Chips at 13.5 px and popover options at 13 px in the 800x400 card, about 7 px on the page | Fewer, bigger elements. Touch: only a Cancel and a Place chip, at 23 px bold on 46 px pills with 36 px kit glyph discs, centred along the bottom of the screen, plus a 54 px finger ring on Place. Frame rate: a "60 fps" counter at 22 px and a "Frame rate limit" popover (title 21 px, options 22 px bold on 40 px tiles): Display (selected), Max, 90 / 60, 45, 40, 30. That is about 11 to 12 px at the page's 50% card width (checked at 416 px wide) |
| Card text sizes | Device cards had a narrower panel (title 32, caption 20) than the coming-soon cards (38, 25) | One panel for all four cards: 264 px wide, tag 17 px, title 34 px, caption 21 px, note 15 px. The device sits at x 294 and the coming-soon line art moved left to match |
| Header water streaks | Dark and light horizontal smears in the lower-left water | `scene.js` water shader: near the camera, ripple distortion is cut to 20%, normals are softened and the reflection is reduced to 15%, with a faint open-water texture instead. Distant water and the horizon are unchanged. All plates re-rendered, so the hero, social, strip and game views all have the calmer near water |

Checked after the pass: all four cards at 416 px (about the page's card width), the full mock page on #ffffff and #0d1117 (`checks/release-page-light-dark.png`), the social image at 600 px and the header at a 358 px phone width (`checks/social-600-and-header-phone-358.png`). The social PNG is 944,718 bytes, under GitHub's 1 MB limit.

Still not perfect: the "Illustration, not in-game footage" note on the device cards renders at about 8 px at page width (it is a disclaimer, so I kept it small). A few thin bright lines remain in the far-left water of the header, much fainter than in v2.1.

## v2.1 polish (2026-12-17), changes vs v2.0 (superseded by v2.2)

`v2.0/` holds a complete copy of the files as they were before this pass: outputs, source and plates. Everything else in this folder is now v2.1.

| What | v2.0 | v2.1 |
|---|---|---|
| Touch controls card screen | Kit mockup: a flat green grid | An emulated park: a new gameplay-style 3/4 view of the same 3D park (`plates/game-touch.png`) with a translucent teacup-ride placement ghost on a glowing footprint. Over it, in the kit's navy and gold: **Cancel** and **Place** confirm chips (kit `cancel.svg`/`confirm.svg` glyphs) and a finger-touch ring on Place |
| Frame rate card screen | Kit mockup: a purple list on a dim page | An emulated park (`plates/game-fps.png`: wheel, paths, pier, duck boats, water) with a small **60 fps** counter top right and a compact **Frame rate limit** popover: Display (selected, check), Max, 90, 60, 45, 40, 30. These are the options listed in the release notes |
| Device | Small handheld, 71% scale, screen about 210 px | Larger generic handheld, screen 400x250 px on the 800x400 card. The right grip runs off the card. Plain d-pad and stick, no marks, no labels |
| Card disclaimer | None | "Illustration, not in-game footage" under a hairline in the Touch and Frame rate panels |
| Card backgrounds | Sharp scene views | All four cards use a blurred, navy-tinted scene, so the device screen (or line art) is the only sharp thing. Coming-soon cards get a cooler, cleaner tint (less muddy green and brown) |
| Deck download button | Steam glyph with a tiny Linux badge in the corner | Wider tile: Steam and Linux glyphs side by side, split by a hairline. Both read at 264 px display |
| Roadmap strip | Labels 22 px, items 26 px | Labels 25 px semibold, items 28 px, 52 px rows, tighter top spacing |
| Corner radii | 28 / 24 / 22 px source (about 15, 13 and 11 px displayed) | 22 / 22 / 24 px source, about 12 px displayed everywhere |
| Header tagline | Line height 1.22 | 1.28 |
| Plates | 7 | 9 (`game-touch`, `game-fps` added; `render.sh --plates` renders them) |

The gameplay views are new cameras in `scene.js` (`VIEWS.gameTouch`, `VIEWS.gameFps`). The ghost ride is drawn only with `ghost=1`, and that view also clears the trees from the lot, so the hero and the other plates are unchanged.

### design-review pass (skill run, adapted)

The skill grades native apps against the House Design Language checklist (`~/DesignLanguage/CONFORMANCE-CHECKLIST.md`). These are static marketing images, so most items are n-a: chrome, materials, motion, keyboard, VoiceOver, empty and loading states, SF Symbols, and system accent and semantic colours (a fixed brand accent is expected here). I applied the items that transfer and ran its lint idea over `source/*.html`:

- Lint: radii in use: 50% ×11, 12px ×3, 999px ×2, plus single uses of 28/24/22/18/16/15/13/8/6/3/2px. Weights per piece: header 500/600/780; cards 400/500/600 plus 700 inside the in-game UI; buttons 500/600; roadmap 500/600 plus 650.
- Flagged, then fixed: (1) frame radii differed once displayed. Fixed to about 12 px everywhere. (2) The roadmap label used weight 650, which the static Inter files render as 700, a third weight. Changed to 600. (3) The header tagline line height (1.22) was under the 1.3 guide for multi-line text. Raised to 1.28; I kept it under 1.3 because it is a two-line display tagline.
- Flagged, kept as identity or debt: the coral accent is also used decoratively (the i-bulb, the divider bulb, the status dot). That is brand identity, so not a failure. Odd spacing values (7, 13 px) are debt, n-a for one-off images. The 700 weight lives only inside the emulated game UI, which is a separate surface in the kit's own type.
- Passed: one hero (the header); light and dark both checked; hierarchy carried by size and weight; alt text suggested for every image.
- Scorecard (applicable items only): MUST 4/4 (light+dark verified, one hero, accent limited to primary, active and brand, type limited to two families). SHOULD 3/5 before fixes, 4/5 after (spacing scale is the open item). Result: conformant with debt, judged as a marketing surface, not an app.

### Still weakest (honest list)

1. **In-game UI is small at shipped size.** The cards show at about 50% of the page width, so the chips and the popover options render at about 7 px. They read as UI, but the words are hard to read. Making them truly legible would take a bigger device or a magnified callout.
2. **Device cards and coming-soon cards differ in panel type size.** The device cards' panel is narrower (title 32 vs 38 px), so the two card rows don't match exactly.
3. **Left water in the header** still has dark ripple streaks in the lower left. They come from the reflection's distortion; the scrim hides most of it.

## Point of view

v1 read as clip art: outlined vector shapes, a bubbly font, sticker badges and candy colours. v2 keeps the warmth and drops the cartoon finish. The model is key art for a stylised park game, lit the way it would be rendered now.

- **One world, lit once.** Everything sits in one original 3D scene: an island park at golden hour, with lights coming on and long soft shadows. Every image is a view of that scene, so the kit reads as one place.
- **Charm in the forms, polish in the light.** Shapes are soft, rounded and clay-like: big-headed guests, lollipop trees, giant food on the stall roofs, duck pedal boats, a lost balloon over the water. The light is modern: ambient occlusion, depth of field, haze, bloom on ride bulbs, reflections on the water and a light grade with fine grain.
- **Quiet type, one accent.** The type is white Inter on deep navy glass with thin hairlines. The only bold colour is signal coral (#ff5b3a). It is the coaster rail colour in the scene and is used once per piece: the i's tittle, the download arrow, the "Next" node, the divider bulb. Warm lamp gold is for light only, never for UI.
- **Honest.** A small "Illustration, not in-game footage" caption on the header. Coming-soon cards show line drawings over an out-of-focus background. No screenshots stand in for features that don't exist. The device screens show only our own UI kit renders.

References, used for direction only. Nothing was copied, traced or sampled, and no studio or product is named on any image: Two Point (Hospital, Campus, Museum) for rounded charm and guest humour; Planet Coaster and Parkitect key art for golden-hour light, depth and density; RollerCoaster Tycoon 3 and later promo art (RCT3, RCT Touch, RCT Adventures era) for how a lit park scene is framed around a lift hill and a wheel; Heroic, Sunshine, Moonlight and Cemu release pages for restrained launcher UI. **I did not browse these during this session.** The direction comes from prior knowledge of them, not from a fresh look (see "Not verified").

## Files and where each goes

Paths are relative to this folder. "@2x" files are twice their display size.

| File | Pixels | Where it goes |
|---|---|---|
| header-1600x800.png | 1600x800, transparent rounded corners | Top `<img>` of the release notes (width 100%). Also the README hero. Suggested alt: "Thrillhaven: an island theme park at sunset (illustration)" |
| social-1280x640.png | 1280x640, opaque, 959 KB | Repo Settings > Social preview (GitHub limit is under 1 MB) |
| social-1280x640.jpg | 1280x640, 156 KB | Fallback if GitHub rejects the PNG size |
| buttons/download-deck-active-{light,dark}@2x.png | 720x192 | Download row, Steam Deck and Linux, linked to the AppImage |
| buttons/download-mac-soon-{light,dark}@2x.png | 720x192 | Download row, macOS, no link this release |
| buttons/download-win-soon-{light,dark}@2x.png | 720x192 | Download row, Windows, no link this release |
| buttons/download-mac-active-*, download-win-active-* | 720x192 | Later, once those builds exist |
| buttons/download-deck-soon-* | 720x192 | Spare, not for this release |
| cards/card-touch-800x400.png | 800x400 | "What's in this build", left cell |
| cards/card-framerate-800x400.png | 800x400 | "What's in this build", right cell |
| cards/roadmap-1600x360.png | 1600x360 | Top of "Roadmap", above the tables |
| cards/card-controller-800x400.png | 800x400 | Roadmap, under the strip ("Coming soon") |
| cards/card-renderer-800x400.png | 800x400 | Roadmap, under the strip ("Coming soon") |
| dividers/divider-{light,dark}-1600x24.png | 1600x24, transparent | Between sections |
| checks/*.png | various | My checks only, not for publishing |

The `<picture>` markup from the v1 NOTES works unchanged, because the file names are the same. Buttons and dividers have light and dark versions. The header, social image, cards and roadmap are opaque inside rounded corners, so one file works on both themes.

## Copy on the images

All owner-supplied unless marked:
- Header: "Thrillhaven", "Bring your own disc. Build your park again." (set on two lines), plus two small labels I added: "Free and unofficial" and "Illustration, not in-game footage".
- Cards: Touch controls, "Tap, drag, pinch. Confirm before you build." / Frame rate, "30 to 90 fps. Your Deck is doing its best." / Controller, "Bumpers rotate. The stick gets a job." / Modern renderer, "Better light. The original stays the default." Tags: "In this build" (mine) or "Coming soon".
- Buttons: platform name, file type (AppImage, dmg, zip) and a "Coming soon" tag. No jokes.
- Roadmap: lane titles Next, Later, Investigating, and the bold item names copied exactly from the Roadmap section of `release-notes-draft-2026-12-18.md`: Controller support; Widescreen and Steam Deck layout; First-run import screen; Mac and Windows builds; Modern renderer; Smooth motion; SimCoaster on its own.
- No em dashes. None of the words remaster, remastered, HD or definitive appear in any source file or image (checked with grep).

## What each image is made of

| Element | Source |
|---|---|
| Park scene (island, coaster, wheel, drop tower, carousel, stalls, guests, trees, boats, water, sky) | `source/scene.js`: procedural three.js geometry written for this project. No models, textures or images are loaded. Golden-hour gradient sky, sun with soft shadows, sky-lit ambient, reflective water, then GTAO, bokeh depth of field, bloom and a grade pass |
| Scene plates | `source/plates/*.png`, rendered at 2x from scene.js (hero, social, plaza, wheel, lift, dusk, strip) |
| Wordmark | Bricolage Grotesque (variable, opsz 48, weight 780), tracking -0.02em. The i is a dotless i, and its tittle is a lit coral ride bulb drawn in CSS |
| Handheld device on two cards | Drawn in CSS in `card.html`. It is a generic handheld with no brand marks, no button labels and no real product's details |
| Device screens (v2.1) | Our own emulated park: `plates/game-touch.png` and `plates/game-fps.png` from `scene.js`. The in-game UI is drawn in HTML in the kit's colours (tokens.json), with the kit's own `confirm.svg` and `cancel.svg` glyphs (copied into `source/kit-glyphs/`). It is not footage of the game, and the cards say so. (v2.0 used kit mockup renders; they are still in `source/kit-screens/` but are no longer used) |
| Controller and sun line art | Our own SVG line drawings in `card.html`. They are not screenshots |
| Platform glyphs | Simple Icons 16.41.0 (CC0): `steam` with a small `linux` badge on the Deck button, `apple` on macOS |
| Windows glyph | Our own plain monitor outline. Simple Icons has no Windows glyph, and no Microsoft logo is used |

No EA or Bullfrog art, logos, screenshots or names appear on any image.

## Fonts and licences

- **Bricolage Grotesque** (variable, opsz+wght, latin), SIL OFL 1.1, © 2022 The Bricolage Grotesque Project Authors. From npm `@fontsource-variable/bricolage-grotesque`. `source/fonts/bricolage-grotesque-latin-opsz-normal.woff2` + `OFL-BricolageGrotesque.txt`.
- **Inter** (400/500/600/700, latin), SIL OFL 1.1, © The Inter Project Authors. From npm `@fontsource/inter`. `source/fonts/inter-latin-*.woff2` + `OFL-Inter.txt`.
- **three.js** r170, MIT. `source/vendor/three/` (with LICENSE). Used only to render the plates.
- **Simple Icons** 16.41.0, CC0 1.0, copied from v1 with LICENSE.md and DISCLAIMER.md. CC0 covers the icon files only. **The Steam, Linux and Apple logos remain trademarks of Valve, the Linux Foundation and Apple**, and Simple Icons' disclaimer asks users to follow each brand's guidelines.
- The fonts and three.js were fetched from the npm registry (download only) on 2026-12-17. The OFL texts travel with the fonts. The PNGs carry no font-licence obligation.

## How to re-render

```sh
cd ~/dev/.evidence/tpw-port/release-assets-v2-2026-12-18/source
sh render.sh            # all PNGs from the existing plates (~15 s)
sh render.sh --plates   # also re-render the 9 3D plates first (~35 s on this Mac)
```

The script serves this folder on 127.0.0.1:8765 and uses the installed Google Chrome with the GPU (WebGL2 via Metal), so no network is needed. Scene controls: the `VIEWS` table at the bottom of `scene.js`, or URL overrides (`scene.html?view=hero&pos=x,y,z&tgt=x,y,z&fov=30&sunAz=92&sunEl=11&exposure=0.95`). Card copy lives in `CARDS` in `card.html` and the roadmap in `LANES` in `roadmap.html`. To drop the header caption, render `header.html?caption=0`. `release-page-preview.html` lays out the page on both GitHub backgrounds.

## Checked

- Every PNG rendered at its shipping size and looked at: header, social, all 12 buttons (1:1 and at 360 px), 4 cards, roadmap, dividers.
- A mock release page on #ffffff and #0d1117 at about GitHub's width (`checks/release-page-light-dark.png`), a 1:1 crop of buttons and cards (`checks/closeup-buttons-cards-1to1.png`), a card sheet (`checks/cards-sheet.png`), and the social image at 600 px with the header at a 358 px phone width (`checks/social-600-and-header-phone-358.png`). All regenerated for v2.1.
- Text sizes adjusted after the page check: card captions, tags, the button "Coming soon" tag and the header caption were too small at 30 to 50% display width and were enlarged.
- `render.sh --plates` run end to end: it reproduces every file.
- Sizes and modes: buttons, cards, roadmap, dividers and header are RGBA with transparent corners. Social is RGB at 959,109 bytes.

## Not verified

- I did not look at the reference pages or promo art this session. No web browsing was done, so the direction rests on prior knowledge.
- The images have not been seen on github.com. They were checked only in a local page copying GitHub's colours and width. Release bodies may not honour `<picture>` theme switching; if they don't, use the light buttons and dividers, which also read on dark.
- Whether each brand's guidelines allow these glyphs on a fan project's download buttons. Apple restricts third-party use of its logo. The owner chose Simple Icons; the Deck button shows the **Steam** glyph as briefed, not Simple Icons' separate `steamdeck` glyph (also in `simple-icons/`, a one-line swap in `button.html`).
- Cropping of the social image by other sites (1.91:1). Key content sits inside about 60 px, but this was not tested.
- At phone width (about 360 px) the header tagline renders at about 8 px. That is legible but small. Not checked on a device.
- Fine detail in the 3D scene (guest vignettes, the dropped balloon, duck boats) is mostly visible only in the card crops, not at header scale.
- v2.1: `design-review` was run; see its section above. `impeccable critique` was not run.
- Skills (v2.0 pass): `banner-design` was loaded and followed (exact sizes, inspect exports, record untested placements). `design-taste-frontend`, `impeccable`, `style-sampling`, `brand`, `icon-designer`, `ui-ux-pro-max`, `design-system` and `design-review` were **not** run, to stay within budget. Their checks were done by hand in the passes above, with no independent critique. `humanizer` was not run on the image words: almost all of them are owner-supplied, and the three labels I added ("Free and unofficial", "In this build", "Illustration, not in-game footage") are plain. This NOTES file was written plainly, also without the skill.

## What changed vs v1

| | v1 | v2 |
|---|---|---|
| Art | Flat outlined vector island | Lit, stylised 3D park (procedural three.js) with AO, depth of field, bloom, reflections, grade |
| Wordmark | Fredoka Bold, gold face, ink outline | Bricolage Grotesque, white, a coral ride-bulb tittle |
| Palette | Sky blue, candy gold, pink | Golden-hour scene, deep navy UI, one coral accent |
| UI | Bubble kit buttons, sticker badges | Matte and glass panels, thin hairlines, small crisp Inter |
| Header | Island plus a kit button tray | Scene plus wordmark and tagline on two lines, "Free and unofficial" label, illustration caption |
| Cards | Cartoon backgrounds, kit screenshots cropped at the edge | Scene views behind glass panels; kit screens inside a drawn handheld; coming-soon cards use line art over a blurred background |
| Buttons | Bubble pills | Matte tiles: navy active button with a coral download arrow; GitHub-toned "Coming soon" buttons |
| Roadmap | Coaster track with sticker chips | A thin timeline (solid coral for Next, solid for Later, dashed for Investigating) over a darkened panorama |
| Divider | Coaster rail stub | Fading hairline with one coral bulb |
| Copy | v1 card captions | Owner's new deadpan captions |
| Fonts | Fredoka (OFL) | Bricolage Grotesque + Inter (OFL) |

## Owner decisions

1. Keep the header caption "Illustration, not in-game footage"? I recommend yes, because the key art is 3D and the game is not. Remove it with `?caption=0`.
2. Deck button glyph: Steam (as briefed) or Simple Icons' `steamdeck` glyph.
3. The "Free and unofficial" label on the header (added by me), and the "In this build" card tag (mine).
