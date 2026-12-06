from STCOMB import ncr

class Work:
 def __init__(self,data,result):
  self.data,self.result=data,result
 def __len__(self):
  return sum(1 for row in self)
 def __iter__(self):
  ordered,n,replaced,labels,limits,groups=self.data
  good,total=self.result
  yield '%d DRAWS; %s REPLACEMENT'%(n,'WITH'if replaced else'WITHOUT')
  for i,label in enumerate(labels):
   yield ('POSITION 'if ordered else'CONDITION ')+str(i+1)+': '+label
   if not ordered:
    lo,hi=limits[i]
    yield 'COUNT='+str(lo)if lo==hi else'COUNT FROM %d THROUGH %d'%(lo,hi)
  if ordered:
   yield 'ORDER MATTERS: EACH NUMBER IS A DRAW POSITION.'
   if n==2:
    a=sum(size for mask,size in groups if mask&1)
    b=sum(size for mask,size in groups if mask&2)
    both=sum(size for mask,size in groups if mask&3==3)
    yield 'n(A)=%d; n(B)=%d; OVERLAP=%d'%(a,b,both)
    yield 'FAVORABLE=%d*%d=%d'%(a,b,good)if replaced else'FAVORABLE=%d*%d-%d=%d'%(a,b,both,good)
   else:
    yield 'FAVORABLE=SUM OF VALID DRAW-PATH PRODUCTS.'
    for factors,value in self.paths(0,[size for mask,size in groups],[],1):
     yield '*'.join(str(v)for v in factors)+'='+str(value)
   yield 'TOTAL=52^%d=%d'%(n,total)if replaced else'TOTAL=52*51*...*(52-%d+1)=%d'%(n,total)
  else:
   yield 'A CARD MAY MATCH MULTIPLE CONDITIONS; IT IS DRAWN ONCE.'
   for mask,size in groups:
    yield 'MATCHES '+(','.join(str(i+1)for i in range(len(labels))if mask&(1<<i))or'NONE')+': '+str(size)+' CARDS'
   yield 'FAVORABLE=SUM OF VALID CATEGORY PRODUCTS:'
   for terms,value in self.hands(0,n,[0]*len(labels),[],1):
    yield '*'.join(terms)+'='+str(value)
   yield 'TOTAL=52^%d=%d'%(n,total)if replaced else'TOTAL=C(52,%d)=%d'%(n,total)
  yield 'FAVORABLE='+str(good)
  yield 'P=%d/%d'%(good,total)

 def hands(self,i,left,counts,terms,ways):
  ordered,n,replaced,labels,limits,groups=self.data
  if i==len(groups):
   if left==0 and all(limits[j][0]<=counts[j]<=limits[j][1]for j in range(len(limits))):
    yield (terms or['1'],ways)
   return
  mask,size=groups[i]
  for take in range(min(left,left if replaced else size)+1):
   updated=[counts[j]+(take if mask&(1<<j)else 0)for j in range(len(counts))]
   if any(updated[j]>limits[j][1]for j in range(len(counts))):
    break
   factor=ncr(left,take)*size**take if replaced else ncr(size,take)
   term=('C(%d,%d)*%d^%d'%(left,take,size,take))if replaced else'C(%d,%d)'%(size,take)
   for row in self.hands(i+1,left-take,updated,terms+([term]if take else[]),ways*factor):
    yield row

 def paths(self,i,available,factors,ways):
  ordered,n,replaced,labels,limits,groups=self.data
  if i==n:
   yield (factors,ways)
   return
  for j,(mask,size)in enumerate(groups):
   if mask&(1<<i)and available[j]:
    count=available[j]
    if not replaced:
     available[j]-=1
    for row in self.paths(i+1,available,factors+[count],ways*count):
     yield row
    if not replaced:
     available[j]+=1

def rows(data,result):
 return Work(data,result)
