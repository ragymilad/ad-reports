import json

# reuse image constants/tokens from the first build script (everything above `def d`)
ns = {}
exec(open("./build.py", encoding="utf-8").read().split("def d(k)")[0], ns)
FB, V2, V11, T = ns["FB"], ns["V2"], ns["V11"], dict(ns["T"])

T.update({
 "998": "AQI6ER0RVH0myWYWPwFVRsVMYKjp6K7jADr0bNLGDQHYHWrbuQ_IunLCBmjNZNiDKlnmSaALRbOf2ZGxOULQIxAQxpwxvt2tQM81JomC772mTRQo1BDa71NMRSZCFM5bNrBKj8808Ev1rPq3bQ3MOm4o",
 "1144": "AQJ8YpDeOoavDmFXFTBtT4Cvn6PUqdIBYHDRMlyklTPFBQYuX3aUvX7jsrL9NN_InFapNvBlEeZLHc8xjd_MmaIBZCHBqGyHXUb-dP8Wiie4QT8S_f7nvWVDaXNQmBPQkT4vjOBQb7qC8OK-e53LOLj3",
 "2953": "AQJv95UJJN-G6-rpHcrEEh6c-PWy4Mcd2JetC_QDo8jpUM_OKOoMphj2qNBdnJIkl0dY8WYe8IFknNfohLNEvpD0LbuH9QA_-B-sK0Za_OWOp3puMnZ4Rlh6_IFzVuqZBWFooZdYSXBN-12nwlyO1bkY",
 "1116": "AQKxIQ-VR4n0wpcS4WSDBg8lS-5hDWKQvnhRjB3l5X9A_XbbLj4Q7JjVHnVxt_BVvc9qdoI04WYFr4C8Q1iWXTHAJWXvi8ZRr2D7AAAXK4RoTOMm-zPrW2L01G3PW22fiYIdvuRf_bd4L1-qdfhaZnzN",
 "1734": "AQJK2Ezo-TFeEYklyHwIEdVtug5W1loxb-YhcJW4nRGCDXBHFJ7rYPkqtxqfPKP5SKbWKY8LM-E4mJGHKpMB2zhdN4M1SWZyV4ctHMlIvz48OMn7ItFenf03EmmBDz_tfPNuHUVxtft5tFvy70J45egM",
})
V18 = "https://scontent-ord5-1.xx.fbcdn.net/v/t15.5256-10/899617622_1769612064143569_1831006443190225818_n.jpg?_nc_cat=101&_nc_map=urlgen_bucketless&ccb=1-7&_nc_ohc=_C9ZSE-Lk2QQ7kNvwE3evm4&_nc_oc=Adrf4EjFvTV9THp_j2yJav3M_OmnGWtTwwKoW_TpTvuPdjJ5flr-lOD2dzSJrmARM-A&_nc_zt=23&_nc_ht=scontent-ord5-1.xx&edm=AEZPnVgEAAAA&_nc_gid=UjR0-sKgaXhIN4Czg9Lvgg&_nc_tpa=Q5bMBQKLrso0q2txj8n14_nu9kuV_FLEQIa6sz7ZpHovk1Oaql20ZpR941MlgzmdCgbcJYax0ucGbCC2ow&stp=c0.5000x0.5000f_dst-emg0_p64x64_q75_tt6&ur=a7ce7f&_nc_sid=58080a&oh=00_AQTI6C5ROLc4T6E0cnaNeXoFRlG2Bn3TebgZp-05LTfPOQ&oe=6B04D326"
def d(k): return FB + T[k]

