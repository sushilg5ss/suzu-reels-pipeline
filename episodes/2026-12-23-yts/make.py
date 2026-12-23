import json, os
D = os.path.dirname(os.path.abspath(__file__))
W = [w for w in json.load(open(D + "/words.json"))["words"] if w["type"] == "word" and not w["text"].startswith("[")]
def T(s, after=0.0):
    for w in W:
        if w["start"] >= after - 1e-6 and s in w["text"]: return round(w["start"], 2)
    raise KeyError(s)
S = []
def sc(t, kind, bg, params, **o): S.append({"t": t, "kind": kind, "bg": "img:" + bg, "bg_opts": o, "params": params})
sc(0, "hook", "rohtang-weather-hero-1", {"badge": "भारत दर्शन", "line1": "इस दर्रे का नाम:", "line2": "लाशों का ढेर!", "line2_at": T("लाशों"),
   "pill": {"at": T("फिर"), "text": "फिर भी गर्मियों में भीड़", "color": "orange"}}, dim=.25, z0=1.0, z1=1.22, f0=[.5, .45], f1=[.55, .5])
t1 = T("ये", T("लगती")); n1 = T("3,978")
sc(t1, "big_number", "rohtang-weather-g-1", {"tag": "रोहतांग दर्रा, मनाली", "tag_color": "orange", "at": n1, "value": 3978,
   "label": "मीटर की ऊँचाई (करीब)", "sub": "मनाली से करीब 51 किलोमीटर ऊपर"}, dim=.35, z0=1.3, z1=1.08, f0=[.45, .55], f1=[.5, .5])
t2 = T("पीर")
sc(t2, "split", "rohtang-weather-g-2", {"title": {"at": t2, "text": "पीर पंजाल के आर-पार"},
   "left": {"name": "कुल्लू घाटी", "color": "navy"}, "right": {"name": "लाहौल", "color": "red"}, "line_at": T("रास्ता", t2),
   "items": [{"at": T("कुल्लू"), "side": "l", "text": "मनाली की तरफ़"}, {"at": T("लाहौल", t2), "side": "r", "text": "चंद्रा नदी की तरफ़"},
             {"at": T("जोड़ता"), "side": "both", "text": "बीच में रोहतांग"}]}, dim=.3, z0=1.05, z1=1.25, f0=[.3, .5], f1=[.6, .45])
t3 = T("पर", T("जोड़ता"))
sc(t3, "fact", "rohtang-weather-g-5", {"badge": "सवाल", "line": {"at": T("इतना"), "text": "इतना डरावना नाम..."},
   "big": {"at": T("क्यों"), "text": "क्यों?", "color": "yellow"}}, dim=.3, z0=1.2, z1=1.0, f0=[.5, .4], f1=[.5, .55])
sc(T("सदियों"), "cards", "rohtang_mule_caravan_blizzard", {"tag": "पुराना व्यापार का रास्ता", "tag_color": "orange", "items": [
   {"at": T("लद्दाख"), "title": "लद्दाख और तिब्बत से", "sub": "व्यापारी यहीं से गुज़रते थे", "icon": "pin", "color": "yellow"},
   {"at": T("खच्चरों"), "title": "खच्चरों पर लदा माल", "sub": "नमक और सुहागा", "icon": "check", "color": "ice"}]},
   dim=.3, z0=1.0, z1=1.18, f0=[.5, .6], f1=[.45, .45])
t5 = T("और", T("गुज़रते"))
sc(t5, "list", "rohtang_pass_noon_wind_mist", {"badge": "पल में बदलता मौसम", "items": [
   {"at": T("अभी"), "text": "अभी धूप...", "icon": "sun"}, {"at": T("अचानक"), "text": "अचानक बर्फ़ का तूफ़ान", "icon": "snow"},
   {"at": T("दोपहर"), "text": "दोपहर से तेज़ हवा", "icon": "cloud"}, {"at": T("धुंध"), "text": "धुंध में कुछ नहीं दिखता", "icon": "warn"}]},
   dim=.35, blur=2, z0=1.2, z1=1.02, f0=[.55, .45], f1=[.5, .55])
jm = T("जान-माल") if any("जान-माल" in w["text"] for w in W) else T("जान")
sc(T("लाहौल-स्पीति") if any("लाहौल-स्पीति" in w["text"] for w in W) else T("लाहौल", t5), "fact", "rohtang-weather-g-6",
   {"badge": "ज़िले की सरकारी साइट", "line": {"at": T("डरावने"), "text": "अपने डरावने नाम पर खरा"},
   "big": {"at": jm, "text": "हर साल नुकसान", "color": "red"}, "sub": {"at": round(jm + .9, 2), "text": "जान-माल का, ऐसा वहाँ लिखा है"}},
   dim=.35, z0=1.05, z1=1.3, f0=[.4, .5], f1=[.6, .5])
