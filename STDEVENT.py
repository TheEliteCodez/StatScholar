import STCORE
def read_pair_event():
 key=STCORE.menu('DICE > DESCRIBE EVENT', [('1','SUM'), ('2','FIRST DIE'), ('3','SECOND DIE'), ('4','DOUBLES / SAME'), ('5','BOTH EVEN'), ('6','BOTH ODD'), ('7','AT LEAST ONE FACE'), ('8','SUM IS ODD'), ('9','SUM IS EVEN'), ('10','AT LEAST ONE EVEN')])
 if key=='0':
  return None
 kind= {'1':'sum','2':'first','3':'second','4':'doubles','5':'even','6':'odd','7':'face','8':'sumodd','9':'sumeven','10':'anyeven'}[key]
 op='='
 value=0
 if key in ('1','2','3'):
  op=STCORE.choice_pages('DICE > WORDS', ((('EXACTLY','='), ('AT MOST','<='), ('AT LEAST','>='), ('LESS THAN','<'), ('MORE THAN','>'), ('BETWEEN','[]')),))
  if op is None:
   return None
  if op=='[]':
   event=STCORE.call('STBW2','read_event',op)
   return (kind,)+event if event else None
  value=STCORE.read_int('VALUE: ')
 elif key=='7':
  value=STCORE.read_size('FACE (1..6): ',6)
 return (kind,op,value)
