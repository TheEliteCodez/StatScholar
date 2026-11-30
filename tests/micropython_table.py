"""Real table worksheet menus/math/viewers; native MicroPython, plot/key stubs."""
import builtins
import gc
import sys
import STAT1
import STCORE as c

class Plot:
  def cls(self):pass
  def window(self,*args):pass
  def pen(self,*args):pass
  def color(self,*args):pass
  def line(self,*args):pass
  def text_at(self,*args):pass
class Keys:
  index=0
  def get_key(self,mode):
    value=(0,105,0)[self.index%3];self.index+=1
    return value

c.wait_key=lambda:'right'
viewer=c.view
answers=[];finals=[]
def view(title,rows):
  if title=='TABLE PROBABILITY ANSWER':answers.append(rows[0])
  if title=='CHI-SQUARE FINAL CONCLUSION':finals.append(rows[0])
  return viewer(title,rows)
c.view=view
heap=gc.mem_free()+gc.mem_alloc()
worksheet=['3','8','2','3','W','N','L','M','H','35','62','20','21','65','33',
 '1','1','5','2','5','1','4','5','1','4','5','2','0',
 '2','WALKING STATUS','BLOOD PRESSURE LEVEL','1','.05',
 '1','1','5','0','3','4','2','3','1','1','5','0','0','0','0']
for graphics in (False,True):
  c.ON_TI=graphics
  if graphics:
    sys.modules['ti_plotlib']=Plot();sys.modules['ti_system']=Keys();c.KEY_STYLE='scan'
  for repeat in range(2):
    pending=iter(worksheet);builtins.input=lambda prompt='':next(pending)
    STAT1.main()
    assert list(pending)==[]
    assert not c.topic_modules() and not c._call_depth
    gc.collect()
    assert gc.mem_free()+gc.mem_alloc()==heap
assert answers==['P(H)=0.225','P(H U W)=0.636','P(H|W)=0.171','P(H|N)=0.277','P(H)=0.225','P(H)=0.225']*4,answers
assert finals==['REJECT H0']*4
print('TABLE_NATIVE_PASS',len(answers),len(finals),heap)
