import STCORE as c

def choose(name):
 return c.call({'prob':'STVENN','data':'STDATA','study':'STSTU1','graphs':'STGRAPH','outliers':'STDESC1','experiments':'STBEXTRA','money':'STDWK','count':'STCOUNT6'}[name],'choose')

def run(name):
 stack=[name]
 while stack:
  action=choose(stack[-1])
  if action is None:
   stack.pop()
  elif action[0]=='branch':
   stack.append(action[1])
  else:
   if action[0]=='once':
    stack.pop()
   module,function,args=action[1:]
   action=None
   result=c.call(module,function,*args)
   args=None
   while isinstance(result,tuple)and len(result)==3 and result[0]=='OPEN':
    route,resume=result[1:]
    result=None
    c.call(*route)
    route=None
    result=c.call('STSTUDY','definitions_menu',resume)
    resume=None
