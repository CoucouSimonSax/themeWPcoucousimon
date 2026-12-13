import math, random, sys
W,H=461.85,232.25; CX,CY=W/2,H/2
PAL=["#73e4e4","#44dada","#1fd0d2","#06c6c9","#00b6bd","#00a4ac","#009aa3"]
def circ(a,b,c):
    ax,ay=a;bx,by=b;cx,cy=c
    d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    if abs(d)<1e-9:return None
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    return ux,uy,(ax-ux)**2+(ay-uy)**2
def delaunay(P):
    n=len(P);M=1e5
    pts=P+[(-M,-M),(M,-M),(0,M)]
    T=[(n,n+1,n+2)]
    for i in range(n):
        p=pts[i];bad=[];
        for t in T:
            c=circ(*[pts[k] for k in t])
            if c and (p[0]-c[0])**2+(p[1]-c[1])**2<c[2]:bad.append(t)
        edges={}
        for t in bad:
            for e in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
                k=tuple(sorted(e));edges[k]=edges.get(k,0)+1
        T=[t for t in T if t not in bad]
        for e,c in edges.items():
            if c==1:T.append((e[0],e[1],i))
    return [t for t in T if max(t)<n]
def minang(a,b,c):
    def ang(p,q,r):
        v1=(q[0]-p[0],q[1]-p[1]);v2=(r[0]-p[0],r[1]-p[1])
        return math.degrees(math.acos(max(-1,min(1,(v1[0]*v2[0]+v1[1]*v2[1])/(math.hypot(*v1)*math.hypot(*v2))))))
    return min(ang(a,b,c),ang(b,a,c),ang(c,a,b))
def build(seed,counts):
    rnd=random.Random(seed)
    # grille décalée, centrée, pour que le centre soit un sommet
    pts=[];s=46
    for j in range(-4,5):
        for i in range(-6,7):
            x=CX+i*s+(s/2 if j%2 else 0)+rnd.uniform(-14,14)
            y=CY+j*s*0.87+rnd.uniform(-12,12)
            if i==0 and j==0:x,y=CX,CY
            pts.append((x,y))
    T=delaunay(pts)
    items=[]
    for t in T:
        a,b,c=[pts[k] for k in t]
        if minang(a,b,c)<25:continue
        g=((a[0]+b[0]+c[0])/3,(a[1]+b[1]+c[1])/3)
        d=math.hypot((g[0]-CX)/W*2,(g[1]-CY)/H*2)
        items.append((d*(0.75+0.5*rnd.random()),t,g,(a,b,c)))
    items.sort(key=lambda x:x[0])
    return items
def svg(items,k):
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" focusable="false" aria-hidden="true">']
    for r,(d,t,g,tri) in enumerate(items[:k]):
        dx,dy=g[0]-CX,g[1]-CY;dist=math.hypot(dx,dy) or 1
        push=0.28*dist  # l'explosion : chaque éclat s'écarte du centre
        ox,oy=dx/dist*push,dy/dist*push
        # teinte : plus clair au centre, plus profond au bord
        ci=min(len(PAL)-1,int(d*len(PAL)*1.1+ (hash((round(g[0]),round(g[1])))%3)*0.4))
        pts=" ".join(f"{x+ox:.2f} {y+oy:.2f}" for x,y in tri)
        out.append(f'<polygon points="{pts}" fill="{PAL[ci]}"/>')
    out.append('</svg>');return "".join(out)
if __name__=="__main__":
    counts=[3,10,24]
    seed=int(sys.argv[1]);it=build(seed,counts)
    names=["acoustique","sax","djsax"]
    for n,k in zip(names,counts):
        open(f"{sys.argv[2]}/eclat-{n}.svg","w").write(svg(it,k))
    print(len(it))
