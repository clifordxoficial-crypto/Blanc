import sys
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.references')
sys.path.insert(0,'/opt/dgvibe-data/projects/site-como-catalogo-kam9/.pdf-research')
import build_mozzer_gallery as b
from rows import bands
want=set(int(x) for x in sys.argv[1:])
for group,name,page,layout in b.PRODUCTS:
    if page not in want: continue
    x0,y0,x1,y1=b.rect_for(page,layout)
    bs=bands(page,x0,x1,y0,y1,thresh=246,minrun=2,gap=6)
    print('p%03d %-6s %-40s rect=%s bands=%s'%(page,str(layout)[:6],name[:40],(x0,y0,x1,y1),bs))
