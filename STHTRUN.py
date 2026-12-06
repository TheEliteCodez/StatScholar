import STCORE as c
def run(setup,result,probability,critical,regions=('p',)):
 for region in regions:
  extent=c.call('STHTPLOT','curve',setup,result,probability,critical,region)
  if not extent:
   return False
  labels=c.call('STHTHEAD','prepare',setup,result,probability,critical,region,extent)
  labels+=c.call('STHTAR','prepare',setup,result,probability,critical,region,extent)
  c.call('STHTHEAD','labels',labels)
  labels=None
  c.call('STHTAX','labels',setup,result,probability,critical,region,extent)
  plot=c.call('STHTHEAD','heading',setup,result,probability,critical,region)
  action=c.call('STGKEY','wait',plot)
  plot=None
  if action=='back':
   return action
 return'next'
