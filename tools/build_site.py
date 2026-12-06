#!/usr/bin/env python3
"""Stage only explicitly public site assets, never .git or development files."""
from pathlib import Path
import shutil
r=Path(__file__).resolve().parents[1]; out=r/'_site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
for name in ('index.html','topics.html','exercises.html','classrooms.html','.nojekyll'):
 shutil.copy2(r/name,out/name)
for name in ('assets','data','lessons','models','docs','schemas'):
 shutil.copytree(r/name,out/name)
print(f'Staged {sum(1 for p in out.rglob("*") if p.is_file())} public files to {out}')
