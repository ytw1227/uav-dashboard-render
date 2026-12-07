"""Restore lossless bundled results during Render build; never calculate flights."""
from pathlib import Path
import gzip,hashlib,json,shutil
root=Path(__file__).resolve().parent
for row in json.loads((root/'data_archives.json').read_text(encoding='utf8')):
    path=root/row['path']
    if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']:
        continue
    with gzip.open(str(path)+'.gz','rb') as src,path.open('wb') as dst:
        shutil.copyfileobj(src,dst,1024*1024)
    if path.stat().st_size!=row['size'] or hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:
        raise RuntimeError('Result checksum failed: '+row['path'])
print('Verified all four original flight databases')
