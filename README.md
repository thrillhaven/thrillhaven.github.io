# Thrillhaven site

The mini site for Thrillhaven, a free, unofficial, bring-your-own-disc build of Theme Park World and SimCoaster, forked from [tpw-port](https://github.com/ThemeParkWorldDecomp/tpw-port).

It is static HTML, one CSS file and a small script, with no framework and no build step. The published site is the `docs/` folder. Fonts are self-hosted, and the site loads nothing from other websites.

**Status: not published.** The repository is private at `thrillhaven/thrillhaven.github.io` (remote `origin`). GitHub Pages is off and nothing has been deployed. The gates below are still closed.

## View it locally

```sh
cd ~/dev/thrillhaven-site/docs && python3 -m http.server 8000
```

Open http://localhost:8000 and press Ctrl+C to stop the server when you're done. Opening the `.html` files straight from disk also works, except `404.html`, whose links start with the site address so they work from any missing path.

## Layout

| Path | What it is |
| --- | --- |
| `docs/` | The site: `index.html`, `install.html`, `faq.html`, `legal.html`, `404.html`, favicons, `robots.txt`, `.nojekyll` |
| `docs/assets/css/site.css` | The whole design system: tokens, light and dark, components |
| `docs/assets/img/` | Web images (AVIF, WebP and JPEG or PNG fallbacks) made from the art kit |
| `docs/assets/fonts/` | Bricolage Grotesque and Inter (SIL OFL 1.1, licence texts beside them) |
| `kit/` | Our own copy of the approved release-art kit v2.2, with its NOTES and licences. Not published |
| `scripts/import-kit.sh` | Copies the kit and makes the web images (needs `sips`, `cwebp` and `ffmpeg` with SVT-AV1) |
| `scripts/prepublish-check.sh` | The publish gate. It fails while anything is unready |
| `scripts/prepublish-selftest.sh` | Proves the gate catches planted problems and passes a clean copy |
| `PRODUCT.md` | Product facts the design work follows |

## Publish gates (owner decides each one)

1. **The owner approves publishing.** The `thrillhaven` organisation and the private repository `thrillhaven/thrillhaven.github.io` exist. Making it public and turning on Pages wait for that approval.
2. **Every placeholder is filled.** `sh scripts/prepublish-check.sh` ends with `PREPUBLISH: PASS` on `golive/prep`. Values in use: site `https://thrillhaven.github.io`, source `https://github.com/thrillhaven/thrillhaven`, version 0.1.0 shown as "Beta 1", file name `STP-TPW-Launcher-0.1.0-x86_64.AppImage` (Jason confirmed 12-18, existing name pattern).
3. **The download links point at the releases page.** They work once the Beta 1 pre-release exists, with the AppImage, `SHA256SUMS.txt` and the controller layout file attached.
4. **The legal text is still true of the released build.** Check it again against the legal review, section 7. The disc sentence uses that section's fallback wording until SimCoaster runs on its own.

## Deploy later (after the gates)

1. The repository `thrillhaven/thrillhaven.github.io` is the organisation site, served at the root, so `404.html` works.
2. Push `main`, then go to Settings, Pages and choose *Deploy from a branch*, with `main` and `/docs`.
3. For a custom domain, add `docs/CNAME`, set the DNS records, then replace `https://thrillhaven.github.io` in `docs/` and run the check with `SITE_ORIGIN` set to the new address.
4. Open the live pages at 390 and 1280 px in light and dark, test one share preview, and click every link once.

## Updating the art

The kit lives in `~/dev/.evidence/tpw-port/release-assets-v2-2026-12-18/`. Its top-level files are the final v2.2 set; ignore the `v2.0/` and `v2.1/` backups. After the kit changes, run:

```sh
cd ~/dev/thrillhaven-site && sh scripts/import-kit.sh
```

## Licence

Code GPL-3.0-or-later. Site text and Thrillhaven's art CC BY 4.0, © 2026 Jason Bowdach. Fonts SIL OFL 1.1. Platform icons Simple Icons, CC0. Full details are on `docs/legal.html`.
