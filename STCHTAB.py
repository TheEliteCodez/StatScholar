import STCORE as c

def prepare(rows):
  rowname=input('ROW VARIABLE (e.g. WALKING STATUS): ').strip() or 'ROW VARIABLE'
  colname=input('COLUMN VARIABLE (e.g. BLOOD PRESSURE): ').strip() or 'COLUMN VARIABLE'
  label=rowname+' AND '+colname
  random=c.call('STHYIO','check','RANDOM INDEPENDENT OBSERVATIONS?')
  if random is None:return
  alpha=c.read_number('SIGNIFICANCE alpha: ')
  if not 0<alpha<1:raise ValueError('USE 0<alpha<1')
  expected,ts,df,rt,ct=c.call('STCHIM','independence',rows)
  p=c.call('STCHIM','survival',ts,df)
  cv=c.call('STCHIM','critical',alpha,df)
  return (True,label,random,alpha,len(rows[0]),[o for row in rows for o in row],expected,ts,df,p,cv,0,rt,ct)
