import subprocess, sys
from pathlib import Path
ROOT=Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC=ROOT/'.pdf-research'/'moz-pages'
def prof(page,x0,x1,y0,y1,w=300):
    h=y1-y0
    raw=subprocess.run(['convert',str(SRC/('p%03d.jpg'%page)),'-crop','%dx%d+%d+%d'%(x1-x0,h,x0,y0),'+repage','-resize','%dx%d!'%(w,h),'-depth','8','rgb:-'],capture_output=True,check=True).stdout
    rows=[]
    for yy in range(h):
        base=yy*w*3
        dark=0; sat=0
        for xx in range(w):
            r=raw[base+xx*3]; g=raw[base+xx*3+1]; b=raw[base+xx*3+2]
            lum=(r*299+g*587+b*114)//1000
            if lum<238: dark+=1
            if max(r,g,b)-min(r,g,b)>45 and lum<245: sat+=1
        rows.append((dark/w, sat/w))
    # print runs where dark>0 with gaps
    active=[i+y0 for i,v in enumerate(rows) if v[0]>0.008]
    segs=[]
    for i in active:
        if segs and i-segs[-1][1]<=3: segs[-1][1]=i
        else: segs.append([i,i])
    print('segs', [(a,b,b-a+1) for a,b in segs if b-a>=1])
    # find sat threshold transitions
    satrows=[i+y0 for i,v in enumerate(rows) if v[1]>0.015]
    ssegs=[]
    for i in satrows:
        if ssegs and i-ssegs[-1][1]<=4: ssegs[-1][1]=i
        else: ssegs.append([i,i])
    print('sat ', [(a,b,b-a+1) for a,b in ssegs if b-a>=2])
if __name__=='__main__':
    page=int(sys.argv[1]); prof(page,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
