import json,re,subprocess
R="/home/claude/rp/youtube/2026-12-29-kashmir-circuit"
import sys
sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(open("/home/claude/kc/film.py").read().split('if __name__ == "__main__":')[0],"film.py","exec"),g)
used=[]
for s in g["SHOTS"]:
    b=s.get("bg") or [];b=[b] if isinstance(b,str) else b
    for x in b:
        c=g["credit"](x)
        if c.startswith("Photo") and "Suzu" not in c:used.append(c)
P=json.load(open("photos.json"));C={**json.load(open("ep/com.json")),**json.load(open("ep/credits.json"))}
for k in P:used.append(C[P[k]])
n={}
for c in used:
    m=re.match(r"Photo: (.+?),? (?:via )?(CC[^/,]*|Public domain|PDM)",c)
    a,l=(m.group(1).replace("https://www.flickr.com/photos/dainismatisons/","Dainis Matisons").rstrip(","),m.group(2).strip()) if m else (c[7:40],"")
    n.setdefault(l,[]);a=re.sub(r"( from .*|, Wikimedia.*)$","",a);n[l]+= [a] if a not in n[l] else []
cr="; ".join(f"{l}: {', '.join(v)}" for l,v in sorted(n.items()))
ch=subprocess.run(["python3","film.py","ep","check"],capture_output=True,text=True).stdout;ch="\n".join(l for l in ch.splitlines() if re.match(r"^\d+:\d\d ",l))
open(f"{R}/chapters.txt","w").write(ch)
D=f"""कश्मीर का पूरा 2027 टूर प्लान, नक्शे पर: श्रीनगर और डल झील (3 रात) → सोनमर्ग (दिन भर) → गुलमर्ग (1 रात) → पहलगाम (2 रात)। 6 रातें 7 दिन, करीब 500 किमी, गोंडोला टिकट का सही तरीक़ा, ट्यूलिप गार्डन का समय, हर महीने का हाल और दिल्ली, मुंबई, पुणे, बेंगलुरु से घर से घर तक का ख़र्च।
Kashmir tour plan 2027: a 7-day Srinagar, Sonamarg, Gulmarg and Pahalgam itinerary on a real 3D map, with Gulmarg gondola tickets, tulip garden dates, best month to visit, January 2027 snow update, closed places, shorter 4, 5 and 6-day plans and the full trip cost per person.

Chapters
{ch}

Key facts (checked 29 Dec 2026)
• Tulip garden: 2027 dates are not announced yet. It was open 26 March to 24 April in 2025, and 16 March to 16 April in 2026. The first week of April was open in both years.
• Gulmarg gondola: Phase 1 about ₹800, Phase 2 about ₹1,000. Book only on etickets.jammukashmircablecar.com, up to 120 days ahead. Closed on the 2nd and 4th Monday (11 and 25 January 2027).
• Closed for tourists as of late December 2026: Baisaran, Chandanwari, Doodhpathri, Yusmarg. The list changes, so ask before you go.
• Heavy snow after 24 December 2026: NH-44 was shut for 4 days and flights for 3 days. Flights restarted on 28 December. Check the traffic police update before you use the Sonamarg road.
• Jammu Tawi–Srinagar Vande Bharat: 06:20 (not Tuesday), 10:30 and 13:20 (not Wednesday), about 5 hours.
• Prepaid SIM cards from other states do not work in Kashmir. Postpaid does.
• Cost for one person, off-season (approx.): Delhi ₹45,000, Pune ₹49,500, Mumbai ₹52,500, Bengaluru ₹57,000. This is our package from ₹24,999 (2 in a room, 4 in a car), lunch, tickets, local taxis and return flights seen for mid-February 2027.
Timings, fares and government orders change. Check them again before you travel.

पूरा पैकेज: https://suzutravels.com/packages/kashmir-package-6-nights-7-days/
WhatsApp / Call: +91 70874 88961 (Suzu Travels, Bilaspur, Himachal)

आप किस शहर से आ रहे हो, कितने दिन हैं, और बर्फ़ चाहिए, ट्यूलिप या चिनार? कमेंट में लिखो।

Sources: Greater Kashmir, Rising Kashmir, Kashmir Observer, Kashmir Life, The Federal, Northlines, National Herald, Deccan Herald, J&K Cable Car Corporation, train timetable sites, live fares seen on 29 December 2026.
Maps: real elevation (Terrain Tiles on AWS) and Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), roads and railway © OpenStreetMap contributors.
Photos, Wikimedia Commons: {cr}
The animations are illustrations. Photos are file photos, not from this week.

#Kashmir #Srinagar #Gulmarg
"""
open(f"{R}/description.txt","w").write(D);print(len(D));print(D)
