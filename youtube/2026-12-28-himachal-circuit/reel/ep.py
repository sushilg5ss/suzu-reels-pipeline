import json
exec(open("../make.py").read().split("day=lambda")[0].replace("import json",""))
lab=lambda t,s=None,n=None,y=None:{"label":{"title":t,**({"y":y} if y else {}),**({"sub":s} if s else {}),**({"n":n} if n else {})}}
p=lambda cue,bg,l=None,**k:{"cue":cue,"bg":bg,**(l or {}),**k}
S=[
 fly("",near("man",look="gold",ex=1.35,snl=3300,sna=.55,cloud=[2700,.24]),{"keys":[[0,77.165,32.30,15500,6400,352,900,44],[1,77.150,32.335,10500,4600,344,900,44]],"clear":500}),
 p("तो पुराने वीडियो","atal-tunnel-hero-1",pan=[.35,.6]),
 p("क्योंकि बहुत कुछ","solang-valley-weather-hero-1",pan=[.62,.42]),
 p("कालका-शिमला की 10","barog-dagshai-g-3",lab("10 टॉय ट्रेनें रद्द","20 जनवरी 2027 तक","सावधान",590),pan=[.36,.5]),
 fly("मंडी से कुल्लू",kul(ex=1.5,look="gold",cloud=None),{"leg":"pandoh>aut|aut>kullu","keys":[[0,16000,8500,40,0,44],[1,12500,7000,12,0,44]],"lead":.1},prog={"leg":"pandoh>aut|aut>kullu"},**lab("2 घंटे की जगह करीब 1","मंडी से कुल्लू, नई सुरंगें","नया",560)),
 fly("इसलिए आज 2027",hc(look="gold"),{"keys":[[0,76.12,31.30,190000,500000,4,0,40],[1,76.12,31.33,150000,430000,1,0,40]]},routes=[[ALL,G,0,4.2]],over=[{"kind":"quote2","lines":["हिमाचल 2027","10 दिन का पूरा प्लान"],"dt":.2}]),
 fly("चंडीगढ़ से शिमला",hc(),{"keys":[[0,76.12,31.30,140000,450000,-3,0,40],[1,76.12,31.30,170000,425000,3,0,40]]},prog={"leg":ALL,"u0":.02,"u1":.93,"wd":4.4},labels=[L("chandigarh","चंडीगढ़","शुरुआत",h=.03),L("shimla","शिमला","2 रातें",u0=.12,h=.03),L("manali","मनाली","3 रातें",u0=.34),L("dharamshala","धर्मशाला",u0=.55,h=.03,dx=80),L("dalhousie","डलहौज़ी","2 रातें",u0=.68,h=.03,dx=-90),L("amritsar","अमृतसर",u0=.85,h=.03)]),
 p("5 शहर 9","dharamshala-snowfall-g-3",lab("5 शहर, 9 रातें","करीब 915 किलोमीटर"),pan=[.6,.75]),
 p("रिज पर क्राइस्ट","shimla-ghumne-ki-jagah-g-3",lab("शिमला","रिज और क्राइस्ट चर्च","दिन 1"),pan=[.45,.56]),
 p("लक्कड़ बाज़ार की","mall-road-shimla-g-5",pan=[.25,.5]),
 p("और हाथ में","mall-road-shimla-g-3",pan=[.3,.45]),
 {"kind":"tunnel","cue":"फिर अटल टनल",**lab("अटल टनल","9 किमी, 3,000 मीटर ऊपर","दिन 5"),"credit":"प्रतीकात्मक एनिमेशन"},
 p("इधर कुल्लू के","kullu-ka-mausam-g-1",lab("इधर: कुल्लू"),pan=[.4,.6]),
 p("और उधर निकलते","sissu-weather-g-2",lab("उधर: लाहौल"),pan=[.42,.56]),
 p("सूखे ऊँचे पहाड़","atal-tunnel-g-4",lab("सिस्सू, लाहौल",None,None,560),pan=[.5,.68]),
 p("ताज़ी बर्फ़ के","solang-valley-weather-g-6",lab("ताज़ी बर्फ़ के बाद","गाड़ियाँ सोलांग पर रुकती हैं","याद रखना",600),pan=[.7,.86]),
 p("रास्ते में बैजनाथ","@baijnath",lab("बैजनाथ मंदिर","13वीं सदी","दिन 6"),pan=[.80,.70]),
 fly("आठवाँ दिन खजियार",near("dal",ex=1.4,det=.55,sun=[215,50]),{"leg":"dalhousie>khajjiar","keys":[[0,11500,6400,70,0,44],[1,8000,4200,95,0,44]],"lead":.12},prog={"leg":"dalhousie>khajjiar","u0":.15},labels=[L("dalhousie","डलहौज़ी"),L("khajjiar","खजियार","24 किमी",u0=.3)]),
 p("देवदार के घेरे","khajjiar-meadow-lake-paraglider-chamba",lab("खजियार","मिनी स्विट्ज़रलैंड","दिन 8"),pan=[.34,.72]),
 p("और रात को","@gtnight",lab("स्वर्ण मंदिर","अमृतसर","दिन 9",560),pan=[.63,.63],zoom=[1.0,1.25]),
 p("और मन एकदम","@gt2",pan=[.5,.46]),
 {"kind":"plans","cue":"10 दिन की","bg":"kangra-ka-mausam-g-3","items":[{"cue":"कोई बात नहीं","k":"a"}],"credit":"Suzu Travels"},
 {"kind":"cost","cue":"और आख़िर में","bg":"hidimba-devi-g-3","items":[{"cue":"दिल्ली पुणे","k":"del"},{"cue":"पुणे और","k":"pun"},{"cue":"बेंगलुरु से","k":"blr"}],"credit":"Suzu Travels"},
 {"kind":"five","cue":"साथ में वो","bg":"rohtang-weather-g-3","credit":"Suzu Travels"},
 p("हर दिन का","bir-weather-hero-1",pan=[.7,.5]),
 p("छोटे प्लान और","rohtang-weather-g-3",pan=[.35,.55]),
 {"kind":"yt","cue":"सब कुछ है","bg":"sissu-fig-1","items":[{"cue":"हमारे यूट्यूब चैनल","k":"ch"},{"cue":"वीडियो का लिंक","k":"link"}]},
]
json.dump({"chip":"","small":"हिमाचल 2027: पूरी गाइड","hook":["2027 में हिमाचल?","पहले ये देख लो!"],"chapters":[{"title":"","shots":S}],"mood":[[0,"epic"],[.30,"travel"],[.36,"epic"],[.52,"dream"],[.68,"sacred"],[.74,"tense"],[.86,"epic"]],"end_bg":"diorama","thumbs":[]},open("ep/episode.json","w"),ensure_ascii=False)
