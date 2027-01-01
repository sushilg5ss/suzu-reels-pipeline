import json,re
C=json.load(open('credits.json'));s=open('rparts.py').read();u=[k for k in C if re.search(rf"'{k}'",s) and k not in('flag2',)];by={}
for k in u:by.setdefault('Unsplash' if 'Unsplash' in C[k]['lic'] else 'भारत सरकार, GODL-India, Wikimedia Commons',[]).append(C[k]['by'])
cr='; '.join(f"{', '.join(dict.fromkeys(v))} ({k})" if k=='Unsplash' else k for k,v in by.items());ch=open('chapters.txt').read()
T='26 जनवरी परेड 2027: टिकट कब और कैसे? पहली परेड यहाँ नहीं हुई थी! | Republic Day Parade Tickets'
d=f'''26 जनवरी की परेड टीवी पर नहीं, सामने बैठकर देखनी है? इस वीडियो में पूरा प्लान है: टिकट कब और कैसे मिलते हैं, बिना टिकट मुफ़्त में क्या देख सकते हैं, कौन सा मेट्रो स्टेशन, गेट पर क्या मना है। और 1950 की पहली परेड कर्तव्य पथ पर हुई ही नहीं थी!

⚠️ 1 जनवरी 2027 तक: रक्षा मंत्रालय ने 2027 की टिकट बिक्री की तारीख़ और दाम नहीं बताए हैं। वीडियो में दाम, समय, गेट, मेट्रो और ब्लॉक की जानकारी पिछले साल (2026) की है। जाने से पहले ये देखें:
• टिकट: https://aamantran.mod.gov.in
• सरकारी सूचना: https://rashtraparv.mod.gov.in
टिकट की ताज़ा तारीख़ आते ही हम यहीं लिख देंगे।

🎟️ टिकट की पूरी गाइड: https://suzutravels.com/republic-day-parade-tickets/
🎺 बीटिंग रिट्रीट गाइड: https://suzutravels.com/beating-retreat-ceremony/

⏱️ इस वीडियो में
{ch}

📌 काम की बातें (पिछले साल के हिसाब से)
• परेड के टिकट ₹100 और ₹20, बीटिंग रिट्रीट ₹100, उसकी फ़ुल ड्रेस रिहर्सल ₹20
• बिक्री सुबह 9 बजे खुलती थी, उस दिन का कोटा ख़त्म तो बिक्री बंद
• मुफ़्त: 23 जनवरी की फ़ुल ड्रेस रिहर्सल (पास ज़रूरी), और लाल क़िले पर भारत पर्व
• गेट 7 बजे, परेड 10:30 बजे। बैग, खाना, पावर बैंक, कैमरा मना
• टिकट सिर्फ़ रक्षा मंत्रालय बेचता है, किसी दलाल से न ख़रीदें

💬 इस बार आप कहाँ से देखेंगे, कर्तव्य पथ से या टीवी पर? कमेंट में लिखिए।

📞 दिल्ली, आगरा और हिमाचल की यात्रा: +91 70874 88961
🌐 https://suzutravels.com

📚 स्रोत: रक्षा मंत्रालय, PIB, आकाशवाणी, पर्यटन मंत्रालय, IANS, The Hindu, Deccan Herald, ThePrint, Brut, DNA। 2027 के मुख्य मेहमान और झाँकियों की जानकारी मीडिया ख़बरों पर आधारित है।

🎬 "सांकेतिक दृश्य (AI)" लिखे चित्र AI से बने हैं, असली तस्वीरें नहीं। आवाज़ भी AI से बनी है। 3D नक्शा, एनिमेशन और संगीत: Suzu Travels
🗺️ नक्शा: © OpenStreetMap contributors
📷 फ़ोटो: {cr}

#RepublicDay #26January #KartavyaPath
'''
fb=f'''26 जनवरी की पहली परेड कर्तव्य पथ पर हुई ही नहीं थी! 🇮🇳

तो कहाँ हुई थी? और इस बार सामने बैठकर देखनी हो, तो टिकट कब और कैसे मिलेगा? पूरा प्लान इस वीडियो में है:

🎟️ पिछले साल टिकट ₹20 से शुरू थे
🆓 टिकट न मिले तो 2 मुफ़्त तरीक़े
🚇 कौन सा मेट्रो स्टेशन, गेट पर क्या मना है
🎺 बीटिंग रिट्रीट और 4 दिन का दिल्ली प्लान

⚠️ 2027 की टिकट बिक्री की तारीख़ 1 जनवरी तक नहीं बताई गई है। दाम और समय पिछले साल के हैं। टिकट सिर्फ़ यहाँ: aamantran.mod.gov.in

पूरी गाइड: https://suzutravels.com/republic-day-parade-tickets/

💬 इस बार आप कहाँ से देखेंगे, कर्तव्य पथ से या टीवी पर?

आवाज़ और "सांकेतिक" लिखे दृश्य AI से बने हैं। फ़ोटो: {cr}। नक्शा © OpenStreetMap contributors

#RepublicDay #26January #KartavyaPath #Delhi #SuzuTravels
'''
R='/home/claude/rp/youtube/2027-01-01-republic-day/'
open(R+'description.txt','w').write(d);open(R+'facebook.txt','w').write(fb);open(R+'title.txt','w').write(T);print(len(T),len(d.encode()),len(d),len(fb));print(cr)
