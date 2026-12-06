import STCORE as c
DEFINITIONS= ('TYPE I: REJECT H0 WHEN H0 IS TRUE. FALSE POSITIVE; ITS PROBABILITY IS alpha.','TYPE II: FAIL TO REJECT H0 WHEN H0 IS FALSE. FALSE NEGATIVE; ITS PROBABILITY IS beta.','POWER=1-beta: REJECT H0 WHEN IT IS FALSE.','FAIL TO REJECT DOES NOT MEAN ACCEPT OR PROVE H0.','A DECISION ALONE DOES NOT TELL YOU WHETHER AN ERROR OCCURRED. YOU ALSO NEED THE ACTUAL TRUTH.')
def model(parameter,relation,value,context='',given_null=False,alternative=None,claim_side=None):
 return c.call('STHERMD','model',parameter,relation,value,context,given_null,alternative,claim_side)
def describe(m):
 return c.call('STHERMD','describe',m)
def classify(reject,null_true):
 return c.call('STHERMD','classify',reject,null_true)
def outcome(m=None):
 return c.call('STHERMD','outcome',m)
def read_model(given_null):
 return c.call('STHERMD','read_model',given_null)
def menu():
 while True:
  key=c.menu('TYPE I / TYPE II ERRORS', [('1','FROM A CLAIM: BUILD H0/H1'), ('2','FROM GIVEN H0 AND H1'), ('3','IDENTIFY DECISION + TRUTH'), ('4','DEFINITIONS / alpha / beta')])
  if key=='0':
   return
  if key=='4':
   c.view('TYPE I / II DEFINITIONS',DEFINITIONS)
  elif key=='3':
   c.call('STHERMD','outcome')
  else:
   m=c.call('STHERMD','read_model',key=='2')
   if m is not None:
    c.view('TYPE I / II: YOUR QUESTION',c.call('STHERMD','describe',m))
    if c.menu('IDENTIFY AN OUTCOME', [('1','ENTER DECISION AND TRUTH')])=='1':
     c.call('STHERMD','outcome',m)
