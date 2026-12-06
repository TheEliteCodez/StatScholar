import STCORE as c
def critical_session(kind,first=None,direct_df=False):
 result=c.call('STCRTIN','prepare',kind,first,direct_df)
 if result is not None:
  c.call('STCIEST','estimate_work',*result)
_read_number=c.read_number
def prepare(kind,first=None,direct_df=False):
 key=first or c.menu(kind.upper()+'* CRITICAL VALUE: GIVEN', [('1','TWO-SIDED CONFIDENCE LEVEL'), ('2','TWO-SIDED alpha'), ('3','AREA TO RIGHT OF CUTOFF'), ('4','AREA TO LEFT / PERCENTILE'), ('5','ONE-SIDED CONFIDENCE LEVEL'), ('6','AREA BETWEEN 0 AND CUTOFF')])
 if key=='0':
  return
 area=_read_number({'1':'CONFIDENCE LEVEL: ','2':'TOTAL alpha: ','3':'RIGHT-TAIL AREA: ','4':'LEFT-TAIL AREA: ','5':'ONE-SIDED CONFIDENCE: ','6':'AREA FROM 0 TO CUTOFF: '}[key])
 if not 0<area<1 or (key=='6'and area>=0.5):
  raise ValueError('USE 0<AREA<1; FROM ZERO USE AREA<0.5')
 side=None
 if key in ('5','6'):
  side=c.menu('WHICH CUTOFF?', [('1','LOWER CUTOFF / LEFT TAIL'), ('2','UPPER CUTOFF / RIGHT TAIL')])
  if side=='0':
   return
 left= (1+area)/2 if key=='1'else 1-area/2 if key=='2'else 1-area if key=='3'else area
 if key=='5':
  left=1-area if side=='1'else area
 if key=='6':
  left=0.5-area if side=='1'else 0.5+area
 details= ['INPUT AREA=%.6f'%area,'AREA TO LEFT=%.6f'%left]
 details+= [{'1':'LEFT=(1+C)/2','2':'LEFT=1-alpha/2','3':'LEFT=1-RIGHT AREA','4':'LEFT=GIVEN PERCENTILE','5':'LEFT=1-C (LOWER) OR C (UPPER)','6':'LEFT=0.5-AREA (LOWER) OR 0.5+AREA (UPPER)'}[key]]
 if kind=='t':
  source='1'if direct_df else c.menu('t DEGREES OF FREEDOM', [('1','ENTER df DIRECTLY'), ('2','ONE-SAMPLE / PAIRED: ENTER n')])
  if source=='0':
   return
  degrees=_read_number('df: ')if source=='1'else c.read_int('SAMPLE SIZE / NUMBER OF PAIRS n: ')-1
  value=c.call('STTCRIT','t_quantile',left,degrees)
  details+= ['df=%.4f'%degrees,'invT(%.6f,%.4f)'% (left,degrees)]
  if source=='2':
   details+= ['df=n-1=%.0f-1=%.4f'% (degrees+1,degrees)]
 else:
  degrees=1
  value=c.call('STZINV','standard_normal_quantile',left)
  details+= ['invNorm(%.6f,0,1)'%left]
 if key in ('1','2'):
  details+= ['CRITICAL VALUES=+/-%.6f'%value,'EACH TAIL=%.6f'% (1-left)]
  bounds= (-value,value)
  shading='3'if key=='1'else'outside'
 else:
  details+= ['SIGNED CRITICAL CUTOFF=%.6f'%value]
  bounds= (value,)
  shading='2'if key=='3'or (key=='5'and side=='2')else'1'
  if key=='6':
   bounds= (min(0,value),max(0,value))
   shading='3'
 if key=='5':
  details+= ['ONE-SIDED alpha=%.6f'% (1-area)]
 details=details+c.call('STGINTR','curve','t'if kind=='t'else'NORMAL',0,degrees,shading,bounds,kind)
 c.view(kind.upper()+'* CRITICAL VALUE',c.summary(['CV='+ ('+/-'if key in ('1','2')else'')+'%.6g'%value,'LEFT AREA=%.6g'%left]+ (['df=%.6g'%degrees]if kind=='t'else []))+details)
 return (value,key,side)
