import STCORE as c
def get(index=None):
 if isinstance(index,int):
  if index<0:
   index+=68
  if not 0<=index<68:
   raise IndexError('DEFINITION INDEX')
  group,position=divmod(index,23)
  return c.call(('STSTHELP','STDF0B','STDF0C')[group],'get')[position]
 data= []
 for mod in ('STSTHELP','STDF0B','STDF0C'):
  data.extend(c.call(mod,'get'))
 return data if index is None else data[index]
