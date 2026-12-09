import STCORE as c

def show(data):
 table,label,random,alpha,nc,observed,expected,ts,df,p,cv,fitted,rt,ct=data[:14]
 graph=('STGCHI','chi',(ts,df,alpha,p,cv))
 if c.view('CHI '+('INDEPENDENCE'if table else'GOF')+' ANSWER',c.graph_lines(c.call('STCHRES','summary',ts,df,alpha,p,cv,['n=%d; MIN E=%.6g'%(sum(observed),min(expected)),'EXPECTED >=5: '+('PASS'if min(expected)>=5 else'NOT MET')]),graph))in('back','exit'):
  return
 while True:
  key=c.menu('CHI-SQUARE: REVIEW',[('1','HYPOTHESES'),('2','EXPECTED COUNTS / MATRIX'),('3','TEST STATISTIC'),('4','CRITICAL VALUE / GRAPH'),('5','p-VALUE / GRAPH'),('6','DECISION / CONCLUSION'),('7','SHOW WORK')])
  if key=='0':
   return
  if key in('4','5'):
   c.show_graph(('STGCHI','show',(ts,df,alpha,p,cv,'1'if key=='4'else'2')))
   continue
  rows=c.call('STCHRES','hypotheses',data)if key=='1'else c.call('STCHRES','expected_rows',data)if key=='2'else c.call('STCHRES','statistic_rows',data)if key=='3'else c.call('STCHEND','conclusion',data)if key=='6'else c.call('STCHRES','work',data,False)
  c.view('CHI-SQUARE: '+{'1':'HYPOTHESES','2':'EXPECTED COUNTS','3':'TEST STATISTIC','6':'CONCLUSION','7':'SHOW WORK'}[key],c.graph_lines(rows,graph))
  rows=None
