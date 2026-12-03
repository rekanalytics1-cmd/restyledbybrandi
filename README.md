# Restyled by Brandi website

Restyled by Brandi website, first version

Files: index.html, robots.txt, sitemap.xml, check_placeholders.sh, GOOGLE_BUSINESS_PROFILE_CHECKLIST.md

Fill these in (search for the double-underscore names) before publishing:
  __DOMAIN__         the final domain, e.g. restyledbybrandihair.com (no https://)
  __PHONE_E164__     phone for the Call now buttons, e.g. +14025551234
  __PHONE_DISPLAY__  phone as shown, e.g. (402) 555-1234
  __STREET__ __ZIP__ salon street address and ZIP (if she works from home, remove the address lines instead)

Run ./check_placeholders.sh to confirm nothing is left.
Booking link used everywhere: https://brandisharp.glossgenius.com/

Services and prices live in services.json (source: her GlossGenius services page, Nov 26, 2026).
To change them: edit services.json, then run: python3 build.py   (rebuilds the services section and the Google markup).


BEFORE LAUNCH: remove the TEMPORARY-NOINDEX meta line in index.html (it keeps Google from indexing the unfinished site).
