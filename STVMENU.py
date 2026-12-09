import STCORE
def menu(title,items,shortcuts=(),other_shortcuts=(),page_size=5):
 copied=not (hasattr(items,'__len__')and hasattr(items,'__getitem__'))
 if copied:
  items=list(items)
 for shortcut in shortcuts if len(shortcuts)<=3 else ():
  if shortcut in ('C','S')and (not any((k==shortcut for k,label in items))):
   if not copied:
    items=list(items)
    copied=True
   items.append((shortcut,'CHANGE DATA'if shortcut=='C'else'SELECT MANY'))
 # Pack each page independently so one long label does not shrink every page.
 pages=[]
 start=rows=0
 for i,(key,label)in enumerate(items):
  width=sum(1 for line in STCORE.wrapped_lines([key+' '+label]))
  if i>start and(i-start>=page_size or rows+width>6):
   pages.append((start,i))
   start,rows=i,0
  rows+=width
 pages.append((start,len(items)))
 number=1
 for key,label in items:
  if key.isdigit():
   number=max(number,int(key)+1)
 page=min(STCORE._menu_pages.get(title,0),len(pages)-1)
 while True:
  STCORE.call('STVMENU','show',title,items,page,page_size,number,pages)
  key=STCORE.read_choice()
  if key=='0':
   STCORE._menu_pages.pop(title,None)
   return key
  if key in ('N','P')and any((key==item[0]for item in items)):
   return key
  if key=='N'and len(pages)>1:
   page=(page+1)%len(pages)
  elif key=='P':
   if page==0:
    STCORE._menu_pages.pop(title,None)
    return'0'
   page-=1
  else:
   alias=number
   for i, (item,label)in enumerate(items):
    shown=item
    if not item.isdigit()and item not in ('N','P'):
     shown=str(alias)
     alias+=1
    if key in (item,shown):
     if len(STCORE._menu_pages)>32:
      STCORE._menu_pages.clear()
     STCORE._menu_pages[title]=next(j for j,(lo,hi)in enumerate(pages)if lo<=i<hi)
     return item
   if key in shortcuts or key in other_shortcuts:
    return key
def show(title,items,page,page_size,number,pages=None):
 pages=pages or[(i,min(len(items),i+page_size))for i in range(0,len(items),page_size)]or[(0,0)]
 first,last=pages[page]
 STCORE.heading(title)
 if len(pages)>1:
  print('MENU %d OF %d'%(page+1,len(pages)))
 alias=number
 for i, (key,label)in enumerate(items):
  shown=key
  if not key.isdigit()and key not in ('N','P'):
   shown=str(alias)
   alias+=1
  if first<=i<last:
   if key in ('N','P'):
    shown= ('RIGHT'if key=='N'else'LEFT')if STCORE.HAS_KEYS else'ENTER'if key=='N'else'-'
   for line in STCORE.wrapped_lines([shown+' '+label]):
    print(line)
 print(('0 EXIT'if title in ('STAT1','STAT1 QUICK SOLVE')else'LEFT / 0 BACK'if STCORE.HAS_KEYS and page==0 else'0 BACK')+ (((' RIGHT NEXT'if page==0 else' RIGHT NEXT LEFT PREV')if STCORE.HAS_KEYS else' ENTER NEXT - PREV')if len(pages)>1 else''))
