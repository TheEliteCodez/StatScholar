import STCORE as c
def prob():
 return c.branch('prob')
def data():
 return c.branch('data')
def graphs():
 return c.branch('graphs')
def study():
 return c.branch('study')
def choose(name):
 return c.call('STBRANCH','choose',name)

def run(name):
 return c.branch(name)

def regression_definitions():
 return c.call('STREGD1','menu')
def definitions_menu(resume=None):
 from STSTHELP import BIAS_DEFINITIONS,DefinitionBank,MEASUREMENT_DEFINITIONS,SAMPLING_DEFINITIONS,STUDY_DEFINITIONS,SearchMatches,definition_list,definition_pages,normalized_term
 if resume:
  title, (kind,value)=resume
  if kind=='SEARCH':
   entries=SearchMatches()
   entries.rows=value
  elif kind=='QUERY':
   entries=search_matches(value)
  elif kind=='BANK':
   entries=DefinitionBank(value)
  else:
   entries=value
  action=definition_list(title,entries)
  if action:
   return action
  resume=entries=action=None
 while True:
  key=c.menu('DEFINITIONS', [('1','SAMPLING TYPES / BIAS'), ('2','LEVELS OF MEASUREMENT'), ('3','ERRORS / SIGNIFICANCE'), ('4','OUTLIER'), ('5','SEARCH ALL DEFINITIONS'), ('6','SURVEY BIAS / QUOTAS'), ('7','LINEAR REGRESSION')])
  if key=='0':
   return
  action=None
  if key=='1':
   action=definition_list('SAMPLING TYPES / BIAS',SAMPLING_DEFINITIONS)
  elif key=='2':
   action=definition_list('MEASUREMENT LEVELS',MEASUREMENT_DEFINITIONS)
  elif key=='3':
   action=definition_list('ERRORS / SIGNIFICANCE',STUDY_DEFINITIONS[:-1])
  elif key=='4':
   definition_pages(*STUDY_DEFINITIONS[-1])
  elif key=='6':
   action=definition_list('BIAS / QUOTAS',BIAS_DEFINITIONS)
  elif key=='7':
   regression_definitions()
  elif key=='5':
   term=input('SEARCH TERM: ').strip().lower()
   term=normalized_term(term)
   if not term:
    continue
   matches=search_matches(term)
   if matches:
    action=definition_list('SEARCH RESULTS',matches)
   else:
    definition_pages('NO MATCH','TRY SAMPLE, BIAS, ORDINAL, ERROR, SIGNIFICANT, OR OUTLIER.')
  if action:
   return action
def search_matches(term):
 from STSTHELP import BIAS_DEFINITIONS,DEFINITIONS,MEASUREMENT_DEFINITIONS,REGRESSION_DEFINITIONS,SAMPLING_DEFINITIONS,STUDY_DEFINITIONS,SearchMatches,normalized_term
 matches=SearchMatches()
 matches.query=term
 for group in (SAMPLING_DEFINITIONS,MEASUREMENT_DEFINITIONS,STUDY_DEFINITIONS,BIAS_DEFINITIONS,DEFINITIONS,REGRESSION_DEFINITIONS):
  for position, (name,definition)in enumerate(group):
   if group is DEFINITIONS and name=='outlier':
    continue
   if term in normalized_term(name)or term in normalized_term(definition):
    matches.rows.append((group.name,position,name))
   name=definition=None
 name=definition=None
 return matches
