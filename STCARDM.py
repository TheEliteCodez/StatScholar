from STCOMB import ncr

def falling(n,k):
 value=1
 for j in range(k):
  value*=n-j
 return value

def hand(n,groups,limits,replaced=False):
 total=52**n if replaced else ncr(52,n)
 if any(lo>hi for lo,hi in limits):
  return (0,total)
 strides=[]
 stride=n+1
 for lo,hi in limits:
  strides.append(stride)
  stride*=hi+1
 dp={0:1}
 for mask,size in groups:
  nxt={}
  step=1+sum(strides[i]for i in range(len(limits))if mask&(1<<i))
  for state,ways in dp.items():
   used=state%(n+1)
   cap=min(n-used,n if replaced else size)
   for i,(lo,hi)in enumerate(limits):
    if mask&(1<<i):
     cap=min(cap,hi-(state//strides[i])%(hi+1))
   for take in range(cap+1):
    factor=ncr(used+take,take)*size**take if replaced else ncr(size,take)
    key=state+take*step
    nxt[key]=nxt.get(key,0)+ways*factor
  dp=nxt
 good=sum(ways for state,ways in dp.items()if state%(n+1)==n and all((state//strides[i])%(hi+1)>=lo for i,(lo,hi)in enumerate(limits)))
 return (good,total)

def sequence(n,groups,replaced=False):
 if replaced:
  good=1
  for i in range(n):
   good*=sum(size for mask,size in groups if mask&(1<<i))
  return (good,52**n)
 dp={0:1}
 for mask,size in groups:
  if not mask:
   continue
  nxt={}
  for filled,ways in dp.items():
   free=mask&~filled
   subset=free
   while True:
    count=bin(subset).count('1')
    if count<=size:
     key=filled|subset
     nxt[key]=nxt.get(key,0)+ways*falling(size,count)
    if not subset:
     break
    subset=(subset-1)&free
  dp=nxt
 return (dp.get((1<<n)-1,0),falling(52,n))
