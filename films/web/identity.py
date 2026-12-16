from pathlib import Path
s=Path('../motor_film/edit.py').read_text()
exec('if True:\n'+s[s.index(' def rect('):s.index(' word="KESTREL"')])
parts=[]
for idx,c in enumerate("KESTREL"):
 paths=[]
 for poly in letters[c]:
  paths.append('M'+' '.join(f'{(idx*123+u+.205*(100-v))*1.215:.1f} {v}' for u,v in poly)+'Z')
 if c!='R':
  parts.extend('<path d="'+d+'"/>' for d in paths)
  continue
 parts.append('<path fill-rule="evenodd" d="'+' '.join(paths)+'"/>')
p=Path('site/assets')
(p/'kestrel.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1046 100" fill="#fafbf9">'+''.join(parts)+'</svg>')
(p/'wing.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 59 36" fill="#d9ff37"><path d="M0 2h59l-7 8H6zm10 12h38l-7 8H16zm11 12h16l-8 9z"/></svg>')
