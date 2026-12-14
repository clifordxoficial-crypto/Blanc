import sys
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.references')
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.pdf-research')
import build_mozzer_gallery as b
from rows import bands
for group,name,page,layout in b.PRODUCTS:
    x0,y0,x1,y1=b.rect_for(page,layout)
    bs=bands(page,x0,x1,y0,y1,thresh=248,minrun=2,gap=8)
    # trim trailing small bands separated by gap>=8
    trimmed=y1; removed=[]
    while len(bs)>=2:
        last=bs[-1]; prev=bs[-2]
        h=last[1]-last[0]
        gap=last[0]-prev[1]
        if gap>=8 and h<=150:
            removed.append((last[0],last[1]))
            trimmed=prev[1]+6
            bs=bs[:-1]
        else:
            break
    if removed:
        print('p%03d %-6s %-42s y1 %d->%d removed %s'%(page,layout,name[:42],y1,trimmed,removed))
