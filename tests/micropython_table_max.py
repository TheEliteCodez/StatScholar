# Appended to micropython_table.py: maximum-size table after the worksheets.
pending=iter(['4','4','10','10']+['R'+str(i) for i in range(1,11)]+
  ['C'+str(i) for i in range(1,11)]+['20']*100+
  ['1','1','11','3','1','11','4','11','1','0',
   '2','ROW','COLUMN','1','.05','0','0','0'])
builtins.input=lambda prompt='':next(pending)
STAT1.main()
assert not list(pending) and not c.topic_modules() and not c._call_depth
assert answers[-3:]==['P(A)=0.100','P(A & B)=0.010','P(A|B)=0.100'],answers[-3:]
assert finals[-1]=='FAIL TO REJECT H0'
print('TABLE_MAX_PASS')
