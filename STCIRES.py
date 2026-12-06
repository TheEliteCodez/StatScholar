import STCORE as c

def _show_result(title,estimate,se,critical,interval,confidence,df=None,warning=None,estimate_label='ESTIMATE',parameter='POPULATION VALUE',critical_label='CRITICAL VALUE',input_summary=(),work=(),summary_inputs=()):
 lines=c.summary(['CI=(%.6g, %.6g)'%interval,'C=%.5g%%'% (100*confidence),'alpha=%.5g'% (1-confidence),estimate_label+'=%.6g'%estimate,'SE=%.6g'%se,'E=%.6g'% (critical*se),critical_label+'=%.6g'%critical]+ (['df=%.6g'%df]if df is not None else [])+list(summary_inputs))
 lines+=list(input_summary)
 lines.extend(['CONFIDENCE='+'%.1f'% (100*confidence)+'%','ALPHA='+'%.4f'% (1-confidence),estimate_label+'='+'%.4f'%estimate,'STANDARD ERROR='+'%.4f'%se,critical_label+'='+'%.4f'%critical,'MARGIN OF ERROR='+'%.4f'% (critical*se)])
 if df is not None:
  lines.append('DF='+'%.2f'%df)
 lines.extend(work)
 lines.extend(['E='+critical_label+'*SE=%.10g*%.10g=%.10g'% (critical,se,critical*se)])
 lines.extend(['LOWER=estimate-E=%.10g-%.10g=%.10g'% (estimate,critical*se,interval[0]),'UPPER=estimate+E=%.10g+%.10g=%.10g'% (estimate,critical*se,interval[1])])
 lines.extend(['INTERVAL=('+'%.4f'%interval[0]+', '+'%.4f'%interval[1]+')','INTERPRETATION: '+parameter+' IS ESTIMATED WITH THIS INTERVAL.'])
 if warning:
  lines.append(warning)
 lines=lines+c.call('STGINTR','confidence',estimate,interval[0],interval[1],confidence,critical,'t'if df is not None else'z')
 c.view(title,lines)
def _show_zstar(title,confidence,critical,values):
 lines= ['CONFIDENCE='+'%.2f'% (100*confidence)+'%','z*='+'%.4f'%critical]
 lines.extend(values)
 lines=lines+c.call('STGINTR','curve','NORMAL',0,1,'3', (-critical,critical),'z')
 c.view(title,lines)
def render(args,kwargs):
 return _show_result(*args,**kwargs)

def show_interval(title,lines,graph):
 return c.view(title,c.graph_lines(lines,graph))
