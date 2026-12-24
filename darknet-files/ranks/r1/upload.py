import json
T=json.load(open('r1/build/full.time.json'));CH=['The message that emptied a life','$15 billion in one complaint','Who is Chen Zhi','Inside the compounds: the allegations','How pig butchering actually works','The small thing: the keys','Arrest, denial and what is not proven','What happens to the money']
tc=[0]+T['cards'];ch='\n'.join(f'{int(t//60):02d}:{int(t%60):02d} {c}' for t,c in zip(tc,CH))
open('r1/deliver/Upload-text.md','w').write(f'''# Rank 1 - Chen Zhi and the $15 billion bitcoin case

Darknet Files. Nothing has been uploaded. Oluwashola approves the video and each reel first.

## Titles
A (search): Chen Zhi Prince Group $15 Billion Bitcoin Seizure Explained
B (browse): They Seized $15 Billion From One Man. He Was Not Even in Court.

Use Thumbnail-A with title A, Thumbnail-B with title B.

## Description (paste-ready)
It starts with "sorry, wrong number". Weeks later, the savings are gone.

US prosecutors allege Chen Zhi and Prince Group ran forced labour scam compounds in Cambodia, behind the fraud known as pig butchering. In October 2025 the US filed to forfeit about 127,271 bitcoin, then worth about $15 billion. He was arrested in Cambodia in January 2026 and sent to China. He has not been convicted in the United States, and Prince Group denies wrongdoing. No final forfeiture order had been reported when this video was made in December 2026.

Watch next: Invictus Obi https://youtu.be/2Egkl3v_Ah8

Chapters:
{ch}

If this has happened to you: stop paying, keep every message and receipt, call your bank, and report it. In the US: ic3.gov. In the UK: reportfraud.police.uk. In Nigeria: efcc.gov.ng. Anyone who promises to recover your money for a fee is very likely another scammer.

Sources:
US Department of Justice, 14 October 2025: https://www.justice.gov/opa/pr/chairman-prince-group-indicted-operating-cambodian-forced-labor-scam-compounds-engaged
Elliptic, origin of the coins: https://www.elliptic.co/insights/15-billion-us-seizure-reveals-prince-groups-connection-to-iran-china-bitcoin-mining-theft/
Arkham, coin tracing: https://info.arkm.com/research/us-government-btc-seizure-lubian-chen-zhi-pig-butchering
Decrypt, China agency accusation: https://decrypt.co/348109/chinese-cybersecurity-watchdog-alleges-us-stole-13-2b-in-bitcoin-five-years-ago
ICIJ, questions about the forfeiture: https://www.icij.org/investigations/coin-laundry/questions-swirl-around-us-plans-for-record-15b-prince-group-crypto-seizure/
VnExpress, arrest and transfer to China: https://e.vnexpress.net/news/business/companies/cambodia-arrests-extradites-alleged-scam-tycoon-chen-zhi-to-china-5003073.html
JD Supra, September 2026 ruling: https://www.jdsupra.com/legalnews/prince-group-bitcoin-forfeiture-scam-7732029/
Singapore Police, October 2025: https://www.police.gov.sg/media-hub/news/2025/10/20251031_police_seize_assets_and_issue_prohibition_of_disposal_orders
Singapore Police, March 2026: https://www.police.gov.sg/media-hub/news/2026/03/20260303_police_arrest_three_singaporeans_in_money_laundering_investigation
TRM Labs: https://www.trmlabs.com/resources/blog/historic-u-s--u-k-operation-targets-southeast-asias-scam-compounds-with-record-15-billion-bitcoin-seizure

Footage: Mixkit (free licence). People in stock footage are not connected to the case. Phone, app, map and coin graphics are illustrations by Darknet Files. The narration uses a synthetic voice. Map data: Natural Earth.

#ChenZhi #PrinceGroup #Bitcoin #PigButchering #DarknetFiles

## Pinned comment
Everything about Chen Zhi in this video is an allegation. He has not been convicted in the US, and Prince Group denies wrongdoing. Has a "wrong number" text ever turned into a crypto pitch for you? Tell us what you did. Next, watch Invictus Obi: https://youtu.be/2Egkl3v_Ah8

## Tags
Chen Zhi, Prince Group, 127271 bitcoin, pig butchering, bitcoin seizure, Cambodia scam compounds, LuBian, crypto scam, wrong number text, Darknet Files

## Reels (set the full video as the related video on each)
1. The Wrong Number Text - It starts with "sorry, wrong number". Has it happened to you? #crypto #scam #DarknetFiles
2. 127,271 Bitcoin - Forget the $15 billion headline. This is the real number. #bitcoin #DarknetFiles
3. Two Victims, One Phone - The person who lost the money, and the person allegedly forced to type. #truecrime #DarknetFiles
4. The Tax To Withdraw Trick - If an app asks for a fee before you can withdraw, stop. #cryptoscam #DarknetFiles
5. Seized Does Not Mean Paid Back - Why the victims are still waiting. #bitcoin #DarknetFiles

## Before you publish
- YouTube asks about altered or synthetic content: say yes, because the narration is a synthetic voice.
- Upload Captions.srt as the English subtitles.
- Check the case again on the day. Figures and rulings are correct as of 24 December 2026.
- The end screen leaves space for one video and the subscribe button in the last 14 seconds.
''')
