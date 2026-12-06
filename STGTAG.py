import STGINK as font
def tag(plt,text,x,y,color,boxes):
 width=6*len(text)-1
 left=max(1,min(318-width,x+6 if x>=159.5 else x-width-6))
 if y<55:
  left=1 if x<159.5 else 318-width
 wanted=max(36,min(82,y-15))
 for top in (wanted,36,46,56,66,76,86):
  if all((left+width+2<a or left>b+2 or top+9<c or (top>d+2)for a,b,c,d in boxes)):
   break
 boxes.append((left,left+width,top,top+7))
 plt.color(*color)
 font.line(plt,left+width/2,top+8,x,y)
 font.ink(plt,text,left,top,color)
