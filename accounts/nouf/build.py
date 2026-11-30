import json, html

FB = "https://www.facebook.com/ads/image/?d="
V2 = "https://scontent-ord5-1.xx.fbcdn.net/v/t15.5256-10/727689478_1710029310187376_8815922600071214454_n.jpg?_nc_cat=110&_nc_map=urlgen_bucketless&ccb=1-7&_nc_ohc=vTjKmfMiUYQQ7kNvwETWNN2&_nc_oc=AdpJcVS9h0uBYlqKVf8PoI2IJb-r5hIk3Q4Ale6HSNwVnu3ODj4R7FrovTbpzBtk9Zw&_nc_zt=23&_nc_ht=scontent-ord5-1.xx&edm=AEZPnVgEAAAA&_nc_gid=XMC7PDT1gmHkM2GHB7pI5A&_nc_tpa=Q5bMBQJV-IDMx7lqFUBTsscibc9fq9diWivjD0Jb_NdD_WX1n7LI7LD6rDECLD3ipxNwR-WzTtsV99Sawg&stp=c0.5000x0.5000f_dst-emg0_p64x64_q75_tt6&ur=a7ce7f&_nc_sid=58080a&oh=00_AQR4lfe56yhz6cesplOCboTH3r2xSGdOHNJ_V6pX8J6cqw&oe=6B04EC33"
V11 = "https://scontent-ord5-1.xx.fbcdn.net/v/t15.5256-10/867528810_1777119046837738_5029413313348513649_n.jpg?_nc_cat=106&_nc_map=urlgen_bucketless&ccb=1-7&_nc_ohc=ICyedNGM7D4Q7kNvwEbFwOk&_nc_oc=AdpkUjBmbmyxZFUGybQfWwEsH1xu4TuoZvHa6BrwyCI6rwz0qjrZ3XPRQOHyoMXd5Jw&_nc_zt=23&_nc_ht=scontent-ord5-1.xx&edm=AEZPnVgEAAAA&_nc_gid=XMC7PDT1gmHkM2GHB7pI5A&_nc_tpa=Q5bMBQICZcDtpYZLZnbm4T5BN7hFr7M_eKkVu17XPEftG4AlRfnh3I3xPRZuzD1vpqAqSyEHJrXzrsxbEg&stp=c0.5000x0.5000f_dst-emg0_p64x64_q75_tt6&ur=a7ce7f&_nc_sid=58080a&oh=00_AQRJ27_Ap7W8t9U7W2VXfTfVAK-LoENCPArsRDBKo-6e5g&oe=6B04EF1F"
V15 = "https://scontent-ord5-2.xx.fbcdn.net/v/t15.5256-10/779001258_1033295766206391_8916181476933533518_n.jpg?stp=dst-jpg_p160x160_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=1-7&_nc_sid=1701c7&_nc_ohc=LNXk6IoDUloQ7kNvwFKPfA4&_nc_oc=AdoctWieREcNrKWQlpLfP8XIvmYCj-LL-6-gc_o9FXRB5tEx_YLZ8L76F7apCRrG_wQ&_nc_zt=23&_nc_ht=scontent-ord5-2.xx&edm=AEZPnVgEAAAA&_nc_gid=An_omDYm0Szg8hzi0Bg5sQ&_nc_tpa=Q5bMBQLub3Jg1FXwvIivfoEZ2TP7z6HBnm03Qz_A_5wjRdGiCwnQc8MovaXunsiIZEEeuJ3_CYi5lldxwA&oh=00_AQRk4xRs3VanWcSlO3RYveqz6nqEwhM3F6-N1aHMzyVOaA&oe=6B04D31D"

