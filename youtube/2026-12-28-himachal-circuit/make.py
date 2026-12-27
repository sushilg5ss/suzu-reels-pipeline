import json
G=[.18,.70,1.0]; D=[.55,.80,.75]; I=[1.0,.78,.40]; R=[.28,.18,.95]; GR=[.45,.85,.30]     # b,g,r
A1="chandigarh>solan|solan>shimla"; A2="shimla>ghanahatti|ghanahatti>bilaspur|bilaspur>sundernagar|sundernagar>mandi|mandi>pandoh|pandoh>aut|aut>kullu|kullu>manali"
A3="manali>mandi|mandi>jogin|jogin>baijnath|baijnath>palampur|palampur>dharamshala"; A4="dharamshala>lahru|lahru>dalhousie"; A5="dalhousie>pathankot|pathankot>amritsar"; ALL="|".join([A1,A2,A3,A4,A5])
hc=lambda **k:{"geo":"hc","look":"day","ex":2.8,"snl":4300,"sna":0,"det":0,"fd":.28e-6,"cloud":[3000,.10],**k}
kul=lambda **k:{"geo":"kul","look":"day","ex":1.55,"snl":4600,"sna":0,"det":.2,"fd":2.0e-6,"cloud":[3700,.045],**k}
near=lambda g,**k:{"geo":g,"look":"day","ex":1.4,"snl":4600,"sna":0,"det":.5,"fd":3.0e-6,**k}
fly=lambda cue,scene,cam,**k:{"kind":"fly","cue":cue,"scene":scene,"cam":cam,**k}
ph=lambda cue,bg,t=None,s=None,**k:{"kind":"photo","cue":cue,"bg":bg,**({"label":{"title":t,**({"sub":s} if s else {})}} if t else {}),**k}
L=lambda at,name,sub=None,**k:{"at":at,"name":name,**({"sub":sub} if sub else {}),**k}
HFC={"hook": "Photo: UnpetitproleX / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "promise": "Photo: Ganesh Mohan T, Harvinder Chandigarh, Saad Faruque / Wikimedia Commons (CC). एनिमेशन: Suzu Travels, नक्शा: Sentinel-2 cloudless by EOX", "toy": "Photo: Amitabha Gupta / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "sissu": "Photo: Saad Faruque / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "clock": "Photo: Rukn950 / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "plans": "Photo: ShashankSharma2511, Ganesh Mohan T, Ashish Gupta, Bleezebub, UnpetitproleX / Wikimedia Commons (CC). एनिमेशन: Suzu Travels, नक्शा: Sentinel-2 cloudless by EOX", "months": "Photo: ShashankSharma2511, Dainis Matisons, Harvinder Chandigarh, Vyacheslav Argenberg, Ashish Gupta, Bleezebub / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "compare": "Photo: UnpetitproleX / Wikimedia Commons (CC). एनिमेशन: Suzu Travels", "mistakes": "Photo: ShashankSharma2511 / Wikimedia Commons (CC). एनिमेशन: Suzu Travels"}
hf=lambda cue,id,items=(),**k:{"kind":"hf","cue":cue,"id":id,"items":[{"cue":c,"k":n} for c,n in items],"credit":k.pop("credit",HFC.get(id,"एनिमेशन: Suzu Travels")),**k}
chip=lambda a,b,**k:{"kind":"chip","text":a,"sub":b,**k}
day=lambda n,t,*f:{"n":f"दिन {n}","title":t,"facts":[list(x) for x in f]}
ch=[]
# 1 hook
ch.append({"title":"","shots":[
 fly("",near("man",look="gold",ex=1.35,snl=3300,sna=.55,cloud=[2700,.24]),{"keys":[[0,77.165,32.30,15500,5200,352,1200,44],[1,77.150,32.335,9800,3300,344,1200,44]],"clear":500}),
 hf("कालका-शिमला की 10","hook",[("20 जनवरी","date"),("मंडी से कुल्लू","road"),("करीब 1 घंटे","one"),("और अटल टनल","sissu"),("कुछ हफ़्ते","closed")]),
 fly("इसलिए आज 2027",hc(look="gold"),{"keys":[[0,76.1,31.5,330000,300000,6,0,40],[1,76.2,31.75,205000,120000,2,0,40]]},routes=[[ALL,G,0,3.2]],over=[{"kind":"hero","text":"हिमाचल 2027","sub":"10 दिन का पूरा सर्किट, नक्शे के साथ","dt":.4}])]})
# 2 whole loop
ch.append({"title":"पूरा सर्किट, नक्शे पर","shots":[
 fly("",hc(),{"keys":[[0,76.2,31.45,215000,150000,0,0,40],[1,76.15,31.6,205000,135000,8,0,40]]},prog={"leg":ALL,"u0":.02,"u1":.93,"wd":3.4},labels=[L("chandigarh","चंडीगढ़","शुरुआत"),L("shimla","शिमला","2 रातें",u0=.17),L("manali","मनाली","3 रातें",u0=.42),L("dharamshala","धर्मशाला","1 रात",u0=.64),L("dalhousie","डलहौज़ी","2 रातें",u0=.76),L("amritsar","अमृतसर","1 रात",u0=.88)]),
 fly("5 शहर 9 रातें",hc(look="gold"),{"keys":[[0,76.15,31.55,250000,170000,12,0,40],[1,76.15,31.55,235000,150000,24,0,40]]},routes=[[ALL,G,0,3.2]],labels=[L("chandigarh","चंडीगढ़"),L("shimla","शिमला"),L("manali","मनाली"),L("dharamshala","धर्मशाला"),L("dalhousie","डलहौज़ी"),L("amritsar","अमृतसर")],over=[chip("915 किमी","5 शहर, 9 रातें, 10 दिन")]),
 fly("मैं हूँ सुशील",kul(look="gold",ex=1.6,cloud=None),{"keys":[[0,76.72,31.38,30000,14000,320,0,42],[1,76.74,31.40,22000,9000,338,0,42]]},labels=[L([76.715,31.4467],"घुमारवीं, बिलासपुर","Suzu Travels का घर")]),
 hf("इस वीडियो में हर","promise",[("इस वीडियो में हर","a"),("हर जगह की","b"),("छोटे प्लान","c"),("सही महीना","d"),("और आख़िर में","e"),("दिल्ली पुणे","f"),("साथ में वो","g")])]})
# 3 reach
ch.append({"title":"दिल्ली और चंडीगढ़ से कैसे पहुँचें","shots":[
 ph("",["chandigarh-junction-railway-station-scaled"],"चंडीगढ़","इस पूरे चक्कर का दरवाज़ा"),
 hf("दिल्ली से सुबह 5","train",[("8 बजकर 38","arr1"),("ये मंगलवार","tue"),("दूसरी है","t2"),("और 10:59","arr2"),("वहाँ से टैक्सी","taxi")]),
 fly("सीधे सड़क से आना",hc(),{"leg":A1,"keys":[[0,90000,50000,10,0,42],[1,60000,27000,34,0,42]],"lead":.08},prog={"leg":A1},labels=[L("chandigarh","चंडीगढ़","दिल्ली से 250 किमी"),L("shimla","शिमला","दिल्ली से 345 किमी",u0=.4)],over=[chip("345 किमी","दिल्ली से शिमला, 7-8 घंटे")]),
 ph("लेकिन बुज़ुर्ग और",["solan-ka-mausam-g-5","solan-tourist-places-g-8"],"ट्रेन + टैक्सी","बुज़ुर्ग और बच्चों के लिए सबसे आरामदायक")]})
# 4 toy train
ch.append({"title":"टॉय ट्रेन का सच","shots":[
 ph("",["barog-dagshai-g-3"],"कालका-शिमला टॉय ट्रेन","96 किमी, यूनेस्को विश्व धरोहर"),
 ph("सफ़र सच में",["barog-dagshai-hero-1"],"बड़ोग स्टेशन"),
 hf("लेकिन 2 दिक़्क़तें","toy",[("पहली सीटें","one"),("दूसरी अगस्त","two"),("पुल नंबर 57","bridge"),("तब से कालका","stop"),("बार-बार आगे","again")]),
 fly("अभी ट्रेन सिर्फ़",near("shm",ex=1.5,det=.3),{"keys":[[0,77.08,30.93,42000,24000,20,0,42],[1,77.10,31.00,33000,16000,32,0,42]]},routes=[["kalkarail",R,0,2.2]],prog={"leg":"dhrail","u1":.9,"col":GR},nocar=True,labels=[L("kalka","कालका","ट्रेन बंद"),L([77.028,30.898],"धर्मपुर","यहाँ से चालू"),L("shimla","शिमला",u0=.4)]),
 {"kind":"quote","cue":"तो मेरी सलाह","bg":"barog-dagshai-g-3","lines":["टॉय ट्रेन को बोनस रखो","प्लान मत बनाओ"]}]})
# 5 flights
ch.append({"title":"पुणे, मुंबई, बेंगलुरु से","shots":[
 hf("","flight",[("आओ चंडीगढ़","in"),("और लौटो","out"),("पुणे से चंडीगढ़","pune"),("सुबह साढ़े","land"),("बेंगलुरु से दिन","blr"),("मुंबई से भी","bom"),("और अमृतसर से","ret")],credit="नक्शा: Terrain Tiles (AWS), Natural Earth. उड़ानें प्रतीकात्मक"),
 {"kind":"list","cue":"बस एक बात","bg":"kangra-airport-g-1","title":"पहाड़ की फ़्लाइट","items":[{"cue":"शिमला और कुल्लू","text":"शिमला, कुल्लू: इनके भरोसे प्लान नहीं","icon":"cross"},{"cue":"मौसम बिगड़ा","text":"मौसम बिगड़ा, तो उड़ान रद्द","icon":"cross"},{"cue":"धर्मशाला के पास","text":"कांगड़ा: उड़ानें ज़्यादा, मौसम का असर यहाँ भी","icon":"check"}]}]})
# 6 day 1
ch.append({"title":"दिन 1: चंडीगढ़ से शिमला","dn":1,"shots":[
 fly("",near("shm",ex=1.5,det=.35),{"leg":A1,"keys":[[0,34000,17000,30,0,42],[1,19000,8000,52,0,42]],"lead":.08},day=day(1,"चंडीगढ़ से शिमला",("दूरी","115 किमी"),("समय","3-3.5 घंटे"),("रात","शिमला")),prog={"leg":A1,"u0":.12},hud=[0,115],labels=[L("chandigarh","चंडीगढ़"),L("parwanoo","परवाणू","चढ़ाई शुरू",u0=.25),L("solan","सोलन",u0=.45),L("shimla","शिमला",u0=.75)]),
 ph("होटल में सामान",["mall-road-shimla-g-5","mall-road-shimla-fig-1"],"मॉल रोड","यहाँ गाड़ियाँ नहीं चलतीं"),
 ph("रिज पर क्राइस्ट",["mall-road-shimla-g-3","shimla-ghumne-ki-jagah-g-3"],"रिज और क्राइस्ट चर्च"),
 ph("शिमला मशहूर है",["shimla-ghumne-ki-jagah-fig-2","mall-road-shimla-g-6"],"शिमला की पहचान","अंग्रेज़ों के ज़माने की इमारतें, रिज, शामें"),
 fly("होटल ऐसा चुनो",near("shm",look="gold",ex=1.5,det=.6),{"keys":[[0,77.1734,31.1048,9000,4200,330,0,44],[1,77.1734,31.1048,6500,2700,350,0,44]]},labels=[L("shimla","मॉल रोड और लिफ़्ट","होटल इसके पास लो",h=.05)]),
 {"kind":"stat","cue":"पहली रात शिमला","bg":"shimla-ghumne-ki-jagah-g-9","kicker":"दिन 1 पूरा","big":"रात 1","text":"शिमला"}]})
# 7 day 2
ch.append({"title":"दिन 2: कुफ़री और शिमला","dn":2,"shots":[
 fly("",near("shm",ex=1.45,det=.5),{"leg":"shimla>kufri|kufri>fagu","keys":[[0,14000,6500,60,0,44],[1,9500,3800,85,0,44]],"lead":.1},day=day(2,"कुफ़री और शिमला",("दूरी","16 किमी"),("निकलो","सुबह 8 बजे"),("रात","शिमला")),prog={"leg":"shimla>kufri","u0":.15},labels=[L("shimla","शिमला"),L("kufri","कुफ़री",u0=.35)]),
 ph("वहाँ घोड़े या",["kufri-tourist-places-g-1","kufri-tourist-places-fig-1"],"महासू पीक","घोड़े या याक से"),
 ph("हिमालयन नेचर पार्क",["kufri-tourist-places-g-6-scaled","kufri-tourist-places-g-5"],"बच्चों के लिए भी","नेचर पार्क और फ़न वर्ल्ड"),
 ph("बर्फ़ के सबसे",["kufri-tourist-places-g-7","shimla-snowfall-g-7"],"बर्फ़ के चांस","आधे दिसंबर से फ़रवरी"),
 {"kind":"quote","cue":"घोड़े वाले से","bg":"kufri-tourist-places-fig-1","lines":["बैठने से पहले","रेट और रास्ता तय"]},
 ph("भीड़ पसंद नहीं",["kufri-tourist-places-g-3","kufri-tourist-places-hero-1"],"फागू","सेब के बाग़ और शांत नज़ारे"),
 ph("दोपहर बाद शिमला",["@jakhu","shimla-ghumne-ki-jagah-g-5"],"जाखू मंदिर","रोपवे से जाओ, बंदरों से बचकर"),
 {"kind":"stat","cue":"दूसरी रात भी","bg":"mall-road-shimla-g-2","kicker":"दिन 2 पूरा","big":"रात 2","text":"शिमला"}]})
# 8 day 3
ch.append({"title":"दिन 3: शिमला से मनाली","dn":3,"shots":[
 fly("",hc(ex=2.0,fd=.8e-6),{"keys":[[0,76.95,31.5,150000,85000,345,0,40],[1,76.95,31.65,125000,62000,358,0,40]]},day=day(3,"शिमला से मनाली",("दूरी","250 किमी"),("समय","7-8 घंटे"),("निकलो","सुबह 7 बजे")),routes=[[A2,G,0,3.2]],labels=[L("shimla","शिमला"),L("bilaspur","बिलासपुर"),L("mandi","मंडी"),L("manali","मनाली")]),
 fly("लेकिन रास्ता ख़ुद",kul(ex=1.6,cloud=None),{"leg":"shimla>ghanahatti|ghanahatti>bilaspur","keys":[[0,26000,12000,300,0,42],[1,17000,7000,325,0,42]],"lead":.08},prog={"leg":"shimla>ghanahatti|ghanahatti>bilaspur"},hud=[115,205],labels=[L("bilaspur","बिलासपुर","गोबिंद सागर",u0=.3)]),
 ph("जिसके नीचे पुराना",["bilaspur-gobind-sagar-hero-1"],"गोबिंद सागर","पानी में डूबा पुराना बिलासपुर"),
 fly("फिर सुंदरनगर मंडी",kul(ex=1.6,cloud=None),{"leg":"bilaspur>sundernagar|sundernagar>mandi|mandi>pandoh","keys":[[0,23000,10500,10,0,42],[1,15000,6200,40,0,42]],"lead":.08},prog={"leg":"bilaspur>sundernagar|sundernagar>mandi|mandi>pandoh"},hud=[205,290],labels=[L("sundernagar","सुंदरनगर",u0=.1),L("mandi","मंडी",u0=.4),L("pandoh","पंडोह डैम",u0=.7)]),
 fly("और ब्यास नदी",kul(ex=1.5,look="gold"),{"leg":"pandoh>aut|aut>kullu","keys":[[0,14000,5600,40,0,44],[1,12000,4600,8,0,44]],"lead":.1},prog={"leg":"pandoh>aut|aut>kullu"},hud=[290,325],labels=[L([77.13,31.70],"नई सुरंगें","हणोगी, दयोड"),L("kullu","कुल्लू",u0=.5)]),
 ph("कुल्लू में रुककर",["kullu-ka-mausam-hero-1","kullu-river-rafting-group"],"कुल्लू","शॉल, और मौसम सही हो तो राफ़्टिंग"),
 {"kind":"quote","cue":"बरसात में पंडोह","bg":"kullu-ka-mausam-g-4","lines":["जुलाई, अगस्त: पत्थर गिरते हैं","यहाँ बहुत सावधान"]},
 fly("शाम तक मनाली",kul(ex=1.45,look="gold",snl=4000,sna=.3),{"leg":"kullu>manali","keys":[[0,16000,6000,0,600,44],[1,10500,3600,10,800,44]],"lead":.12},prog={"leg":"kullu>manali"},hud=[325,365],labels=[L("manali","मनाली","पूरी 3 रातें")])]})
# 9 day 4
ch.append({"title":"दिन 4: मनाली शहर","dn":4,"shots":[
 fly("",near("man",look="dawn",ex=1.35,cloud=None,sun=[165,46]),{"keys":[[0,77.185,32.24,13000,7800,-10,0,44],[1,77.183,32.252,8200,4700,4,0,44]]},day=day(4,"मनाली शहर",("आज","आराम से घूमो"),("रात","मनाली")),labels=[L([77.1802,32.2483],"हिडिंबा मंदिर",h=.05)]),
 ph("सुबह हिडिंबा मंदिर",["hidimba-devi-g-3","hidimba-devi-g-6","hidimba-devi-g-4"],"हिडिंबा मंदिर","1553 में बना, देवदारों के बीच"),
 ph("फिर वशिष्ठ गाँव",["@vashisht"],"वशिष्ठ","ज़मीन से निकलता गरम पानी"),
 ph("उसके बाद ओल्ड",["manali-ghumne-ki-jagah-g-1","manali-ghumne-ki-jagah-g-2","manali-ghumne-ki-jagah-g-3"],"ओल्ड मनाली","लकड़ी के घर, कैफ़े, नदी"),
 ph("एक घंटा बचे",["kullu-ka-mausam-g-2","kullu-ka-mausam-hero-1"],"नग्गर का क़िला","करीब 20 किमी, पूरी घाटी का नज़ारा"),
 ph("शाम मॉल रोड",["mall-road-manali-hero-1","manali-mall-road-night"],"मनाली मॉल रोड"),
 fly("क्योंकि कल इस",near("man",look="gold",ex=1.4,snl=3300,sna=.5),{"keys":[[0,77.16,32.33,16000,6500,350,900,44],[1,77.15,32.36,12000,4600,356,900,44]]},over=[chip("कल: सबसे बड़ा दिन","सोलांग, अटल टनल, सिस्सू")])]})
# 10 day 5
ch.append({"title":"दिन 5: सोलांग, अटल टनल, सिस्सू","dn":5,"shots":[
 fly("",near("man",ex=1.35),{"leg":"manali>solang","keys":[[0,11500,4600,340,0,44],[1,7600,2900,356,0,44]],"lead":.12},day=day(5,"सोलांग, अटल टनल, सिस्सू",("सोलांग","13 किमी"),("सिस्सू","40 किमी"),("रात","मनाली")),prog={"leg":"manali>solang","u0":.2},labels=[L("manali","मनाली"),L("solang","सोलांग घाटी","करीब 2,500 मी",u0=.4)]),
 ph("सबसे पहले रोपवे",["solang-valley-weather-hero-1","solang-valley-weather-fig-1"],"सोलांग रोपवे","3,200 मीटर तक, ₹600 से 1,000"),
 ph("गर्मी में पैराग्लाइडिंग",["solang-valley-weather-g-4"],"पैराग्लाइडिंग","छोटी उड़ान ₹1,000 से"),
 ph("सर्दी में स्कीइंग",["solang-valley-weather-g-6"],"स्कीइंग और स्नो ट्यूब","ज़्यादातर दिसंबर आख़िर से फ़रवरी"),
 {"kind":"tunnel","cue":"फिर अटल टनल","label":{"title":"अटल टनल","sub":"9 किमी लंबी, करीब 3,000 मीटर पर"},"credit":"प्रतीकात्मक एनिमेशन"},
 ph("इधर कुल्लू के",["kullu-ka-mausam-g-1"],"इधर: कुल्लू","हरे देवदार"),
 ph("और उधर निकलते",["atal-tunnel-hero-1","sissu-weather-g-2"],"उधर: लाहौल","सूखे ऊँचे पहाड़, चंद्रा नदी"),
 ph("वहीं है सिस्सू",["sissu-fig-1","sissu-g-4","sissu-g-2"],"सिस्सू","झील, झरना और गेफ़ांग चोटी"),
 fly("मनाली से करीब 40",near("man",ex=1.4),{"keys":[[0,77.15,32.36,26000,15000,340,0,42],[1,77.14,32.37,22000,11500,352,0,42]]},prog={"leg":"manali>solang|solang>south|south>sissu","u1":.8},labels=[L("manali","मनाली"),L("south","अटल टनल",u0=.3),L("sissu","सिस्सू","40 किमी, 1.5 घंटा",u0=.6)],over=[chip("परमिट नहीं चाहिए","टनल के लिए",dt=3.0)])]})
# 11 rules
ch.append({"title":"बर्फ़ के नियम और रोहतांग","dn":5,"shots":[
 hf("","rules",[("पुलिस गाड़ियाँ","stop"),("कभी सिर्फ़","four"),("कभी टायर","chain"),("ये फ़ैसला","daily"),("इसलिए मनाली","spare")]),
 hf("और 2026 में","sissu",[("20 जनवरी","from"),("28 फ़रवरी","to"),("2027 की तारीख़ें","ask"),("उनके त्योहार","respect")]),
 ph("और रोहतांग दर्रा",["rohtang-weather-g-3","rohtang-weather-g-2"],"रोहतांग दर्रा","सर्दी में बंद"),
 {"kind":"list","cue":"आम तौर पर","bg":"rohtang-weather-g-6","title":"रोहतांग","items":[{"text":"आम तौर पर मई-जून में खुलता है","icon":"check"},{"cue":"और उसके लिए","text":"ऑनलाइन परमिट चाहिए","icon":"check"}]}]})
# 12 day 6
ch.append({"title":"दिन 6: मनाली से धर्मशाला","dn":6,"shots":[
 fly("",hc(ex=2.0,fd=.8e-6),{"keys":[[0,76.75,31.9,140000,80000,12,0,40],[1,76.75,32.0,115000,56000,0,0,40]]},day=day(6,"मनाली से धर्मशाला",("दूरी","235 किमी"),("समय","6-7 घंटे"),("निकलो","सुबह 8 बजे")),routes=[[A3,G,0,3.2]],labels=[L("manali","मनाली"),L("mandi","मंडी"),L("baijnath","बैजनाथ"),L("dharamshala","धर्मशाला")]),
 fly("फिर गाड़ी मुड़ती",near("kan",ex=1.55,det=.3,fd=2.2e-6),{"leg":"mandi>jogin|jogin>baijnath","keys":[[0,22000,10000,330,0,42],[1,15000,6200,320,0,42]],"lead":.08},prog={"leg":"mandi>jogin|jogin>baijnath"},hud=[471,546],labels=[L("mandi","मंडी"),L("jogin","जोगिंदरनगर",u0=.3),L("baijnath","बैजनाथ",u0=.65)]),
 ph("रास्ते में बैजनाथ",["@baijnath"],"बैजनाथ मंदिर","13वीं सदी, पत्थर की नक़्क़ाशी"),
 ph("फिर पालमपुर के",["kangra-ka-mausam-g-3"],"पालमपुर","चाय के बाग़"),
 fly("और पीछे धौलाधार",near("kan",look="gold",ex=1.55,snl=2700,sna=.9,cloud=None),{"keys":[[0,76.45,32.22,24000,7000,20,1500,44],[1,76.40,32.24,20000,5200,28,1700,44]]},over=[chip("धौलाधार","बर्फ़ की सफ़ेद दीवार")]),
 ph("जिन्हें उड़ना है",["bir-weather-hero-1","bir-weather-g-4"],"बीड़ बिलिंग","पैराग्लाइडिंग, 1 दिन अलग रखो"),
 fly("शाम तक धर्मशाला",near("kan",look="gold",ex=1.4,snl=3600,sna=.4),{"leg":"palampur>dharamshala|dharamshala>mcleod","keys":[[0,14000,5600,320,300,44],[1,7800,2900,350,500,44]],"lead":.12},prog={"leg":"palampur>dharamshala|dharamshala>mcleod"},hud=[563,600],labels=[L("dharamshala","धर्मशाला"),L("mcleod","मैक्लोडगंज","रात 6",u0=.5,h=.10)])]})
# 13 day 7
ch.append({"title":"दिन 7: मैक्लोडगंज, फिर डलहौज़ी","dn":7,"shots":[
 fly("",near("kan",look="dawn",ex=1.4,snl=3600,sna=.4),{"keys":[[0,76.32,32.235,11500,6200,20,300,44],[1,76.323,32.24,8000,4200,38,300,44]]},day=day(7,"मैक्लोडगंज, फिर डलहौज़ी",("सुबह","मैक्लोडगंज"),("फिर","120 किमी, 4-5 घंटे"),("रात","डलहौज़ी")),labels=[L("mcleod","मैक्लोडगंज","छोटा तिब्बत",h=.07)]),
 ph("दलाई लामा का",["dharamshala-ghumne-ki-jagah-g-3"],"मैक्लोडगंज","दलाई लामा का मंदिर: सुबह जल्दी, एंट्री मुफ़्त"),
 ph("घूमते प्रार्थना चक्र",["@wheels"],"प्रार्थना चक्र"),
 ph("फिर भागसूनाग",["bhagsu-dharamkot-hero-1","bhagsu-dharamkot-fig-1"],"भागसूनाग","मंदिर और झरना"),
 ph("नीचे उतरते हुए",["dharamshala-ghumne-ki-jagah-hero-1"],"धर्मशाला क्रिकेट स्टेडियम","पीछे धौलाधार"),
 fly("दोपहर तक निकल",near("dal",ex=1.55,det=.3,fd=2.2e-6),{"keys":[[0,76.1,32.33,62000,34000,340,0,42],[1,76.08,32.36,54000,27000,350,0,42]]},prog={"leg":A4,"u1":.95},hud=[600,720],labels=[L("dharamshala","धर्मशाला"),L("dalhousie","डलहौज़ी","120 किमी, 4-5 घंटे",u0=.5)]),
 {"kind":"list","cue":"बर्फ़ या तेज़","bg":"dalhousie-ka-mausam-g-5","title":"डलहौज़ी के 2 रास्ते","items":[{"cue":"ऊपर वाला जोत","text":"ऊपर वाला: जोत होकर, सिर्फ़ साफ़ मौसम में","icon":"cross"},{"cue":"नीचे वाला रास्ता","text":"नीचे वाला: बर्फ़ और बारिश में यही","icon":"check"}]},
 {"kind":"quote","cue":"सच बताऊँ","bg":"dharamshala-snowfall-hero-1","lines":["1 दिन और है?","धर्मशाला में लगाओ"]},
 ph("पूरी ट्रिप का",["triund-weather-hero-1"],"धौलाधार की शाम","मैक्लोडगंज के ऊपर")]})
# 14 day 8
ch.append({"title":"दिन 8: खजियार और डलहौज़ी","dn":8,"shots":[
 fly("",near("dal",ex=1.4,det=.55,sun=[215,50]),{"leg":"dalhousie>khajjiar","keys":[[0,11500,6400,70,0,44],[1,8000,4200,95,0,44]],"lead":.12},day=day(8,"खजियार और डलहौज़ी",("दूरी","24 किमी"),("रात","डलहौज़ी")),prog={"leg":"dalhousie>khajjiar","u0":.15},labels=[L("dalhousie","डलहौज़ी"),L([76.030,32.535],"कालाटोप",u0=.35),L("khajjiar","खजियार",u0=.55)]),
 ph("देवदार के घेरे",["khajjiar-meadow-lake-paraglider-chamba","@khajjiar"],"खजियार","देवदारों के बीच हरा मैदान"),
 {"kind":"stat","cue":"1992 में स्विट्ज़रलैंड","bg":"dalhousie-ka-mausam-g-3","kicker":"1992 में मिला नाम","big":"मिनी","text":"स्विट्ज़रलैंड"},
 ph("रास्ते में कालाटोप",["dalhousie-ka-mausam-g-6"],"कालाटोप का जंगल"),
 ph("और 2,755 मीटर",["dalhousie-ka-mausam-g-5","dalhousie-ka-mausam-hero-1"],"डैनकुंड, 2,755 मीटर","साफ़ दिन में बर्फ़ीली चोटियाँ"),
 ph("शाम को गांधी",["@dalhousie","dalhousie-ka-mausam-g-7"],"डलहौज़ी की शाम","गांधी चौक, पुराने चर्च"),
 fly("सर्दी में एक",near("dal",look="winter",sun=[215,38],ex=1.4,snl=2100,det=.5),{"keys":[[0,76.02,32.54,9500,4600,40,0,44],[1,76.02,32.54,8000,3600,58,0,44]]},routes=[["dalhousie>khajjiar",R,0,3.0]],labels=[L("dalhousie","डलहौज़ी"),L("khajjiar","खजियार","भारी बर्फ़ के बाद सड़क बंद")],anim={"snow":[[0,0],[.6,.9],[1,1]]}),
 {"kind":"stat","cue":"सातवीं और आठवीं","bg":"dalhousie-ka-mausam-fig-2","kicker":"दिन 7 और 8","big":"2 रातें","text":"डलहौज़ी"}]})
# 15 day 9
ch.append({"title":"दिन 9: अमृतसर और वाघा","dn":9,"shots":[
 fly("",hc(ex=2.2),{"leg":A5,"keys":[[0,85000,42000,265,0,42],[1,62000,30000,240,0,42]],"lead":.1},day=day(9,"अमृतसर और वाघा",("दूरी","195 किमी"),("समय","4.5-5 घंटे"),("रात","अमृतसर")),prog={"leg":A5,"u0":.12},hud=[720,915],labels=[L("dalhousie","डलहौज़ी"),L("pathankot","पठानकोट",u0=.4),L("amritsar","अमृतसर",u0=.6)]),
 hf("सर्दियों में वाघा-अटारी","clock",[("शाम साढ़े","par"),("ढाई बजे","seat"),("इसलिए डलहौज़ी","go"),("गर्मियों में","sum")]),
 ph("एंट्री बिल्कुल मुफ़्त",["wagah-attari-border-ceremony-stands"],"वाघा-अटारी","एंट्री मुफ़्त, बैग अंदर नहीं जाता"),
 ph("2025 से गेट",["@attari"],"2025 से","गेट बंद, हाथ मिलाना बंद, जोश वही"),
 ph("और रात को स्वर्ण",["@gtnight","@gt2"],"स्वर्ण मंदिर","रात में ज़रूर जाना"),
 {"kind":"stat","cue":"नौवीं रात अमृतसर","bg":"@gt2","kicker":"दिन 9 पूरा","big":"रात 9","text":"अमृतसर"}]})
# 16 day 10
ch.append({"title":"दिन 10: घर वापसी के 3 रास्ते","dn":10,"shots":[
 ph("",["@gt3"],"दरबार साहिब","सुबह की अरदास और लंगर"),
 ph("फिर जलियाँवाला बाग",["jallianwala-bagh-garden-amritsar"],"जलियाँवाला बाग","फिर अमृतसरी कुलचा"),
 fly("अब वापसी के 3",hc(),{"keys":[[0,75.8,31.7,190000,120000,0,0,40],[1,75.8,31.75,180000,108000,6,0,40]]},routes=[["dalhousie>pathankot|pathankot>amritsar",G,0,3.2],["dalhousie>pathankot",I,0,2.6],["pathchd",GR,0,2.6]],labels=[L("dalhousie","डलहौज़ी"),L("amritsar","1. अमृतसर"),L("pathankot","2. पठानकोट",u0=.2),L("chandigarh","3. चंडीगढ़",u0=.35)]),
 {"kind":"table","cue":"दिल्ली की वंदे","bg":"@gt2","title":"1. अमृतसर से वापसी","widths":[520,330,420],"rows":[{"cells":["वंदे भारत, दिल्ली","सुबह 8:20","5.5 घंटे, शुक्रवार नहीं"]},{"cue":"शाम 4:50","cells":["शताब्दी, दिल्ली","शाम 4:50","6 घंटे"]},{"cue":"और दूर के","cells":["पुणे, मुंबई, बेंगलुरु","सीधी फ़्लाइट","रोज़"]}]},
 fly("दूसरा पठानकोट से",near("dal",ex=1.5,det=.3,fd=2.2e-6),{"leg":"dalhousie>pathankot","keys":[[0,26000,12000,235,0,42],[1,19000,8000,222,0,42]],"lead":.1},prog={"leg":"dalhousie>pathankot","col":I},labels=[L("dalhousie","डलहौज़ी"),L("pathankot","पठानकोट","80 किमी, 2.5-3 घंटे",u0=.4)],over=[chip("रात की ट्रेन","पठानकोट से दिल्ली",dt=4.5)]),
 fly("तीसरा वापस चंडीगढ़",hc(),{"keys":[[0,76.2,31.7,170000,95000,10,0,40],[1,76.3,31.6,160000,88000,18,0,40]]},prog={"leg":"dalhousie>pathankot|pathchd2","col":GR,"u1":.92},labels=[L("dalhousie","डलहौज़ी"),L("chandigarh","चंडीगढ़","300 किमी, 7 घंटे",u0=.4)])]})
# 17..21
ch.append({"title":"4, 5, 6 और 9 दिन के प्लान","shots":[hf("","plans",[("4 दिन हैं","d4"),("6 दिन हैं","d6"),("पहली बार","first"),("भीड़ से दूर","d5"),("9 दिन हैं","d9"),("और 10 दिन","d10"),("बस 6 दिन","no")])]})
ch.append({"title":"2027 में कौन सा महीना सबसे अच्छा","shots":[hf("","months",[("जनवरी और फ़रवरी","jan"),("पर 6 जनवरी","cheap"),("मार्च और अप्रैल","mar"),("मई से जून","may"),("जुलाई और अगस्त","jul"),("और मेरा सबसे","oct"),("दिसंबर के आख़िर","dec"),("पर 20 दिसंबर","peak")],credit="फ़ोटो के नाम वीडियो के नीचे")]})
ch.append({"title":"ख़र्च: गाड़ी, होटल, खाना","shots":[hf("","compare",[("सबसे सस्ता तरीक़ा","bus"),("हिमाचल में एक","rate"),("यानी 10 दिन","ten"),("आराम वाला तरीक़ा","car"),("23,999 रुपये","price"),("जब 2 लोग","cond"),("सीज़न में यही","peak"),("और सिर्फ़ 2","two")])]})
ch.append({"title":"घर से घर तक पूरा हिसाब","shots":[hf("","cost",[("पैकेज 24","pk"),("दोपहर का खाना","ln"),("रोपवे पैराग्लाइडिंग","ac"),("ये हुआ 31","s31"),("दिल्ली से आना-जाना","dl"),("साढ़े 32","dls"),("पुणे से फ़रवरी","pn"),("48 हज़ार के","pns"),("और बेंगलुरु से","bl"),("ये ऑफ़ सीज़न","note")])]})
ch.append({"title":"5 ग़लतियाँ जो ट्रिप बिगाड़ती हैं","shots":[hf("","mistakes",[("पहली गूगल","m1"),("दूसरी रात","m2"),("तीसरी लौटने","m3"),("चौथी सर्दी","m4"),("और पाँचवीं","m5"),("पहले होटल का","fix")])]})
# 22 end
ch.append({"title":"","shots":[
 fly("",hc(look="gold"),{"keys":[[0,76.15,31.5,255000,185000,-8,0,40],[1,76.15,31.55,235000,150000,12,0,40]]},prog={"leg":ALL,"u1":.9},labels=[L("shimla","शिमला",u0=.15),L("manali","मनाली",u0=.38),L("dharamshala","धर्मशाला",u0=.6),L("dalhousie","डलहौज़ी",u0=.72),L("amritsar","अमृतसर",u0=.85)]),
 ph("शिमला की शाम",["mall-road-shimla-g-3","atal-tunnel-g-4","dharamshala-snowfall-g-3","khajjiar-meadow-lake-paraglider-chamba","@gtnight"]),
 {"kind":"list","cue":"अब आप कमेंट","bg":"kullu-ka-mausam-fig-1","title":"कमेंट में बताओ","items":[{"cue":"आप किस शहर","text":"किस शहर से आ रहे हो?","n":1},{"cue":"कितने दिन हैं","text":"कितने दिन हैं?","n":2},{"cue":"और कौन सा","text":"कौन सा महीना?","n":3}]},
 fly("ये वीडियो सेव",near("man",look="gold",ex=1.4,snl=3300,sna=.5),{"keys":[[0,77.14,32.38,20000,7500,20,900,44],[1,77.13,32.42,15000,5200,34,900,44]]},over=[chip("सेव करो, शेयर करो","उस दोस्त को, जो बोलता है: इस बार पक्का")]),
 {"kind":"cta","cue":"चैनल को सब्सक्राइब","bg":"diorama"}]})
json.dump({"chip":"हिमाचल 2027","chapters":ch,"end_bg":"diorama","thumbs":[]},open("ep/episode.json","w"),ensure_ascii=False,indent=0)
print(len(ch),sum(len(c["shots"]) for c in ch))
