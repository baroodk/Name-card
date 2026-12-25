# Harvin's portfolio page: developer handoff

A static page. No build step, dependencies, cookies or trackers.

| File | What it is |
|---|---|
| `index.html` | The whole page: HTML, CSS and a small script |
| `preview.png` | Image shown when the link is shared (1200 x 630) |
| `qr/` | QR code for print and email. Opens `https://hs.kakr.ai/?from=qr`. Don't upload it |

## Put it online

1. Host both files in the root of `hs.kakr.ai`. Any static host works.
2. Add the DNS record your host gives you for the `hs` subdomain (usually a CNAME).
3. Turn on HTTPS and redirect HTTP to HTTPS. The copy and share buttons need HTTPS.
4. Forward `hs.eignum.ai` to `https://hs.kakr.ai/?from=eignum` with a 302 redirect, over HTTPS too. Don't host a second copy. Confirm first that we own eignum.ai; the main site is eignum.com, so use `hs.eignum.com` if not.
5. If the address changes, replace `https://hs.kakr.ai/` in the three marked places in the `<head>`.

## Confirm before launch

- [ ] **Business Health Score:** the button opens the eignum.com homepage. If the score has its own page, use that address (marked `EDIT` in the file).
- [ ] **Request a pilot:** `https://kakr.ai/contact?intent=pilot#contact-form` opens the pilot form with the extra `utm_` parameters in place.
- [ ] **Every other link** loads the right live page: kakr.ai, Newsroom, Trust Center, Google Cloud Marketplace, PTERI Score, X (@KAKRCO). The addresses were checked, but the live pages were not.
- [ ] **Logos:** both were redrawn as inline SVG. Compare them with the official KAKR and EIGNUM files, and swap those in if they differ.

## Good to know

- **Security policy:** a `<meta>` Content-Security-Policy blocks everything from other sites. It allows the inline script by its SHA-256 hash. If you edit anything between `<script>` and `</script>`, including spaces, update the hash. The browser console prints the new value when it doesn't match. Text, links and CSS are safe to edit.
- **Cloudflare or similar:** turn off features that inject scripts, such as Email Address Obfuscation, Rocket Loader and automatic analytics. The policy blocks them, and obfuscation would break the email link.
- **Where visitors come from:** links to kakr.ai and eignum.com carry `utm_source=harvin_links`. Opening the page as `/?from=x-kakr` adds `utm_content=x-kakr` to them. Analytics on those two sites can report on it.
- **Colors** are CSS variables at the top of the `<style>` block.

Recommended response headers (these can't all be set from inside the page):

```
Strict-Transport-Security: max-age=31536000
X-Content-Type-Options: nosniff
Content-Security-Policy: frame-ancestors 'none'
Cache-Control: no-cache
```

Use `Cache-Control: no-cache` for `index.html` so edits show right away. `preview.png` can be cached.

## After launch

- [ ] Open it on an iPhone and an Android phone, and inside the X app.
- [ ] Tap Share and Copy.
- [ ] Open `hs.eignum.ai` and check that it lands on `hs.kakr.ai`.
- [ ] Scan the QR code before anything is printed.
- [ ] Post the link in a private message to check that the preview image appears.
