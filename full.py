"""Replay the pinned Vojta import in the same directory as the conditional modules."""
from graphlib import TopologicalSorter
from hashlib import sha1
from pathlib import Path
import re, subprocess, sys

src, out = map(Path, sys.argv[1:3])
patch = out / 'port'
patch.mkdir(exist_ok=True)
tree = subprocess.check_output(['git','-C',src,'ls-tree','-r','HEAD','--','OAI'],text=True)
blobs = {name: meta.split()[-1] for meta,name in (line.split('\t',1) for line in tree.splitlines())}
pattern = re.compile(rb'^[ \t]*(?:(?:public|meta|private|all)[ \t]+)*import[ \t]+(?:all[ \t]+)?([a-zA-Z0-9_.\x80-\xff]+)',re.M)
deps = {}
files = {}

def collect(name):
    if name in deps:
        return
    rel = name.replace('.', '/') + '.lean'
    raw = (src / rel).read_bytes()
    obj = sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    if obj != blobs[rel]:
        raise ValueError('Source differs from checked commit: ' + rel)
    diff = Path('ports') / (name + '.diff')
    root = src
    if diff.exists():
        root = patch
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(raw)
        subprocess.run(['patch','-s',root / rel,diff],check=True)
        raw = (root / rel).read_bytes()
    files[name] = (root, rel)
    deps[name] = [x.decode() for x in pattern.findall(raw) if x.startswith(b'OAI.')]
    for dep in deps[name]:
        collect(dep)

collect('OAI.NumberTheory.Vojta.Main')
print('Checked upstream blobs:',len(deps),flush=True)
if len(sys.argv) == 4 and sys.argv[3] == "--verify-only":
    sys.exit(0)
for i, name in enumerate(TopologicalSorter(deps).static_order(), 1):
    root, rel = files[name]
    obj = (out / rel).with_suffix('.olean')
    obj.parent.mkdir(parents=True, exist_ok=True)
    print(i,name,flush=True)
    subprocess.run(['lean','-j1','-M9500','-DautoImplicit=false','-R',root,
                    '-o',obj,root / rel],check=True)
