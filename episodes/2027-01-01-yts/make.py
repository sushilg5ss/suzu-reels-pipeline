import json, os
D = os.path.dirname(os.path.abspath(__file__))
W = [w for w in json.load(open(D + "/words.json"))["words"] if w["type"] == "word" and not w["text"].startswith("[")]
def T(s, after=0.0):
    for w in W:
        if w["start"] >= after - 1e-6 and s in w["text"]: return round(w["start"], 2)
    raise KeyError(s)
S = []
def sc(t, kind, bg, params, **o): S.append({"t": t, "kind": kind, "bg": "img:" + bg, "bg_opts": o, "params": params})
RU, IN, FORT, DUNE = "kuldhara-ruined-village-near-jaisalmer", "kuldhara-restored-house-interior", "jaisalmer-fort-golden-walls", "sam-sand-dunes-camel-sunset-jaisalmer"
NIGHT, WELL = "kuldhara_legend_moonlit_exodus_bullock_carts_lanterns", "thar_dry_stone_well_cracked_mud_golden"
sc(0, "hook", RU, {"badge": "भारत दर्शन", "line1": "410 घर...", "line2": "एक भी इंसान नहीं!", "line2_at": T("इंसान"),
   "pill": {"at": T("सूरज"), "text": "सूरज ढलने के बाद रुकना मना", "color": "red"}}, dim=.25, z0=1.0, z1=1.25, f0=[.45, .5], f1=[.4, .55])
t2 = T("ये"); n2 = T("18")
sc(t2, "big_number", IN, {"tag": "कुलधरा, राजस्थान", "tag_color": "orange", "at": n2, "value": 18,
   "label": "किलोमीटर, जैसलमेर से (करीब)", "sub": "पीले पत्थर का उजड़ा गाँव"}, dim=.35, z0=1.25, z1=1.05, f0=[.55, .5], f1=[.45, .45])
t3 = T("यहाँ", T("दूर"))
sc(t3, "duo", RU, {"head": "पत्थरों पर लेख", "head_icon": "pin", "pill": {"at": T("लेख"), "text": "ईस्वी सन्"},
   "items": [{"at": T("1235"), "name": "पहला", "value": 1235, "suffix": "", "label": "ईस्वी", "color": "yellow"},
             {"at": T("1238"), "name": "दूसरा", "value": 1238, "suffix": "", "label": "ईस्वी", "color": "green"}]},
   dim=.42, blur=2, z0=1.3, z1=1.1, f0=[.25, .45], f1=[.35, .5])
t4 = T("यानी")
sc(t4, "cards", DUNE, {"tag": "कौन रहते थे?", "tag_color": "orange", "corner": "जैसलमेर का रेगिस्तान", "items": [
   {"at": T("800"), "title": "करीब 800 साल पहले भी", "sub": "यहाँ लोग रहते थे", "icon": "check", "color": "yellow"},
   {"at": T("पालीवाल"), "title": "पालीवाल ब्राह्मणों का गाँव", "sub": "कुलधरा", "icon": "pin", "color": "ice"},
   {"at": T("खेती"), "title": "रेगिस्तान में खेती", "sub": "सूखी ज़मीन पर भी फ़सल", "icon": "sun", "color": "green"}]},
   dim=.3, z0=1.05, z1=1.25, f0=[.5, .5], f1=[.55, .45])
t5 = T("फिर")
sc(t5, "fact", IN, {"badge": "सवाल", "line": {"at": T("पूरा"), "text": "फिर पूरा गाँव ख़ाली..."},
   "big": {"at": T("क्यों"), "text": "क्यों?", "color": "yellow"}}, dim=.35, z0=1.0, z1=1.2, f0=[.35, .45], f1=[.45, .5])
t6 = T("मान्यता")
sc(t6, "cards", FORT, {"tag": "मान्यता है", "tag_color": "orange", "corner": "जैसलमेर का क़िला", "items": [
   {"at": T("दीवान"), "title": "जैसलमेर रियासत का दीवान", "sub": "सालिम सिंह", "icon": "warn", "color": "red"},
   {"at": T("लड़की"), "title": "गाँव की एक लड़की", "sub": "से शादी करना चाहता था", "icon": "pin", "color": "yellow"}]},
   dim=.3, z0=1.2, z1=1.0, f0=[.6, .5], f1=[.4, .5])
t7 = T("इज़्ज़त")
sc(t7, "big_number", NIGHT, {"tag": "मान्यता", "tag_color": "orange", "at": T("83"), "value": 83,
   "label": "गाँव और, कुलधरा के साथ", "sub": "एक ही रात में सब छोड़ गए"}, dim=.28, z0=1.0, z1=1.18, f0=[.5, .65], f1=[.5, .5])