T = {
 "1591": "AQLGRtcRLqBhMeY4IeU957Tf-fMfmWf95FvI6U8mj_-_WfZ3Ri_g-J0_tngc40SOgh878OcOPSJsRwnp3thuGR4cYYTsBW3NyU5yOAN2lZBBAUc4UK1YupBMtw5J9eYuf6HQVrmqMPLOBJ0SsxD3dBHd",
 "1807": "AQI8vJHmvrTVy0AfHEIgqxUr00hs3ifDagNOe5vl92-KO4NZwD3zOzaiPTnyp2_LoMYmVkMwxrlsAjHbrq1yBSJmHoARP8MAZerM5sTjlI2dZto3C4u2zk0lsjEww7g54E8GLXbw7HjVwZaNrcHVm2bj",
 "8776": "AQL5U2A4ITXsqWnecTYenK9e-OkIsvUFTHusa75hihx2oBYZH9bFVCAnR1Eq0vvlHU-xfWeTAZN3tfOLdeOYK7ZpydeJeC86Hw08TfWeQarZVcKlCTrT43mqVJpbnQ5UNN-GeVrXppu5sUdQggwDEQdy",
 "1107": "AQLNHgqq78ixHBF74AupyoGsmZcjHFkt8IxhouT-UnuN0Y7Z6p1cms4hukqEHohptNcTIzqdd0RDjQkigWXTiu3yz2cVaSIfXnivogpVMACDgXsyj1baQp5GOtn7XVlXcP1ZweY9n8D_Y7YEAcIGL0TY",
 "1455": "AQJeyJ6x5BtdZ4dD6S2H4t2bXevhHxg-o6eZeQ7rAmrgCeS8L4Vu30TIYsi-RQDbPVQcedHNE7TwfZs8rWsoEOGQ2Rm71E2gKhLRYl5CCEur1cOrCFuKxMEIlFgOXykOCArI20JRF8VIibhXGtsHCk54",
 "9820": "AQLKGgg3WvED-LDSrEmEWzPniJoh2IfBeCmsWdKV-o3DLP95ojM5rGePhPGn3E0C8LTSVvGqTfd9CngTI7zqSAZ6XSpeXankOJi_ElcT9WuBJmHiWteTTamqou8n2ryolLh9G_2KLAidv-hobvIbpvX-",
 "1680": "AQLjsroKufvdN0nWl70ceXVzhAWkCgmkQhauXzztqMhqjJLGVdgsZC-uc91ZpyhMriasG9SD_MslWJoae5dYTfCrxIOcwQnx0pNd50mcVefOv1LTRrZMUwBlwm5ZZcCKO8Xda8YdtLrrJP51zQIF8fBd",
 "2181": "AQKVXhmNExscbWca1wFLUar05Lk31r6fArtCzuF95fArDLIbv9nkY_QfPgvnAv_X9j-2MqLF_9FlWAU3a9q5ZFacphzxgSLq9tT2JRBuO-8yy783MDqfwtBrFqkb6ZzVJxlAaZK95N7-oVBlZlV5dSON",
 "1431": "AQJNnHS1a0KlnYHM8mNrwzKpjzfmAjdo-iSBrQfp7g4FpUe3gZMePLXphkzXKTPFOKxOHlW3mrW470w-CouMosSnnMpt2DRCkUl8FuB2vwZEQ6IZEZ-VPfQFLyLzJi2xVlExZ-b3_0r6rmigOktLcbNY",
 "1556": "AQII6kZFW-jCoCodKY2zC_dho6ivlh75SokS7zhCDFaZap_TAYhWMf5boM_aYkg4Vqs_4TU3dJPskBZkxgTEYx2DiOfWpllu-4h53cUF6wGD1VCKmfy8I0LD-Zz4zbg8u5YJkykuwNkQt_mvUyfnIM9i",
 "1048": "AQKdzRv1SbMb-QAyOXsOu1Un7k6i514i18yOG9n_mjxkZF_Sovzqh3hlPyuXzUtfj3fzBaKgJsrTcYTR7Yfh8lZg10PL909aFtBF42kWPj5PmyOaRWbpPRiWrr-y10c6azqqZpeBEPnfkvWNatUsgpdp",
 "1109x": "AQIItfTxThxAhJzzPS7rGWT8Md0K4xEI8l0JxHS2kNnDGp7Zsh_GkRUckkCchLwNOScDDRVicwLP8QjINNp9S03XC5H9rbGqlU02f0wqDnvCx4Lhwl2RlhxJV3LHWe7F523IJyKetMhxjHWB7iboI-V_",
 "2595": "AQIwVB6Ad7kzumGbcRCE48FsmkFuhKU9XqXHf4-tHTOxP92t0L2zS3CQfiQpWOCyrTZVyfRlVBlago4vEY9nN2VK0NMAmJgiCQdOLCX9D7f_wqfNjgwgYPkd9LSbchc3ql9hCWcGYwBdNmXvPVuoQZS9",
 "1109y": "AQIMcWbR5mTVRHst7k0hnWF7XrPC9W_TYLfUL521GpNT2jR4MxBFquyo4c36OPrQh2o8ec0hA6yXRl2Mn4sITh7Hu_YnapoJ2z6Z6UeMbv9eLt9yeera4B-143axDO5iTgpJArW4OiHSJMmjE_mO43RV",
 "1283": "AQIkx6cWnuzLsgQZrNC9YS2G_3zWuD3QYObza9PMxNWzrJ3UWqG10s2RC-680CtOU6YfuzVD2jN8MQRO_dQd_c_kA31XVrgI11STiwJCAOXYVZt_x0otYiDD2CfuaKADFRGsO9mAkqAagO5jUOOoMFGw",
 "1550": "AQIq0AxVs7afAT71qvBKGZVngz035OyLAyq--UjZ75BETb4dWJnP6XbwO5HYmuNCcclr9tVrwFvtm90iw20BTVNwQJoRfjNbjIsm2W_AJJYcyqgh4eQ_JHke1UDK2GoinwxYkJ4DrsczztqrKMMbOMcq",
 "1014": "AQLe3mVkoWUNdQSVlq_ZmAvzvXWJrDKVL22cGIzxDkmv2H_tY2_HWgi6BsA4EE1-Wkx-QjfNFMeIQ8Glr63Y7_2yZS52NEojVGCKVJ5B9sPIFKDOvsoP9ADUy2pxbg7_sebw9IZVJ9CEif3qJ1nRWCc2",
}
def d(k): return FB + T[k]

