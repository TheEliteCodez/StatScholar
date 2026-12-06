import math
_DIGITS=b">QIE>\x00B\x7f@\x00BaQIF!AEK1\x18\x14\x12\x7f\x10'EEE9<JII0\x01q\t\x05\x036III6\x06II)\x1e\x00``\x00\x00\x08\x08\x08\x08\x08\x08\x08>\x08\x088TTT\x18"
def axis_number(plt,value,x,y,right=False):
 text='%.4g'% (0 if value==0 else value)
 width=6*len(text)-1
 x=max(1,min(318-width,x-width if right else x-width/2))
 for char in text:
  start=5*'0123456789.-+e'.index(char)
  for col in range(5):
   bits=_DIGITS[start+col]
   for row in range(7):
    if bits&1<<row:
     plt.line(x+col,y+3-row,x+col+0.5,y+3-row)
  x+=6
def axis_range(low,high):
 pad= (high-low)*0.06 or max(1,abs(low)*0.06)
 low-=pad
 high+=pad
 unit=10**math.floor(math.log((high-low)/4)/math.log(10))
 scale= (high-low)/ (4*unit)
 step=unit* (1 if scale<=1 else 2 if scale<=2 else 5 if scale<=5 else 10)
 return (math.floor(low/step)*step,math.ceil(high/step)*step,step)

def paint_position(mean,sd,x):
 try:
  import ti_plotlib as plt
 except ImportError:
  return False
 span=max(4*sd,1.15*abs(x-mean)) or 1
 mark=160+126*(x-mean)/span
 plt.cls()
 plt.window(0,319,0,209)
 plt.pen('thin','solid')
 plt.color(0,0,0)
 plt.text_at(1,'OBSERVATION POSITION','center')
 plt.text_at(3,'x CENTER (MEAN): %.6g'%mean,'center')
 plt.line(34,112,286,112)
 plt.line(160,107,160,117)
 if sd:
  plt.line(34,45,286,45)
  plt.line(160,40,160,50)
  plt.text_at(8,'z CENTER: 0','center')
 plt.color(210,45,45)
 plt.line(mark,104,mark,120)
 plt.text_at(4,'OBSERVED x: %.6g'%x,'center')
 if sd:
  plt.line(mark,37,mark,53)
  plt.text_at(9,'OBSERVED z: %.6g'%((x-mean)/sd),'center')
 else:
  plt.text_at(9,'SD=0: z IS UNDEFINED','center')
 plt.color(0,0,0)
 plt.text_at(12,'LEFT = BACK  RIGHT = NEXT','center')
 return ('STGKEY','wait',(plt,))
