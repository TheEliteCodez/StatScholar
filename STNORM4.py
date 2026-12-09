import STCORE as c
def axis_lines(mean,sd,start,observations=()):
 def labels(values):
  line=''
  for value in values:
   gap=10-len(value)
   line+=' '* (gap//2)+value+' '* (gap-gap//2)
  return line.rstrip()
 ticks=range(start,start+3)
 values= [c.fixed(c.call('STNOBS','x_value',(z,1),mean,sd),4).rstrip('0').rstrip('.')for z in ticks]
 keys= []
 for i,value in enumerate(values):
  if len(value)>9:
   name=chr(65+i)
   keys.append(name+'='+value)
   values[i]=name
 marks= [' ']*30
 for x in observations:
  z=c.call('STNOBS','z_value',x,mean,sd)
  offset=c.rdiv(c.call('STNOBS','sub',z,(start,1)),(2,1))
  if c.compare_exact(offset,0)>=0 and c.compare_exact(offset,1)<=0:
   marks[4+int(round(20*offset[0]/offset[1]))]='*'
 axis='    |---------|---------|'
 lines= ['z: '+str(start)+' TO '+str(start+2),labels([str(z)for z in ticks]),axis,axis,labels(values),'x: SAME TICKS AS z']
 if observations:
  lines.insert(0,''.join(marks).rstrip()or'NO OBSERVATION IN THIS PANEL')
 return lines+keys
def show_axes(title,mean,sd,observations=()):
 import STNOBS,STEFMT
 if not sd[0]:
  c.view(title,['SD=0: z AXIS UNDEFINED','ALL MODEL VALUES EQUAL MEAN'])
  return
 lines= []
 starts=[-3,-1,1]
 if observations:
  import math
  for x in observations:
   z=c.number(c.call('STNOBS','z_value',x,mean,sd))
   if z < -3 or z > 3:
    start=int(math.floor(z))-1
    if start not in starts:
     starts.append(start)
 for start in sorted(starts):
  panel=axis_lines(mean,sd,start,observations)
  lines+=panel+ ['']* (-len(panel)%c.VIEW_LINES)
 c.view(title,lines)
def relative_session():
 inputs= []
 for name in ('A','B'):
  c.heading('RELATIVE POSITION '+name)
  inputs.append((c.read_exact('x: '),c.read_exact('MEAN: '),c.read_exact('SD: ')))
 while True:
  vals= [c.call('STNOBS','z_value',*entry)for entry in inputs]
  if any((isinstance(z,str)for z in vals)):
   higher='UNDEFINED: SD=0'
  else:
   cmp=c.compare_exact(vals[0],vals[1])
   higher='A'if cmp>0 else'B'if cmp<0 else'TIE'
  c.results('GRAPH > RELATIVE POSITION',[('z A',vals[0]),('z B',vals[1]),('HIGHER RELATIVE',higher)],[])
  while True:
   key=c.menu('RELATIVE > NEXT',[('1','LABEL BOTH x / Z AXES'),('2','CHANGE A'),('3','CHANGE B')])
   if key=='0':
    return
   if key in ('2','3'):
    inputs[int(key)-2]= (c.read_exact('x: '),c.read_exact('MEAN: '),c.read_exact('SD: '))
    break
   for name,(x,mean,sd)in zip(('A','B'),inputs):
    c.call('STNORM4','show_axes','AXES '+name+' (* = OBSERVATION)',mean,sd,(x,))
    c.results('AXES '+name,[('z='+str(z)+' x',c.call('STNOBS','x_value',(z,1),mean,sd))for z in range(-3,4)]+ [('OBSERVATION x',x),('OBSERVATION z',c.call('STNOBS','z_value',x,mean,sd))],[])
def usual_data(values,stats,title,inclusive,population=False):
 # Share helpers across observations; STCORE.call releases them on return.
 import STNOBS,STEFMT
 variance=stats['POPULATION VARIANCE'if population else'SAMPLE VARIANCE s^2']
 if variance=='DNE':
  c.view(title,['NEED TWO VALUES FOR SAMPLE SD'])
  return
 sd=c.as_ratio(str(stats['POPULATION SD'if population else'SAMPLE SD Sx']))
 answers= [('MIN USUAL',c.call('STNOBS','x_value',(-2,1),stats['MEAN'],sd)),('MAX USUAL',c.call('STNOBS','x_value',(2,1),stats['MEAN'],sd))]
 for x in values:
  result=c.call('STNOBS','usual_classification',x,stats['MEAN'],variance,inclusive)
  if result!='NOT UNUSUAL':
   answers.append((c.exact_text(x),result))
 if len(answers)==2:
  answers.append(('UNUSUAL OBSERVATIONS','NONE'))
 work=c.call('STNOBS','usual_work',stats['MEAN'],sd,answers[0][1],answers[1][1])
 c.results(title,answers,work+['POPULATION MEAN +/- 2 SD'if population else'SAMPLE MEAN +/- 2s','BOUNDARIES ARE UNUSUAL'if inclusive else'BOUNDARIES ARE USUAL','CLASSIFICATION USES UNROUNDED VARIANCE'])
