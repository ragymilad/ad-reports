"""Download every creative thumbnail listed in all_imgs.py and shrink it to a small JPEG.

Run it on a machine that can reach facebook.com / fbcdn.net (links expire, so run soon after
pulling fresh ones):   python3 fetch_thumbs.py

Output: thumbs/<creative_id>.jpg  (max 360px wide, quality 72)
"""
import io, os, sys, urllib.request, concurrent.futures as cf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import all_imgs as A

try:
    from PIL import Image
except ImportError:
    os.system(f'"{sys.executable}" -m pip install --quiet pillow')
    from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbs")
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0"}


def grab(item):
    cid, url = item
    dest = os.path.join(OUT, f"{cid}.jpg")
    try:
        req = urllib.request.Request(url, headers=UA)
        data = urllib.request.urlopen(req, timeout=40).read()
        im = Image.open(io.BytesIO(data)).convert("RGB")
        if im.width > 360:
            im = im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS)
        im.save(dest, "JPEG", quality=72, optimize=True)
        return cid, "ok", os.path.getsize(dest)
    except Exception as e:  # keep going, report at the end
        return cid, f"FAIL {type(e).__name__}: {e}", 0


jobs = [(c, A.FB + t) for c, t in A.TOK.items()] + list(A.OLD_URLS.items()) + list(A.RAW.items())
with cf.ThreadPoolExecutor(6) as ex:
    res = list(ex.map(grab, jobs))
ok = [r for r in res if r[1] == "ok"]
print(f"{len(ok)}/{len(jobs)} ok, {sum(r[2] for r in ok)/1024:.0f} KB total")
for r in res:
    if r[1] != "ok":
        print(r)
