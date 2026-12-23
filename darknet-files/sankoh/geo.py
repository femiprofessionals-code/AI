import json,math
C=json.load(open('data/adm0_10.json'))['features']
def rings(g):
    return [p[0] for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
def simp(r,e):
    # Douglas-Peucker, iterative
    k=[False]*len(r);k[0]=k[-1]=True;m=max(range(len(r)),key=lambda i:(r[i][0]-r[0][0])**2+(r[i][1]-r[0][1])**2);k[m]=True;st=[(0,m),(m,len(r)-1)]
    while st:
        a,b=st.pop()
        if b-a<2:continue
        (x1,y1),(x2,y2)=r[a][:2],r[b][:2];L=math.hypot(x2-x1,y2-y1) or 1e-9;d=0
        for i in range(a+1,b):
            q=abs((x2-x1)*(y1-r[i][1])-(x1-r[i][0])*(y2-y1))/L
            if q>d:d=q;j=i
        if d>e:k[j]=True;st+=[(a,j),(j,b)]
    return [r[i][:2] for i in range(len(r)) if k[i]]
area=lambda r:abs(sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r))))/2
near={'Sierra Leone','Liberia','Guinea'}
O=[]
for f in C:
    n=f['properties']['ADMIN'];e=.012 if n in near else .1
    R=[]
    for r in rings(f['geometry']):
        xs=[p[0] for p in r];ys=[p[1] for p in r]
        if max(xs)<-22 or min(xs)>48 or max(ys)<-36 or min(ys)>60:continue
        if area(r)<(.004 if n in near else .15):continue
        s=simp(r,e)
        if len(s)>3:R.append([[round(a,3),round(b,3)] for a,b in s])
    if R:O.append([n,R])
json.dump(O,open('build/geo.json','w'));print(len(O),sum(len(r) for _,R in O for r in R))
