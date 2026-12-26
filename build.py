from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
from zipfile import ZipInfo
def add(z,name,p):
 info=ZipInfo(str(name),(2026,12,26,0,0,0))
 info.external_attr=0o100644 << 16
 z.writestr(info,p.read_bytes() if isinstance(p,Path) else p,compress_type=ZIP_DEFLATED)
import re
from xml.etree import ElementTree as ET
version=ET.parse('pkg_bredcextensions.xml').findtext('version')
assert re.fullmatch(r'\d+\.\d+\.\d+(?:-[a-zA-Z]+\d+)?',version)
with ZipFile(f'dist/pkg_bredcextensions-{version}.zip','w',ZIP_DEFLATED) as z:
 for p in ['pkg_bredcextensions.xml','script.php','LICENSE','COPYING.md']:add(z,p,Path(p))
 for folder,child in [('component','com_bredcextensions'),('module','mod_bredcextensions_status'),('task','plg_task_bredcextensions')]:
  buf=BytesIO()
  with ZipFile(buf,'w',ZIP_DEFLATED) as inner:
   for p in sorted(Path(folder).rglob('*')):
    if p.is_file():add(inner,p.relative_to(folder),p)
  add(z,'packages/'+child+'.zip',buf.getvalue())


