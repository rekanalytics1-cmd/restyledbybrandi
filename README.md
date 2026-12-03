# Restyled by Brandi website

A one-page site for Restyled by Brandi, a hair salon in Gretna, Nebraska. Booking goes to https://brandisharp.glossgenius.com/

## Files
- index.html: the whole site (services, prices, hours text, FAQ, and the hidden Google business data)
- robots.txt, sitemap.xml: for search engines
- check_placeholders.sh: run before launch to find anything left unfilled
- GOOGLE_BUSINESS_PROFILE_CHECKLIST.md: steps for her Google profile

## Before launch
Fill in these placeholders in index.html, robots.txt and sitemap.xml:
- __DOMAIN__ (the final domain, no https://)
- __PHONE_E164__ (for Call now buttons, e.g. +14025551234) and __PHONE_DISPLAY__ (e.g. (402) 555-1234)
- __STREET__ and __ZIP__ (or remove the address lines if she works from home)
Then remove the TEMPORARY-NOINDEX line in index.html and run ./check_placeholders.sh.

## Changing services or prices
Edit index.html directly. A service appears in two places: the visible price list (search for the service name) and the hidden JSON-LD business data near the top (the "makesOffer" list). Change both so they match.
