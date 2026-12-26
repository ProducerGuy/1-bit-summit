"""Exercise the exact guard functions without reexecuting the whole suite. Synthetic nested aliases, cycles and exception."""
import ast, pathlib, sys
p=pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'
t=ast.parse(p.read_text())
main=next(n for n in t.body if isinstance(n,ast.If) and ast.unparse(n.test)=="__name__ == '__main__'")
defs=[n for n in main.body if isinstance(n,ast.FunctionDef) and n.name in ('snapshot','same','restore','guarded')]
assert len(defs)==4
g={}
exec(compile(ast.Module(body=defs,type_ignores=[]),str(p),'exec'),g)
snap, same, guarded = [g[k] for k in ('snapshot','same','guarded')]
shared={'a','b'}
lst=[shared]
# Add a real cycle and alias through immutable tuple
parent={'left':lst,'right':(lst,shared)}
lst.append(parent)
outer={'A':parent,'B':shared}
memo=snap([outer,lst,shared])
def tear():
    lst[0]=None
    lst.append(['new'])
    shared.clear()
    shared.add('extra')
    parent['unknown_field']={'bogus':None}
    del parent['left']
    outer['A']=None
    raise KeyError('deliberate')
assert len(memo)==5
ok,why=guarded([outer,parent,lst,shared],tear)
assert not ok and 'KeyError' in why
assert all(same(o,e) for o,e in memo.values())
assert outer['A'] is parent and outer['B'] is shared
assert parent['left'] is lst and parent['right'][0] is lst and parent['right'][1] is shared
assert lst[0] is shared and lst[1] is parent
print('guard: nested aliases, tuple paths, cyclic dict/list, keyed removals, extra malformed fields, exception: restored all 5 original objects and contents by exact object identity')
# The guard deliberately restores in-place content, but not a binding the test replaces.
table={'x':parent}; old=table['x']
new={}
ok,why=guarded([table],lambda: (table.__setitem__('x',new),None))
assert table['x'] is old
print('guard: replacement nested table binding to a new object restored exact original object too')
