import sys, subprocess
from pathlib import Path
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.references')
import build_mozzer_gallery as b
ROOT=Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC=ROOT/'.pdf-research'/'moz-pages'
_cache={}
def rowstats(page,x0,x1,w=240):
    key=(page,x0,x1)
    if key in _cache: return _cache[key]
    y0,y1=60,1320; h=y1-y0
    raw=subprocess.run(['convert',str(SRC/('p%03d.jpg'%page)),'-crop','%dx%d+%d+%d'%(x1-x0,h,x0,y0),'+repage','-resize','%dx%d!'%(w,h),'-depth','8','rgb:-'],capture_output=True,check=True).stdout
    out=[]
    for yy in range(h):
        base=yy*w*3; sat=0; dark=0
        for xx in range(w):
            r=raw[base+xx*3]; g=raw[base+xx*3+1]; bl=raw[base+xx*3+2]
            lum=(r*299+g*587+bl*114)//1000
            if max(r,g,bl)-min(r,g,bl)>40 and lum<246: sat+=1
            if lum<180: dark+=1
        out.append((sat/w, dark/w))
    _cache[key]=out
    return out
def segs(page,x0,x1,y0,y1,satthr=0.012,darkthr=0.12,gap=6):
    rs=rowstats(page,x0,x1)
    active=[y for y in range(y0,y1) if rs[y-60][0]>satthr or rs[y-60][1]>darkthr]
    out=[]
    for i in active:
        if out and i-out[-1][1]<=gap+1: out[-1][1]=i
        else: out.append([i,i])
    return [s for s in out if s[1]-s[0]>=3]
if __name__=='__main__':
    for group,name,page,layout in b.PRODUCTS:
        if isinstance(layout,tuple) or layout.startswith('G'): continue
        if layout in ('L','R'): x0,x1=b.COL['L' if layout=='L' else 'R']; y0,y1=92,1230
        elif layout.startswith('L') or layout.startswith('R'):
            col=layout[0]; x0,x1=b.COL[col]
            if layout[1]=='T':
                by=b.bottom_bar(page,col); y0=92; y1=(by-4) if by else 1230
            else:
                by=b.bottom_bar(page,col) or 680; y0=by+40; y1=1230
        else:
            x0,x1=55,1835; y0=92; y1=1230
        s=segs(page,x0,x1,y0,y1)
        print('p%03d %-5s %-38s %s'%(page,layout,name[:38],s))
