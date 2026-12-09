import STCORE as c
from STGLINES import Chain
def _steps(value):
 return c.call(value[1],value[2],*value[3])if isinstance(value,tuple)and len(value)==4 and (value[0]=='LAZY')else value or ()
def results(title,answers,steps=None,default_places=4,drawing=(),graph=None):
 style,places=default_places if isinstance(default_places,tuple)else ('D',default_places)
 while True:
  lines=c.call('STAFMT','answer_rows',answers,style,places)
  lines=c.summary(lines)
  lazy=isinstance(steps,tuple)and len(steps)==4 and (steps[0]=='LAZY')
  content=Chain(lines, ('WORK: CHOOSE SHOW WORK',)if lazy else ('SHOW WORK',)if steps else (), ()if lazy else _steps(steps),drawing)
  content.work=steps
  action=c.view(title,c.graph_lines(content,graph))if graph else c.view(title,content)
  content=None
  lines=None
  if action in ('back','exit'):
   return
  key=c.menu('ANSWER OPTIONS', [('1','DONE / NEXT PART'), ('2','DECIMAL PLACES'), ('3','REDUCED FRACTIONS'), ('4','PERCENT PLACES'), ('5','SHOW WORK'), ('6','SIGNIFICANT DIGITS')])
  if key in ('0','1'):
   return
  if key=='5':
   c.view('SHOW WORK',_steps(steps)if steps else ['NO ADDITIONAL METHOD'])
   continue
  if key=='3':
   style='F'
  elif key=='6':
   style='S'
   places=c.read_size('SIGNIFICANT DIGITS: ',10,1)
  else:
   style='P'if key=='4'else'D'
   places=max(0,c.read_int('DECIMAL PLACES: '))