# name, status, campaign, type, img, spend, imp, cpm, ctr, clicks, lpv, atc, ic, pur, value, api_roas, cpp, plays, thru
ADS = [
 ("Carousel | Bamboo Shawl | Brown","CAMPAIGN_PAUSED","Mix Hijab (Brown) | KW & UAE","Carousel",d("1591"),163.72,11595,14.12,1.94,132,122,74,24,20,3057.09,18.672673,8.19,None,None),
 ("IG | 22-Jun26 | Modest Burkini | Reel","CAMPAIGN_PAUSED","Modest Burkini | KW | Cold","Video",V2,156.61,11459,13.67,0.63,51,52,60,24,19,1317.70,8.413894,8.24,10312,456),
 ("Carousel 2 | Silk Scarf w/clips | Dynamic","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1807"),145.08,9166,15.83,2.72,146,223,83,11,11,1196.73,8.248759,13.19,None,None),
 ("IG | 14-Jul26 | Carousel | Linen Shawl","CAMPAIGN_PAUSED","Bamboo,Linen,Scarf | KW | Cold","Carousel",d("8776"),143.41,12131,11.82,1.42,107,119,65,15,15,1242.07,8.660972,9.56,None,None),
 ("IG | 20-Oct26 | Hijabs | Existing Post","CAMPAIGN_PAUSED","Autumn Posts | KW & QA | Cold","Post",d("1107"),141.35,10347,13.66,2.24,153,188,99,20,8,488.92,3.458932,17.67,None,None),
 ("Carousel 2 | Silk Scarf w/clips | Dynamic","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1455"),140.00,8836,15.84,3.08,161,165,61,9,12,1331.45,9.510357,11.67,None,None),
 ("IG | 5-Nov26 | Princess Turban | Carousel","ACTIVE","Mix Hijabs | KW,QA,SA | Cold","Carousel",d("9820"),130.91,6728,19.46,2.21,97,98,62,14,9,1152.01,8.800015,14.55,None,None),
 ("Carousel 3 | Silk Scarf w/clips","ACTIVE","Silk Scarf w/clips | KW,QA,UAE | Cold","Carousel",d("1680"),110.41,7764,14.22,1.53,86,86,42,13,13,946.47,8.572321,8.49,None,None),
 ("IG | 18-Oct26 | Modest Burkini | Carousel","PAUSED","Modest Burkini | KW | Cold","Carousel",d("2181"),76.84,6176,12.44,2.66,93,98,28,12,4,555.79,7.233082,19.21,None,None),
 ("IG | 29-Oct26 | Striped shawl hijab | Image","PAUSED","Mix Hijabs | KW,QA,SA | Cold","Image",d("1431"),65.36,5304,12.32,3.07,120,126,44,17,4,229.47,3.510863,16.34,None,None),
 ("IG | 10-Oct26 | Hijab Protector | Reel","ADSET_PAUSED","Hijab Protector | KW,QA","Video",V11,64.55,4542,14.21,1.06,39,48,42,8,3,504.17,7.810534,21.52,4061,187),
 ("IG | 11-Jul26 | Silk Scarf w Clips","PAUSED","Silk Scarf | QA&SA&KW","Post",d("1556"),63.97,4059,15.76,3.97,87,94,46,6,6,830.76,12.986713,10.66,None,None),
 ("IG | 11-Jul26 | Silk Scarf w Clips","CAMPAIGN_PAUSED","Silk Scarf | QA&SA&KW","Post",d("1048"),61.48,3625,16.96,2.32,57,53,45,9,6,411.06,6.686077,10.25,None,None),
 ("IG | 14-Oct26 | Hijab Protector | Image","PAUSED","Hijab Protector | KW,QA","Image",d("1109x"),60.84,5559,10.94,1.58,60,71,44,12,1,41.80,0.687048,60.84,None,None),
 ("IG | Reel | Bamboo Cotton","CAMPAIGN_PAUSED","Bamboo,Linen,Scarf | KW | Cold","Video",V15,57.72,5266,10.96,0.89,38,60,29,14,11,714.75,12.383056,5.25,4821,331),
 ("IG | 10-Nov26 | Linen Shawl | Existing Post","ACTIVE","Existing Post | KW,QA | Cold","Post",d("2595"),56.28,5422,10.38,2.73,100,106,72,9,8,792.03,14.073028,7.04,None,None),
 ("IG | 29-Oct26 | Striped shawl hijab | Image","ACTIVE","Mix Hijabs | KW,QA,SA | Cold","Image",d("1109y"),56.11,3431,16.35,1.78,45,55,91,9,6,616.08,10.979861,9.35,None,None),
 ("Carousel | Shawl Hijabs | Brown&Beige | Dynamic","ADSET_PAUSED","Mix Hijabs | Brown & Beige | Cold","Carousel",d("1283"),53.02,3507,15.12,2.79,46,60,45,12,4,260.99,4.922482,13.26,None,None),
 ("IG | 14-Oct26 | Hijab Protector | Image","ADSET_PAUSED","Hijab Protector | KW,QA","Image",d("1550"),52.42,3480,15.06,1.41,31,30,41,7,10,1020.64,19.470431,5.24,None,None),
 ("IG | Carousel | Omra Abaya","CAMPAIGN_PAUSED","Abaya Hijab & Omra Abaya | Cold","Carousel",d("1014"),50.32,3333,15.10,2.10,57,54,21,6,3,232.54,4.621224,16.77,None,None),
]
keys = ["name","status","camp","type","img","spend","imp","cpm","ctr","clicks","lpv","atc","ic","pur","val","api_roas","cpp","plays","thru"]
rows = [dict(zip(keys, a)) for a in ADS]

# --- checks against the API numbers ---
for r in rows:
    roas = r["val"] / r["spend"]
    assert abs(roas - r["api_roas"]) < 0.02, (r["name"], roas, r["api_roas"])
    cpp = r["spend"] / r["pur"]
    assert abs(cpp - r["cpp"]) < 0.02, (r["name"], cpp, r["cpp"])
    assert abs(r["clicks"] / r["imp"] * 100 - r["ctr"]) < 3.0  # ctr(all) >= link ctr; sanity only

tot_spend = sum(r["spend"] for r in rows); tot_val = sum(r["val"] for r in rows); tot_pur = sum(r["pur"] for r in rows)
print("spend", round(tot_spend,2), "purchases", tot_pur, "value", round(tot_val,2), "ROAS", round(tot_val/tot_spend,2), "CPA", round(tot_spend/tot_pur,2))

PAGE = open("./template.html", encoding="utf-8").read()
PAGE = PAGE.replace("__DATA__", json.dumps(rows, ensure_ascii=False))
open("./nouf_top_ads_report.html", "w", encoding="utf-8").write(PAGE)
print("ok", len(PAGE))
