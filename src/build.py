"""Builds ../index.html from site.src.html by inlining images from data/*.txt."""
import glob, os
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, 'site.src.html'), encoding='utf-8').read()
R = {'__BOOKSY__': 'https://booksy.com/pl-pl/154844_sisterhood_medycyna-estetyczna_7567_biala-podlaska'}
named = {'hero5': '__HERO__', 'band1': '__BAND__', 'grp9': '__GRP__', 'map': '__MAP__'}
for f in glob.glob(os.path.join(here, 'data', '*.txt')):
    name = os.path.basename(f)[:-4]
    key = named.get(name) or '__%s%s__' % (name[0].upper(), name[1:])
    R[key] = open(f, encoding='utf-8').read()
for k, v in sorted(R.items(), key=lambda x: -len(x[0])):
    s = s.replace(k, v)
assert 'src="__' not in s, 'unresolved image placeholder'
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(s)
print('built index.html', len(s) // 1024, 'KB')
