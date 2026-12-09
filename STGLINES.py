class GraphLines:
 def __init__(self,lines,graph,parts=False):
  self.lines=lines
  self.graph=graph
  self.parts=parts
 def __len__(self):
  return sum((len(x)for x in self.lines))if self.parts else len(self.lines)
 @property
 def work(self):
  return getattr(self.lines,'work',None)
 def __getitem__(self,index):
  if isinstance(index,slice):
   return list(self)[index]
  if index<0:
   index+=len(self)
  for i,line in enumerate(self):
   if i==index:
    return line
  raise IndexError(index)
 def __iter__(self):
  for x in self.lines:
   if self.parts:
    for line in x:
     yield line
   else:
    yield x
 def __add__(self,other):
  return GraphLines((self,other),self.graph,True)
 def __radd__(self,other):
  return GraphLines((other,self),self.graph,True)
def attach(lines,module,function,args):
 return GraphLines(lines, (module,function,args))

class Chain:
 def __init__(self,*parts):
  self.parts=parts
 @property
 def graph(self):
  for part in self.parts:
   graph=getattr(part,'graph',None)
   if graph:
    return graph
 def __radd__(self,other):
  return Chain(other,self)
 def __add__(self,other):
  return Chain(self,other)
 def __len__(self):
  return sum((len(part)for part in self.parts))
 def __iter__(self):
  for part in self.parts:
   for line in part:
    yield line