# name, status, campaign, type, img, spend, imp, cpm, ctr, clicks, lpv, atc, ic, pur, value, api_roas, cpp, plays, thru
ADS = [
 ("Carousel 2 | Silk Scarf w/clips | Dynamic","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1807"),145.08,9166,15.83,2.72,146,223,83,11,11,1196.73,8.248759,13.19,None,None),
 ("Carousel 2 | Silk Scarf w/clips | Dynamic","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1455"),140.00,8836,15.84,3.08,161,165,61,9,12,1331.45,9.510357,11.67,None,None),
 ("IG | 5-Nov26 | Princess Turban | Carousel","ACTIVE","Mix Hijabs | KW,QA,SA | Cold","Carousel",d("9820"),130.91,6728,19.46,2.21,97,98,62,14,9,1152.01,8.800015,14.55,None,None),
 ("Carousel 3 | Silk Scarf w/clips","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1680"),110.41,7764,14.22,1.53,86,86,42,13,13,946.47,8.572321,8.49,None,None),
 ("IG | 22-Jun26 | Modest Burkini | Reel","CAMPAIGN_PAUSED","Modest Burkini | KW | Cold","Video",V2,90.60,7460,12.14,0.58,31,28,31,12,8,536.98,5.926932,11.33,6718,316),
 ("Carousel | Bamboo Shawl | Brown","CAMPAIGN_PAUSED","Mix Hijab (Brown) | KW & UAE","Carousel",d("1591"),73.44,5695,12.90,1.88,67,62,45,8,7,819.39,11.157271,10.49,None,None),
 ("IG | 29-Oct26 | Striped shawl hijab | Image","PAUSED","Mix Hijabs | KW,QA,SA | Cold","Image",d("1431"),65.36,5304,12.32,3.07,120,126,44,17,4,229.47,3.510863,16.34,None,None),
 ("IG | 10-Nov26 | Linen Shawl | Existing Post","ACTIVE","Existing Post | KW,QA | Cold","Post",d("2595"),56.28,5422,10.38,2.73,100,106,72,9,8,792.03,14.073028,7.04,None,None),
 ("IG | 29-Oct26 | Striped shawl hijab | Image","ACTIVE","Mix Hijabs | KW,QA,SA | Cold","Image",d("1109y"),56.11,3431,16.35,1.78,45,55,91,9,6,616.08,10.979861,9.35,None,None),
 ("IG | 10-Oct26 | Hijab Protector | Reel","ADSET_PAUSED","Hijab Protector | KW,QA","Video",V11,52.80,3831,13.78,0.86,25,27,38,6,3,504.17,9.548674,17.60,3403,152),
 ("IG | 14-Oct26 | Hijab Protector | Image","PAUSED","Hijab Protector | KW,QA","Image",d("1109x"),52.45,4895,10.72,1.68,57,66,41,12,1,41.80,0.796949,52.45,None,None),
 ("IG | Carousel | Omra Abaya","CAMPAIGN_PAUSED","Abaya Hijab & Omra Abaya | Cold","Carousel",d("1014"),50.32,3333,15.10,2.10,57,54,21,6,3,232.54,4.621224,16.77,None,None),
 ("Carousel 1 | Silk Scarf w/clips | Dynamic","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("998"),47.74,2695,17.71,1.52,22,26,12,4,6,389.60,8.160871,7.96,None,None),
 ("IG | 20-Oct26 | Hijabs | Existing Post","CAMPAIGN_PAUSED","Autumn Posts | KW & QA | Cold","Post",d("1107"),42.90,3143,13.65,2.51,54,57,49,9,0,0.0,0.0,None,None,None),
 ("IG | 5-Nov26 | Princess Turban | Carousel (copy)","ACTIVE","Mix Hijabs | KW,QA,SA | Cold","Carousel",d("1144"),35.96,2589,13.89,1.93,35,31,14,3,3,292.33,8.12931,11.99,None,None),
 ("IG | 6-May26 | Carousel | Shash mini","PAUSED","Mix | KW | Broad","Carousel",d("2953"),32.41,2543,12.74,2.91,56,69,66,5,3,186.45,5.752854,10.80,None,None),
 ("IG | 18-Oct26 | Modest Burkini | Carousel","PAUSED","Modest Burkini | KW | Cold","Carousel",d("2181"),31.25,2632,11.87,1.98,32,30,9,5,1,149.53,4.78496,31.25,None,None),
 ("IG | 9-Nov26 | Cashmere Shawl | Reel","PAUSED","Existing Post | KW,QA | Cold","Video",V18,27.35,2330,11.74,2.96,61,64,39,5,2,99.50,3.638026,13.68,2268,117),
 ("IG | 17-Aug26 | Standard Abaya Hijab","PAUSED","Abaya Hijab & Omra Abaya | Cold","Post",d("1116"),26.08,1620,16.10,1.91,19,21,0,1,1,62.59,2.399923,26.08,None,None),
 ("IG | 5-Nov26 | Shawl Hijabs | Carousel","PAUSED","Mix Hijabs | KW,QA,SA | Cold","Carousel",d("1734"),24.20,1179,20.53,2.37,20,23,7,1,1,80.87,3.341736,24.20,None,None),
]
keys = ["name","status","camp","type","img","spend","imp","cpm","ctr","clicks","lpv","atc","ic","pur","val","api_roas","cpp","plays","thru"]
rows = [dict(zip(keys, a)) for a in ADS]
assert len(rows) == 20 and all(r["img"] for r in rows)

for r in rows:
    assert abs(r["val"] / r["spend"] - r["api_roas"]) < 0.02, (r["name"], r["val"] / r["spend"], r["api_roas"])
    if r["pur"]:
        assert abs(r["spend"] / r["pur"] - r["cpp"]) < 0.02, (r["name"], r["spend"] / r["pur"], r["cpp"])
    assert r["spend"] == sorted([x["spend"] for x in rows], reverse=True)[rows.index(r)]

s = sum(r["spend"] for r in rows); v = sum(r["val"] for r in rows); p = sum(r["pur"] for r in rows)
print("spend", round(s, 2), "purchases", p, "value", round(v, 2), "ROAS", round(v / s, 2), "CPA", round(s / p, 2))

page = open("./template.html", encoding="utf-8").read()
page = page.replace("__RANGE__", "1–18 Nov 2026").replace("__DATA__", json.dumps(rows, ensure_ascii=False))
assert "__" not in page.replace("__proto__", "")
open("./nouf_top_ads_1-18_nov.html", "w", encoding="utf-8").write(page)
print("written", len(page))
