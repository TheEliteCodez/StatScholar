def show(estimate,low,high,level=None,label='ESTIMATE',bound=None):
 from STGPEN import frame,line,ink,scale,dot,wait,BLACK,BLUE,RED,GREEN
 estimate=float(estimate)
 low=float(low)
 high=float(high)
 difference='1'in label and'-'in label or'DIFFERENCE'in label or label=='d-bar'
 a=min(low,estimate,0 if difference else low)
 b=max(high,estimate,0 if difference else high)
 pad= (b-a)*0.15 or 1
 a-=pad
 b+=pad
 plt=frame('CONFIDENCE INTERVAL'if not bound else'ONE-SIDED CONFIDENCE',label,'CONFIDENCE=%.5g%%'% (100*level)if level is not None else'E=%.6g'%max(estimate-low,high-estimate))
 if plt is None:
  return False
 at=lambda x:scale(x,a,b)
 line(plt,26,125,306,125)
 plt.color(*BLUE)
 left=26 if bound=='upper'else at(low)
 right=306 if bound=='lower'else at(high)
 line(plt,left,100,right,100)
 if bound:
  edge=left if bound=='upper'else right
  line(plt,edge,100,edge+ (6 if bound=='upper'else-6),94)
  line(plt,edge,100,edge+ (6 if bound=='upper'else-6),106)
 for i,x in enumerate((low,high)if not bound else (high,)if bound=='upper'else (low,)):
  line(plt,at(x),90,at(x),110)
  ink(plt,'%.6g'%x,at(x)-18,132+i*10,BLUE)
 dot(plt,at(estimate),100,GREEN)
 ink(plt,'PE=%.6g'%estimate,at(estimate)-24,65,GREEN)
 if a<=0<=b:
  ink(plt,'0',at(0)-3,157,BLACK)
 plt.color(*RED)
 plt.text_at(2,'E=%.6g'%max(abs(estimate-low),abs(high-estimate)),'center')
 return wait(plt)
import STCORE as c
def prepare(data):
 points,first,second,sign,label,differences,stats,n,mean,sd,setup,random,normal,confidence,interval,result,inference=data
 estimate,se,critical,bounds=interval
 margin=critical*se
 return ['WE ARE %.8g%% CONFIDENT THE POPULATION MEAN %s IS BETWEEN %.10g AND %.10g.'% (100*confidence,label,bounds[0],bounds[1]),'ZERO IS '+ ('INSIDE'if bounds[0]<=0<=bounds[1]else'OUTSIDE')+' THIS INTERVAL.']+c.call('STGINTR','confidence',mean,bounds[0],bounds[1],confidence,critical,'t','d-bar')
def confidence(estimate,low,high,level,critical,kind,label='ESTIMATE'):
 lines= ['LEFT END=%.4f'%low,'CENTER ESTIMATE=%.4f'%estimate,'RIGHT END=%.4f'%high,'CRITICAL-VALUE CURVE: '+kind,'CURVE CENTER=0; CV=+/-%.4f'%critical,'MIDDLE AREA=%.4f'%level,'EACH OUTSIDE TAIL=%.4f'% ((1-level)/2)]
 return c.call('STGLINES','attach',lines,'STGINTR','show',(estimate,low,high,level,label))
def curve(kind,center,spread,event=None,bounds=(),label=None):
 lines= []
 if kind=='UNIFORM':
  lines+= ['RECTANGLE FROM %.4f TO %.4f'% (center,spread),'HEIGHT=%.4f'% (1/ (spread-center))]
 elif kind=='t':
  lines+= ['df=%.4f; HEAVIER TAILS THAN z.'%spread]
 else:
  lines+= ['CENTER=%.4f; SD=%.4f'% (center,spread)]
  lines+= ['z=%+d: x=%.4f'% (i,center+i*spread)for i in range(-3,4)]
 lines+= ['MARK CUTOFF: '+str(x)for x in bounds]
 return c.call('STGLINES','attach',lines,'STGCPLOT','show',(kind,center,spread,event,bounds,label))
