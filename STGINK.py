from STGCHAR import line,ink,_CHARS,_GLYPHS
def tag(plt,text,x,y,color,boxes):
 import STCORE as c
 return c.call('STGTAG','tag',plt,text,x,y,color,boxes)
