import sys, json, subprocess
from pathlib import Path
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.references')
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.pdf-research')
import build_mozzer_gallery as b
ROOT=Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC=ROOT/'.pdf-research'/'moz-pages'
_cache={}
def rowmetrics(page,x0,x1,y0=60,y1=1330,w=240):
    key=(page,x0,x1)
    if key in _cache: return _cache[key]
    h=y1-y0
    raw=subprocess.run(['convert',str(SRC/('p%03d.jpg'%page)),'-crop','%dx%d+%d+%d'%(x1-x0,h,x0,y0),'+repage','-resize','%dx%d!'%(w,h),'-depth','8','rgb:-'],capture_output=True,check=True).stdout
    out=[]
    for yy in range(h):
        base=yy*w*3; dark=0; sat=0
        for xx in range(w):
            r=raw[base+xx*3]; g=raw[base+xx*3+1]; bl=raw[base+xx*3+2]
            lum=(r*299+g*587+bl*114)//1000
            if lum<244: dark+=1
            if max(r,g,bl)-min(r,g,bl)>45 and lum<245: sat+=1
        out.append((dark/w, sat/w))
    _cache[key]=out
    return out
def runs(page,x0,x1,y0,y1,gap=2,thr=0.004):
    rm=rowmetrics(page,x0,x1)
    active=[yy for yy in range(y0,y1) if rm[yy-60][0]>thr or rm[yy-60][1]>thr]
    segs=[]
    for i in active:
        if segs and i-segs[-1][1]<=gap+1: segs[-1][1]=i
        else: segs.append([i,i])
    return [[a,b] for a,b in segs if b-a>=1]
if __name__=='__main__':
    for group,name,page,layout in b.PRODUCTS:
        if isinstance(layout,tuple): continue
        if layout.startswith('G'): continue
        x0,y0,x1,y1=b.rect_for(page,layout)
        bar_y = 52
        if layout in ('LB','RB'): bar_y = b.bottom_bar(page,layout[0]) or 680
        elif layout in ('L','R'): bar_y = 52
        elif layout in ('LT','RT'): bar_y = 52
        elif layout=='FULL': bar_y=52
        # find bar height end: assume 40
        rs=runs(page,x0,x1,bar_y+42,bar_y+130)
        print('p%03d %-5s %-40s bar=%s runs_after_bar=%s'%(page,layout,name[:40],bar_y,rs))
