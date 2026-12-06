import STCORE as c
def empirical_percent(k,region='within'):
 within= ((68,1),(95,1),(997,10))[k-1]
 outside=c.call('STNOBS','sub',(100,1),within)
 return within if region=='within'else outside if region=='outside'else c.rdiv(outside,(2,1))
def empirical_session(mean=None,sd=None):
 while True:
  key=c.menu('GRAPH > EMPIRICAL RULE',[(str(i),label)for i,label in enumerate(('WITHIN 1 SD','WITHIN 2 SD','WITHIN 3 SD','OUTSIDE 1 SD','OUTSIDE 2 SD','OUTSIDE 3 SD','ONE TAIL','ENTER / CHANGE MEAN AND SD','BETWEEN SD MARKS'),1)])
  if key=='0':
   return (mean,sd)
  if key=='8':
   mean=c.read_exact('MEAN: ')
   sd=c.read_exact('SD: ')
   continue
  if key=='9':
   low=c.read_int('LOWER z (-3..3): ')
   high=c.read_int('UPPER z (-3..3): ')
   marks= {-3:0.15,-2:2.5,-1:16,0:50,1:84,2:97.5,3:99.85}
   if low not in marks or high not in marks or low>high:
    raise ValueError('USE ORDERED INTEGER z -3..3')
   answers= [('APPROX PERCENT',c.as_ratio(str(marks[high]-marks[low])))]
   if mean is not None:
    answers+= [('LOW x',c.call('STNOBS','x_value',(low,1),mean,sd)),('HIGH x',c.call('STNOBS','x_value',(high,1),mean,sd))]
   c.results('EMPIRICAL > BETWEEN',answers,['APPROX NORMAL ONLY','OPTION 8 ENTERS MEAN / SD'],drawing=c.call('STGINTR','curve','NORMAL',0,1,'3',(low,high),'z')+ ['AXIS ABOVE IS z, IN SD UNITS.'])
   continue
  k= (int(key)-1)%3+1
  region='within'if int(key)<=3 else'outside'
  if key=='7':
   k=c.read_size('HOW MANY SD (1..3): ',3)
   side=c.menu('GRAPH > TAIL',[('1','BELOW -k SD'),('2','ABOVE +k SD')])
   if side=='0':
    continue
   region='tail'
  label= ('BELOW -'if side=='1'else'ABOVE +')+str(k)+' SD'if region=='tail'else region.upper()+' '+str(k)+' SD'
  answers= [('APPROX PERCENT',empirical_percent(k,region)),('REGION',label)]
  if mean is not None:
   if region=='tail':
    answers.append(('BELOW x'if side=='1'else'ABOVE x',c.call('STNOBS','x_value',(-k if side=='1'else k,1),mean,sd)))
   else:
    answers+= [('LOW x',c.call('STNOBS','x_value',(-k,1),mean,sd)),('HIGH x',c.call('STNOBS','x_value',(k,1),mean,sd))]
  drawing=c.call('STGINTR','curve','NORMAL',0,1,side if region=='tail'else'3'if region=='within'else'outside',(-k if side=='1'else k,)if region=='tail'else (-k,k),'z')
  c.results('GRAPH > EMPIRICAL ANSWER',answers,['PERCENT UNITS, NOT PROBABILITY','APPROX NORMAL / BELL-SHAPED ONLY','OPTION 8 ENTERS MEAN / SD','68 / 95 / 99.7 WITHIN','OUTSIDE=100-WITHIN','ONE TAIL=OUTSIDE/2'],drawing=drawing+ ['AXIS ABOVE IS z, IN SD UNITS.'])
def normal_session(mean=None,sd=None,first=None,variance=None,single=False):
 inclusive=False
 while True:
  key=first or c.menu('GRAPH > NORMAL / Z',[('1','FIND Z FROM x'),('2','FIND x FROM Z'),('3','LABEL x AND Z AXES'),('4','EMPIRICAL RULE'),('5','USUAL RANGE +/- 2 SD'),('6','CHANGE MEAN / SD'),('7','BOUNDARY RULE < OR <='),('8','SEVERAL x: Z / USUAL / AXES')])
  first=None
  if key=='0':
   return
  if key=='7':
   rule=c.call('STNOBS','boundary_rule')
   if rule is not None:
    inclusive=rule
   continue
  if key=='4':
   c.call('STNORM3','empirical_session',mean,sd)
   continue
  if single and key=='5':
   inclusive=c.call('STNOBS','boundary_rule')
   if inclusive is None:
    return
  if mean is None or key=='6':
   mean=c.read_exact('MEAN: ')
   sd=c.read_exact('SD: ')
   variance=None
   if key=='6':
    continue
  if key=='8':
   c.call('STNDIST','z_list',mean,sd,variance if variance is not None else c.rmul(sd,sd),inclusive)
   if single:
    return
   continue
  if key=='1':
   x=c.read_exact('x: ')
   c.call('STNOBS','observation_report',x,mean,sd,variance,inclusive)
  elif key=='2':
   z=c.read_exact('z: ')
   x=c.call('STNOBS','x_value',z,mean,sd)
   c.results('GRAPH > FIND x',[('x',x)],['x=MEAN+z*SD',c.exact_text(mean)+'+'+c.exact_text(z)+'*'+c.exact_text(sd)],drawing=c.call('STNOBS','position_lines',mean,sd,x))
  elif key=='3':
   c.call('STNORM4','show_axes','ALIGNED x / z AXES',mean,sd)
   c.results('GRAPH > AXES',[('z='+str(z)+' x',c.call('STNOBS','x_value',(z,1),mean,sd))for z in range(-3,4)],['x=MEAN+z*SD; EVEN TICK SPACING'])
   while True:
    raw=input('OBSERVATION x (ENTER=DONE): ').strip()
    if not raw:
     break
    x=c.as_ratio(raw)
    z=c.call('STNOBS','z_value',x,mean,sd)
    if isinstance(z,str):
     c.view('Z-SCORE',[z])
     continue
    c.call('STNORM4','show_axes','AXES (* = OBSERVATION)',mean,sd,(x,))
    import math
    v=c.number(z)
    place='AT z='+c.exact_text(z)if v==int(v)else'BETWEEN z='+str(math.floor(v))+' AND '+str(math.ceil(v))
    c.results('GRAPH > PLACE OBSERVATION',[('z',z),('PLACE',place)],['LEFT OF MEAN IF z<0','RIGHT OF MEAN IF z>0'])
  elif key=='5':
   c.call('STNOBS','usual_range',mean,sd,inclusive,variance,single)
  if single:
   return
