import json,os,re
W=re.compile(r'[^\W_]+').findall
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
m=d['message'];h=d['history'];n=d['name']
w={x.lower()for x in W(m)if len(x)>2}
R=[]
for l in h:
 if l[:6]=='user: ':
  t=W(l[6:])
  if any(x.lower()in w for x in t if len(x)>2):R+=[x for x in t if x[0].isupper()and x!='I'and x not in R]
N=list(dict.fromkeys(x for x in W(m)if x[0].isupper()and x!='I'))
v='yay sorry rest breathe vent thrilling company game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(d['mood'])]
r=f"oh {n}, {v}!"+(" i remember "+", ".join(R)+"."if R else" tell me more.")
C=[l[11:]for l in h if l[:11]=='companion: ']
if C and[w.lower()for w in W(r)]==[w.lower()for w in W(C[-1])]:r+=' again'
e=['mentioned '+' '.join(N)]if N else[]
print(json.dumps({'reply':r,'remember':e}),file=open('/output/'+f[:-3]+'.out','w'))
