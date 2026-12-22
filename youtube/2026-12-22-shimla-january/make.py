import json
P=lambda bg,cue=None,title=None,sub=None,lc=None:{k:v for k,v in {"cue":cue,"bg":bg,"kind":"photo","label":({k:v for k,v in {"title":title,"sub":sub,"cue":lc}.items() if v} if title else None)}.items() if v}
def S(kind,bg,cue=None,**k): d={"kind":kind,"bg":bg,**k}; d.update({"cue":cue} if cue else {}); return d
E={"chip":"शिमला विंटर गाइड","music":"travel_upbeat.mp3","end_bg":"shimla-ghumne-ki-jagah-g-3","chapters":[
{"title":"","shots":[
 P("shimla-snowfall-hero-1",None,"शिमला, सर्दियों में"),
 S("stat","shimla-snowfall-g-6","पिछली सर्दी में",kicker="सर्दी 2025-26",big="23 जनवरी",text="करीब 3 महीने के सूखे के बाद पहली बर्फ़",color="ice"),
 S("stat","snowfall_road_clearing","उसी दिन पूरे",kicker="23 जनवरी 2026, हिमाचल",big="565",text="सड़कें एक दिन में बंद",color="red"),
 S("stat","traffic_jam_snow","और शिमला से",kicker="ढली–कुफ़री रोड",big="फँसे!",text="बसें और गाड़ियाँ बर्फ़ में अटकीं",color="red"),
 S("list",["mall-road-shimla-g-1","kufri-tourist-places-hero-1"],"इसलिए इस वीडियो",title="इस वीडियो में",icon="check",items=[
  {"cue":"शिमला में बर्फ़ के","text":"बर्फ़ के असली चांस"},{"cue":"कुफ़री और नारकंडा में","text":"कुफ़री और नारकंडा"},{"cue":"टॉय ट्रेन का","text":"टॉय ट्रेन का ताज़ा हाल"},{"cue":"4 दिन का","text":"4 दिन का प्लान"},{"cue":"और एक आदमी","text":"एक आदमी का ख़र्च"}]),
 P("shimla-ghumne-ki-jagah-hero-1","मैं हूँ सुशील"),
 P("mall-road-shimla-g-3","और आख़िर में","आख़िर में: सबसे सस्ती तारीख़ें"),
]},
{"title":"मौसम: बर्फ़ के असली चांस","card_bg":"shimla-snowfall-fig-2","shots":[
 P("shimla-snowfall-g-3"),
 S("stat","mall-road-shimla-g-1","मौसम विभाग के",kicker="जनवरी का औसत (IMD 1991–2020)",big="9° / 2°",text="दिन करीब 9 डिग्री, रात करीब 2",color="ice"),
 S("stat","shimla-snowfall-g-4","और जनवरी का रिकॉर्ड",kicker="जनवरी का रिकॉर्ड",big="−10.6°",text="जनवरी का अब तक का सबसे कम तापमान",color="ice"),
 S("table","shimla-snowfall-fig-2","औसत जनवरी में",title="औसत बर्फ़, शिमला (IMD)",cols=["महीना","बर्फ़","दिन"],widths=[420,360,360],rows=[
  {"cells":["जनवरी","42 cm","4.2"],"color":"gold"},{"cue":"दिसंबर में बस","cells":["दिसंबर","7 cm","1.3"],"color":"red"},{"cue":"और फ़रवरी में","cells":["फ़रवरी","43 cm","4.2"],"color":"ice"}]),
 S("quote","shimla-snowfall-hero-1","मतलब, क्रिसमस",lines=["क्रिसमस से ज़्यादा चांस","जनवरी और फ़रवरी में!"],highlight=1),
 P("mall-road-shimla-g-6","दिन में धूप","रिज, शिमला"),
 P(["shimla-ghumne-ki-jagah-g-4","shimla-snowfall-g-3"],"लेकिन शाम को","बर्फ़ के बाद मॉल रोड","छाँव वाली गलियाँ देर सुबह तक जमी"),
]},
{"title":"","shots":[
 S("quote","hatu-peak-narkanda-g-2",None,lines=["बर्फ़ तारीख़ देखकर","नहीं गिरती!"],highlight=1),
 S("list","shimla-snowfall-g-6","ये पश्चिमी",title="पश्चिमी विक्षोभ",icon="num",items=[
  {"cue":"ये पश्चिमी","text":"2–3 दिन बादल और बर्फ़"},{"cue":"फिर साफ़ धूप","text":"फिर साफ़ धूप"}]),
 S("table",["kufri-tourist-places-hero-1","hatu-peak-narkanda-g-3","shimla-snowfall-g-3"],"कभी बर्फ़ जल्दी",title="शिमला में पहली बर्फ़ कब आई?",cols=["सर्दी","पहली बर्फ़"],widths=[440,700],rows=[
  {"cells":["2024-25","दिसंबर की शुरुआत"],"color":"green"},{"cue":"2023 में, 13","cells":["2022-23","13 जनवरी तक नहीं"],"color":"red"},{"cue":"और 2026 में","cells":["2025-26","23 जनवरी"],"color":"red"}]),
 P("shimla-snowfall-g-7","तो कोई भी","कुफ़री","बर्फ़ का पक्का वादा कोई नहीं कर सकता"),
 S("list","mall-road-shimla-hero-1","सही तरीक़ा है",title="बर्फ़ का सही तरीक़ा",icon="check",items=[
  {"cue":"जनवरी में जाओ","text":"जनवरी में जाओ"},{"cue":"एक दिन ख़ाली","text":"एक दिन ख़ाली रखो"},{"cue":"और जाने से","text":"आख़िरी हफ़्ते IMD फ़ोरकास्ट देखो"}]),
]},
{"title":"बर्फ़ कहाँ मिलेगी: कुफ़री, फागू, नारकंडा","card_bg":"kufri-tourist-places-hero-1","shots":[
 P("hatu-peak-narkanda-g-2",None,"ऊपर की पहाड़ियाँ","शहर सूखा, ऊपर बर्फ़"),
 S("route","shimla-snowfall-g-6","पहला, कुफ़री",title="शिमला से कुफ़री (NH-5)",stops=[
  {"name":"शिमला","sub":"2,376 m"},{"cue":"ढली होकर","name":"ढली"},{"cue":"साफ़ रास्ते पर","name":"कुफ़री","sub":"करीब 16 km","color":"gold"}]),
 P(["kufri-tourist-places-g-1","kufri-tourist-places-fig-1"],"यहाँ घोड़े","कुफ़री: याक और घोड़े","महासू पीक तक"),
 S("stat","kufri-tourist-places-g-2","बस सवारी से",kicker="सवारी से पहले",big="रेट तय करो",text="रेट, रास्ता और समय पहले",color="gold"),
 S("quote","kufri-tourist-places-hero-1","और अगर बर्फ़",lines=["बर्फ़ नहीं मिली?","स्नो किंगडम: साल भर बर्फ़"],highlight=1),
 S("quote","kufri-tourist-places-g-3","दूसरा, फागू",lines=["दूसरा: फागू","सेब के बाग़, भीड़ कम"],highlight=0),
]},
{"title":"","shots":[
 P(["hatu-peak-narkanda-g-3","narkanda-ka-mausam-g-1"],None,"नारकंडा","शिमला से करीब 60 km"),
 S("stat","hatu-peak-narkanda-g-5","यहाँ नए लोगों",kicker="नारकंडा, 2,708 m",big="स्कीइंग",text="नए लोगों के लिए ढलान",color="ice"),
 P(["hatu-peak-narkanda-hero-1","hatu-peak-narkanda-fig-1"],"और करीब 8","हाटू पीक"),
 S("stat","hatu-peak-narkanda-g-4","लेकिन भारी बर्फ़",kicker="भारी बर्फ़ के बाद",big="बंद",text="हाटू की सड़क अक्सर बंद",color="red"),
 S("list",["shimla-snowfall-g-6","hatu-peak-narkanda-g-4","kufri-tourist-places-g-7"],"और एक नियम",title="बर्फ़ वाले दिन का नियम",icon="num",items=[
  {"cue":"ताज़ा बर्फ़ के","text":"ढली के आगे सड़क पहले बंद"},{"cue":"सुबह 9 बजे","text":"सुबह 9 बजे तक निकलो"},{"cue":"अंधेरे से पहले","text":"अंधेरे से पहले लौटो"},{"cue":"और बिना चेन","text":"बिना चेन वाली गाड़ी आगे नहीं"}]),
 P(["chail-weather-g-5","naldehra-mashobra-g-6-scaled"],"और चायल या","चायल और मशोबरा","यहाँ बर्फ़ मिले तो बोनस"),
]},
{"title":"रास्ता: बस, गाड़ी और टॉय ट्रेन","card_bg":"barog-dagshai-hero-1","shots":[
 S("route","solan-tourist-places-g-4",None,title="चंडीगढ़ से शिमला: करीब 115 km",stops=[
  {"name":"चंडीगढ़"},{"cue":"परवाणू और","name":"परवाणू"},{"cue":"सोलन होकर","name":"सोलन"},{"cue":"आमतौर पर","name":"शिमला","sub":"साढ़े 3–4 घंटे","color":"gold"}]),
 S("table",["mall-road-shimla-g-5","solan-tourist-places-g-4"],"दिल्ली से करीब",title="दिल्ली से शिमला",cols=["कैसे","कितना (करीब)"],widths=[500,640],rows=[
  {"cells":["दूरी","345 km, 7–8 घंटे"]},{"cue":"दिल्ली से सरकारी","cells":["सरकारी बस","₹540 से"]},{"cue":"और AC वोल्वो","cells":["AC वोल्वो","₹1,300–2,800"]}]),
 S("stat","solan-tourist-places-g-7","हवाई जहाज़ से",kicker="हवाई जहाज़ से",big="चंडीगढ़",text="सुबह का कोहरा फ़्लाइट लेट कर सकता है",color="ice"),
 P("barog-dagshai-hero-1","और टॉय ट्रेन?","कालका–शिमला रेलवे","बड़ोग स्टेशन और सुरंग"),
 S("stat","barog-dagshai-g-7","तक्सल और गुम्मा",kicker="पुल नंबर 57, तक्सल–गुम्मा",big="10 ट्रेनें रद्द",text="20 जनवरी 2027 तक",color="red"),
 S("stat","barog-dagshai-g-3","एक ट्रेन सिर्फ़",kicker="अभी चल रही",big="धरमपुर–शिमला",text="सिर्फ़ एक ट्रेन, आधे रास्ते",color="gold"),
 S("quote","barog-dagshai-hero-1","ये तारीख़ पहले",lines=["तारीख़ पहले भी बढ़ी है।","बुकिंग से पहले 139 पर देखो।"],highlight=1),
]},
{"title":"जनवरी में शिमला में क्या करें","card_bg":"shimla-ghumne-ki-jagah-g-3","shots":[
 P("mall-road-shimla-hero-1",None,"शिमला, रिज"),
 P("shimla_natural_ice_rink_skaters_sunrise","सबसे ख़ास, आइस","आइस स्केटिंग रिंक"),
 S("stat","shimla_natural_ice_rink_skaters_sunrise","इस बार सीज़न",kicker="सीज़न 2026-27",big="20 दिसंबर",text="से स्केटिंग, सुबह 8–10 (बर्फ़ जमी हो तो)",color="ice"),
 P(["mall-road-shimla-hero-1","shimla-snowfall-fig-2"],"फिर रिज,","रिज और क्राइस्ट चर्च"),
 P("mall-road-shimla-fig-1","और पास में","मॉल रोड, स्कैंडल पॉइंट"),
 P("shimla-ghumne-ki-jagah-g-5","जाखू मंदिर","जाखू मंदिर","बर्फ़ के बाद रोपवे या टैक्सी"),
 P("shimla-ghumne-ki-jagah-fig-2","और वायसरीगल","वायसरीगल लॉज","₹200 (भारतीय), सोमवार बंद"),
]},
{"title":"4 दिन का प्लान (चंडीगढ़ से)","card_bg":"mall-road-shimla-g-1","shots":[
 P("shimla-ghumne-ki-jagah-hero-1",None,"4 दिन का प्लान","स्क्रीनशॉट ले लीजिए"),
 P(["mall-road-shimla-g-3","mall-road-shimla-g-6"],"पहला दिन।","दिन 1: चंडीगढ़ से शिमला","3 बजे तक पहुँचो, शाम रिज पर"),
 P(["shimla-snowfall-g-7","kufri-tourist-places-g-1"],"दूसरा दिन।","दिन 2: कुफ़री और फागू"),
 S("stat","shimla-ghumne-ki-jagah-g-5","अगर उस सुबह",kicker="रास्ता बंद?",big="प्लान B",text="पहले जाखू और रिंक, कुफ़री अगले दिन",color="gold"),
 P(["hatu-peak-narkanda-g-5","hatu-peak-narkanda-hero-1"],"तीसरा दिन।","दिन 3: नारकंडा","स्कीइंग, बर्फ़, सड़क खुली हो तो हाटू"),
 P(["shimla-ghumne-ki-jagah-fig-2","shimla-ghumne-ki-jagah-g-3"],"चौथा दिन।","दिन 4: वायसरीगल लॉज, चर्च","लंच के बाद वापसी"),
 S("list","shimla-snowfall-hero-1","देखा? हर",title="4 दिन एक नज़र में",icon="num",items=[
  {"text":"शिमला, रिज, मॉल रोड"},{"text":"कुफ़री और फागू"},{"text":"नारकंडा, हाटू"},{"text":"वायसरीगल लॉज, वापसी"}]),
 P("manali-mall-road-night","और 5-6 दिन","आगे मनाली?","5–6 दिन हों तो"),
]},
{"title":"ख़र्च: एक आदमी का हिसाब","card_bg":"mall-road-shimla-g-5","shots":[
 P("mall-road-shimla-g-4",None,"दिल्ली से, 3 दिन / 2 रात","2 लोग एक कमरे में, ख़र्च एक आदमी का"),
 S("table",["mall-road-shimla-g-5","mall-road-shimla-hero-1","shimla-snowfall-g-7","shimla-ghumne-ki-jagah-g-5"],"बस, आना-जाना",title="3 दिन का ख़र्च, प्रति व्यक्ति (₹, करीब)",cols=["क्या","बजट"],widths=[640,500],rows=[
  {"cue":"बस, आना-जाना","cells":["बस, आना-जाना","1,080–2,600"]},{"cue":"2 रात का","cells":["कमरा, 2 रात (आधा)","1,000–1,500"]},{"cue":"3 दिन का खाना","cells":["खाना, 3 दिन","करीब 1,500"]},{"cue":"कुफ़री, फागू और","cells":["टैक्सी दिन (₹2,500 ÷ 2)","1,250"]},{"cue":"और रोपवे और","cells":["रोपवे और टिकट","720–750"]},{"cue":"तो टोटल?","cells":["टोटल","5,500–7,600"],"total":True}]),
 S("stat","mall-road-shimla-hero-1","प्राइवेट गाड़ी",kicker="प्राइवेट गाड़ी + 3 स्टार",big="₹10,500–18,000",text="प्रति व्यक्ति, करीब",color="gold"),
 S("quote","shimla-snowfall-hero-1","बस इतना याद",lines=["ये अंदाज़ा है, बिल नहीं।","रेट तारीख़ के साथ बदलते हैं।"]),
]},
{"title":"जनवरी की सस्ती और महँगी तारीख़ें","card_bg":"shimla-snowfall-g-3","shots":[
 P("shimla-ghumne-ki-jagah-g-9",None,"सस्ती तारीख़ें"),
 S("stat","traffic_jam_snow","2027 में नया",kicker="नया साल शुक्रवार को",big="1–5 जनवरी",text="लंबा वीकेंड, शिमला भरा रहता है",color="red"),
 P("mall-road-shimla-g-2","रिज पर विंटर","विंटर कार्निवल, रिज","हर साल 24 दिसंबर से 1 जनवरी"),
 S("stat",["mall-road-shimla-g-1","shimla-snowfall-g-3"],"6 जनवरी से",kicker="ऑफ़-सीज़न",big="6 जनवरी से",text="भीड़ कम, होटल में छूट",color="green"),
 S("stat","shimla-snowfall-g-4","बस जिस हफ़्ते",kicker="ध्यान रहे",big="बर्फ़ का फ़ोरकास्ट",text="उस वीकेंड अचानक भीड़",color="ice"),
 S("stat","hatu-peak-narkanda-g-7","फिर 26 जनवरी",kicker="रिपब्लिक डे: मंगलवार",big="23–26 जनवरी",text="लंबा वीकेंड, भीड़ फिर बढ़ेगी",color="red"),
 S("stat",["shimla-snowfall-hero-1","mall-road-shimla-hero-1"],"यानी सबसे",kicker="सबसे बढ़िया खिड़की",big="6–22 जनवरी",text="रेट कम, भीड़ कम",color="green"),
 S("stat","mall-road-shimla-g-6","और 13 जनवरी",kicker="बोनस",big="13 जनवरी",text="लोहड़ी के अलाव",color="gold"),
]},
{"title":"5 ग़लतियाँ जो हर साल होती हैं","card_bg":"black_ice_road","shots":[
 P("shimla-snowfall-g-3"),
 S("list",["shimla-snowfall-g-7","mall-road-shimla-g-1","black_ice_road","barog-dagshai-g-3","hatu-peak-narkanda-g-7"],"नंबर 1।",title="ये 5 ग़लतियाँ मत करना",icon="cross",items=[
  {"cue":"नंबर 1।","text":"बर्फ़ के लिए सिर्फ़ 1 दिन","sub":"एक दिन ख़ाली रखो"},{"cue":"नंबर 2।","text":"सादे स्पोर्ट्स शूज़","sub":"गहरी पकड़ वाले वाटरप्रूफ़ जूते"},{"cue":"नंबर 3।","text":"बिना चेन ढली से आगे","sub":"ताज़ा बर्फ़ में सबसे ख़तरनाक"},{"cue":"नंबर 4।","text":"टॉय ट्रेन, बिना स्टेटस देखे","sub":"पहले 139 पर देखो"},{"cue":"नंबर 5।","text":"शाम तक ऊपर रुकना","sub":"साढ़े 5 के बाद ठंड तेज़"}]),
 S("list","hatu-peak-narkanda-g-2","और हाँ, थर्मल",title="साथ रखो",icon="check",items=[
  {"cue":"और हाँ, थर्मल","text":"थर्मल"},{"cue":"दस्ताने और","text":"दस्ताने"},{"cue":"पावर बैंक","text":"पावर बैंक","sub":"ठंड में बैटरी जल्दी गिरती है"}]),
]},
{"title":"","shots":[
 P(["kufri-tourist-places-g-1","hatu-peak-narkanda-g-3"],None,"कुफ़री या नारकंडा?","कमेंट में लिखिए"),
 P(["mall-road-shimla-g-1","shimla-snowfall-g-3"],"अगर आप पहले","आपका शिमला टिप?","कमेंट में लिखिए"),
 S("cta","shimla-snowfall-hero-1","और चैनल को",title="सब्सक्राइब कर लीजिए"),
]}],
"thumbs":[
 {"bg":"shimla-ghumne-ki-jagah-g-3","kicker":"जनवरी 2027","title":["शिमला में","बर्फ़ कब?"],"highlight":"कुफ़री + नारकंडा + ख़र्च","side":"r"},
 {"bg":"kufri-tourist-places-g-1","kicker":"SHIMLA KUFRI","title":["बर्फ़ यहाँ","मिलेगी!"],"highlight":"4 दिन का प्लान + ख़र्च","side":"l"},
 {"bg":"shimla-snowfall-fig-2","kicker":"शिमला जनवरी","title":["₹5,500 में","शिमला?"],"highlight":"पूरा हिसाब देखो","side":"r"}]}
json.dump(E,open(__file__.replace("make.py","episode.json"),"w"),ensure_ascii=False,indent=1)
