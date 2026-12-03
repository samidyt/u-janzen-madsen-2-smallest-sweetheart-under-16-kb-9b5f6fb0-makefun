import json,os,re,sys
M={'happy':('yay','glad'),'sad':('hug','sorry'),'tired':('rest','nap'),'anxious':('calm','safe'),'angry':('vent','rant'),'excited':('hype','eager'),'lonely':('friend','beside'),'bored':('game','quest')}
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
a=sys.argv
i=o=0
if len(a)>2:i,o=a[1],a[2]
else:
 try:
  f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0];i='/input/'+f;o='/output/'+f[:-3]+'.out';os.makedirs('/output',exist_ok=True)
 except:pass
if not i:i,o='/dev/stdin','/dev/stdout'
d=json.load(open(i,encoding='utf-8'));n,m,h,s=d['name'],d['mood'],d['history'],d['message']
w={x.lower()for x in W(s)if len(x)>2};r=[]
for t in h:
 if t[:6]=='user: 'and any(len(x)>2 and x.lower()in w for x in W(t[6:])):
  for x in N(t[6:]):
   if x not in r:r.append(x)
u,v=M[m]
if len(s)%2:u,v=v,u
p=f"Oh {n}, {u} and {v}, i remember {' and '.join(r)}." if r else f"Oh {n}, {u} and {v}, tell me more."
json.dump({'reply':p,'remember':['met '+x for x in dict.fromkeys(N(s))]},open(o,'w',encoding='utf-8'))
