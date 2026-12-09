import STCORE as c
from STGLINES import Chain
def paged_results(title,count,row_at,steps=None,drawing=(),graph=None):
 if count<=c.VIEW_LINES:
  c.results(title, [row_at(i)for i in range(count)],steps,drawing=drawing,graph=graph)
  return
 # Row callbacks share this formatter; STCORE.call releases it with the table.
 import STEFMT
 lazy=isinstance(steps,tuple)and len(steps)==4 and (steps[0]=='LAZY')
 start=0
 style,places= ('D',4)
 while True:
  end=min(count,start+c.VIEW_LINES)
  lines=c.call('STAFMT','answer_rows',[row_at(i)for i in range(start,end)],style,places)
  content=Chain(['ROWS '+str(start+1)+'..'+str(end)+'/'+str(count)]+lines, (('WORK: CHOOSE SHOW WORK',)if lazy else ('SHOW WORK',))if steps and end==count else (),steps if steps and end==count and (not lazy)else (),drawing if end==count else ())
  content.work=steps
  navigation=c.view(title,c.graph_lines(content,graph))if graph else c.view(title,content)
  content=None
  lines=None
  if navigation=='exit':
   return
  if navigation=='back':
   if start==0:
    return
   start=max(0,start-c.VIEW_LINES)
   continue
  key=c.menu('TABLE PAGE / FORMAT', [('N','NEXT ROWS'), ('P','PREVIOUS ROWS'if start else'BACK'), ('2','DECIMAL PLACES'), ('3','REDUCED FRACTIONS'), ('4','PERCENT PLACES'), ('5','SHOW WORK')],page_size=6)
  if key=='5':
   c.view('SHOW WORK',c.call(steps[1],steps[2],*steps[3])if lazy else steps or ['NO ADDITIONAL WORK'])
   continue
  if key=='0':
   return
  if key=='N':
   if end<count:
    start=end
  elif key=='P':
   if start==0:
    return
   start=max(0,start-c.VIEW_LINES)
  elif key=='3':
   style='F'
  else:
   style='P'if key=='4'else'D'
   places=max(0,c.read_int('DECIMAL PLACES: '))
