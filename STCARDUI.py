import STCORE as c

def query(ordered=False):
 key=c.menu('CARD FOR THIS DRAW'if ordered else'ONE CARD MAY MATCH MANY RULES',[('1','CHOOSE RANK / SUIT / COLOR'),('2','TYPE EVENT: AND / OR / NOT')])
 if key=='0':
  return
 if key=='1':
  return c.call('STEXPER','guided_event','cards')
 print('SEPARATE SEVEN OUTSIDE SUITS:')
 print('7 AND NOT HEARTS AND NOT SPADES')
 return input('CARD EVENT (AND / OR / NOT): ').strip().upper()

def read(ordered=False):
 key=c.menu('CARD DRAWS',[('1','WITHOUT REPLACEMENT'),('2','REPLACE AFTER EACH DRAW')])
 if key=='0':
  return
 replaced=key=='2'
 n=c.read_int('NUMBER OF CARDS DRAWN: ')
 if n<1 or(not replaced and n>52):
  raise ValueError('USE n>=1; WITHOUT REPLACEMENT n<=52')
 labels=[]
 limits=[]
 masks=[0]*52
 count=n if ordered else c.read_size('NUMBER OF COUNT CONDITIONS: ',c.MAX_ROWS)
 for i in range(count):
  c.heading(('DRAW POSITION 'if ordered else'CONDITION ')+str(i+1))
  label=query(ordered)
  if not label:
   return
  labels.append(label)
  if not ordered:
   word=c.choice_pages('HOW MANY MATCH?',((('EXACTLY','='),('AT LEAST','>='),('AT MOST','<='),('LESS THAN','<'),('MORE THAN','>'),('BETWEEN','[]')),))
   if word is None:
    return
   event=c.call('STBW2','read_event',word)
   if event is None:
    return
   low,high=c.call('STBW2','event_bounds',n,event)
   limits.append((max(0,low),min(n,high)))
  for index in c.call('STEVPAR','experiment_indices',list(range(52)),'cards',label):
   masks[index]|=1<<i
 groups={}
 for mask in masks:
  groups[mask]=groups.get(mask,0)+1
 return (ordered,n,replaced,labels,limits,list(groups.items()))
