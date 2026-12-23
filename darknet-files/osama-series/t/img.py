# t/img.py : copy cleared photographs into img/, make reel backdrops, write index.json and CREDITS.md
import json,os,subprocess,glob
D='/tmp/claude-0/s/446340716583/scratchpad/pics/dl/';os.makedirs('img/b',exist_ok=True)
C={ # key:(credit, licence, object-position, usable as portrait, commons file, what it shows)
'obl':('Hamid Mir','CC BY-SA 3.0','50% 20%',1,'Osama bin Laden portrait.jpg','Osama bin Laden'),
'zaw':('Hamid Mir','CC BY-SA 3.0','50% 20%',1,'Ayman al-Zawahiri portrait.JPG','Ayman al-Zawahiri'),
'ksm':('CIA, public domain','Public domain','45% 30%',1,'Khalid Shaikh Mohammed after capture.jpg','Khalid Sheikh Mohammed, 2003'),
'ksm22':('US Dept of Defense, public domain','Public domain','50% 0%',1,'Khalid Sheikh Mohammed 2022.jpg','Khalid Sheikh Mohammed, 2022'),
'zub':('US Dept of Defense, public domain','Public domain','50% 20%',1,'Abu Zubaydah.jpg','Abu Zubaydah'),
'zub24':('US Dept of Defense, public domain','Public domain','50% 10%',1,'Abu Zubaydah June 2024.jpg','Abu Zubaydah, 2024'),
'hamza':('NJ Homeland Security, public domain','Public domain','50% 20%',1,'Hamza bin Laden.png','Hamza bin Laden'),
'turabi82':('Public domain, via Wikimedia Commons','Public domain','70% 20%',0,'Nimieri and Turabi 1982.jpg','Nimeiri and al-Turabi, 1982'),
'bashir':('Public domain, via Wikimedia Commons','Public domain','50% 15%',1,'Omar al-Bashir 1989.jpg','Omar al-Bashir, 1989'),
'bashir2':('US Navy, public domain','Public domain','50% 25%',1,'Omar al-Bashir, 12th AU Summit, 090131-N-0506A-347.jpg','Omar al-Bashir, 2009'),
'yousef':('Public domain, via Wikimedia Commons','Public domain','50% 20%',1,'Ramzi Yousef.jpg','Ramzi Yousef'),
'fahd':('Public domain, via Wikimedia Commons','Public domain','50% 15%',1,'Fahd of Saudi Arabia Portrait.jpg','King Fahd'),
'bushfahd':('George Bush Presidential Library, public domain','Public domain','50% 35%',0,'President George H. W. Bush meets with Saudi Arabian King Fahd in Riyadh, Saudi Arabia.jpg','President Bush and King Fahd'),
'reagan':('White House, public domain','Public domain','50% 35%',0,'Reagan sitting with people from the Afghanistan-Pakistan region in February 1983.jpg','President Reagan, February 1983'),
'wtc93':('Bureau of ATF, public domain','Public domain','50% 50%',0,'WTC 1993 ATF Commons.jpg','World Trade Center garage, 1993'),
'wtc93b':('FBI, public domain','Public domain','50% 45%',0,'1993 World Trade Center bombing debris.jpg','World Trade Center bomb crater, 1993'),
'sit':('Pete Souza, White House, public domain','Public domain','50% 35%',0,'Obama and Biden await updates on bin Laden.jpg','White House Situation Room, 1 May 2011'),
'obama':('White House, public domain','Public domain','50% 25%',0,'Barack Obama 20110501.jpg','President Obama, 1 May 2011'),
'biden':('White House, public domain','Public domain','50% 40%',0,'President Biden meets his national security team regarding Ayman al-Zawahiri.jpg','President Biden and advisers, July 2022'),
'comp':('Sajjad Ali Qureshi, CC BY-SA 2.0','CC BY-SA 2.0','50% 50%',0,'Osama bin Laden compound1.jpg','The Abbottabad compound'),
'compair':('CIA, public domain','Public domain','50% 50%',0,'CIA aerial view Osama bin Laden compound Abbottabad.jpg','The Abbottabad compound from above'),
'cole':('US Navy, public domain','Public domain','50% 55%',0,'MV Blue Marlin carrying USS Cole.jpg','USS Cole carried home, 2000'),
'colehole':('US Navy, public domain','Public domain','50% 55%',0,'Defense.gov News Photo 001012-N-0000N-002.jpg','USS Cole after the attack'),
'nairobi':('US Air Force, public domain','Public domain','50% 45%',0,'Defense.gov News Photo 980813-F-7466S-003.jpg','Nairobi, August 1998'),
'nairobi2':('US government, public domain','Public domain','50% 45%',0,'Kenya bombing 2.jpg','Nairobi after the bombing, 1998'),
'dar':('US State Department, public domain','Public domain','50% 50%',0,'The U.S. Embassy in Dar es Salaam, Tanzania, in the aftermath of the August 7, 1998, al-Qaida suicide bombing.jpg','Dar es Salaam, August 1998'),
'arlmem':('Tim Evanson, CC BY-SA 2.0','CC BY-SA 2.0','50% 50%',0,'1998 Embassy Bombings memorial - Arlington National Cemetery.jpg','Embassy bombings memorial, Arlington'),
'tarnak':('Eddie Maloney, CC BY-SA 2.0','CC BY-SA 2.0','50% 55%',0,'EM TARNAK FARMS (2755231141).jpg','Tarnak Farms'),
'sov1':('RIA Novosti archive, A. Solomonov, CC BY-SA 3.0','CC BY-SA 3.0','50% 30%',0,'RIAN archive 58833 Withdrawal of Soviet troops from Afghanistan.jpg','Soviet withdrawal'),
'sov2':('RIA Novosti archive, Yuriy Somov, CC BY-SA 3.0','CC BY-SA 3.0','50% 60%',0,'RIAN archive 644461 First stage in the Soviet troop withdrawal from Afghanistan.jpg','Soviet withdrawal'),
'sov3':('Public domain, via Wikimedia Commons','Public domain','50% 55%',0,'T-62 withdraws from Afghanistan.JPEG','Soviet tank leaving Afghanistan'),
'palace':('Mikhail Evstafiev, CC BY-SA 3.0','CC BY-SA 3.0','50% 40%',0,'Evstafiev-40th army HQ-Amin-palace-Kabul.jpg','Amin palace, Kabul'),
'jaji':('Erwin Lux, CC BY-SA 3.0','CC BY-SA 3.0','50% 50%',0,'August 1984 - captured field guns in Jaji, Paktia.jpg','Jaji, Paktia, 1984'),
'muj1':('Erwin Lux, CC BY-SA 3.0','CC BY-SA 3.0','50% 50%',0,'Mujahideen prayer in Shultan Valley Kunar, 1987.jpg','Afghan mujahideen, 1987'),
'muj2':('Erwin Lux, CC BY-SA 3.0','CC BY-SA 3.0','50% 50%',0,'August 1985 Muja.jpg','Afghan mujahideen, 1985'),
'khyber2':('','','50% 50%',0,'On the Khyber Road.jpg','Khyber road'),
'kabul':('Vadim Chuprina, CC BY-SA 4.0','CC BY-SA 4.0','50% 60%',0,'Вадим Чуприна-Кабул VADIM CHUPRINA © Kabul 09.jpg','Kabul'),
'khart':('ekstijn, CC BY-SA 3.0','CC BY-SA 3.0','50% 55%',0,'Khartoum, 1986 - panoramio (11).jpg','Khartoum, 1986'),
'tora':('Jnordmar, public domain','Public domain','50% 50%',0,'Tora bora.jpg','Tora Bora'),
'rawa':('RAWA, CC BY 3.0','CC BY 3.0','50% 35%',0,'RAWA protest rally against Taliban in Peshawar April28-1998.jpg','Afghan women protest the Taliban, Peshawar 1998'),
'pool':('Ron Cogswell, CC BY 2.0','CC BY 2.0','50% 55%',0,'World Trade Center South Tower 9 11 Memorial Pool -- New York (NY) April 2016 (26575952521).jpg','9/11 Memorial, New York'),
}
I={};R=[]
for k,(cr,li,op,fc,fn,wh) in C.items():
    s=next((D+k+e for e in('.jpg','.png') if os.path.exists(D+k+e)),None)
    if not s or not cr or not li:continue
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-vf',"scale='min(1920,iw)':-2:flags=lanczos,format=yuvj420p",'-q:v','2','-frames:v','1',f'img/{k}.jpg'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'img/{k}.jpg','-vf','scale=96:-2,gblur=3,scale=540:-2:flags=bicubic,eq=brightness=-.12:saturation=.8','-frames:v','1',f'img/b/{k}.jpg'],check=True)
    I[k]={'cr':'Photo: '+(cr if li in cr or 'ublic domain' in cr else cr+', '+li),'op':op,**({} if fc else {'face':0}),'w':int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width','-of','csv=p=0',f'img/{k}.jpg'],capture_output=True,text=True).stdout)}
    R.append(f'| {wh} | {cr} | {li} | https://commons.wikimedia.org/wiki/File:{fn.replace(" ","_")} |')
json.dump(I,open('img/index.json','w'),indent=0)
open('CREDITS.md','w').write('# Photo credits\n\nPhotographs are shown unaltered apart from cropping, scaling and an overall darkening for readability. Each credit is also shown on screen.\n\n| Picture | Credit | Licence | Source |\n|---|---|---|---|\n'+'\n'.join(R)+'\n')
print(len(I),' '.join(I))
