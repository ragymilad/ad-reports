# ad-reports

Superads-style "Top Ads by Spend" gallery reports (creative thumbnail + purchase funnel per ad).

**This repo is private. It holds client ad-account numbers, so do not make it public and do not publish it with GitHub Pages.**

## Layout

```
accounts/
  nouf/                  The Nouf Shop (Meta ad account 752815865670653, USD)
    template.html        report page (HTML/CSS/JS)
    all_ads_data.py      ad metrics pulled from Meta (1-18 Nov 2026)
    all_imgs.py          creative_id -> thumbnail link
    build_all.py         builds reports/nouf_all_ads_1-18_nov.html
    build.py, build_nov.py   helpers that hold the thumbnail links of the first 20 ads
    reports/             finished HTML reports
```

## Rebuild the Nouf report

```
cd accounts/nouf
python3 build_all.py
```

`build_all.py` checks that the sum of all ads equals the account-level totals from Meta
(spend 1857.84, 122 purchases) and stops if it does not.

## Notes

- Funnel rates are taken against landing page views, so they never exceed 100%. ROAS = purchase value / spend.
- Thumbnail links come from Meta and expire. Open a freshly built report in Chrome; if an image shows
  "Preview unavailable", rebuild with fresh links.
- Video / Reel thumbnails only come as 64px images from the Meta connector, so they look blurry.
- `build.py` and `build_nov.py` are helper modules; their own 20-ad reports are older versions.

## Next steps

1. Embed the images inside each HTML file so reports never break when Meta links expire.
2. Add TikTok and Snapchat for The Nouf Shop.
3. Add the other client accounts as new folders under `accounts/`.
