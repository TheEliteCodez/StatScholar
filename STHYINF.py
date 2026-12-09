def inference(ts,alpha,alternative,degrees=None):
 if not 0<alpha<1 or alternative not in ('<','>','!='):
  raise ValueError('CHECK alpha AND ALTERNATIVE')
 if degrees is None:
  from STCLTM import normal_sf
  from STZINV import standard_normal_quantile as quantile
  tail=normal_sf(abs(ts))
 else:
  from STTCRIT import t_sf,t_quantile
  tail=t_sf(abs(ts),degrees)
  quantile=lambda area:t_quantile(area,degrees)
 if ts==0:
  tail=0.5
 if alternative=='!=':
  probability=min(1,2*tail)
  positive=quantile(1-alpha/2)
  critical= (-positive,positive)
 else:
  probability=tail if (ts<0)==(alternative=='<')else 1-tail
  critical=(quantile(alpha if alternative=='<'else 1-alpha),)
 return (probability,critical,probability<=alpha)
