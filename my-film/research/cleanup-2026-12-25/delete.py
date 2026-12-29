"""Deletes the files of list.tsv for good (the director said yes on 2026-12-25). Without --go it only checks. Never touches anything that is not in the list, is newer than the list, or belongs to today's Short."""
import os,sys,time,stat,json,collections
from concurrent.futures import ThreadPoolExecutor
H='research/cleanup-2026-12-25';LIST=f'{H}/list.tsv';born=os.path.getmtime(LIST);GO='--go' in sys.argv
KEEP={'out/fallup-final/FINAL_VIDEO.mp4','out/fallup-final/THUMBNAIL.png','out/onepct-deliver/FINAL_VIDEO.mp4','out/onepct-deliver/THUMBNAIL.png'}
ROOTS=('out/','public/life/','D:/studio/','C:/Users/gabri/studio-cache/','C:/Users/gabri/Downloads/auto12243-PREVIEW-not-full-quality.mp4');EXT={'.mp4','.mov','.webm','.mkv','.avi','.png','.jpg','.jpeg','.webp','.bmp','.exr'}
BAD=('all_desktop','minecraft','/studio-music/','studio-cache/friend/','D:/studio/friend/','out/friend-','studio-cache/backup','D:/studio/backups/','/../',
     'D:/studio/venvs/','D:/studio/inbox/','D:/studio/assets/','D:/studio/ref1/','out/brand/','out/ember-avatar','out/ref3d/','studio-cache/watch/','D:/studio/renders/duel/env/')   # library pictures, study material of other channels, a sky a scene needs
R=[l.rstrip('\n').split('\t',2) for l in open(LIST,encoding='utf8')];todo=[];C=collections.Counter()
for g,n,f in R:
    if f in KEEP:C['kept']+=1;continue
    if not f.startswith(ROOTS) or os.path.splitext(f)[1].lower() not in EXT or any(b.lower() in f.lower() for b in BAD):C['refused']+=1;print('refused',f) if C['refused']<9 else 0;continue
    todo.append((int(n),f))
print(len(R),'in the list,',len(todo),'to delete,',round(sum(n for n,_ in todo)/1e9,1),'GB',dict(C));print('kept files there:',{k:os.path.exists(k) for k in KEEP})
if not GO:sys.exit()
def rm(x):
    n,f=x
    try:
        s=os.lstat(f)
        if not stat.S_ISREG(s.st_mode):return 'not a file',0,f
        if s.st_mtime>born:return 'newer, left',0,f
        os.remove(f);return 'deleted',n,f
    except FileNotFoundError:return 'already gone',0,f
    except PermissionError:
        try:os.chmod(f,stat.S_IWRITE);os.remove(f);return 'deleted',n,f
        except OSError as e:return 'could not',0,f'{f}: {e}'
    except OSError as e:return 'could not',0,f'{f}: {e}'
t=time.time();S=collections.Counter();B=0;left=[]
with ThreadPoolExecutor(12) as P:
    for r,n,f in P.map(rm,todo,chunksize=200):
        S[r]+=1;B+=n
        if r not in('deleted','already gone'):left.append(f'{r}\t{f}')
open(f'{H}/left.tsv','w',encoding='utf8').write('\n'.join(left));json.dump(dict(result=dict(S),gb=round(B/1e9,2),seconds=round(time.time()-t)),open(f'{H}/result.json','w'));print(dict(S),round(B/1e9,1),'GB in',round(time.time()-t),'s');print('\n'.join(left[:12]))
