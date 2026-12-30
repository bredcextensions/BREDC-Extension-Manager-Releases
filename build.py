from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
from zipfile import ZipInfo
def add(z,name,p):
 info=ZipInfo(name.as_posix() if isinstance(name,Path) else str(name),(2026,12,30,0,0,0))
 info.external_attr=0o100644 << 16
 z.writestr(info,p.read_bytes() if isinstance(p,Path) else p,compress_type=ZIP_DEFLATED)
with ZipFile('dist/pkg_bredcextensions-1.18.0.zip','w',ZIP_DEFLATED) as z:
 for p in ['pkg_bredcextensions.xml','script.php','LICENSE','COPYING.md']:add(z,p,Path(p))
 for folder,child in [('component','com_bredcextensions'),('module','mod_bredcextensions_status'),('task','plg_task_bredcextensions')]:
  buf=BytesIO()
  with ZipFile(buf,'w',ZIP_DEFLATED) as inner:
   for p in sorted(Path(folder).rglob('*')):
    if p.is_file():add(inner,p.relative_to(folder),p)
  add(z,'packages/'+child+'.zip',buf.getvalue())
