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
near={'Afghanistan','Pakistan','Sudan','Saudi Arabia','Iran','Kenya','United Republic of Tanzania','Yemen','Somalia','Somaliland','Egypt','Ethiopia','Kuwait','Iraq','Syria','Eritrea','United Arab Emirates','Qatar','South Sudan'}
O=[];St=[]
for f in C:
    n=f['properties']['ADMIN'];e=.05 if n in near else .1
    R=[]
    for r in rings(f['geometry']):
        xs=[p[0] for p in r];ys=[p[1] for p in r]
        if not (max(xs)>-22 and min(xs)<100 and max(ys)>-16 and min(ys)<72):continue
        if area(r)<(.05 if n in near else .3):continue
        s=simp(r,e)
        if len(s)>3:R.append([[round(a,3),round(b,3)] for a,b in s])
    if R:
        O.append([n,R])
        if n in near:St.append(['Tanzania' if 'Tanz' in n else n,R])
json.dump(O,open('geo/geo.json','w'));json.dump(St,open('geo/st.json','w'));print(len(O),sum(len(r) for _,R in O for r in R),len(St))
