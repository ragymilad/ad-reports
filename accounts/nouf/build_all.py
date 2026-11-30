import json, re, sys
sys.path.insert(0, ".")
from all_ads_data import ROWS, CAMP
from all_imgs import FB as FB2, TOK, RAW

# constants / tokens for the first 20 creatives (already verified earlier)
src = open("./build_nov.py", encoding="utf-8").read().split("# name, status, campaign")[0]
ns = {}
exec(src, ns)
d, V2, V11, V18 = ns["d"], ns["V2"], ns["V11"], ns["V18"]

OLD = {
 "1807411133714847": d("1807"), "1455814586683175": d("1455"), "982029481638977": d("9820"),
 "1680868226943012": d("1680"), "1688891978984044": V2, "1591616469095549": d("1591"),
 "1431467299147545": d("1431"), "2595824017569536": d("2595"), "1109945435142390": d("1109y"),
 "3937975316343045": V11, "1109375871457386": d("1109x"), "1014209575050099": d("1014"),
 "998736279220189": d("998"), "1107709235510861": d("1107"), "1144595008123904": d("1144"),
 "29533858312876155": d("2953"), "2181644249388614": d("2181"), "1000765306407960": V18,
 "1116135137899733": d("1116"), "1734779224290718": d("1734"),
}

import os
B64 = json.load(open("thumbs/thumbs_b64.json")) if os.path.exists("thumbs/thumbs_b64.json") else {}

def img_for(cid):
    if cid in B64: return B64[cid]  # embedded copy: never expires
    if cid in OLD: return OLD[cid]
    if cid in TOK: return FB2 + TOK[cid]
    if cid in RAW: return RAW[cid]
    raise KeyError(cid)

def kind(name):
    n = name.lower()
    if "reel" in n: return "Video"
    if "carousel" in n: return "Carousel"
    if "image" in n: return "Image"
    return "Post"

for t in TOK.values():
    assert re.fullmatch(r"AQ[A-Za-z0-9_-]{150}", t), t

keys = ["name","status","camp","type","img","spend","imp","cpm","ctr","clicks","lpv","atc","ic","pur","val","plays","thru"]
rows = []
for (name, st, c, cid, spend, imp, ctr, clk, lpv, atc, ic, pur, val, plays, thru) in ROWS:
    name = re.sub(r"\s+", " ", name).strip()
    camp = CAMP[c].replace("Conv | ", "", 1).replace("*", "")
    if plays and thru is None: thru = 0
    rows.append(dict(zip(keys, [name, st, camp, kind(name), img_for(cid), spend, imp,
        round(spend / imp * 1000, 2), ctr, clk, lpv, atc, ic, pur, val, plays, thru])))

assert len(rows) == 89 and all(r["img"] for r in rows)
assert [r["spend"] for r in rows] == sorted([r["spend"] for r in rows], reverse=True)
S = sum(r["spend"] for r in rows); P = sum(r["pur"] for r in rows); V = sum(r["val"] for r in rows)
assert abs(S - 1857.84) < 0.01 and P == 122 and abs(V - 11583.25) < 0.05, (S, P, V)  # == account-level totals from Meta
print("ads", len(rows), "spend", round(S, 2), "purchases", P, "value", round(V, 2), "ROAS", round(V / S, 2), "CPA", round(S / P, 2))
print("zero-purchase ads", sum(1 for r in rows if r["pur"] == 0), "spend on them", round(sum(r["spend"] for r in rows if r["pur"] == 0), 2))

page = open("./template.html", encoding="utf-8").read()
def rep(a, b):
    global page
    assert a in page, a
    page = page.replace(a, b)
rep("top 20 ads by spend", "all 89 ads with spend &gt; $0 (totals match the account total)")
rep("r.cvr=r.pur/r.lpv*100;", "r.cvr=r.lpv?r.pur/r.lpv*100:0; r.atcr=r.lpv?r.atc/r.lpv*100:null; r.icr=r.lpv?r.ic/r.lpv*100:null;")
rep("ATC ${fmt(r.atc/r.lpv*100,0)}%", "ATC ${r.atcr==null?'—':fmt(r.atcr,0)+'%'}")
rep("IC ${fmt(r.ic/r.lpv*100,0)}%", "IC ${r.icr==null?'—':fmt(r.icr,0)+'%'}")
page = page.replace("__RANGE__", "1–18 Nov 2026").replace("__DATA__", json.dumps(rows, ensure_ascii=False))
assert "__RANGE__" not in page and "__DATA__" not in page
open("reports/nouf_all_ads_1-18_nov.html", "w", encoding="utf-8").write(page)
print("written", len(page), "| embedded images", sum(1 for r in rows if r["img"].startswith("data:")), "of", len(rows))
