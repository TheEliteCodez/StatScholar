"""Record real input streams for every automatically explored menu path."""
import hashlib
import json
import sys
import types
from menu_walk import Walker,ROOT

class Recorder(Walker):
    def __init__(self):
        super().__init__();self.inputs=[];self.recorded=[]
    def profile(self,frame,event,arg):
        main=frame.f_globals.get('__name__')=='STAT1' and frame.f_code.co_name=='main'
        if main and event=='call':self.inputs=[]
        # Import completion records every module-defined function/class. Calls
        # through the loader record live module objects without profiling each
        # scalar arithmetic helper during maximum-size data calculations.
        if (event=='return' and frame.f_code.co_name=='<module>') or (event=='call' and frame.f_globals.get('__name__')=='STCORE' and frame.f_code.co_name=='call'):
            super().profile(frame,event,arg)
        if main and event=='return':self.recorded.append({'path':list(self.path),'answers':list(self.inputs)})
    def menu(self,title,items,*args,**kwargs):
        key=super().menu(title,items,*args,**kwargs);self.inputs.append(key);return key
    def pages(self,title,pages):
        key=super().pages(title,pages)
        if key is None or key=='0':self.inputs.append('0')
        else:
            page,index=next((p,i) for p,values in enumerate(pages) for i,(label,token) in enumerate(values) if token==key)
            self.inputs+=['N']*page+[str(index+1)]
        return key
    def read(self,prompt=''):
        value=super().read(prompt);self.inputs.append(value);return value

def main():
    ti=types.ModuleType('ti_system');ti.recall_list=lambda number:[1,2,3,4,5] if number=='1' else [3,5,8,9,12]
    sys.modules['ti_system']=ti
    before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.glob('ST*.py')}
    walker=Recorder()
    walker.queue += [['3','1','8','4','1']]
    walker.queue += [['15','9',mode,parameter] for mode in ('1','2') for parameter in ('1','2','3','4')]
    walker.queue += [[home,'8',source,direction] for home in ('15','11') for source in ('1','2') for direction in ('1','2')]
    result=walker.run()
    walker.replacement='N';walker.queue=[['2','finite']];result=walker.run()
    for term in ('mean','median','z score','outlier','empirical rule','range rule of thumb','expected value'):
        walker.search=term;walker.queue=[['6','7','5']];result=walker.run()
    walker.queue=[['4','5','1','0','E']];result=walker.run()
    walker.large=True
    walker.queue=[['4',key] for key in ('1','2','3','4','5')]+[['2','full']]+[
        ['4','1','0','5','4',method] for method in ('1','2','3')]+[['4','1','0','6'],['4','1','0','10','1','1']]
    result=walker.run()
    walker.small_clt=True;walker.large=False;walker.queue=[['9','2','2','2']];result=walker.run()
    missing={name:sorted(set(menu['options'])-set(menu['passed'])) for name,menu in result['menus'].items() if set(menu['options'])-set(menu['passed'])}
    assert len(walker.recorded)==len(result['runs'])
    for record,run in zip(walker.recorded,result['runs']):record.update(fixture=run['fixture'],error=run['error'])
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.glob('ST*.py')}
    assert before==hashes,'Runtime source changed during the audit; rerun after edits finish'
    result['runtime_sha256']=hashes;result['uncovered']=missing
    from menu_report import render
    render(result)
    (ROOT/'MENU_AUDIT.json').write_text(json.dumps(result,indent=2)+'\n')
    data={'scope':'Production menu renderer, calculations, input streams and weak-reference cleanup. Desktop export; native execution is separate.',
          'menus':result['menus'],'runs':walker.recorded,'failures':result['failures'],'uncovered':missing,'runtime_sha256':hashes}
    (ROOT/'artifacts/menu_replays.json').write_text(json.dumps(data,indent=2)+'\n')
    print(len(result['menus']),'menus;',len(walker.recorded),'recorded paths;',len(result['failures']),'failures;',len(missing),'unchecked menus',flush=True)
    for failure in result['failures']:print(failure['path'],failure['error'][-1600:])
    assert not result['failures'] and not missing and not result['unclassified_menu_sites'],result['unclassified_menu_sites']

if __name__=='__main__':main()
