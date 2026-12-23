import re
L=open('/tmp/claude-0/s/446340716583/scratchpad/osama/s.txt').read().replace('\f','').split('\n')
def sec(a,b,start,end):
    t='\n'.join(L[a-1:b]);i=t.index(start);return t[i:t.index(end,i)]
def chap(t,hd):
    t=re.sub(r'\[CHAPTER CARD:\s*(.*?)\]',lambda m:'\n\n@@'+re.sub(r'\s+',' ',m[1])+'\n\n',t,flags=re.S)
    t=re.sub(r'<!--.*?-->','\n\n',t,flags=re.S);t=re.sub(r'\[.*?\]','\n\n',t,flags=re.S)
    if hd:t=re.sub(hd,lambda m:'\n\n@@'+m[0].strip()+'\n\n',t,flags=re.M)
    ch=[]
    for p in re.split(r'\n\s*\n',t):
        p=re.sub(r'\s+',' ',p).strip()
        if not p:continue
        if p[:2]=='@@':ch.append([re.sub(r'^(Chapter \d|Cold [Oo]pen|Closing|0:00) ?-? ?','',p[2:]),[]]);continue
        P=ch[-1][1]
        if P and P[-1][-1] not in '.?!':P[-1]+=' '+p
        else:P.append(p)
    return ch
def raw():
    H=r'^\s*(Cold [Oo]pen - .*|Chapter \d - .*|Closing - .*|0:00 .*|The Price Of A Closed Door)\s*$'
    E={}
    E['ep3']=chap('@@The Bulldozer\n\n'+sec(508,1079,'Before we say his name','[END CARD'),None)
    E['ep4']=chap(sec(1080,1627,'0:00 The Door That Stayed Shut\nOn','<!-- NARRATION END') if 0 else sec(1080,1627,'NARRATION START -->','<!-- NARRATION END').replace('NARRATION START -->',''),H)
    E['ep5']=chap(sec(1628,2254,'FULL NARRATION SCRIPT','[VISUAL: End card').replace('FULL NARRATION SCRIPT',''),H)
    E['ep6']=chap(sec(2255,2889,'NARRATION START -->','[END CARD').replace('NARRATION START -->',''),H)
    E['bonus']=chap(sec(2890,3414,'NARRATION START -->','<!-- NARRATION END').replace('NARRATION START -->',''),H)
    return E
def reels(a,b,start,end,rx):
    t=re.sub(r'\s+',' ',sec(a,b,start,end));return [m.strip() for m in re.findall(rx,t)]
