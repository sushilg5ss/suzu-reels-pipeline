import sys,re,json;sys.path.insert(0,"/home/claude/rp/youtube/2026-12-26-bhakra-kahlur")
from script import S
N={"1,280 फ़ुट":"बारह सौ अस्सी फ़ुट","7,206":"सात हज़ार दो सौ छह","1,281":"बारह सौ इक्यासी","7,427":"सात हज़ार चार सौ सत्ताईस","5,064 को":"पाँच हज़ार चौंसठ को","1,441 को":"चौदह सौ इकतालीस को","922 को":"नौ सौ बाईस को","1,197 करोड़":"ग्यारह सौ सत्तानवे करोड़","7.19 प्रतिशत":"सात दशमलव एक नौ प्रतिशत","9 अगस्त 1961। बाँध":"9 अगस्त, 1961। बाँध"}
TAG={0:"[serious] ",1:"[warmly] ",2:"[calm] ",3:"[curious] ",4:"[confident] ",5:"[tense] ",6:"[sad] ",7:"[serious] ",8:"[warmly] ",9:"[serious] ",10:"[softly] "}
P=[];sec=[]
for i,(h,v,n) in enumerate(S):
    for a,b in N.items(): n=n.replace(a,b)
    cur="";first=True
    for l in n.split("\n")+["\0"]:
        if l in("\0","[लंबी चुप्पी]") or len(cur)+len(l)+2>630:
            if cur: P.append((TAG[i] if first else "")+cur);sec.append(i);first=False
            cur="" if l in("\0","[लंबी चुप्पी]") else l
        else: cur=(cur+"\n\n"+l) if cur else l
for k,p in enumerate(P,1): open(f"ep/parts/{k}.txt","w").write(p);print("=====",k,"sec",sec[k-1],len(p));print(p)
json.dump(sec,open("ep/sec.json","w"));print(len(P),sum(map(len,P)))
