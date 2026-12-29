"""Only lists, deletes nothing: every video and picture our films left behind. Writes list.tsv (group, bytes, path)."""
import os,stat,collections
V={'.mp4','.mov','.webm','.mkv','.avi'};I={'.png','.jpg','.jpeg','.webp','.bmp','.exr'};FILMS=set(os.listdir('src/films'))
C='C:/Users/gabri/studio-cache';D='D:/studio';NOT={'friend','zzstickrun','zzjointcheck','vroot'}
def link(p):
    s=os.lstat(p);return bool(s.st_file_attributes&stat.FILE_ATTRIBUTE_REPARSE_POINT) and s.st_reparse_tag in(0xA0000003,0xA000000C)
def files(r,ext=V|I):
    if os.path.isfile(r):yield r;return
    for d,ds,fs in os.walk(r):
        ds[:]=[x for x in ds if not link(os.path.join(d,x)) and x not in('node_modules','venvs')]
        for f in fs:
            if os.path.splitext(f)[1].lower() in ext:yield os.path.join(d,f).replace('\\','/')
G=[('finished videos and covers','out',V|I),('clips of the twin film','public/life',V)]
Dskip={'models','hf','voice','web-data','vendor','tools','research','backups','sfx','sound','music','blender','friend'}
other=[]
for x in sorted(os.listdir(D)):
    p=f'{D}/{x}'
    if os.path.isfile(p):
        if os.path.splitext(x)[1].lower() in V:G.append(('finished videos and covers',p,V))
    elif x in Dskip or x.startswith('web-data') or link(p):other.append(p)
    else:G.append(('old drawings on D',p,V|I))
for x in sorted(os.listdir(C)):
    p=f'{C}/{x}'
    if not os.path.isdir(p) or link(p) or x in NOT or x.startswith('backup'):other.append(p);continue
    G.append(('drawings of our films' if x in FILMS and not x.startswith('zz') else 'drawings of tests',p,V|I))
for q in('cache','d'):G.append(('drawings of tests',f'{D}/web-data/backup-testcopies/{q}',V|I))
P='C:/Users/gabri/Downloads/auto12243-PREVIEW-not-full-quality.mp4';os.path.exists(P) and G.append(('finished videos and covers',P,V))
seen=set();T=collections.defaultdict(lambda:[0,0,0]);W=collections.defaultdict(int);N=collections.Counter();out=[]
for g,r,e in G:
    for f in files(r,e):
        s=os.stat(f);k=(s.st_dev,s.st_ino);n=0 if k in seen else s.st_size;seen.add(k)
        v=os.path.splitext(f)[1].lower() in V;T[g][0 if v else 1]+=1;T[g][2]+=n;W[f[:2] if f[1]==':' else 'C:']+=n;N[r]+=n;out.append(f'{g}\t{n}\t{f}')
open('research/cleanup-2026-12-25/list.tsv','w',encoding='utf8').write('\n'.join(out))
for g,t in T.items():print(f'{g:30} videos {t[0]:6} pictures {t[1]:7} {t[2]/1e9:7.2f} GB')
print('per drive',{k:round(v/1e9,1) for k,v in W.items()},len(out),'files');print([f'{k} {v/1e9:.2f}' for k,v in N.most_common(75)]);print('LEFT OUT',other)
