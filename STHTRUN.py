import STCORE as c
def run(setup,result,probability,critical,regions=('p',)):
 for region in regions:
  import STHTPLOT as curve
  extent=curve.curve(setup,result,probability,critical,region)
  if not extent:
   return False
  import STHTHEAD as head
  import STHTAR as area
  labels=head.prepare(setup,result,probability,critical,region,extent)
  labels+=area.prepare(setup,result,probability,critical,region,extent)
  head.labels(labels)
  labels=None
  import STHTAX as axis
  axis.labels(setup,result,probability,critical,region,extent)
  import STGKEY as keys
  plot=head.heading(setup,result,probability,critical,region)
  action=keys.wait(plot)
  plot=None
  if action=='back':
   return action
 return'next'
