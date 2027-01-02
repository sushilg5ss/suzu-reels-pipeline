import json
P=lambda bg,cue=None,title=None,sub=None,lc=None:{k:v for k,v in {"cue":cue,"bg":bg,"kind":"photo","label":({k:v for k,v in {"title":title,"sub":sub,"cue":lc}.items() if v} if title else None)}.items() if v}
def S(kind,bg,cue=None,**k): d={"kind":kind,"bg":bg,**k}; d.update({"cue":cue} if cue else {}); return d
E={"chip":"शिमला फ़रवरी गाइड","music":"travel_upbeat.mp3","end_bg":"mall-road-shimla-g-3","chapters":[
{"title":"","shots":[
 P("shimla-snowfall-hero-1",None,"शिमला, फ़रवरी में"),
 S("stat",["shimla-snowfall-fig-2","shimla-snowfall-g-4"],"2023-24 की",kicker="सर्दी 2023-24",big="1 फ़रवरी 2024",text="शहर में सीज़न की पहली बर्फ़",color="ice"),
 S("stat","shimla_natural_ice_rink_skaters_sunrise","और इस सर्दी",kicker="आइस रिंक, 30 दिसंबर 2026 तक",big="सिर्फ़ 1 सेशन",text="बर्फ़ जमी ही नहीं",color="red"),
 S("list",["mall-road-shimla-g-1","kufri-tourist-places-g-1","hatu-peak-narkanda-g-3"],"इसलिए इस वीडियो",title="इस वीडियो में",icon="check",items=[
  {"cue":"असली मौसम","text":"असली मौसम"},{"cue":"बर्फ़ के चांस","text":"बर्फ़ के चांस"},{"cue":"बर्फ़ कहाँ मिलेगी","text":"बर्फ़ कहाँ मिलेगी"},{"cue":"टॉय ट्रेन का","text":"टॉय ट्रेन का हाल"},{"cue":"3 रात का","text":"3 रात का प्लान + ख़र्च"}]),
 P("shimla-ghumne-ki-jagah-hero-1-opt","मैं हूँ सुशील"),
 P("shimla-snowfall-g-3","और आख़िर में","आख़िर में:","पहला हफ़्ता या आख़िरी?"),
]},
{"title":"फ़रवरी का मौसम","card_bg":"mall-road-shimla-g-6","shots":[
 P("mall-road-shimla-g-3",None,"शिमला, शाम","फ़रवरी की ठंड"),
 S("table",["shimla-snowfall-g-4","mall-road-shimla-g-1","shimla-snowfall-hero-1"],"मौसम विभाग के",title="औसत तापमान, शिमला (IMD 1991–2020)",cols=["महीना","दिन","रात"],widths=[420,360,360],rows=[
  {"cue":"फ़रवरी में शिमला","cells":["फ़रवरी","10.3°","2.4°"],"color":"gold"},{"cue":"जनवरी में भी","cells":["जनवरी","9.3°","1.7°"]},{"cue":"मार्च में जाकर","cells":["मार्च","14.5°","6.1°"],"color":"green"}]),
 P(["shimla-snowfall-g-7","hatu-peak-narkanda-g-4"],"और बर्फ़ के बाद","बर्फ़ के बाद","रात माइनस में"),
 S("table",["hatu-peak-narkanda-g-3","shimla-snowfall-g-8"],"24 फ़रवरी 2024",title="24 फ़रवरी 2024: रात का तापमान",cols=["जगह","न्यूनतम"],widths=[520,520],rows=[
  {"cue":"शिमला में 0","cells":["शिमला","0°"]},{"cue":"कुफ़री में माइनस","cells":["कुफ़री","−2.2°"],"color":"ice"},{"cue":"और नारकंडा में","cells":["नारकंडा","−3.8°"],"color":"ice"}]),
 S("stat","hatu-peak-narkanda-g-2","फ़रवरी का रिकॉर्ड",kicker="फ़रवरी का रिकॉर्ड, शिमला",big="−8.5°",text="अब तक की सबसे ठंडी फ़रवरी रात",color="ice"),
 S("table",["mall-road-shimla-g-6","shimla-ghumne-ki-jagah-g-9"],"एक अच्छी बात",title="शिमला में सूरज कब ढलता है",cols=["तारीख़","सूर्यास्त"],widths=[520,520],rows=[
  {"cue":"1 जनवरी को","cells":["1 जनवरी","5:29 pm"]},{"cue":"1 फ़रवरी को","cells":["1 फ़रवरी","5:56 pm"],"color":"gold"},{"cue":"और 28 फ़रवरी","cells":["28 फ़रवरी","6:18 pm"],"color":"green"}]),
]},
{"title":"क्या फ़रवरी में बर्फ़ मिलेगी?","card_bg":"shimla-snowfall-g-3","shots":[
 P("shimla-snowfall-g-3",None,"मॉल रोड, बर्फ़ के बाद"),
 S("table",["shimla-snowfall-fig-2","shimla-snowfall-g-6"],"मौसम विभाग के औसत",title="औसत बर्फ़, शिमला (IMD 1990–2010)",cols=["महीना","बर्फ़","दिन"],widths=[420,360,360],rows=[
  {"cue":"शिमला में फ़रवरी","cells":["फ़रवरी","43 cm","4.2"],"color":"gold"},{"cue":"जनवरी में 42","cells":["जनवरी","42 cm","4.2"]},{"cue":"और दिसंबर में","cells":["दिसंबर","7 cm","1.3"],"color":"red"}]),
 S("quote","mall-road-shimla-g-1","मतलब कागज़ पर",lines=["कागज़ पर फ़रवरी,","जनवरी जितना ही अच्छा"],highlight=1),
 P("shimla-snowfall-g-4","और पिछले कई","हाल के सालों में","बर्फ़ जनवरी या फ़रवरी की शुरुआत में"),
 S("quote","storm_clouds_valley","लेकिन औसत एक",lines=["औसत एक चीज़,","असली साल दूसरी"],highlight=1),
]},
{"title":"","shots":[
 S("table",["shimla-snowfall-fig-2","hatu-peak-narkanda-g-5","kufri-tourist-places-g-7"],None,title="पिछली 3 फ़रवरी",cols=["साल","क्या हुआ"],widths=[300,880],rows=[
  {"cells":["2024","1 फ़रवरी: शहर में पहली बर्फ़"],"color":"green"},{"cue":"2025 में, 5","cells":["2025","ऊँचे इलाक़ों और कुफ़री में"],"color":"gold"},{"cue":"और 2026 में","cells":["2026","कुफ़री 4 cm, शहर में बारिश"],"color":"red"}]),
 S("stat","shimla-ghumne-ki-jagah-g-4","तो सीधी बात",kicker="सीधी बात",big="वादा नहीं",text="शहर में ताज़ा बर्फ़ का वादा कोई नहीं कर सकता",color="red"),
 P(["hatu-peak-narkanda-g-2","kufri-tourist-places-g-1"],"लेकिन कुफ़री, नारकंडा","ऊपर की पहाड़ियाँ","बर्फ़ पड़ी मिलने के अच्छे चांस"),
 S("quote","hatu-peak-narkanda-g-4","इसलिए प्लान में",lines=["प्लान में 1 दिन","ऊपर की पहाड़ियों का"],highlight=1),
]},
{"title":"बर्फ़ कहाँ मिलेगी: कुफ़री, नारकंडा, चायल","card_bg":"kufri-tourist-places-hero-1","shots":[
 S("route","shimla-snowfall-g-6",None,title="शिमला से कुफ़री",stops=[
  {"name":"शिमला"},{"cue":"ढली होकर","name":"ढली"},{"cue":"करीब 16 से","name":"कुफ़री","sub":"करीब 16–20 km","color":"gold"}]),
 P(["kufri-tourist-places-g-1","kufri-tourist-places-g-2"],"बर्फ़ हो, तो","कुफ़री","घोड़े, स्लेज, स्नो ट्यूब"),
 S("stat","kufri-tourist-places-fig-1","बस सवारी से",kicker="सवारी से पहले",big="रेट तय करो",text="रेट और रास्ता पहले बात करके",color="gold"),
 S("stat","hatu-peak-narkanda-g-3","दूसरा, नारकंडा",kicker="नारकंडा",big="करीब 60 km",text="शिमला से; ऊँचाई करीब 2,700 m",color="ice"),
 P(["hatu-peak-narkanda-g-5","shimla-snowfall-g-8"],"ये कुफ़री से","नारकंडा","बर्फ़ कुफ़री से ज़्यादा देर"),
 S("stat","hatu-peak-narkanda-g-2","नए लोगों के",kicker="अच्छी बर्फ़ हो तो",big="स्कीइंग",text="नए लोगों के लिए ढलानें और छोटे कोर्स",color="ice"),
 P(["chail-weather-g-1","chail-weather-g-2"],"और तीसरा, चायल","चायल","कुफ़री होकर करीब 44 km"),
 P("chail-weather-fig-1","पुराना महल,","चायल","पुराना महल, शांत दिन"),
]},
{"title":"","shots":[
 P("shimla-snowfall-g-6",None,"भारी बर्फ़ के बाद","ढली के आगे सड़क सबसे पहले रुकती है"),
 S("stat","hatu-peak-narkanda-g-1","जनवरी 2026 की",kicker="जनवरी 2026, पहली बड़ी बर्फ़",big="ढली से आगे बंद",text="जब तक सड़क साफ़ नहीं हुई",color="red"),
 S("stat","shimla-snowfall-g-7","और इसी 17",kicker="17 दिसंबर 2026, कुफ़री",big="करीब 1 घंटा जाम",text="हल्की बर्फ़ देखने हज़ारों लोग",color="red"),
 S("list",["black_ice_sunrise_red_suv_chains","hatu-peak-narkanda-g-4"],"इसलिए नियम सीधा",title="बर्फ़ वाले दिन का नियम",icon="num",items=[
  {"cue":"सुबह साढ़े 8","text":"सुबह 8:30 तक निकलो"},{"cue":"अंधेरे से पहले","text":"अंधेरे से पहले लौटो"},{"cue":"और बर्फ़ में","text":"चेन या अच्छे टायर के बिना आगे नहीं"}]),
]},
{"title":"शिमला शहर में क्या करें","card_bg":"mall-road-shimla-g-1","shots":[
 P(["mall-road-shimla-g-1","shimla-snowfall-fig-2"],None,"रिज और क्राइस्ट चर्च","बर्फ़ के बाद सबसे सुंदर"),
 P("shimla-ghumne-ki-jagah-g-4","बस जूते अच्छी","पकड़ वाले जूते","सुबह ढलानों पर बर्फ़ जमती है"),
 P("shimla-ghumne-ki-jagah-g-5","फिर जाखू मंदिर","जाखू मंदिर","शहर की सबसे ऊँची जगह, करीब 2,450 m"),
 P("shimla-snowfall-g-4","रोपवे से जाओ","जाखू की पहाड़ी","रोपवे, या सुबह जल्दी चढ़ाई"),
 P("shimla_natural_ice_rink_skaters_sunrise","और आइस स्केटिंग","आइस स्केटिंग रिंक","बर्फ़ सिर्फ़ साफ़, बहुत ठंडी रातों में जमती है"),
 S("stat","mall-road-shimla-g-4","सीज़न दिसंबर से",kicker="रिंक का सीज़न",big="दिसंबर–फ़रवरी",text="पर हर सेशन मौसम पर टिका",color="ice"),
 S("stat","mall-road-shimla-g-3","इस बार 20",kicker="सीज़न 2026-27",big="20 दिसंबर",text="पहला सेशन; 30 दिसंबर तक बस वही एक",color="ice"),
 S("quote","shimla-snowfall-g-4","तो रिंक को",lines=["रिंक = बोनस,","प्लान नहीं"],highlight=1),
]},
{"title":"रास्ता और टॉय ट्रेन","card_bg":"barog-dagshai-hero-1","shots":[
 S("table",["solan-tourist-places-g-4","solan-tourist-places-g-7"],None,title="शिमला तक सड़क (करीब)",cols=["कहाँ से","दूरी","समय"],widths=[380,340,440],rows=[
  {"cells":["चंडीगढ़","115 km","3–3.5 घंटे"],"color":"gold"},{"cue":"कालका से करीब","cells":["कालका","85 km",""]},{"cue":"और दिल्ली से","cells":["दिल्ली","345 km","7–8 घंटे"]}]),
 P("barog-dagshai-hero-1","और टॉय ट्रेन?","कालका–शिमला रेलवे","बड़ोग स्टेशन"),
 S("stat",["barog-dagshai-g-3","barog-dagshai-hero-1"],"कालका से शिमला की",kicker="पुल नंबर 57, तक्सल–गुम्मा",big="10 ट्रेनें रद्द",text="20 जनवरी 2027 तक",color="red"),
 S("stat","barog-dagshai-g-7","अभी एक ट्रेन",kicker="अभी",big="1 ट्रेन",text="सिर्फ़ धरमपुर से शिमला",color="gold"),
 S("quote",["shimla-ghumne-ki-jagah-hero-1-opt","solan-tourist-places-g-8"],"ये तारीख़ पहले",lines=["फ़रवरी का आदेश अभी नहीं।","टिकट से पहले 139 पर देखो।"],highlight=1),
]},
{"title":"3 रात का प्लान (चंडीगढ़ से)","card_bg":"mall-road-shimla-g-6","shots":[
 P("mall-road-shimla-fig-1",None,"3 रात, 4 दिन","स्क्रीनशॉट ले लो"),
 P(["mall-road-shimla-g-3","mall-road-shimla-g-6"],"पहला दिन।","दिन 1: चंडीगढ़ से शिमला","शाम रिज और मॉल रोड"),
 P(["kufri-tourist-places-hero-1","hatu-peak-narkanda-g-3"],"दूसरा दिन।","दिन 2: कुफ़री, फिर नारकंडा","सड़क खुली हो तो"),
 P(["shimla-ghumne-ki-jagah-g-5","shimla-ghumne-ki-jagah-g-7"],"तीसरा दिन।","दिन 3: जाखू, फिर चायल या नालदेहरा","रात को रिंक, अगर चल रहा हो"),
 S("stat","hatu-peak-narkanda-g-7","अगर बर्फ़ का",kicker="बर्फ़ का फ़ोरकास्ट?",big="प्लान B",text="दिन 2 और 3 आपस में बदल दो",color="gold"),
 S("list","shimla-snowfall-fig-2","चौथा दिन।",title="3 रात एक नज़र में",icon="num",items=[
  {"text":"शिमला: रिज, मॉल रोड"},{"text":"कुफ़री + नारकंडा"},{"text":"जाखू + चायल / नालदेहरा"},{"cue":"नाश्ता, क्राइस्ट","text":"चर्च, वापसी"},{"cue":"और अगर भारी","text":"सड़क बंद? यही ख़ाली दिन"}]),
]},
{"title":"ख़र्च: एक आदमी का हिसाब","card_bg":"mall-road-shimla-g-5","shots":[
 S("stat",["mall-road-shimla-g-5","mall-road-shimla-fig-1"],None,kicker="दिल्ली से, 3 दिन, बजट",big="₹5,500–7,600",text="प्रति व्यक्ति, करीब",color="gold"),
 S("table",["mall-road-shimla-g-4","shimla-snowfall-g-7","shimla-ghumne-ki-jagah-g-5"],"इसमें बस,",title="3 दिन, प्रति व्यक्ति (₹, करीब)",cols=["क्या","बजट"],widths=[660,480],rows=[
  {"cue":"इसमें बस,","cells":["बस, आना-जाना","1,080–2,600"]},{"cue":"2 लोगों में","cells":["कमरा, 2 रात (आधा)","1,000–1,500"]},{"cue":"खाना,","cells":["खाना, 3 दिन","करीब 1,500"]},{"cue":"और कुफ़री-फागू-मशोबरा","cells":["टैक्सी दिन (₹2,500 ÷ 2)","1,250"]},{"cue":"टैक्सी दिन","cells":["रोपवे और टिकट","720–750"]},{"cue":"शामिल है","cells":["टोटल","5,500–7,600"],"total":True}]),
 S("stat","solan-tourist-places-g-7","चंडीगढ़ से यही",kicker="चंडीगढ़ से, वही ट्रिप",big="₹5,000–7,100",text="प्रति व्यक्ति, करीब",color="green"),
 S("stat","mall-road-shimla-hero-1","और अपनी गाड़ी",kicker="अपनी गाड़ी + 3 स्टार होटल",big="₹10,500–18,000",text="प्रति व्यक्ति, करीब",color="gold"),
 S("stat",["shimla-snowfall-g-3","shimla-snowfall-hero-1"],"और फ़रवरी की",kicker="हमारे ऑफ़ सीज़न रेट",big="6 जनवरी–14 मार्च",text="क्रिसमस–न्यू ईयर पर करीब 25% ज़्यादा",color="green"),
]},
{"title":"5 ग़लतियाँ","card_bg":"shimla-snowfall-g-7","shots":[
 S("list",["shimla-snowfall-g-7","kufri-tourist-places-g-7","barog-dagshai-g-7","shimla-ghumne-ki-jagah-g-4"],None,title="ये 5 ग़लतियाँ मत करना",icon="cross",items=[
  {"cue":"पहली, सिर्फ़","text":"सिर्फ़ शहर में बर्फ़ की उम्मीद","sub":"कुफ़री या नारकंडा का दिन रखो"},{"cue":"दूसरी, कोई","text":"कोई ख़ाली दिन नहीं"},{"cue":"तीसरी, टॉय","text":"टॉय ट्रेन, बिना हाल देखे"},{"cue":"चौथी, हल्के","text":"हल्के जूते","sub":"पकड़ वाले, वॉटरप्रूफ़ + 2 जोड़ी ऊनी मोज़े"},{"cue":"और पाँचवीं","text":"सिर्फ़ मोटी जैकेट"}]),
 S("list",["hatu-peak-narkanda-g-2","power_line_repair"],"साथ में थर्मल",title="साथ रखो",icon="check",items=[
  {"cue":"साथ में थर्मल","text":"थर्मल"},{"cue":"टोपी, दस्ताने","text":"टोपी, दस्ताने"},{"cue":"धूप का चश्मा","text":"धूप का चश्मा"},{"cue":"और पावर बैंक","text":"पावर बैंक","sub":"भारी बर्फ़ के बाद बिजली अक्सर जाती है"}]),
]},
{"title":"पहला हफ़्ता या आख़िरी?","card_bg":"hatu-peak-narkanda-g-3","shots":[
 S("quote","shimla-snowfall-hero-1",None,lines=["फ़रवरी का पहला हिस्सा,","या दूसरा?"],highlight=1),
 S("list",["hatu-peak-narkanda-g-3","shimla-snowfall-fig-2"],"1 से 14",title="1–14 फ़रवरी",icon="check",items=[
  {"cue":"शहर में बर्फ़ के","text":"शहर में बर्फ़: सबसे अच्छे चांस"},{"cue":"और कुफ़री-नारकंडा भी","text":"कुफ़री–नारकंडा भी अच्छे"},{"cue":"पर भारी बर्फ़","text":"भारी बर्फ़ के बाद 1 दिन सड़क बंद","icon":"cross"},{"cue":"ये बर्फ़ के","text":"बर्फ़ के शौक़ीन, परिवार"}]),
 S("list",["kufri-tourist-places-hero-1","mall-road-shimla-g-6"],"15 से 28",title="15–28 फ़रवरी",icon="check",items=[
  {"cue":"शहर में चांस","text":"शहर में बर्फ़ के चांस कम","icon":"cross"},{"cue":"पर कुफ़री और","text":"कुफ़री–नारकंडा अक्सर सफ़ेद"},{"cue":"सड़कें ज़्यादा","text":"सड़कें ज़्यादा साफ़, दिन लंबे"},{"cue":"ये कपल्स","text":"कपल्स, पहली बार पहाड़"}]),
 S("stat","mall-road-shimla-hero-1","और एक बात।",kicker="14 फ़रवरी 2027 = रविवार",big="भीड़!",text="वैलेंटाइन वाला वीकेंड",color="red"),
]},
{"title":"","shots":[
 P(["hatu-peak-narkanda-g-3","shimla-snowfall-g-3"],None,"पहला हफ़्ता या आख़िरी?","कमेंट में लिखिए"),
 P("kufri-tourist-places-g-1","और आपको बर्फ़","बर्फ़ या धूप?","कमेंट में लिखिए"),
 S("cta","shimla-snowfall-hero-1","ये वीडियो उस",title="शेयर करें, सब्सक्राइब करें"),
]}],
"thumbs":[
 {"bg":"shimla-snowfall-fig-2","kicker":"फ़रवरी 2027","title":["शिमला में","बर्फ़ मिलेगी?"],"highlight":"पहला या आख़िरी हफ़्ता?","side":"l"},
 {"bg":"hatu-peak-narkanda-g-3","kicker":"SHIMLA FEBRUARY","title":["फ़रवरी में","शिमला?"],"highlight":"बर्फ़ + प्लान + ख़र्च","side":"l"},
 {"bg":"mall-road-shimla-g-1","kicker":"फ़रवरी 2027","title":["बर्फ़","कहाँ मिलेगी?"],"highlight":"कुफ़री + नारकंडा","side":"r"}]}
json.dump(E,open(__file__.replace("make.py","episode.json"),"w"),ensure_ascii=False,indent=1)
