#!/bin/sh
# Run before publishing: fails if any __PLACEHOLDER__ is left.
if grep -rn "__[A-Z_0-9]*__\|TEMPORARY-NOINDEX" index.html robots.txt sitemap.xml; then echo "Placeholders or the temporary noindex tag remain."; exit 1; else echo "All filled."; fi
