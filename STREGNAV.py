import STCORE as c

def choose():
 while True:
  key=c.menu('REGRESSION / CORRELATION',[('1','ANSWERS / r / EQUATION'),('2','SCATTER + REGRESSION LINE'),('3','BEST PREDICTION: LINE / MEAN'),('4','RESIDUAL'),('5','SLOPE / r^2: MEANING'),('6','SHOW WORK'),('7','REMOVE PAIRS / REFIT'),('8','COMPARE ORIGINAL / REFIT'),('9','RESTORE ORIGINAL DATA'),('10','MORE TOOLS')],page_size=6)
  if key!='10':
   return key
  extra=c.menu('REGRESSION: MORE TOOLS',[('1','PAIRED WORK TABLE'),('2','REGRESSION LINE ONLY'),('3','RESIDUAL GRAPH'),('4','TEST DISTRIBUTION GRAPH'),('5','ROUND MODEL / LINE ANSWER'),('6','REGRESSION DEFINITIONS'),('7','EVALUATE FITTED LINE'),('8','SCATTERPLOT ONLY')])
  if extra!='0':
   return ('P','L','R','T','Q','D','F','S')[int(extra)-1]
