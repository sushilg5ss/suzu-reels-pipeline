import json
S = []
def sc(t, kind, bg, params, **o): S.append({"t": t, "kind": kind, "bg": "img:" + bg, "bg_opts": o, "params": params})
sc(0, "hook", "malana-village-fig-1", {"badge": "भारत दर्शन", "line1": "दीवार छुई?", "line2": "तो जुर्माना!", "line2_at": 5.52,
   "pill": {"at": 2.85, "text": "बाहर से आए लोगों के लिए", "color": "orange"}}, dim=.22, z0=1.0, z1=1.25, f0=[.35, .5], f1=[.42, .48])
sc(7.12, "big_number", "malana-village-g-1", {"tag": "मलाणा, कुल्लू", "tag_color": "orange", "at": 10.68, "value": 2652, "label": "मीटर की ऊँचाई (करीब)",
   "sub": "पार्वती घाटी के ऊपर बसा गाँव"}, dim=.35, z0=1.35, z1=1.1, f0=[.5, .55], f1=[.5, .5])
sc(12.8, "statement", "malana-village-g-3", {"lines": [{"at": 13.52, "text": "जरी की तरफ़ से सड़क", "size": 60, "pill": "red", "y": 500},
   {"at": 15.36, "text": "फिर पैदल चढ़ाई", "size": 96, "color": "yellow", "y": 660}]}, dim=.3, z0=1.1, z1=1.3, f0=[.3, .5], f1=[.6, .45])
sc(16.41, "list", "malana-village-g-2", {"badge": "बाहर वालों के लिए नियम", "items": [
   {"at": 19.07, "text": "गाँव वालों को मत छुइए", "icon": "warn"}, {"at": 20.08, "text": "घरों को मत छुइए", "icon": "warn"},
   {"at": 21.24, "text": "मंदिरों को मत छुइए", "icon": "warn"}]}, dim=.4, blur=2, z0=1.25, z1=1.05, f0=[.45, .45], f1=[.5, .55])
sc(23.72, "duo", "malana-village-g-4", {"head": "नियम तोड़ा तो जुर्माना", "head_icon": "warn", "pill": {"at": 24.72, "text": "करीब, रुपये में"},
   "items": [{"at": 25.12, "name": "कम से कम", "value": 2500, "suffix": "", "label": "रुपये", "color": "yellow"},
             {"at": 26.44, "name": "ज़्यादा से ज़्यादा", "value": 3500, "suffix": "", "label": "रुपये", "color": "red"}]},
   dim=.42, blur=3, z0=1.05, z1=1.3, f0=[.6, .5], f1=[.4, .5])
sc(28.91, "fact", "malana_money_on_counter_goldenhour", {"badge": "दुकान पर भी", "line": {"at": 29.48, "text": "पैसे हाथ में नहीं..."},
   "big": {"at": 31.04, "text": "नीचे रखिए", "color": "yellow"}}, dim=.25, z0=1.0, z1=1.15, f0=[.4, .6], f1=[.45, .62])
sc(32.25, "cards", "malana-village-g-5", {"tag": "पर क्यों?", "tag_color": "red", "items": [
   {"at": 34.4, "title": "देवता जमलू का गाँव", "sub": "ऐसी मान्यता है", "icon": "pin", "color": "yellow"},
   {"at": 36.68, "title": "जमदग्नि ऋषि", "sub": "जमलू इन्हीं को माना जाता है", "icon": "sun", "color": "ice"},
   {"at": 39.16, "title": "पवित्रता का नियम", "sub": "इसलिए बाहर वाले कुछ न छुएँ", "icon": "check", "color": "green"}]},
   dim=.38, z0=1.2, z1=1.0, f0=[.5, .4], f1=[.5, .5])
sc(41.05, "split", "malana-village-hero-1", {"title": {"at": 42.04, "text": "गाँव की अपनी संसद!"},
   "left": {"name": "ज्येष्ठांग", "color": "red"}, "right": {"name": "कनिष्ठांग", "color": "navy"}, "line_at": 44.08,
   "items": [{"at": 45.12, "side": "l", "text": "ऊपर का सदन"}, {"at": 46.68, "side": "l", "text": "11 सदस्य"},
             {"at": 47.84, "side": "r", "text": "नीचे का सदन"}, {"at": 49.52, "side": "r", "text": "हर घर से 1 बुज़ुर्ग"}]},
   dim=.3, z0=1.05, z1=1.25, f0=[.3, .5], f1=[.25, .45])
sc(51.55, "board", "malana-village-g-6", {"tag": "अपनी भाषा", "tag_color": "orange", "board": {"at": 52.76, "text": "कणाशी"},
   "line": {"at": 53.68, "text": "आसपास की बोलियों से अलग", "size": 60, "y": 930},
   "ticket": {"at": 55.48, "top": "बाहर वालों को", "text": "नहीं सिखाते"}}, dim=.3, z0=1.3, z1=1.1, f0=[.5, .5], f1=[.55, .4])
sc(57.62, "fact", "malana_greek_helmet_bluehour", {"badge": "एक मान्यता", "line": {"at": 59.84, "text": "सिकंदर के सैनिकों के वंशज?"},
   "big": {"at": 61.88, "text": "सबूत नहीं", "color": "red"}, "sub": {"at": 62.12, "text": "इतिहासकारों को पक्का सबूत नहीं मिला"}},
   dim=.2, z0=1.0, z1=1.18, f0=[.5, .55], f1=[.5, .5])
sc(65.37, "cards", "malana-village-g-1", {"tag": "आज का मलाणा", "tag_color": "orange", "items": [
   {"at": 65.44, "title": "2008 की आग", "sub": "कई पुराने लकड़ी के घर जले", "icon": "warn", "color": "red"},
   {"at": 69.36, "title": "गेट पर लिखे नियम", "sub": "हिंदी और अंग्रेज़ी में", "icon": "pin", "color": "yellow"},
   {"at": 74.29, "title": "इज़्ज़त से जाएँ", "sub": "कुछ न छुएँ, नियम पढ़ें", "icon": "check", "color": "green"}]},
   dim=.45, blur=3, z0=1.0, z1=1.2, f0=[.4, .4], f1=[.6, .6])
sc(77.21, "cta", "malana-village-fig-1", {"line1": "आप निभा पाएँगे?", "line2": {"at": 79.88, "text": "कमेंट में बताइए!"}, "follow_at": 80.29,
   "share": {"at": 81.12, "top": "उस दोस्त को भेजिए", "bottom": "जो हर चीज़ छूकर देखता है"}}, dim=.35, z0=1.4, z1=1.15, f0=[.7, .5], f1=[.6, .5])
ep = {"date_label": "21 दिसंबर 2026", "series": "bharat-darshan", "brand": ["भारत", "दर्शन"], "ticker": [], "music": "travel_upbeat.mp3",
      "impacts": [5.52, 10.68, 25.12, 31.04, 46.68, 61.88], "no_captions_from": 77.21, "end": {"line": "हर हफ़्ते नई कहानी"},
      "cover": {"bg": "img:malana-village-g-2", "kicker": "भारत दर्शन", "title": ["दीवार छुई?", "तो जुर्माना!"],
                "highlight": "हिमाचल का मलाणा गाँव", "date": ""}, "scenes": S}
json.dump(ep, open(__file__.rsplit("/", 1)[0] + "/episode.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", [round(S[i + 1]["t"] - S[i]["t"], 1) for i in range(len(S) - 1)])
