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
    fetch_thumbs.py      downloads + shrinks the thumbnails
    thumbs/thumbs_b64.json   embedded images used by the build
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
- Images are embedded inside the HTML (base64, from `thumbs/thumbs_b64.json`), so the report works offline and never expires.
- To refresh images for a new period: put new links in `all_imgs.py`, run `python3 fetch_thumbs.py` on a machine that can reach
  facebook.com (it writes `thumbs/*.jpg`), pack them into `thumbs/thumbs_b64.json` ({creative_id: data-URI}), then run `build_all.py`.
- Video / Reel thumbnails only come as 64px images from the Meta connector, so they look blurry. Their links expire within hours:
  fetch fresh ones from `ads_get_creatives` right before downloading.
- `build.py` and `build_nov.py` are helper modules; their own 20-ad reports are older versions.

## Next steps

1. Add TikTok and Snapchat for The Nouf Shop.
2. Add the other client accounts as new folders under `accounts/`.
