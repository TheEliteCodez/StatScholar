import STCORE as c
from STCOMB import ncr

def event_probability(total,targets,draws,event):
 low=max(0,draws-(total-targets))
 high=min(draws,targets)
 denom=ncr(total,draws)
 favorable=0
 for k in range(low,high+1):
  if c.event_match((k,1),*event):
   favorable+=ncr(targets,k)*ncr(total-targets,draws-k)
 return c.ratio(favorable,denom)
