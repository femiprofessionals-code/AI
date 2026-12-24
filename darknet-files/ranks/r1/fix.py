# corrections and additions to the supplied script. Every replacement must hit, so nothing slips by
import json,re
D=json.load(open('r1/src.json'));n=0
def fix(a,b):
    global n;h=0
    for c in D['ch']:
        for i,p in enumerate(c['p']):
            if a in p:c['p'][i]=p.replace(a,b,1);h+=1
    assert h,a;n+=h
fix('By two minutes in, you will know the payoff. Here it is, plain.','So here it is, plain.')
fix('We will come back to that at about the 65 percent mark, because that silence is','We will come back to that, because that silence is')
fix("In crypto, a private key is not like a password","In crypto, a private key is not like a password")
fix("The public complaint tells us the coins are now subject to forfeiture and that the government filed to take them as proceeds and tools of the alleged crimes. It does not give a simple, public, step by step account that satisfies every victim and every lawyer watching. That is the open loop we promised you, and we are not going to fill it with guesswork.",
"The public complaint says the coins are now in United States custody. It does not say how they got there. That is the question we promised to come back to, so here is what is on the record, and who is saying it.")
k=[i for i,p in enumerate(D['ch'][5]['p']) if 'who is saying it.' in p][0]
D['ch'][5]['p'].insert(k+1,"Blockchain analysts at Arkham and Elliptic traced the same coins back to a bitcoin mining business called LuBian. According to Arkham, about 127,000 bitcoin left LuBian's wallets in December 2020, in what looked like a theft that nobody had announced. Then the coins sat almost still for more than three years. In mid 2024 they moved again, to wallets that Arkham now labels as United States government. In November 2025, a Chinese state cybersecurity agency went further, and accused the United States of being behind that hack. That is an accusation from a rival government. American officials have rejected it, and it has not been tested in court. Elliptic says it is not even clear that a theft really took place. So the honest answer is this. We know where the coins are. How they left Chen Zhi's reach is still disputed.")
fix('In Sept 2026, a judge struck nine victim claims for lack of standing, a ruling about who may be heard in that case, which decided nothing about who the bitcoin finally belongs to.','His lawyers say the government has not shown that these coins came from fraud at all. In Sept 2026, the judge ruled that nine people who say they were victims could not contest the case directly. That was a ruling about who may be heard. It decided nothing about who the bitcoin finally belongs to.')
fix('and said Chen Zhi and his known associates were not in Singapore at the time.','and said Chen Zhi and his associates were not in Singapore at the time. By Mar 2026, Singapore police put the total at more than S$500 million.')
fix('what investigators call phone farms, used for mass messaging.','what investigators call phone farms, used for mass messaging. The indictment describes 1,250 phones, controlling about 76,000 social media accounts.')
fix('Hotels, casinos, property developments with glossy brochures and men in suits cutting ribbons.','Hotels, casinos, property developments with glossy brochures and men in suits cutting ribbons. And behind it, prosecutors allege, yachts, private jets, and a Picasso bought at auction.')
fix('watch our Invictus Obi film next','watch our Invictus Obi video next')
fix('The strongest crime films do not','The strongest crime videos do not')
fix('Say it that way every time, because accuracy is not weakness.','That difference matters, because accuracy is not weakness.')
fix('every charge in this script is labelled','every charge in this video is labelled')
for c in D['ch']:c['p']=[re.sub(r'\bfilm\b','video',p) for p in c['p']]
for r in D['reels']:
    r['script']=re.sub(r'\bfilm\b','video',r['script']).replace(' Share this with one person today because one careful check can stop the next loss before it starts.',' Send this to one person today.')
D['reels'][4]['script']=D['reels'][4]['script'].replace('some victim claims were struck for standing','nine alleged victims were told they cannot contest it directly')
for r in D['reels']:r['script']=r['script'].replace('no final order had been issued in our Dec 2026 check','no final order had been issued as of Dec 2026')
json.dump(D,open('r1/script.json','w'),indent=1,ensure_ascii=False)
t=' '.join(p for c in D['ch'] for p in c['p']);print(n,len(t.split()),'words','film' in t.lower());print(sorted(set(re.findall(r'\S*\d\S*(?: \w+)?',t+' '.join(r['script'] for r in D['reels'])))));print(sorted(set(re.findall(r'\b(?:[A-Z]{2,}|S\$\S+)\b',t))))
