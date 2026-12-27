import json,re,subprocess
R="/home/claude/rp/youtube/2026-12-28-himachal-circuit"
import sys
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(open("/home/claude/him/film.py").read().split('if __name__ == "__main__":')[0],"film.py","exec"),g)
used=[]
for s in g["SHOTS"]:
    b=s.get("bg") or [];b=[b] if isinstance(b,str) else b
    for x in b:
        c=g["credit"](x)
        if c.startswith("Photo") and "Suzu" not in c:used.append(c)
P=json.load(open("photos.json"));C=json.load(open("ep/credits.json"))
for k in "sissu hidimba khajjiar sissu2 barog wagah shimla triund solang kullu monsoon tea".split():used.append(C[P[k]])
n={}
for c in used:
    m=re.match(r"Photo: (.+?),? (?:via )?(CC[^/,]*|Public domain|PDM)",c)
    a,l=(m.group(1).replace("https://www.flickr.com/photos/dainismatisons/","Dainis Matisons").rstrip(","),m.group(2).strip()) if m else (c[7:40],"")
    n.setdefault(l,[]);a=re.sub(r"( from .*|, Wikimedia.*)$","",a);n[l]+= [a] if a not in n[l] else []
cr="; ".join(f"{l}: {', '.join(v)}" for l,v in sorted(n.items()))
ch=subprocess.run(["python3","film.py","ep","check"],capture_output=True,text=True).stdout;ch="\n".join(l for l in ch.splitlines() if re.match(r"^\d+:\d\d ",l))
open(f"{R}/chapters.txt","w").write(ch)
D=f"""हिमाचल का पूरा 2027 टूर प्लान, नक्शे पर: चंडीगढ़ → शिमला (2 रात) → मनाली (3 रात) → धर्मशाला (1 रात) → डलहौज़ी (2 रात) → अमृतसर (1 रात)। 10 दिन, करीब 915 किमी, हर दिन का रास्ता, सही महीना और दिल्ली, पुणे, बेंगलुरु से घर से घर तक का ख़र्च।
Himachal tour plan 2027: a 10-day Shimla, Manali, Dharamshala, Dalhousie and Amritsar itinerary on a real 3D map, with trains, flights, Atal Tunnel, Sissu and Solang, best month, shorter 4, 5, 6 and 9-day plans and the full trip cost per person.

Chapters
{ch}

Key facts (checked 27 Dec 2026)
• Kalka–Shimla toy train: 10 trains cancelled till 20 January 2027 (Bridge No. 57). Only Dharampur–Shimla runs. Check 139 before you book.
• New Delhi–Chandigarh: Vande Bharat 05:50–08:38 (not on Tuesday), Shatabdi 07:40–10:59.
• Amritsar–Delhi: Vande Bharat 08:20 (not on Friday), Shatabdi 16:50.
• Sissu was closed to tourists from 20 January to 28 February 2026. Ask about the 2027 dates before you go.
• Wagah-Attari parade: 4:30 pm in winter. Reach by 2:30 pm, entry is free.
• Cost for one person, off-season (approx.): Delhi ₹32,500, Pune ₹48,000, Bengaluru ₹48,500. This is our package at ₹24,000 (2 in a room, 4 in a car), lunch, activities and the return journey from home.
Timings, fares and road orders change. Check them again before you travel.

पूरा प्लान और रेट: https://suzutravels.com/himachal-trip-cost/
दूरी और समय का चार्ट: https://suzutravels.com/himachal-distance-chart/
WhatsApp / Call: +91 70874 88961 (Suzu Travels, Bilaspur, Himachal)

आप किस शहर से आ रहे हो, कितने दिन हैं, और कौन सा महीना? कमेंट में लिखो।

Sources: The Tribune, Himachal Headlines, PTC News, Outlook Traveller, IRCTC timetable sites (erail, ixigo), live fares seen on 27 December 2026.
Maps: real elevation (Terrain Tiles on AWS) and Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), roads and railway © OpenStreetMap contributors, India map: Natural Earth.
Photos, Wikimedia Commons: {cr}
The animations are illustrations. The miniature picture on the thumbnail and end screen is made with AI.

#Himachal #Shimla #Manali
"""
open(f"{R}/description.txt","w").write(D);print(len(D));print(D)
