"""Resolve literal dispatch through pure positional forwarding wrappers.

Only wrappers with matching terminal defaults are eligible. Compatibility
functions remain available; production dispatch can skip their import frames.
"""
import ast
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent

def discover(root=ROOT):
    trees={p.stem:ast.parse(p.read_text()) for p in root.glob('ST*.py')}
    functions={(module,n.name):n for module,tree in trees.items()
               for n in tree.body if isinstance(n,ast.FunctionDef)}
    aliases={}
    for key,fn in functions.items():
        if len(fn.body)!=1 or not isinstance(fn.body[0],ast.Return):continue
        call=fn.body[0].value
        if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Attribute) or call.func.attr!='call':continue
        if len(call.args)<2 or call.keywords:continue
        if not all(isinstance(n,ast.Constant) and isinstance(n.value,str) for n in call.args[:2]):continue
        target=tuple(n.value for n in call.args[:2])
        if target not in functions or target==key:continue
        args=fn.args
        if args.posonlyargs or args.kwonlyargs or args.vararg or args.kwarg:continue
        names=[n.arg for n in args.args]
        if len(call.args[2:])!=len(names) or any(not isinstance(n,ast.Name) or n.id!=name for n,name in zip(call.args[2:],names)):continue
        other=functions[target].args
        if len(other.args)!=len(names) or other.posonlyargs or other.kwonlyargs or other.vararg or other.kwarg:continue
        if [ast.dump(n) for n in args.defaults]!=[ast.dump(n) for n in other.defaults]:continue
        aliases[key]=target
    resolved={}
    for key,target in aliases.items():
        seen={key}
        while target in aliases and target not in seen:
            seen.add(target);target=aliases[target]
        if target not in seen:resolved[key]=target
    return trees,resolved

def rewrite():
    trees,aliases=discover();changes=[]
    for module,tree in trees.items():
        path=ROOT/(module+'.py');source=path.read_bytes();lines=source.splitlines(keepends=True)
        offsets=[];offset=0
        for line in lines:offsets.append(offset);offset+=len(line)
        edits={}
        for node in ast.walk(tree):
            values=node.args if isinstance(node,ast.Call) else node.elts if isinstance(node,(ast.Tuple,ast.List)) else []
            if len(values)<2 or not all(isinstance(n,ast.Constant) and isinstance(n.value,str) for n in values[:2]):continue
            key=tuple(n.value for n in values[:2])
            if key not in aliases:continue
            target=aliases[key]
            for value,text in zip(values[:2],target):
                if value.value==text:continue
                start=offsets[value.lineno-1]+value.col_offset
                end=offsets[value.end_lineno-1]+value.end_col_offset
                edits[start,end]=repr(text).encode()
            changes.append({'file':path.name,'line':node.lineno,'from':key,'to':target})
        for (start,end),text in sorted(edits.items(),reverse=True):source=source[:start]+text+source[end:]
        if edits:path.write_bytes(source)
    destination=ROOT/'artifacts/dispatch_resolution.json'
    destination.write_text(json.dumps({'changes':changes},indent=2)+'\n')
    print(len(changes),'literal dispatches resolved across',len({c['file'] for c in changes}),'files')

if __name__=='__main__':rewrite()
