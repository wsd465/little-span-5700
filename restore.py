"""Restore BB-0546 using only Python 3.11+ standard library."""
import argparse,hashlib,shutil,json,os,time,tempfile,zipfile,urllib.request,concurrent.futures
from pathlib import Path
here=Path(__file__).resolve().parent
src=here/'BB-0546'
download='https://github.com/wsd465/little-span-5700/releases/download/BB0546-v1/'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def safe(root,name):
 p=(root/name).resolve()
 if not p.is_relative_to(root.resolve()):raise ValueError(name)
 return p
def run():
 a=argparse.ArgumentParser();a.add_argument('output',type=Path);a.add_argument('--parts-dir',type=Path,help='Use already downloaded files');opt=a.parse_args()
 root=opt.output.resolve()/'BB-0546';root.mkdir(exist_ok=True,parents=True)
 if root==src:raise ValueError('Choose a separate output folder')
 data=json.loads((src/'manifest.json').read_text('utf8'));checks={x['path']:x['sha256'] for x in data['files']}
 def valid(p,h):return p.is_file() and sha(p)==h
 def copy(p,rel):
  dst=safe(root,rel);dst.parent.mkdir(exist_ok=True,parents=True)
  if dst.exists():
   if sha(dst)==sha(p):return
   raise FileExistsError(dst)
  tmp=dst.with_suffix(dst.suffix+'.partial');shutil.copyfile(p,tmp);tmp.replace(dst)
 for p in src.rglob('*'):
  if p.is_file():copy(p,p.relative_to(src).as_posix())
 for n in sorted({str(Path(k).parent) for k in checks}):safe(root,n).mkdir(exist_ok=True,parents=True)
 def part(x):
  label=x['name'];h=x['sha256'];size=x['bytes']
  if Path(label).name!=label:raise ValueError(label)
  if label.endswith('.mp4'):names=[data['master']]
  elif label=='Light_controls.zip':names=sorted(n for n in checks if n.startswith('08_preview/validation/TEST_'))
  else:
   shot,span=label[:-4].split('_');lo,hi=map(int,span.split('-'));names=[f'04_render/{shot}/{shot}_{i:04}.png' for i in range(lo,hi+1)]
  if all(valid(safe(root,n),checks[n]) for n in names):print('SHA256 OK',label,flush=True);return
  if opt.parts_dir:p=opt.parts_dir/label
  else:
   store=opt.output.resolve()/'downloads';store.mkdir(exist_ok=True);p=store/label
   for i in range(6):
    if valid(p,h):break
    try:
     tmp=p.with_suffix(p.suffix+'.partial')
     with urllib.request.urlopen(download+label,timeout=120) as r,tmp.open('wb') as f:shutil.copyfileobj(r,f,1024*1024)
     if not valid(tmp,h):raise IOError('Downloaded checksum mismatch')
     tmp.replace(p);break
    except Exception:
     if i==5:raise
     time.sleep(3*(i+1))
  if not valid(p,h) or p.stat().st_size!=size:raise IOError('Invalid part '+label)
  if label.endswith('.mp4'):copy(p,names[0])
  else:
   with zipfile.ZipFile(p) as z:
    if sorted(z.namelist())!=sorted('BB-0546/'+n for n in names):raise ValueError(label)
    for n in names:
     dst=safe(root,n)
     if valid(dst,checks[n]):continue
     if dst.exists():raise FileExistsError(dst)
     dst.parent.mkdir(exist_ok=True,parents=True);tmp=dst.with_suffix('.png.partial')
     with z.open('BB-0546/'+n) as a,tmp.open('wb') as b:shutil.copyfileobj(a,b,1024*1024)
     if not valid(tmp,checks[n]):raise IOError(n)
     tmp.replace(dst)
  print('SHA256 OK',label,flush=True)
 parts=json.loads((here/'parts.json').read_text('utf8'))
 with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(part,parts))
 for n in checks:
  if n.startswith('08_preview/validation/SH') and n.endswith('.png'):
   name=Path(n).name;copy(safe(root,'04_render/'+name[:5]+'/'+name),n)
 for n,h in checks.items():
  if not valid(safe(root,n),h):raise IOError(n)
 print('PASS',len(checks),'files /',len(parts),'downloads / 1440 frames')
if __name__=='__main__':run()
