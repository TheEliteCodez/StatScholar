from STGLYPH import _CHARS,_GLYPHS
def line(plt,x1,y1,x2,y2):
 plt.line(x1,209-y1,x2,209-y2)
def ink(plt,text,x,y,color):
 x=max(1,min(318- (6*len(text)-1),x))
 plt.pen('medium','solid')
 plt.color(255,255,255)
 for row in range(-1,8):
  line(plt,x-1,y+row,x+6*len(text),y+row)
 plt.pen('thin','solid')
 plt.color(*color)
 for char in text:
  index=_CHARS.find(char)
  if index<0:
   index=_CHARS.find(char.lower())
  glyph=_GLYPHS[5*index:5*index+5]if index>=0 else b'\x00'*5
  for col,bits in enumerate(glyph):
   row=0
   while row<7:
    if bits&1<<row:
     start=row
     while row<6 and bits&1<<(row+1):
      row+=1
     line(plt,x+col,y+start,x+col+0.3,y+row)
    row+=1
  x+=6
