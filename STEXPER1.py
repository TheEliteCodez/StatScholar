import STCORE
def experiment_inputs(kind):
 return STCORE.call('STEXPER4','experiment_inputs',kind)
def label(x):
 return str(x%13+1)+'SDCH'[x//13]if isinstance(x,int)else x[0]
def experiment_session(kind,word=None):
 outcomes,weights=experiment_inputs(kind)
 while True:
  key=STCORE.call('STEXPER','question',kind)if not word else'8'if word=='one'else'1'
  if key=='0':
   return
  if key in ('9','10'):
   data=STCORE.call('STCARDUI','read',key=='10')
   if data is None:
    continue
   ordered,n,replaced,labels,limits,groups=data
   result=STCORE.call('STCARDM','sequence',n,groups,replaced)if ordered else STCORE.call('STCARDM','hand',n,groups,limits,replaced)
   STCORE.results('ORDERED CARD DRAWS'if ordered else'CARD HAND COUNTS',[('P',STCORE.ratio(*result)),('FAVORABLE',str(result[0])),('TOTAL',str(result[1]))],('LAZY','STCARDW','rows',(data,result)))
   data=result=None
   continue
  if key=='7':
   outcomes,weights=experiment_inputs(kind)
   continue
  if key=='5':
   STCORE.view('SAMPLE SPACE', ['TOTAL='+str(len(outcomes))]+ [label(x)for x in outcomes])
   continue
  if key=='6':
   query=input('EVENT (BACK=RETURN): ').strip().upper()
   if query=='BACK':
    continue
  else:
   query=STCORE.call('STEXPER','guided_event',kind,None if key=='8'else word)
   if query is None:
    word=None
    continue
   if key in ('2','3'):
    second=STCORE.call('STEXPER','guided_event',kind)
    if second is None:
     continue
    query+=' AND 'if key=='2'else' OR '
    query+=second
   if key=='4':
    query='NOT '+query
  if key=='8':
   chosen=STCORE.call('STEVPAR','experiment_indices',outcomes,kind,query)
   n=STCORE.read_int('NUMBER OF DRAWS / TRIALS: ')
   replacement='1'if kind!='cards'else STCORE.menu('CARD DRAWS', [('1','WITH REPLACEMENT'), ('2','WITHOUT REPLACEMENT')])
   if replacement=='1':
    chance=STCORE.rdiv(STCORE.rsum((weights[i]for i in chosen)),STCORE.rsum(weights))
    STCORE.call('STBEXTRA','wording_session',word,n,chance)
   elif replacement=='2':
    STCORE.call('STSAMP1','sample_tasks',52,len(chosen),n,word)
   word=None
   continue
  word=None
  chosen=STCORE.call('STEVPAR','experiment_indices',outcomes,kind,query)
  total=STCORE.rsum(weights)
  good=STCORE.rsum([weights[i]for i in chosen])
  parts=STCORE.call('STEVPAR','component_weights',outcomes,weights,kind,query)
  work=STCORE.call('STEVWORK','events',outcomes,weights,kind,query,chosen,parts)
  parts=None
  STCORE.results('CARD PROBABILITY'if kind=='cards'else'EXPERIMENT PROBABILITY', [('P(EVENT)',STCORE.rdiv(good,total))],work)
def guided_event(kind,word=None):
 return STCORE.call('STEXPER','guided_event',kind,word)
def experiment_indices(outcomes,kind,query):
 return STCORE.call('STEVPAR','experiment_indices',outcomes,kind,query)