t8 = T("और", T("गए।"))
sc(t8, "fact", RU, {"badge": "श्राप", "line": {"at": T("फिर", t8), "text": "यहाँ फिर कभी..."},
   "big": {"at": T("बस", t8), "text": "कोई नहीं बसेगा!", "color": "red"}}, dim=.45, z0=1.2, z1=1.35, f0=[.7, .4], f1=[.6, .45])
t9 = T("पर", T("पाएगा"))
sc(t9, "list", WELL, {"badge": "पुराने रिकॉर्ड", "items": [
   {"at": T("1815"), "text": "1815 तक: ज़्यादातर कुएँ सूखे", "icon": "sun"},
   {"at": T("पानी"), "text": "पानी घटता गया", "icon": "warn"},
   {"at": T("लगान"), "text": "पर लगान कम नहीं हुआ", "icon": "warn"}]}, dim=.35, blur=1, z0=1.25, z1=1.02, f0=[.5, .6], f1=[.5, .5])
t10 = T("उसी")
sc(t10, "bars", IN, {"tag": "आबादी घटती गई", "tag_color": "orange", "panel_title": "कुलधरा में लोग", "unit": "लोग", "max": 800, "items": [
   {"at": T("800", t10), "label": "1815 में (करीब)", "value": 800},
   {"at": T("37"), "label": "1890 में भी", "value": 37}]}, dim=.45, blur=3, z0=1.05, z1=1.2, f0=[.6, .4], f1=[.5, .5])
t11 = T("यानी", t10)
sc(t11, "statement", DUNE, {"lines": [{"at": t11, "text": "एक रात में नहीं...", "size": 86, "color": "white", "y": 520},
   {"at": T("धीरे-धीरे"), "text": "धीरे-धीरे ख़ाली हुआ", "size": 92, "color": "yellow", "y": 700}]}, dim=.3, z0=1.25, z1=1.05, f0=[.45, .5], f1=[.55, .5])
t12 = T("2017")
sc(t12, "fact", RU, {"badge": "2017 की रिसर्च", "line": {"at": T("इशारा"), "text": "इशारा..."},
   "big": {"at": T("भूकंप"), "text": "भूकंप?", "color": "yellow"}, "sub": {"at": T("बहस"), "text": "इस पर अब भी बहस है"}},
   dim=.4, z0=1.05, z1=1.3, f0=[.55, .6], f1=[.5, .5])
t13 = T("और", T("बहस"))
sc(t13, "cards", IN, {"tag": "और आज?", "tag_color": "red", "corner": "कुलधरा", "items": [
   {"at": T("पीले"), "title": "बिना छत के घर", "sub": "पीला पत्थर, सीधी गलियाँ", "icon": "pin", "color": "yellow"},
   {"at": T("मंदिर"), "title": "एक मंदिर और कुछ घर", "sub": "फिर से सँवारे गए", "icon": "check", "color": "green"}]},
   dim=.35, z0=1.2, z1=1.0, f0=[.5, .5], f1=[.6, .45])
t14 = T("आपको")
sc(t14, "cta", NIGHT, {"line1": "श्राप या सूखे कुएँ?", "line2": {"at": T("कमेंट"), "text": "कमेंट में बताइए!"}, "follow_at": T("और", T("बताइए")),
   "share": {"at": T("उस", T("बताइए")), "top": "उस दोस्त को भेजिए", "bottom": "जो हर हवेली को भूतिया कहे!"}}, dim=.4, z0=1.25, z1=1.05, f0=[.5, .3], f1=[.5, .45])
ep = {"date_label": "1 जनवरी 2027", "series": "bharat-darshan", "brand": ["भारत", "दर्शन"], "ticker": [], "music": "travel_upbeat.mp3",
      "impacts": [T("इंसान"), n2, T("1235"), T("क्यों"), T("83"), T("बस", t8), T("37"), T("भूकंप")], "no_captions_from": t14, "end": {"line": "हर हफ़्ते नई कहानी"},
      "cover": {"bg": "img:" + RU, "kicker": "भारत दर्शन", "title": ["एक रात में", "84 गाँव ख़ाली?"], "highlight": "कुलधरा, जैसलमेर", "date": ""}, "scenes": S}
json.dump(ep, open(D + "/episode.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", [s["t"] for s in S], [round(S[i + 1]["t"] - S[i]["t"], 1) for i in range(len(S) - 1)])
