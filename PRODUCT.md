# Product

<!-- impeccable:product-schema 1 -->

Written 2026-12-17 from the owner's brief, which a coordinating session passed on. No interview was held. Lines marked (inferred) are the author's reading of the brief and still need the owner to confirm them.

## Platform

web

## Stack

Static HTML, one CSS file and a little vanilla JS. No framework and no build step. It is hosted on GitHub Pages under the `thrillhaven` organisation, with a custom domain to come later. It makes no third-party requests: fonts are self-hosted and there are no trackers, analytics, CDNs or embeds.

## Users

People who owned Theme Park World / Sim Theme Park, or SimCoaster (Theme Park Inc), still have the disc and want to play it again on a Steam Deck. Later they will be able to play on a Mac or a Windows PC. (inferred) Most of them arrive from a link in a forum, Reddit or Discord thread, often on a phone, and decide in under a minute whether to download.

## Product Purpose

Thrillhaven is a free, unofficial, bring-your-own-disc build of those games for modern hardware. It is a fork of the community project tpw-port. This first test build is a Steam Deck / Linux AppImage that adds touch controls and a frame-rate setting. The site explains what the build is, helps people install it, and states the legal position plainly. It succeeds when a disc owner gets the build running, and when a rights holder can find the contact route and the exact terms within seconds.

## Positioning

It is free, it ships no game files, and you import your own disc. It is built on tpw-port, which gets the credit. Its own additions are touch controls and frame-rate settings, with controller support, widescreen and a modern renderer on the roadmap. It is honest about being untested: nobody has run it on a real Deck yet.

## Operating Context

- Install flow: download the AppImage, make it executable, add it to Steam as a non-Steam game, import your discs in the launcher, and optionally load the untested Steam Input layout.
- The data folder on Linux is `~/.local/share/STP-TPW Launcher`. The log is at `logs/launcher.log`.
- Supported discs come from the tpw-port README "What you need" table plus the release notes draft. The SimCoaster editions and the PS2 disc are still unconfirmed.

## Capabilities and Constraints

- Roadmap. Next: controller support, widescreen and Steam Deck layout, first-run import screen, Mac and Windows builds. Later: modern renderer, smooth motion. Investigating: SimCoaster standalone. PlayStation and PS2 content is planned.
- Licence: code is GPL-3.0-or-later and art is CC BY 4.0. The copyright holder is Jason Bowdach personally.
- The legal wording is fixed (legal review, section 7) and goes in verbatim.
- Never write: remaster, remastered, HD, definitive, abandonware, "bypasses no DRM", "nothing is cracked", "100% legal", "open source" for the whole product, where to get the game, donation links, PixelTools branding, em dashes. Never name or imply a studio in the jokes.
- Open placeholders, not to be invented: download URL, version, contact address, SimCoaster editions, PS2 disc.

## Brand Commitments

- Name: Thrillhaven (working name). Tagline (approved): "Bring your own disc. Build your park again."
- Voice: dry, deadpan, light park-management comedy, as in the release notes draft. The legal and rights-holder text stays plain and exact, with no jokes in it.
- Visual kit v2, owner-approved: a lit, original 3D sunset park, navy glass panels, a Bricolage Grotesque wordmark whose i is dotted with a coral ride bulb, Inter body text and one coral accent (#ff5b3a). Every key-art image is captioned "Illustration, not in-game footage". Do not invent a new look.

## Evidence on Hand

- Kit art: header, social preview, cards, roadmap strip, dividers and buttons (`assets/img/`, copied from the release-assets-v2 kit).
- No game screenshots, game art or EA art, now or ever. There are no testimonials, user counts or performance measurements, so none may be made up.

## Product Principles

1. Honest before exciting: untested is said plainly, and "coming soon" carries no link.
2. Credit upstream prominently.
3. Legal text stays exact and has no comedy near it.
4. Lightweight and private: no third-party requests.

## Accessibility & Inclusion

WCAG AA contrast, visible keyboard focus, semantic landmarks, alt text, prefers-reduced-motion and prefers-color-scheme honoured, and layouts that work from 360 px to 1920 px.
