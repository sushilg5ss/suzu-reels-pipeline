import json
P=lambda bg,cue=None,title=None,sub=None,lc=None:{k:v for k,v in {"cue":cue,"bg":bg,"kind":"photo","label":({k:v for k,v in {"title":title,"sub":sub,"cue":lc}.items() if v} if title else None)}.items() if v}
def S(kind,bg,cue=None,**k): d={"kind":kind,"bg":bg,**k}; d.update({"cue":cue} if cue else {}); return d
E={"chip":"मनाली विंटर गाइड","music":"travel_upbeat.mp3","end_bg":"manali-ka-mausam-fig-2","chapters":[
{"title":"","shots":[
 P("manali-ka-mausam-fig-2",None,"मनाली, जनवरी"),
 S("stat","traffic_jam_snow","पिछली जनवरी की",kicker="23 जनवरी 2026",big="8 km",text="कोठी से मनाली के बीच लंबा जाम",color="red"),
 P("mall-road-manali-hero-1","होटल 100 परसेंट","होटल 100% फ़ुल","कई लोग कमरे के लिए कुल्लू गए"),
 S("list",["solang-valley-weather-hero-1","india-manali-himalaya"],"आपके साथ ऐसा",title="इस वीडियो में",icon="check",items=[
  {"cue":"बर्फ़ असल में","text":"बर्फ़ असल में कहाँ मिलेगी"},{"cue":"अटल टनल और","text":"अटल टनल और रोहतांग का हाल"},{"cue":"5 दिन का","text":"5 दिन का पूरा प्लान"},{"cue":"एक आदमी का","text":"एक आदमी का ख़र्च"},{"cue":"और वो 5","text":"5 ग़लतियाँ जो लोग करते हैं"}]),
 P(["snow-fight-fun-manali","hidimba-devi-g-3","kullu-ka-mausam-fig-1"],"मैं हूँ सुशील"),
]},
{"title":"मौसम: बर्फ़ कब और कहाँ?","card_bg":"shoja-g-5","shots":[
 P("manali-ka-mausam-g-6"),
 S("stat","manali-ka-mausam-g-5","जनवरी में मनाली का दिन",kicker="जनवरी का औसत (मौसम विभाग)",big="10° / −1°",text="दिन करीब 10 डिग्री, रात माइनस 1",color="ice"),
 S("table","solang-valley-weather-g-5","दिसंबर में यहाँ",title="बारिश और बर्फ़ (औसत)",cols=["महीना","कुल","दिन"],widths=[420,360,360],rows=[
  {"cells":["दिसंबर","39 mm","2.2"],"color":"ice"},{"cue":"और जनवरी में","cells":["जनवरी","90 mm","5.6"],"total":True}]),
 P("solang-valley-weather-fig-1","इसीलिए मनाली में","असली बर्फ़ का महीना: जनवरी"),
 S("quote","india-manali-himalaya","लेकिन एक राज़",lines=["बर्फ़ तारीख़ से कम,","ऊँचाई से ज़्यादा तय होती है!"]),
 S("ladder","kullu-ka-mausam-g-1","मनाली शहर है",title="जितना ऊपर, उतनी बर्फ़",base=1400,steps=[
  {"cue":"मनाली शहर है","name":"मनाली","value":2050,"text":"2,050 m","sub":"गिर सकती है, पक्का नहीं","color":"ice"},{"cue":"उसके ऊपर सोलंग","name":"सोलंग","value":2500,"text":"2,500 m","sub":"जनवरी में ज़्यादातर जमी रहती है","color":"gold"},{"cue":"और फिर सिस्सू","name":"सिस्सू","value":3100,"text":"3,100 m","sub":"सबसे गहरी, सबसे टिकाऊ","color":"green"}]),
 P("sissu-hero-1","सबसे गहरी,","सिस्सू, लाहौल","सर्दियों में ऊपर से ऐसा दिखता है"),
 S("table","manali-ka-mausam-g-7","इसी दिसंबर का",title="एक ही तूफ़ान, दिसंबर 2026",cols=["जगह","क्या गिरा"],widths=[520,620],rows=[
  {"cue":"कोठी में 10","cells":["कोठी","10 cm बर्फ़"],"color":"ice"},{"cue":"और वहाँ से","cells":["मनाली शहर","बस बारिश"],"color":"red"}]),
 P(["solang-valley-weather-g-6","solang-valley-weather-g-3"],"तो अगली बार","शहर में नहीं, या सोलंग में भी नहीं?"),
]},
{"title":"रास्ते: क्या खुला, क्या बंद?","card_bg":"atal-tunnel-hero-1","shots":[
 S("route","nehru-kund-beas-river",None,title="दिल्ली से मनाली: करीब 540 km",stops=[
  {"name":"दिल्ली","sub":"शुरुआत"},{"cue":"दिल्ली से मनाली,","name":"चंडीगढ़","sub":"करीब 250 km"},{"cue":"करीब 540","name":"मंडी","sub":"ब्यास घाटी"},{"cue":"रात की वोल्वो","name":"कुल्लू"},{"cue":"और गाड़ी से","name":"मनाली","sub":"2,050 m","color":"gold"}]),
 P("kullu-ka-mausam-hero-1","मनाली तक का","मनाली तक","सर्दियों में रास्ता आमतौर पर खुला"),
 S("stat","rohtang_snow_walls_noon_aerial","रोहतांग पास? सर्दियों",kicker="रोहतांग पास, जनवरी में",big="बंद",text="सर्दियों भर टूरिस्ट के लिए बंद",color="red"),
 P("atal-tunnel-hero-1","अटल टनल और सिस्सू?","अटल टनल, नॉर्थ पोर्टल","साफ़ दिनों में खुला (फ़ोटो गर्मियों की)"),
 P("solang_cars_turned_back","लेकिन ताज़ा बर्फ़","ताज़ा बर्फ़ = रास्ता बंद","पुलिस सोलंग या पलचान पर रोकती है"),
 P("solang_orange_4x4_chains_queue_noon","कई बार सिर्फ़","सिर्फ़ 4×4, चेन के साथ"),
 P(["solang-valley-weather-hero-1","manali-ghumne-ki-jagah-g-4"],"और सोलंग वैली?","सोलंग वैली","ज़्यादातर दिन खुली, सबसे भरोसेमंद"),
 S("list","manali-ka-mausam-g-6","तो एक नियम",title="बर्फ़ वाले दिन का नियम",icon="num",items=[
  {"cue":"बर्फ़ वाला दिन,","text":"तारीख़ पहले से पक्की मत करो"},{"cue":"एक शाम पहले","text":"एक शाम पहले पुलिस की एडवाइज़री देखो"},{"cue":"और जो सुबह","text":"सबसे साफ़ सुबह को ऊपर जाओ"}]),
]},
{"title":"5 दिन का पूरा प्लान","card_bg":"hidimba-devi-g-3","shots":[
 P("india-manali-himalaya",None,"5 दिन का प्लान","स्क्रीनशॉट ले लीजिए"),
 P(["kullu-ka-mausam-g-4","kullu-ka-mausam-fig-1"],"पहला दिन।","दिन 1: दिल्ली से मनाली","रात की वोल्वो या सुबह जल्दी गाड़ी"),
 P("manali-ka-mausam-g-7","दूसरा दिन।","दिन 2: मनाली, आराम से"),
 P(["hidimba-devi-g-3","hidimba-devi-g-5"],"देवदार के जंगल","हिडिम्बा देवी मंदिर","देवदार के जंगल के बीच"),
 P(["manali-ghumne-ki-jagah-g-1","manali-ghumne-ki-jagah-g-2"],"फिर मनु मंदिर","मनु मंदिर और ओल्ड मनाली"),
 P("jogini-waterfall-fig-1","उसके बाद, वशिष्ठ","वशिष्ठ गाँव","गर्म पानी के कुंड, ऊपर जोगिनी झरना"),
 P("mall-road-manali-g-1","और शाम को,","मॉल रोड की शाम"),
 P(["solang-valley-weather-fig-1","solang-valley-weather-g-6"],"तीसरा दिन।","दिन 3: बर्फ़ वाला दिन!","पहले सोलंग वैली"),
 P(["atal-tunnel-g-3","sissu-hero-1"],"और रास्ता खुला","अटल टनल पार, सिस्सू","सिर्फ़ तब, जब रास्ता खुला हो"),
 S("stat","manali-ka-mausam-g-5","शाम साढ़े 4",kicker="याद रखो",big="4:30",text="इसके बाद ठंड तेज़, अंधेरे से पहले वापस",color="ice"),
 P("solang-valley-weather-g-3","चौथा दिन।","दिन 4: दूसरा मौक़ा","या नग्गर, कुल्लू, मणिकरण"),
 P(["kullu-ka-mausam-g-2","kullu-ka-mausam-hero-1"],"तो नग्गर का","नग्गर का किला","नीचे है, ठंड कम, रास्ता आसान"),
 P("mall-road-manali-fig-1","पाँचवाँ दिन।","दिन 5: ख़रीदारी और वापसी"),
 S("list","solang-valley-weather-hero-1","देखा? बर्फ़",title="पूरा प्लान एक नज़र में",icon="num",items=[
  {"text":"दिल्ली से मनाली"},{"text":"हिडिम्बा, ओल्ड मनाली, वशिष्ठ"},{"text":"सोलंग और सिस्सू (बर्फ़)"},{"text":"दूसरा मौक़ा, या नग्गर-कुल्लू"},{"text":"ख़रीदारी और वापसी"}]),
]},
{"title":"ख़र्च: एक आदमी का हिसाब","card_bg":"mall-road-manali-hero-1","shots":[
 P("mall-road-manali-g-1",None,"कितना पैसा लगेगा?"),
 P("manali-ka-mausam-g-7","हिसाब दिल्ली से,","दिल्ली से, 5 दिन / 4 रात","2 लोग एक कमरे में, ख़र्च एक आदमी का"),
 S("table",["kullu-ka-mausam-fig-1","mall-road-manali-fig-1","hidimba-devi-g-3","manali-ka-mausam-g-7","solang-valley-weather-g-4","india-manali-himalaya"],"वोल्वो, आना और",title="5 दिन का ख़र्च, प्रति व्यक्ति (₹)",cols=["क्या","बजट","आराम से"],widths=[500,390,400],rows=[
  {"cue":"वोल्वो, आना और","cells":["वोल्वो (आना-जाना)","2,000–3,600","2,000–3,600"]},{"cue":"4 रात का","cells":["होटल, 4 रात","1,200–3,000","4,000–8,000"]},{"cue":"5 दिन का खाना,","cells":["खाना, 5 दिन","2,500–4,000","5,000–7,500"]},{"cue":"घूमने की गाड़ी,","cells":["घूमने की गाड़ी","1,500–2,500","करीब 4,250"]},{"cue":"सोलंग का रोपवे,","cells":["सोलंग रोपवे","0–1,000","600–1,600"]},{"cue":"और बर्फ़ के","cells":["कपड़े, पार्किंग, चाय","1,000–1,500","1,500–2,500"]},{"cue":"तो टोटल?","cells":["टोटल (करीब)","8–16 हज़ार","17–28 हज़ार"],"total":True}]),
 S("quote","india-manali-himalaya","बस इतना याद",lines=["रेट तारीख़ के साथ बदलते हैं।","इसे अंदाज़ा मानिए, बिल नहीं।"]),
]},
{"title":"जनवरी की सबसे सस्ती तारीख़ें","card_bg":"solang-valley-weather-g-6","shots":[
 P("solang-valley-weather-hero-1"),
 S("stat","mall-road-manali-hero-1","1 से 5",kicker="न्यू ईयर की भीड़",big="1–5 जनवरी",text="होटल महंगे, हो सके तो छोड़ दो",color="red"),
 S("stat",["solang-valley-weather-g-5","manali-ka-mausam-fig-2"],"6 से 22",kicker="सबसे बढ़िया समय",big="6–22 जनवरी",text="रेट कम, भीड़ कम, बर्फ़ की उम्मीद सबसे ज़्यादा",color="green"),
 S("stat","traffic_jam_snow","23 से 26",kicker="रिपब्लिक डे वीकेंड",big="23–26 जनवरी",text="पिछली बार 8 km का जाम यहीं लगा था",color="red"),
 P(["hidimba-devi-g-5","mall-road-manali-g-1"],"और एक बोनस।","मनाली विंटर कार्निवल","पिछले 2 साल 20 जनवरी से; 2027 की तारीख़ जाँच लें"),
]},
{"title":"5 ग़लतियाँ जो हर साल होती हैं","card_bg":"black_ice_road","shots":[
 P("solang-valley-weather-g-6"),
 S("list",["solang-valley-weather-fig-1","solang-valley-weather-g-5","solang_cars_turned_back","manali-ghumne-ki-jagah-g-3","sissu-hero-1"],"नंबर 1।",title="ये 5 ग़लतियाँ मत करना",icon="cross",items=[
  {"cue":"नंबर 1।","text":"बर्फ़ के लिए सिर्फ़ 1 दिन रखना","sub":"2 दिन का मौक़ा रखो"},{"cue":"नंबर 2।","text":"ऊनी दस्ताने","sub":"वाटरप्रूफ़ दस्ताने लो"},{"cue":"नंबर 3।","text":"बिना स्नो चेन की गाड़ी","sub":"सबसे पहले यही लौटाई जाती है"},{"cue":"नंबर 4।","text":"चिकने तले वाले जूते","sub":"गलियों में जमी बर्फ़ पर फिसलन"},{"cue":"नंबर 5।","text":"कैश और पावर बैंक ना रखना","sub":"सोलंग के आगे नेटवर्क और एटीएम कम"}]),
 P(["hidimba-devi-fig-2","india-manali-himalaya"],"तो अब आप","आप किस तारीख़ को जा रहे हैं?","कमेंट में लिखिए"),
 S("cta","solang-valley-weather-hero-1","और चैनल को",title="सब्सक्राइब कर लीजिए"),
]}],
"thumbs":[
 {"bg":"solang-valley-weather-hero-1","kicker":"जनवरी 2027","title":["मनाली में","बर्फ़ कहाँ?"],"highlight":"5 दिन का प्लान + ख़र्च","fx":0.9},
 {"bg":"manali-ka-mausam-fig-2","kicker":"MANALI JANUARY","title":["ये ग़लती","मत करना!"],"highlight":"बर्फ़ + प्लान + ख़र्च"},
 {"bg":"solang-valley-weather-fig-1","kicker":"मनाली जनवरी","title":["₹8,000 में","मनाली?"],"highlight":"पूरा हिसाब देखो"}]}
json.dump(E,open(__file__.replace("make.py","episode.json"),"w"),ensure_ascii=False,indent=1)
