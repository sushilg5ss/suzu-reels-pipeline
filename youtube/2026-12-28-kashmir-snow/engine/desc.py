import json,re,subprocess,sys
R="/home/claude/rp/youtube/2026-12-28-kashmir-snow";sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(open("film.py").read().split('if __name__ == "__main__":')[0],"film.py","exec"),g)
C=json.load(open("ep/credits.json"));n={}
for s in g["SHOTS"]:
    b=s.get("bg") or [];b=[b] if isinstance(b,str) else b
    for x in b:
        m=re.match(r"Photo: (.+?),? (?:via )?(CC[^/,]*|Public domain|PDM)",C[x]);a,l=m.group(1).rstrip(","),m.group(2).strip();a=re.sub(r"^Original: ","",a);n.setdefault(l,[]);n[l]+=[a] if a not in n[l] else []
cr="; ".join(f"{l}: {', '.join(v)}" for l,v in sorted(n.items()));ch="\n".join(g["chapters"]()).replace("0:00 शुरुआत","0:00 सोनमर्ग में 10 फ़ुट बर्फ़")
T="कश्मीर में 10 फ़ुट बर्फ़, क्यों? फ़्लाइट, सड़क, ट्रेन का हाल: जाएँ या रुकें? | Kashmir Snowfall"
D=f"""कश्मीर में दिसंबर की रिकॉर्ड बर्फ़बारी: सोनमर्ग में 8 से 10 फ़ुट, श्रीनगर में करीब 1 फ़ुट। ये हुआ क्यों, फ़्लाइट, हाईवे और ट्रेन का हाल क्या है, फँसे हो तो क्या करें, और नए साल का टिकट हो तो जाएँ या रुकें। हर बात 27 दिसंबर 2026 की रात तक की ख़बरों से जाँची हुई।
Kashmir snowfall December 2026 explained: Sonamarg and Gulmarg snow, Srinagar airport flights, Jammu-Srinagar highway, trains, avalanche warning, helpline numbers, and whether to go for New Year.

मदद के नंबर
112 (इमरजेंसी)
गांदरबल कंट्रोल रूम, सोनमर्ग के लिए: 0194-2416260, 0194-2416261, 84938 68773, 78894 88962

Chapters
{ch}

ध्यान दें: हालात हर घंटे बदल रहे हैं। निकलने से पहले एयरलाइन, रेलवे (139) और J&K ट्रैफ़िक पुलिस से पक्का कर लो। मौत और बर्फ़ के आँकड़े अलग-अलग ख़बरों में थोड़े अलग हैं, इसलिए वीडियो में रेंज बताई है। बर्फ़ में गाड़ी वाले हादसे की वजह ख़बरों के मुताबिक़ है।

आप कश्मीर में हो? कमेंट में अपनी जगह और हाल लिखो।

Suzu Travels, हिमाचल
WhatsApp / Call: +91 70874 88961
https://suzutravels.com

Sources (25 to 27 December 2026): MeT Centre Srinagar and Srinagar Airport statements as reported by Global Kashmir, Rising Kashmir, Kashmir Life, Kashmir Observer, NewsDrum, PTI, BBC, The Federal, Deccan Chronicle; car safety: US National Weather Service winter guidance.
यह वीडियो 3D और ग्राफ़िक्स एनिमेशन से समझाया गया है, मौके का असली वीडियो नहीं है। सभी फ़ोटो पुरानी फ़ाइल फ़ोटो हैं।
Maps: Terrain Tiles on AWS, Sentinel-2 cloudless by EOX (CC BY 4.0), roads and railway © OpenStreetMap contributors.
Photos, Wikimedia Commons: {cr}

#Kashmir #Sonamarg #KashmirSnowfall
"""
open(f"{R}/description.txt","w").write(D);open(f"{R}/title.txt","w").write(T);open(f"{R}/chapters.txt","w").write(ch);print(len(T),len(D));print(D)