t7 = T("लाहौल", jm)
sc(t7, "board", "rohtang-weather-g-7", {"tag": "लाहौल की मान्यता", "tag_color": "orange", "board": {"at": T("पहाड़", t7), "text": "शिव का कोड़ा"},
   "line": {"at": T("दर्रा", t7), "text": "...और दर्रा बन गया", "size": 64, "y": 930},
   "ticket": {"at": T("कहते", t7), "top": "कहते हैं, आज भी", "text": "तूफ़ानी हवा"}}, dim=.32, z0=1.28, z1=1.08, f0=[.5, .5], f1=[.45, .45])
t8 = T("और", T("चलती"))
sc(t8, "cards", "nehru-kund-beas-river", {"tag": "और सुनिए!", "tag_color": "red", "corner": "ब्यास, मनाली के पास", "items": [
   {"at": T("ब्यास"), "title": "ब्यास नदी", "sub": "दर्रे के दक्षिण में ज़मीन से निकलती है", "icon": "pin", "color": "ice"},
   {"at": T("पतली"), "title": "शुरू में पतली धार", "sub": "आगे चलकर बड़ी नदी", "icon": "sun", "color": "yellow"},
   {"at": T("वही"), "title": "वही ब्यास", "sub": "जो मनाली से होकर बहती है", "icon": "check", "color": "green"}]},
   dim=.42, blur=2, z0=1.0, z1=1.2, f0=[.4, .5], f1=[.6, .5])
t9 = T("और", T("बहती"))
sc(t9, "statement", "rohtang-weather-g-3", {"lines": [{"at": t9, "text": "और आज?", "size": 100, "color": "yellow", "y": 470},
   {"at": T("नवंबर"), "text": "आम तौर पर नवंबर से मई", "size": 56, "pill": "red", "y": 640},
   {"at": T("सैलानियों", T("नवंबर")), "text": "सैलानियों की गाड़ियाँ नहीं", "size": 70, "y": 790}]}, dim=.35, z0=1.25, z1=1.05, f0=[.55, .5], f1=[.4, .45])
t10 = T("पर", T("जातीं"))
sc(t10, "duo", "atal-tunnel-hero-1", {"head": "अटल टनल", "head_icon": "pin", "pill": {"at": T("अक्टूबर"), "text": "अक्टूबर 2020 से"},
   "items": [{"at": T("9.02"), "name": "लंबाई", "value": 9.02, "decimals": 2, "suffix": "", "label": "किलोमीटर", "color": "yellow"},
             {"at": T("46"), "name": "मनाली-लेह", "value": 46, "suffix": "", "label": "किलोमीटर छोटा", "color": "green"}]},
   dim=.4, blur=2, z0=1.05, z1=1.25, f0=[.5, .5], f1=[.45, .55])
t11 = T("आप", T("छोटा", T("46")))
sc(t11, "cta", "atal-tunnel-fig-2", {"line1": "दर्रा या टनल?", "line2": {"at": T("कमेंट"), "text": "कमेंट में बताइए!"}, "follow_at": T("और", T("बताइए")),
   "share": {"at": T("उस", T("बताइए")), "top": "उस दोस्त को भेजिए", "bottom": "जो कहता है: रोहतांग चलें!"}}, dim=.38, z0=1.3, z1=1.1, f0=[.5, .55], f1=[.5, .45])
ep = {"date_label": "23 दिसंबर 2026", "series": "bharat-darshan", "brand": ["भारत", "दर्शन"], "ticker": [], "music": "travel_upbeat.mp3",
      "impacts": [T("लाशों"), n1, T("क्यों"), jm, T("पहाड़", t7), T("9.02"), T("46")], "no_captions_from": t11, "end": {"line": "हर हफ़्ते नई कहानी"},
      "cover": {"bg": "img:rohtang-weather-hero-1", "kicker": "भारत दर्शन", "title": ["नाम का मतलब:", "लाशों का ढेर!"],
                "highlight": "रोहतांग दर्रा, मनाली", "date": ""}, "scenes": S}
json.dump(ep, open(D + "/episode.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", [s["t"] for s in S], [round(S[i + 1]["t"] - S[i]["t"], 1) for i in range(len(S) - 1)])
