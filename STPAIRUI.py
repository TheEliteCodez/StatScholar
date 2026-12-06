import STCORE as c
def conclusion(setup,reject):
 parameter= {'mu':'THE POPULATION MEAN','p':'THE POPULATION PROPORTION','mu1-mu2':'THE DIFFERENCE IN POPULATION MEANS','p1-p2':'THE DIFFERENCE IN POPULATION PROPORTIONS','mu_d':'THE POPULATION MEAN PAIRED DIFFERENCE'}.get(setup['parameter'],'THE POPULATION PARAMETER')
 relation= {'<':'IS LESS THAN','>':'IS GREATER THAN','!=':'IS NOT EQUAL TO','=':'IS EQUAL TO','<=':'IS LESS THAN OR EQUAL TO','>=':'IS GREATER THAN OR EQUAL TO'}[setup['claim']]
 statement=parameter+ (' FOR '+setup['context']if setup['context']else'')+' '+relation+' %.8g.'%setup['null']
 action='WARRANT REJECTION OF'if setup['claim']in ('=','<=','>=')else'SUPPORT'
 lead='THERE IS '+ ('SUFFICIENT'if reject else'NOT SUFFICIENT')+' EVIDENCE TO '+action+' THE CLAIM THAT '
 return lead+statement
def step(index,setup,result,probability,critical,reject):
 null=setup['null']
 alt=setup['alternative']
 alpha=setup['alpha']
 parameter=setup['parameter']
 kind='z'if result['df']is None else't'
 if index==7:
  return c.call('STHYPVAL','step',index,setup,result,probability,critical,reject)
 if index==8:
  return ['REJECT H0'if reject else'FAIL TO REJECT H0','INITIAL CONCLUSION: SINCE THE p-VALUE, %.10g, IS %s THE SIGNIFICANCE LEVEL, %.8g, WE %s THE NULL HYPOTHESIS.'% (probability,'LESS THAN OR EQUAL TO'if reject else'GREATER THAN',alpha,'REJECT'if reject else'FAIL TO REJECT')]
 return ['REJECT H0'if reject else'FAIL TO REJECT H0','BECAUSE p=%.10g %s alpha=%.10g.'% (probability,'<='if reject else'>',alpha),'FINAL CONCLUSION ('+ ('TISE'if reject else'TINSE')+'):','AT THE %.8g%% SIGNIFICANCE LEVEL, '% (100*alpha)+conclusion(setup,reject)]
def review(test,data):
 return c.call('STPAIRIP','review',test,data)
def advance(test,data,state,value):
 stage=state[0]if isinstance(state,tuple)else state
 after=state[1]if isinstance(state,tuple)else'ci'
 if stage is None:
  return ('call', ('STPRSUM','show',data),'table')
 if stage=='table':
  return ('call', ('STPAIRUI','show',data),'hyp'if test else'ci')
 if stage=='hyp':
  return page(data,1,'ci')
 if stage=='hyp_rows':
  return ('view', ('PAIRED HT STEP '+str(state[1]),value), ('hyp_next',state[1],state[2]))
 if stage=='hyp_next':
  index,after=state[1:]
  if value in ('back','exit')or index==9:
   return ('view', ('PAIRED ERROR INTERPRETATION', ['TYPE I ERROR: REJECT H0 EVEN THOUGH IT IS TRUE.','TYPE II ERROR: FAIL TO REJECT H0 EVEN THOUGH H1 IS TRUE.','WHEN H0 IS TRUE, alpha=%.10g IS THE CHANCE OF REJECTING IT BY MISTAKE.'%data[10]['alpha']]),after)
  return page(data,index+1,after)
 if stage=='plot_result':
  if value!='back':
   return page(data,7,state[1])
  stage='menu'
 if stage=='ci':
  return ('call', ('STPAIRIP','show',data),'menu')
 if stage=='menu':
  return ('menu', ('PAIRED DATA > REVIEW', [('1','SUMMARY / REQUIREMENTS'), ('2','PAIR / DIFFERENCE WORK'), ('3','HYPOTHESIS TEST'if test else'DIFFERENCE BOXPLOT'), ('4','CONFIDENCE INTERVAL'), ('5','DIFFERENCE BOXPLOT'if test else'SUMMARY AGAIN')]),'review')
 if value=='0':
  return ('done', (),None)
 if value=='1'or (not test and value=='5'):
  return ('call', ('STPRSUM','show',data),'menu')
 if value=='2':
  return ('call', ('STPAIRUI','show',data),'menu')
 if value=='4':
  return ('call', ('STPAIRIP','show',data),'menu')
 if value=='3'and test:
  return page(data,1,'menu')
 return ('call', ('STGBOX','boxplot_data',c.exact_sorted(data[5]),'PAIRED DIFFERENCE BOXPLOT',True),'menu')
def page(data,index,after):
 p,critical,reject=data[16]
 if index==6 and c.ON_TI:
  return ('plot', (data[10],data[15],p,critical, ('alpha','p')), ('plot_result',after))
 module= ('STHYREQ','STHYREQ','STHYREQ','STHYTS','STHYTS','STHYSH','STHYPVAL','STPAIRUI','STPAIRUI')[index-1]
 return ('call', (module,'step',index,data[10],data[15],p,critical,reject), ('hyp_rows',index,after))
def show(data):
 points,first,second,sign,label,differences,stats,n,mean,sd,setup,random,normal,confidence,interval,result,inference=data
 def row(i):
  x,y=points[i]
  d=c.number(differences[i])
  return'PAIR %d: %s=%.10g; %s=%.10g; d=%s=%.10g; d-dbar=%.10g; (d-dbar)^2=%.10g'% (i+1,first,x,second,y,'%.10g-%.10g'% (x,y)if sign==1 else'%.10g-%.10g'% (y,x),d,d-mean, (d-mean)**2)
 return c.view('PAIRED WORK TABLE',c.call('STAFMT','Lines',n,row))
