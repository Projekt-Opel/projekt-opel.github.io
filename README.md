# projektopel.de

Static website of Projekt Opel GmbH, served with GitHub Pages at https://projektopel.de (www.projektopel.de redirects there).

The site was moved here in December 2026 from the old IIS webserver (46.4.43.15). The files are the original HTML and images as served there. Changes made during the move:

- Links written as `http://www.projektopel.de/section=…` are now relative links.
- `section=service_agb.html` (linked in the footer, but missing on the old server) now forwards to `section=service_agb_garantie.html`.
- Added `404.html`, `sitemap.xml` (robots.txt already pointed to it), `CNAME` and `.nojekyll`.

## Editing

Edit the HTML files and push to `main`. GitHub Pages publishes the change within a minute or two.

## DNS (Hetzner Robot)

| Name | Type | Value |
|---|---|---|
| projektopel.de | A | 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 |
| projektopel.de | AAAA | 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153 |
| www | CNAME | projekt-opel.github.io. |

Mail records (MX, SPF, DMARC, mail.projektopel.de) are separate and are not used by the website.
