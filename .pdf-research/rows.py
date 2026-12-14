import subprocess, sys, re
from pathlib import Path
ROOT=Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC=ROOT/'.pdf-research'/'moz-pages'
def bands(page, x0, x1, y0=150, y1=1320, thresh=248, minrun=3, gap=8):
    w=x1-x0; h=y1-y0
    raw=subprocess.run(['convert',str(SRC/('p%03d.jpg'%page)),'-crop','%dx%d+%d+%d'%(w,h,x0,y0),'+repage','-colorspace','Gray','-resize','%dx%d!'%(min(500,w),h),'-depth','8','gray:-'],capture_output=True,check=True).stdout
    rw=min(500,w)
    rows=[]
    for yy in range(h):
        row=raw[yy*rw:(yy+1)*rw]
        # count pixels darker than thresh
        dark=sum(1 for p in row if p<thresh)
        rows.append(dark/rw)
    # content bands: rows with >0.3% nonwhite, close gaps <gap
    active=[y0+i for i,v in enumerate(rows) if v>0.004]
    segs=[]
    for i in active:
        if segs and i-segs[-1][1]<=gap:
            segs[-1][1]=i
        else:
            segs.append([i,i])
    segs=[s for s in segs if s[1]-s[0]>=minrun]
    return segs
if __name__=='__main__':
    page=int(sys.argv[1]); x0=int(sys.argv[2]); x1=int(sys.argv[3])
    print(bands(page,x0,x1))
