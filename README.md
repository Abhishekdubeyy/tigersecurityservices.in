# Tiger Security Services website
Static site (HTML/CSS/JS). Upload this folder to GitHub and enable GitHub Pages (Settings > Pages > main branch, root).
Preview locally: `python3 -m http.server` then open http://localhost:8000
Set your domain (run inside this folder): `python3 tools/set_domain.py https://www.yourdomain.com`
## Fill in before launch
- Office hours; guard training and verification details; replacement and start times in the FAQ
- Armed guard and cash van licence wording in the FAQ
- The three "Tiger at work" clip captions (or replace with real footage)
- Confirm the ISO 9001 certificate year and the Copyright Act registration number/date
- Confirm the pincode 400059 and "Andheri (East)" in the address
## Notes
- Enquiry forms show a layout-only message. Connect a form service (Formspree, Web3Forms) before launch.
- The India map is a schematic tile map, not a survey map.
- The client list is deliberately hidden.
- The (R) mark implies a registered trademark. Use it only if the name is registered under the Trade Marks Act; otherwise use TM.
- Regenerate index.html from source: `python3 source/build_site.py source/site-source.html .`

- Photos are in images/. They look AI-generated; replace them with real photos of your own guards and sites when you have them (same file names).
