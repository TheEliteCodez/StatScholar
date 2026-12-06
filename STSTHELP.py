DATA= [('population','ENTIRE GROUP THE STUDY WANTS TO DESCRIBE.'), ('sample','SUBSET OF POPULATION ACTUALLY OBSERVED.'), ('parameter','NUMBER DESCRIBING A POPULATION.'), ('statistic','NUMBER DESCRIBING A SAMPLE.'), ('qualitative','CATEGORICAL DATA; LABELS OR GROUPS.'), ('quantitative','NUMERICAL COUNTS OR MEASUREMENTS.'), ('discrete','COUNTABLE SEPARATE NUMERICAL VALUES.'), ('continuous','MEASURED VALUES THAT CAN VARY THROUGH AN INTERVAL.'), ('frequency','NUMBER OF TIMES A VALUE OR CATEGORY OCCURS.'), ('relative frequency','FREQUENCY DIVIDED BY TOTAL n.'), ('cumulative frequency','RUNNING TOTAL OF FREQUENCIES.'), ('mean','SUM OF VALUES DIVIDED BY n.'), ('median','MIDDLE ORDERED VALUE; 50TH PERCENTILE.'), ('mode','MOST FREQUENT VALUE.'), ('range','MAXIMUM MINUS MINIMUM.'), ('q1','FIRST QUARTILE; ABOUT LOWEST 25%.'), ('q3','THIRD QUARTILE; ABOUT 75% AT OR BELOW.'), ('iqr','Q3-Q1; SPREAD OF MIDDLE 50%.'), ('outlier','VALUE UNUSUALLY FAR FROM OTHERS.'), ('right skew','LONG TAIL TO RIGHT.'), ('left skew','LONG TAIL TO LEFT.'), ('sample space','SET OF ALL POSSIBLE OUTCOMES.'), ('event','SET OF OUTCOMES FROM SAMPLE SPACE.')]
def get():
 return DATA
import STCORE
from STTEXT import definition_pages,study_yesno
class DefinitionBank:
 def __init__(self,name):
  self.name=name
 def __iter__(self):
  if self.name in ('DEFINITIONS','REGRESSION_DEFINITIONS'):
   for module in ('STSTHELP','STDF0B','STDF0C')if self.name=='DEFINITIONS'else ('STREGD0','STREGD1'):
    entries=STCORE.call(module,'get')
    for entry in entries:
     yield entry
    entries=entry=None
  else:
   for entry in self[None]:
    yield entry
 def __getitem__(self,index):
  return bank_value(self.name,index)
def bank_value(name,index):
 if name=='REGRESSION_DEFINITIONS':
  return STCORE.call('STREGD1','get_definitions',index)
 number= ('DEFINITIONS','SAMPLING_DEFINITIONS','MEASUREMENT_DEFINITIONS','STUDY_DEFINITIONS','BIAS_DEFINITIONS').index(name)
 return STCORE.call(('STDEF0','STDEF1','STDEF2','STDEF3','STDEF4')[number],'get',index)
class SearchMatches:
 def __init__(self):
  self.rows= []
  self.query=None
 def __len__(self):
  return len(self.rows)
 def __iter__(self):
  for group,index,name in self.rows:
   yield (name,'')
 def __getitem__(self,index):
  group,position,name=self.rows[index]
  return bank_value(group,position)
class SearchItems:
 def __init__(self,rows):
  self.rows=rows
 def __len__(self):
  return len(self.rows)
 def __getitem__(self,index):
  return (str(index+1),self.rows[index][2].upper())
 def __iter__(self):
  for i in range(len(self.rows)):
   yield self[i]
DEFINITIONS=DefinitionBank('DEFINITIONS')
SAMPLING_DEFINITIONS=DefinitionBank('SAMPLING_DEFINITIONS')
MEASUREMENT_DEFINITIONS=DefinitionBank('MEASUREMENT_DEFINITIONS')
STUDY_DEFINITIONS=DefinitionBank('STUDY_DEFINITIONS')
BIAS_DEFINITIONS=DefinitionBank('BIAS_DEFINITIONS')
REGRESSION_DEFINITIONS=DefinitionBank('REGRESSION_DEFINITIONS')
def definition_list(title,entries):
 while True:
  items=SearchItems(entries.rows)if isinstance(entries,SearchMatches)else [(str(i+1),entry[0].upper())for i,entry in enumerate(entries)]
  key=STCORE.menu(title,items)
  items=None
  if key=='0':
   return
  term,definition=entries[int(key)-1]
  definition_pages(term,definition)
  definition=None
  action=definition_solver(term,True)
  if action:
   state= (('QUERY',entries.query)if entries.query is not None else ('SEARCH',entries.rows))if isinstance(entries,SearchMatches)else ('BANK',entries.name)if isinstance(entries,DefinitionBank)else ('ROWS',entries)
   return ('OPEN',action, (title,state))
  term=definition=None
def normalized_term(text):
 words=text.lower().replace('convienience','convenience').replace('nonsampling','non sampling').replace('-',' ').replace('sampling','sample').split()
 return' '.join(('distribution'if word in ('dist','distr')else word for word in words))
def definition_solver(term,defer=False):
 routes= {'mean': ('STDATA2','raw_session'),'median': ('STDATA2','raw_session'),'z score': ('STNORM3','normal_session',None,None,'1'),'outlier': ('STDESC1','solver_outlier'),'empirical rule': ('STNORM3','empirical_session'),'range rule of thumb': ('STNORM3','normal_session',None,None,'5'),'expected value': ('STCOUNT3','distribution_session')}
 route=routes.get(term)
 routes=None
 if route and STCORE.menu('USE THIS DEFINITION', [('1','OPEN CALCULATION')])=='1':
  if defer:
   return route
  STCORE.call(*route)
