import json,os,re
F=re.findall
W=lambda s:F(r'[^\W_]+',s)
i=sorted(f for f in os.listdir('/input')if f[-3:]=='.in')[0]
d=json.load(open('/input/'+i))
n,m,H,g=d['name'],d['mood'],d['history'],d['message']
w={x.lower()for x in W(g)if len(x)>2}
r=[]
for h in H:
 if h[0]=='u'and w&{x.lower()for x in W(h[6:])if len(x)>2}:
  for x in W(h[6:]):
   if x[0].isupper()and x!='I'and x not in r:r.append(x)
R=[];c='';s=[]
for x in W(g):
 if x[0].isupper()and x!='I'and x not in s:
  s.append(x);y=c+' '+x if c else x
  if len(y)>100:R.append(c);c=x
  else:c=y
if c:R.append(c)
p=[n+',',{'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[m]+'!']+[x for x in r if x not in W(n)]+['noted.']
l=''
for h in H:
 if h[0]=='c':l=h[11:]
if l and[x.lower()for x in W(' '.join(p))]==[x.lower()for x in W(l)]:p.insert(-1,'indeed')
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':' '.join(p),'remember':R[:10]},ensure_ascii=False)+'\n')
