import STCORE as c
def choose():
 key=c.menu('HYPOTHESIS TESTING', [('1','ONE PROPORTION z TEST'), ('2','TWO PROPORTIONS z TEST'), ('3','ONE MEAN t TEST'), ('4','TWO INDEPENDENT MEANS t TEST'), ('5','CHI-SQUARE GOODNESS OF FIT'), ('6','CHI-SQUARE INDEPENDENCE'), ('7','CORRELATION / REGRESSION'), ('8','PAIRED DATA: TEST + INTERVAL'), ('9','TYPE I / TYPE II ERRORS'), ('10','ONE-WAY ANOVA')])
 if key=='0':
  return
 if key=='10':
  return ('anova','STANOVA','session', ())
 if key=='9':
  return ('call','STHERR','menu', ())
 if key=='7':
  return ('call','STREGSES','session', ())
 if key=='8':
  return ('call','STPAIRIP','session', ())
 number=int(key)
 module='STHYPR'if number<=2 else'STHYME'if number<=4 else'STCHI'
 args=(number%2==0,) if number<=4 else (number%2==0,False)
 return ('test'if number<=4 else'chi',module,'session',args)
