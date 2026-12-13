from pathlib import Path
import sys

fc = Path(sys.argv[1])
src = (fc/'FormalConjectures/ErdosProblems/213.lean').read_text()
geo = (fc/'FormalConjecturesForMathlib/Geometry/2d.lean').read_text()
tri = (fc/'FormalConjecturesForMathlib/Data/Set/Triplewise.lean').read_text()
base = Path('Erdos213.lean').read_text()
new = Path('FixedCover.lean').read_text()
for n in ('Erdos213For', 'NonTrilinear', 'Triplewise'):
    orig = {'Erdos213For': src, 'NonTrilinear': geo, 'Triplewise': tri}[n]
    tag = 'protected def ' if n == 'Triplewise' else 'def '
    body = orig.split(tag+n+' ')[1].split(':=')[1].split('\n\n')[0].strip()
    copied = base.split(tag+n+' ')[1].split(':=')[1].strip().splitlines()
    assert copied[:len(body.splitlines())] == body.splitlines(), n
    print(n, 'body matches')
assert 'notation "ℝ²" => EuclideanSpace ℝ (Fin 2)' in geo and 'notation "ℝ²" => EuclideanSpace ℝ (Fin 2)' in base
target = src.split('theorem erdos_213 : ')[1].split(' := by')[0]
assert '¬ ('+target+') := by' in new
assert 'theorem erdos_213.variants.KK08 : Erdos213For 7' in src
print('Negated target matches. KK08 covers size seven.')
