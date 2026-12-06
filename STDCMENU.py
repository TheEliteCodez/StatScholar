import STCORE
def dice_session(word=None):
 n=STCORE.read_int('HOW MANY FAIR 6-SIDED DICE: ')
 pending= {'and':'2','or':'3'}.get(word)if n==2 else None
 if word and word not in ('and','or'):
  STCORE.call('STMDICE2','word_event',n,word)
 if n!=2:
  STCORE.call('STMDICE2','solver_multi_dice',n)
  return
 while True:
  key=pending or STCORE.menu('TWO DICE > QUESTION',[('1','ONE EVENT / SUM / FIRST'),('2','A AND B / BOTH'),('3','A OR B'),('4','SAMPLE SPACE'),('5','FACE COUNTS / MORE EVENTS'),('6','CHANGE DICE COUNT'),('7','SUM DISTRIBUTION / TABLE / STATS'),('8','FACE COUNT TABLE / STATS')])
  pending=None
  if key=='0':
   return
  if key in ('7','8'):
   STCORE.call('STDICE2','dice_distribution',n,key=='8')
   continue
  if key=='6':
   n=STCORE.read_int('NUMBER OF DICE: ')
   if n!=2:
    STCORE.call('STMDICE2','solver_multi_dice',n)
   n=2
   continue
  if key=='4':
   STCORE.call('STGDIAG','dice')
   continue
  if key=='5':
   STCORE.call('STMDICE2','solver_multi_dice',n)
   continue
  first=STCORE.call('STDEVENT','read_pair_event')
  if first is None:
   continue
  second=STCORE.call('STDEVENT','read_pair_event')if key in ('2','3')else None
  if key in ('2','3')and second is None:
   continue
  join='OR'if key=='3'else'AND'
  p=STCORE.call('STPAIRDC','pair_probability',first,second,join)
  steps=STCORE.call('STDPAIRW','dice_pair',first,second,join)
  STCORE.results('DICE > '+join if second else'DICE > EVENT',[('P',p),('FRACTION',STCORE.answer_text(p,'F')),('SUCCESSFUL',STCORE.number(STCORE.rmul(p,(36,1)))),('TOTAL',36)],steps,graph=('STGDIAG','dice',(first,second,join)))
  show=STCORE.menu('DICE > NEXT',[('1','ANOTHER EVENT'),('2','LIST MATCHING OUTCOMES')])
  if show=='0':
   return
  if show=='2':
   lines= ['('+str(a)+','+str(b)+')'for a,b in STCORE.call('STPAIRDC','pair_outcomes',first,second,join)]
   STCORE.call('STPCT','text_pages','SUCCESSFUL ORDERED PAIRS',', '.join(lines)or'NONE')
