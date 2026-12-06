from STGINK import ink,line,tag
def wait(plt):
 import STCORE as c
 return c.call('STGKEY','wait',plt)
BLACK= (0,0,0)
RED= (210,45,45)
GREEN= (0,135,55)
BLUE= (0,100,210)
def position(score,extent):
 return 8+303* (score+extent)/ (2*extent)
def number(x):
 return x[0]/x[1]if isinstance(x,tuple)else x
def frame(title,xlabel='',ylabel=''):
 try:
  import ti_plotlib as plt
 except ImportError:
  return None
 plt.cls()
 plt.window(0,319,0,209)
 plt.pen('thin','solid')
 plt.color(*BLACK)
 plt.text_at(1,title[:40],'center')
 plt.text_at(2,xlabel[:40],'center')
 plt.text_at(11,ylabel[:40],'center')
 plt.text_at(12,'LEFT = BACK  RIGHT = NEXT','center')
 return plt
def scale(value,low,high,a=26,b=306):
 return (a+b)/2 if high==low else a+ (b-a)* (value-low)/ (high-low)
def dot(plt,x,y,color=BLUE):
 plt.color(*color)
 plt.pen('medium','solid')
 line(plt,x-1,y,x+1,y)
 line(plt,x,y-1,x,y+1)
 plt.pen('thin','solid')
