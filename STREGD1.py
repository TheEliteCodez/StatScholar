DATA= [('correlation coefficient r','PEARSON r MEASURES DIRECTION AND STRENGTH OF LINEAR ASSOCIATION: -1<=r<=1. NEAR +/-1 IS STRONG LINEAR ASSOCIATION; r=0 MEANS NO LINEAR ASSOCIATION, BUT A NONLINEAR PATTERN MAY EXIST. UNITLESS; UNDEFINED IF EITHER VARIABLE IS CONSTANT.'), ('coefficient of determination r squared','r^2 describes how much of the variation in y is explained by using x to predict y with a straight line. Variation means how much the y values differ from their average. Example: r^2=.80 means 80% of the variation in y is explained by its linear relationship with x. It does not mean 80% of predictions are correct, or prove that x causes y.'), ('scatterplot','GRAPH OF PAIRED (x,y) VALUES. CHECK DIRECTION, FORM, STRENGTH AND OUTLIERS BEFORE INTERPRETING A LINEAR FIT.'), ('interpolation','PREDICTING y AT AN x INSIDE THE OBSERVED x RANGE.'), ('extrapolation','PREDICTING y AT AN x OUTSIDE THE OBSERVED x RANGE. THE OBSERVED LINEAR PATTERN MAY NOT CONTINUE THERE.'), ('influential point','A POINT WHOSE REMOVAL SUBSTANTIALLY CHANGES THE FITTED LINE. A POINT FAR FROM THE OTHER x VALUES HAS HIGH LEVERAGE; IT IS NOT NECESSARILY INFLUENTIAL.'), ('correlation and causation','ASSOCIATION ALONE DOES NOT SHOW THAT CHANGING x CAUSES y TO CHANGE. CONFOUNDING VARIABLES OR OTHER EXPLANATIONS MAY PRODUCE THE ASSOCIATION.')]
def get():
 return DATA
import STCORE as c
class Definitions:
 def __iter__(self):
  for module in ('STREGD0','STREGD1'):
   rows=c.call(module,'get')
   for row in rows:
    yield row
   rows=row=None
 def __len__(self):
  return 15
 def __getitem__(self,index):
  return get_definitions(index)
REGRESSION_DEFINITIONS=Definitions()
def get_definitions(index=None):
 if index is None:
  return list(REGRESSION_DEFINITIONS)
 if isinstance(index,slice):
  return list(REGRESSION_DEFINITIONS)[index]
 if index<0:
  index+=15
 if not 0<=index<15:
  raise IndexError('DEFINITION INDEX')
 group,position=divmod(index,8)
 return c.call(('STREGD0','STREGD1')[group],'get')[position]
def menu():
 while True:
  key=c.menu('REGRESSION DEFINITIONS', [(str(i+1),row[0].upper())for i,row in enumerate(REGRESSION_DEFINITIONS)])
  if key=='0':
   return
  title,definition=REGRESSION_DEFINITIONS[int(key)-1]
  c.call('STTEXT','definition_pages',title,definition)
