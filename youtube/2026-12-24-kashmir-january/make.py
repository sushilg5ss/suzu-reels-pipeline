import json
P=lambda bg,cue=None,title=None,sub=None:{k:v for k,v in {"cue":cue,"bg":bg,"kind":"photo","label":({k:v for k,v in {"title":title,"sub":sub}.items() if v} if title else None)}.items() if v}
def S(kind,bg,cue=None,**k): d={"kind":kind,"bg":bg,**k}; d.update({"cue":cue} if cue else {}); return d
E={"chip":"कश्मीर विंटर गाइड","music":"travel_upbeat.mp3","end_bg":"kashmir-ghumne-ki-jagah-hero-1","chapters":[
# 1 hook
{"title":"","shots":[
 P("gulmarg-snowfall-g-3",None,"कश्मीर, जनवरी में"),
 S("stat","budgam-weather-g-7","30 जनवरी 2023",kicker="30 जनवरी 2023, श्रीनगर एयरपोर्ट",big="68 फ़्लाइटें",text="एक ही दिन में सब रद्द",color="red"),
 S("stat","zojila_yellow_plough_orange_barrier_noon_aerial","और अभी 22",kicker="22 दिसंबर 2026",big="5 सड़कें बंद",text="ज़ोजिला और मुग़ल रोड समेत",color="red"),
 S("stat","banihal-weather-g-3","बनिहाल वाले रूट",kicker="बनिहाल–बडगाम",big="ट्रेनें रुकीं",text="बर्फ़ की वजह से बीच में रद्द",color="ice"),
 S("list",["gulmarg-gondola-hero-1","sonmarg-snowfall-hero-1"],"इसलिए इस वीडियो",title="इस वीडियो में",icon="check",items=[
  {"cue":"जनवरी का असली","text":"जनवरी का असली मौसम"},{"cue":"गुलमर्ग का गोंडोला","text":"गुलमर्ग का गोंडोला"},{"cue":"सोनमर्ग और पहलगाम","text":"सोनमर्ग, पहलगाम: क्या खुला"},{"cue":"ट्रेन से कैसे","text":"ट्रेन से कैसे पहुँचें"},{"cue":"6 दिन का","text":"6 दिन का प्लान + ख़र्च"}]),
 P("srinagar-ka-mausam-g-5","मैं हूँ सुशील","डल झील, श्रीनगर"),
 P("gulmarg-gondola-g-3","और आख़िर में","आख़िर में: जनवरी के 2 सोमवार","जिन दिन गुलमर्ग मत जाना"),
]},
# 2 weather
{"title":"मौसम: चिल्लई कलां की जनवरी","card_bg":"chillai-kalan-hero-1","shots":[
 P("chillai-kalan-hero-1",None,"जामा मस्जिद, श्रीनगर","सर्दी में"),
 S("stat","budgam-weather-g-7","21 दिसंबर से",kicker="चिल्लई कलां",big="40 दिन",text="21 दिसंबर से करीब 30 जनवरी तक",color="ice"),
 S("quote","kashmir-ghumne-ki-jagah-hero-1","मतलब पूरी",lines=["पूरी जनवरी","चिल्लई कलां के अंदर"],highlight=1),
 S("stat","srinagar-ka-mausam-hero-1","मौसम विभाग के",kicker="श्रीनगर, जनवरी का औसत (IMD)",big="7° / −2°",text="दिन करीब 7 डिग्री, रात करीब माइनस 2",color="ice"),
 S("stat","gulmarg-snowfall-g-7","इसी 22 दिसंबर",kicker="गुलमर्ग, 22 दिसंबर 2026",big="−3.8°",text="रात का पारा",color="ice"),
 P("gulmarg-snowfall-g-6","अच्छी बात ये","गुलमर्ग","चिल्लई कलां की बर्फ़ टिकती है"),
 P("kashmir-ghumne-ki-jagah-hero-1","डल झील के","डल झील","किनारे जमते हैं, पूरी झील बहुत कम"),
 P("chillai-kalan-fig-1","और शिकारा जनवरी","कांगड़ी","कश्मीर की पुरानी अंगीठी"),
]},
# 3 snow truth
{"title":"","shots":[
 S("quote","budgam-weather-g-7",None,lines=["श्रीनगर की बर्फ़:","बोनस, वादा नहीं"],highlight=1),
 P("srinagar-ka-mausam-g-2","लेकिन कुछ साल","श्रीनगर"),
 S("ladder",["gulmarg-snowfall-g-8"],"बर्फ़ चाहिए",title="बर्फ़ चाहिए? ऊपर जाओ",steps=[
  {"name":"श्रीनगर","value":1585,"text":"1,585 m","sub":"बर्फ़ बोनस","color":"white"},
  {"cue":"गुलमर्ग, सोनमर्ग","name":"पहलगाम","value":2130,"text":"2,130 m","sub":"घाटी की सबसे ठंडी जगहों में","color":"ice"},
  {"cue":"सोनमर्ग और","name":"गुलमर्ग","value":2650,"text":"2,650 m","sub":"स्की सीज़न","color":"ice"},
  {"cue":"ज़मीन पर बर्फ़","name":"सोनमर्ग","value":2730,"text":"2,730 m","sub":"गहरी बर्फ़","color":"gold"}]),
 S("quote","pahalgam-snowfall-g-6","बस कोई भी",lines=["बर्फ़ की गारंटी","कोई नहीं दे सकता"],highlight=0),
 S("stat","pahalgam-snowfall-g-4","25 से 27",kicker="मौसम विभाग, श्रीनगर",big="25–27 दिसंबर",text="कुछ जगहों पर भारी बर्फ़ की चेतावनी",color="red"),
 P("sonmarg-snowfall-g-5","ऐसे दिनों में","सोनमर्ग","बर्फ़ के दिन ऊँची सड़कें घंटों बंद"),
 S("quote","gulmarg-snowfall-g-5","इसलिए हर प्लान",lines=["हर प्लान में","1 दिन ख़ाली रखो"],highlight=1),
]},
# 4 gulmarg gondola
{"title":"गुलमर्ग: गोंडोला और स्कीइंग","card_bg":"gulmarg-gondola-hero-1","shots":[
 P("gulmarg-gondola-g-1",None,"गुलमर्ग गोंडोला"),
 S("route","gulmarg-gondola-g-2","यहाँ गोंडोला",title="गुलमर्ग गोंडोला: 2 फ़ेज़",stops=[
  {"name":"गुलमर्ग","sub":"2,650 m"},{"cue":"कोंगडोरी तक","name":"कोंगडोरी","sub":"फ़ेज़ 1","color":"gold"},{"cue":"अफरवट की तरफ़","name":"अफरवट की ओर","sub":"करीब 13,000 फ़ीट","color":"ice"}]),
 P(["gulmarg-gondola-hero-1","gulmarg-gondola-fig-1"],"करीब 13,000","फ़ेज़ 2, अफरवट की ओर"),
 S("table",["gulmarg-gondola-g-3","gulmarg-snowfall-fig-2"],"टिकट करीब",title="गोंडोला टिकट (प्रति व्यक्ति, करीब)",cols=["फ़ेज़","टिकट"],widths=[560,580],rows=[
  {"cells":["फ़ेज़ 1","करीब ₹800"],"color":"gold"},{"cue":"और करीब 1,000","cells":["फ़ेज़ 2","करीब ₹1,000"],"color":"ice"},{"cue":"ये टिकट सिर्फ़","cells":["कहाँ से","सिर्फ़ ऑनलाइन पोर्टल"],"color":"green"}]),
 S("stat","gulmarg-snowfall-fig-2","गेट पर किसी",kicker="गोंडोला गेट पर",big="एजेंट से नहीं",text="टिकट सिर्फ़ ऑफ़िशियल पोर्टल से",color="red"),
 S("list",["gulmarg-gondola-g-5","gulmarg-gondola-g-6"],"सर्दी में फ़ेज़",title="गोंडोला के नियम",icon="cross",items=[
  {"cue":"सर्दी में फ़ेज़","text":"फ़ेज़ 2: हवा और बर्फ़ ठीक हो तभी"},{"cue":"5 साल से","text":"5 साल से छोटे बच्चे नहीं"},{"cue":"दिल या साँस","text":"दिल या साँस के मरीज़ नहीं"},{"cue":"दूसरे और चौथे","text":"दूसरा और चौथा सोमवार: बंद"}]),
]},
# 5 gulmarg ski + road
{"title":"","shots":[
 P("gulmarg-snowfall-g-5",None,"गुलमर्ग","जनवरी: स्कीइंग का पीक"),
 P("gulmarg-snowfall-hero-1","पहली बार कर","नए लोगों के लिए","1 दिन की क्लास काफ़ी"),
 P("gulmarg-gondola-g-6","स्की का सामान","गुलमर्ग, ऊपर की ढलानें"),
 S("route","gulmarg-snowfall-g-6","श्रीनगर से गुलमर्ग",title="श्रीनगर से गुलमर्ग",stops=[
  {"name":"श्रीनगर"},{"cue":"तंगमर्ग होकर","name":"तंगमर्ग"},{"cue":"आमतौर पर","name":"गुलमर्ग","sub":"50–56 km, डेढ़–2 घंटे","color":"gold"}]),
 P("gulmarg-snowfall-g-6","तंगमर्ग से आख़िरी","आख़िरी 12 km","घुमावदार चढ़ाई"),
 P("manigam_chained_suv_barrier_snow_noon_streetlevel","बर्फ़ के बाद","बर्फ़ के बाद","चेन वाली गाड़ी, भारी दिन 4×4"),
 S("stat","gulmarg-gondola-g-5","ऊपर 30 से",kicker="ऊपर कितनी देर?",big="30–45 मिनट",text="सिर दर्द हो तो नीचे आ जाओ",color="gold"),
]},
# 6 sonamarg + pahalgam
{"title":"सोनमर्ग और पहलगाम: क्या खुला है","card_bg":"sonmarg-snowfall-hero-1","shots":[
 P("sonmarg-snowfall-hero-1",None,"सोनमर्ग"),
 S("stat","sonmarg-snowfall-g-4","लेकिन 13 जनवरी",kicker="ज़ेड-मोड़ सुरंग, 13 जनवरी 2025",big="6.5 km",text="अब सर्दी में भी सोनमर्ग",color="green"),
 S("route","sonamarg-ka-mausam-g-1","श्रीनगर से करीब 80",title="श्रीनगर से सोनमर्ग",stops=[
  {"name":"श्रीनगर"},{"name":"ज़ेड-मोड़ सुरंग"},{"name":"सोनमर्ग","sub":"करीब 80 km, ढाई घंटे","color":"gold"}]),
 P(["sonmarg-snowfall-fig-2","sonmarg-snowfall-g-8"],"डे-ट्रिप में","सोनमर्ग: डे-ट्रिप","बर्फ़, स्लेज, शाम तक वापसी"),
 S("stat","sonmarg-snowfall-g-3","सोनमर्ग से आगे",kicker="सोनमर्ग से आगे",big="ज़ोजिला बंद",text="22 दिसंबर को भी बंद था",color="red"),
 P("pahalgam-snowfall-hero-1","पहलगाम, श्रीनगर","पहलगाम","श्रीनगर से करीब 90 km"),
 S("table",["pahalgam-snowfall-g-3","pahalgam-snowfall-fig-2"],"शहर, लिद्दर",title="पहलगाम, जनवरी में",cols=["जगह","हाल"],widths=[560,580],rows=[
  {"cells":["शहर, लिद्दर नदी","खुला"],"color":"green"},{"cue":"बेताब घाटी","cells":["बेताब घाटी","खुली"],"color":"green"},{"cue":"अरु और चंदनवाड़ी","cells":["अरु, चंदनवाड़ी","आमतौर पर बंद"],"color":"red"}]),
 P("pahalgam-sunrise-snow-peaks","और पहलगाम अक्सर","पहलगाम","घाटी की सबसे ठंडी जगहों में"),
]},
# 7 srinagar
{"title":"श्रीनगर: शिकारा, हरीसा, कहवा","card_bg":"srinagar-ka-mausam-hero-1","shots":[
 P("srinagar-ka-mausam-g-3",None,"मुग़ल बाग़","सर्दी में सूने"),
 P(["srinagar-ka-mausam-g-5","srinagar-ka-mausam-hero-1"],"इसलिए बेहतर है","शिकारा","आमतौर पर सुबह 10 से शाम 4"),
 S("list",["chillai-kalan-hero-1","kashmir-ghumne-ki-jagah-hero-1"],"फिर पुराना शहर",title="जनवरी में श्रीनगर",icon="check",items=[
  {"cue":"फिर पुराना शहर","text":"पुराना शहर"},{"cue":"हज़रतबल","text":"हज़रतबल"},{"cue":"शंकराचार्य","text":"शंकराचार्य पहाड़ी"}]),
 S("quote","srinagar-ka-mausam-g-5","और खाना!",lines=["जनवरी =","हरीसा का मौसम"],highlight=1),
 P("chillai-kalan-hero-1","मटन और चावल","पुराना शहर, श्रीनगर","हरीसा: सुबह-सुबह, दिन चढ़ते ख़त्म"),
 P("gulmarg_hut_samovar_snowfall_bluehour_lowangle","ख़त्म। साथ में","कहवा","केसर और बादाम वाली चाय"),
 S("stat","srinagar-ka-mausam-g-2","शाकाहारी हैं",kicker="शाकाहारी हैं?",big="नदरू",text="कमल ककड़ी, और दम आलू",color="green"),
 S("stat","srinagar-ka-mausam-hero-1","हाउसबोट लें",kicker="हाउसबोट बुक करने से पहले",big="हीटिंग पक्की?",text="पहले पूछ लो",color="gold"),
]},
# 8 reach
{"title":"कैसे पहुँचें: फ़्लाइट, ट्रेन, सड़क","card_bg":"banihal-weather-g-2-scaled","shots":[
 S("stat","budgam-weather-g-7",None,kicker="फ़्लाइट",big="सबसे तेज़",text="लेकिन कोहरा और बर्फ़ लेट या रद्द कर सकते हैं",color="ice"),
 S("list",["kashmir-ghumne-ki-jagah-hero-1"],"इसलिए देर सुबह",title="फ़्लाइट का नियम",icon="check",items=[
  {"cue":"इसलिए देर सुबह","text":"देर सुबह या दोपहर पहुँचो"},{"cue":"और वापसी वाले","text":"वापसी के दिन आगे की फ़्लाइट नहीं"}]),
 P("kashmir_snow_station_train_bluehour","दूसरा रास्ता","वंदे भारत, श्रीनगर तक"),
 S("route","banihal-weather-g-2-scaled","सुबह 6:20",title="वंदे भारत: करीब 4 घंटे 50 मिनट",stops=[
  {"name":"जम्मू तवी","sub":"06:20"},{"cue":"कटरा, रियासी","name":"कटरा"},{"cue":"रियासी और","name":"रियासी"},{"cue":"बनिहाल रुकती","name":"बनिहाल"},{"name":"श्रीनगर","sub":"11:10","color":"gold"}]),
 S("stat","banihal-weather-g-3","और मंगलवार को",kicker="जम्मू तवी 06:20 वाली ट्रेन",big="मंगलवार नहीं",text="उस दिन नहीं चलती",color="red"),
 P(["banihal-weather-g-4","banihal-weather-g-5"],"सड़क से","जम्मू–श्रीनगर हाईवे","भूस्खलन और बर्फ़ से बंद होता है"),
 S("quote","banihal-weather-hero-1","जनवरी में इसे",lines=["सड़क =","बैकअप, प्लान नहीं"],highlight=1),
]},
# 9 plan
{"title":"6 दिन का प्लान (श्रीनगर से)","card_bg":"gulmarg-snowfall-g-4","shots":[
 P("kashmir-ghumne-ki-jagah-hero-1",None,"6 दिन का प्लान","स्क्रीनशॉट ले लीजिए"),
 P("srinagar-ka-mausam-hero-1","पहला दिन।","दिन 1: श्रीनगर","शाम को शिकारा, रात हाउसबोट"),
 P(["gulmarg-gondola-g-1","gulmarg-snowfall-g-3"],"दूसरा दिन।","दिन 2: गुलमर्ग","गोंडोला, रात वहीं"),
 P("gulmarg-snowfall-g-4","तीसरा दिन।","दिन 3: बर्फ़ और स्कीइंग","शाम को श्रीनगर"),
 P("sonmarg-snowfall-fig-2","चौथा दिन।","दिन 4: सोनमर्ग","डे-ट्रिप"),
 P("pahalgam-snowfall-g-7","पाँचवाँ दिन।","दिन 5: पहलगाम, बेताब घाटी","शाम तक श्रीनगर"),
 P("chillai-kalan-hero-1","छठा दिन।","दिन 6: पुराना शहर","हरीसा का नाश्ता, वापसी"),
 S("list","gulmarg-snowfall-g-8","अगर किसी दिन",title="6 दिन एक नज़र में",icon="num",items=[
  {"text":"श्रीनगर, शिकारा"},{"text":"गुलमर्ग"},{"text":"गुलमर्ग, फिर श्रीनगर"},{"text":"सोनमर्ग"},{"text":"पहलगाम"},{"cue":"गोंडोला बंद वाले","text":"पुराना शहर, वापसी","sub":"गुलमर्ग सोमवार को नहीं"}]),
]},
# 10 cost
{"title":"ख़र्च: एक आदमी का हिसाब","card_bg":"srinagar-ka-mausam-g-5","shots":[
 P("pahalgam-snowfall-hero-1",None,"दिल्ली से, 6 दिन","2 लोग एक कमरे में, ख़र्च एक आदमी का"),
 S("table",["srinagar-ka-mausam-hero-1","gulmarg-gondola-hero-1","pahalgam-snowfall-g-6"],"होटल, एक रात",title="6 दिन का ख़र्च, प्रति व्यक्ति (₹, करीब)",cols=["क्या","कितना"],widths=[640,500],rows=[
  {"cells":["बजट पैकेज (होटल, हाउसबोट, गाड़ी)","17,000–25,000"]},{"cue":"दिल्ली से आना-जाना","cells":["फ़्लाइट, आना-जाना","13,000–17,000"]},{"cue":"और वहाँ का","cells":["वहाँ का ऊपरी ख़र्च","3,000–6,000"]}]),
 S("list",["gulmarg-gondola-g-3","srinagar-ka-mausam-g-5","pahalgam-pony-ride-snow-valley"],"इसमें गोंडोला",title="ऊपरी ख़र्च में क्या (करीब)",icon="num",items=[
  {"cue":"इसमें गोंडोला","text":"गोंडोला, दोनों फ़ेज़: ₹1,800"},{"cue":"शिकारा पहला","text":"शिकारा, पहला घंटा: ₹700","sub":"प्रति नाव"},{"cue":"और पहलगाम की","text":"पहलगाम यूनियन टैक्सी","sub":"₹1,500–2,200 प्रति गाड़ी"}]),
 S("table",["gulmarg-snowfall-g-4"],"तो टोटल",title="6 दिन, दिल्ली से: टोटल",cols=["","प्रति व्यक्ति (₹)"],widths=[640,500],rows=[{"cells":["टोटल, करीब","30,000–40,000"],"total":True}]),
 S("stat","kashmir_snow_station_train_bluehour","ट्रेन से जाओ",kicker="ट्रेन से जाओ तो",big="किराया कम",text="जम्मू तक ट्रेन, फिर वंदे भारत",color="green"),
 S("quote","gulmarg-snowfall-g-7","और याद रखो",lines=["ये अंदाज़ा है, बिल नहीं।","रेट तारीख़ के साथ बदलते हैं।"]),
]},
# 11 dates
{"title":"जनवरी की सही तारीख़ें","card_bg":"gulmarg-snowfall-hero-1","shots":[
 S("stat","gulmarg-snowfall-g-5",None,kicker="नया साल",big="1–5 जनवरी",text="भीड़, और हमारा पीक सरचार्ज 5 जनवरी तक",color="red"),
 S("stat","srinagar-ka-mausam-hero-1","6 जनवरी से",kicker="ऑफ़-सीज़न रेट",big="6 जनवरी से",text="रेट सामान्य, भीड़ कम",color="green"),
 S("table",["gulmarg-gondola-g-7","gulmarg-gondola-fig-1"],"अब वो 2",title="जनवरी 2027: गोंडोला बंद",cols=["सोमवार","तारीख़"],widths=[560,580],rows=[
  {"cue":"11 जनवरी","cells":["दूसरा सोमवार","11 जनवरी"],"color":"red"},{"cue":"और 25 जनवरी","cells":["चौथा सोमवार","25 जनवरी"],"color":"red"}]),
 P("gulmarg-snowfall-g-8","तो गुलमर्ग का","गुलमर्ग","इन दो दिनों से हटाकर"),
 S("stat","pahalgam-snowfall-g-5","26 जनवरी मंगलवार",kicker="रिपब्लिक डे: मंगलवार",big="23–26 जनवरी",text="लंबा वीकेंड, भीड़ फिर बढ़ेगी",color="red"),
 S("stat",["gulmarg-gondola-hero-1","kashmir-ghumne-ki-jagah-hero-1"],"यानी सबसे",kicker="सबसे बढ़िया खिड़की",big="6–22 जनवरी",text="11 जनवरी को गुलमर्ग नहीं",color="green"),
]},
# 12 mistakes
{"title":"5 ग़लतियाँ जो हर साल होती हैं","card_bg":"manigam_chained_suv_barrier_snow_noon_streetlevel","shots":[
 P("gulmarg-snowfall-g-6"),
 S("list",["budgam-weather-g-7","gulmarg-snowfall-fig-2","gulmarg-gondola-g-7","gulmarg-snowfall-g-6","pahalgam-snowfall-g-3"],"नंबर 1।",title="ये 5 ग़लतियाँ मत करना",icon="cross",items=[
  {"cue":"नंबर 1।","text":"उसी दिन आगे की फ़्लाइट","sub":"बीच में 1 दिन ख़ाली"},{"cue":"नंबर 2।","text":"गेट पर एजेंट से टिकट","sub":"सिर्फ़ ऑफ़िशियल पोर्टल"},{"cue":"नंबर 3।","text":"सोमवार को गुलमर्ग","sub":"11 और 25 जनवरी बंद"},{"cue":"नंबर 4।","text":"बिना चेन, तंगमर्ग से ऊपर"},{"cue":"नंबर 5।","text":"सादे जूते","sub":"पकड़ वाले वाटरप्रूफ़ जूते"}]),
 S("list","gulmarg-snowfall-g-5","और साथ रखो",title="साथ रखो",icon="check",items=[
  {"cue":"और साथ रखो","text":"थर्मल"},{"cue":"दो जोड़ी","text":"दो जोड़ी दस्ताने"},{"cue":"धूप का चश्मा","text":"धूप का चश्मा","sub":"ऊपर बर्फ़ की चमक तेज़"},{"cue":"और एक पावर","text":"पावर बैंक"}]),
]},
# 13 cta
{"title":"","shots":[
 P(["gulmarg-gondola-hero-1","pahalgam-snowfall-hero-1"],None,"गुलमर्ग या पहलगाम?","कमेंट में लिखिए"),
 P(["kashmir-ghumne-ki-jagah-hero-1","sonmarg-snowfall-hero-1"],"और अगर आप","सर्दी में कश्मीर का आपका टिप?","कमेंट में लिखिए"),
 S("cta","gulmarg-snowfall-g-3","और चैनल को",title="सब्सक्राइब कर लीजिए"),
]}],
"thumbs":[
 {"bg":"gulmarg-gondola-hero-1","kicker":"जनवरी 2027","title":["कश्मीर में","बर्फ़ कहाँ?"],"highlight":"गुलमर्ग + प्लान + ख़र्च","side":"l"},
 {"bg":"kashmir-ghumne-ki-jagah-hero-1","kicker":"KASHMIR IN JANUARY","title":["इन 2 दिन","मत जाना!"],"highlight":"गोंडोला बंद: 11 और 25 जनवरी","side":"r"},
 {"bg":"gulmarg-snowfall-g-7","kicker":"कश्मीर, 6 दिन","title":["₹30,000 में","कश्मीर?"],"highlight":"पूरा हिसाब देखो","side":"l"}]}
json.dump(E,open(__file__.replace("make.py","episode.json"),"w"),ensure_ascii=False,indent=1)
