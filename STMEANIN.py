import STCORE as c

def mean_data(label):
 key=c.menu(label+' MEAN INPUT', [('1','SUMMARY: x-bar, s, n'), ('2','RAW MEASUREMENTS')])
 if key=='0':
  return
 if key=='2':
  return c.call('STMEANIN','read_raw',label+' MEASUREMENTS')
 return (c.read_number(label+' SAMPLE AVERAGE x-bar: '),c.read_number(label+' SAMPLE STANDARD DEVIATION s: '),c.read_int(label+' SAMPLE SIZE n: '))
import math
def read_raw(label):
 c.heading(label)
 raw=input('NUMBER OF VALUES (2..100; 0=LIST): ').strip().upper()
 if raw=='0':
  raw='L'+input('LIST NUMBER (1..6): ').strip()
 values=None
 if raw in ('L1','L2','L3','L4','L5','L6'):
  from ti_system import recall_list
  values=recall_list(raw[1])
  n=len(values or ())
 else:
  n=int(raw)
 if not 2<=n<=100:
  raise ValueError('USE 2..100 MEASUREMENTS')
 mean=0.0
 m2=0.0
 for i in range(n):
  x=float(values[i])if values is not None else c.read_number('VALUE '+str(i+1)+': ')
  delta=x-mean
  mean+=delta/ (i+1)
  m2+=delta* (x-mean)
 return (mean,math.sqrt(max(0,m2)/ (n-1)),n)
