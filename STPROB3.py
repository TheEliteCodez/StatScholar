import STCORE as c
def two_way_values(cells, r, c):
  total = sum((sum(row) for row in cells))
  a = sum(cells[r])
  b = sum((row[c] for row in cells))
  both = cells[r][c]
  return (total, a, b, both)
def two_way_session():
  rl,cl,cells = read_two_way()
  rounding=('D',3)
  while True:
    r = c.menu('TWO-WAY TABLE', [('1','PROBABILITY QUESTION'),('2','CHI-SQUARE: TEST THIS TABLE'),('3','TABLE / TOTALS'),('4','ANSWER ROUNDING'),('5','ALL PROBS FOR ROW / COLUMN'),('6','SELECT MANY FROM A GROUP'),('7','CHANGE DATA')])
    if r == '0':
      return
    if r=='1':
      c.call('STTBQ','session',rl,cl,cells,rounding)
      continue
    if r=='4':
      choice=c.menu('ROUND ANSWERS',[('1','DECIMAL PLACES'),('2','SIGNIFICANT DIGITS')])
      if choice!='0':rounding=('D' if choice=='1' else 'S',c.read_size('DIGITS: ',10,0 if choice=='1' else 1))
      continue
    if r=='3':
      c.call('STTBQ','table',rl,cl,cells)
      continue
    if r=='2':
      payload=c.call('STCHTAB','prepare',cells)
      if payload is not None:c.call('STCHISH','show',payload)
      payload=None
      continue
    if r == '6':
      groups=[(name,sum(cells[i])) for i,name in enumerate(rl)]+[(name,sum(row[i] for row in cells)) for i,name in enumerate(cl)]
      group=c.menu('TARGET ROW OR COLUMN',[(str(i+1),('ROW ' if i<len(rl) else 'COLUMN ')+name) for i,(name,count) in enumerate(groups)])
      if group!='0': c.call('STVENN','selection_session',sum(sum(row) for row in cells),groups[int(group)-1][1])
      continue
    if r == '7':
      rl,cl,cells = read_two_way()
      continue
    r=c.menu('ROW',[(str(i+1),name) for i,name in enumerate(rl)])
    if r=='0':continue
    cc = c.menu('COLUMN', [(str(i + 1), x) for i, x in enumerate(cl)])
    if cc == '0':
      continue
    c.call('STTBALL','show',rl,cl,cells,int(r)-1,int(cc)-1,rounding)

def read_two_way():
  c.heading('P14 TWO-WAY COUNTS')
  nr = c.read_size('ROW COUNT (NO TOTAL): ', 10)
  nc = c.read_size('COLUMN COUNT (NO TOTAL): ', 10)
  rl = [input('ROW NAME: ') for i in range(nr)]
  cl = [input('COLUMN NAME: ') for i in range(nc)]
  cells = []
  for r in range(nr):
    row = []
    for cc in range(nc):
      row.append(c.read_int(rl[r] + ' / ' + cl[cc] + ': '))
    cells.append(row)
  return rl,cl,cells
