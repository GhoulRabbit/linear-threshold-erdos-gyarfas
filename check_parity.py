"""Small finite checks for the strict-improvement templates and the reserve counts."""
from itertools import combinations
from math import comb

def seed(v,s,m,h):
    edges=list(combinations(range(v),2))
    labels={e:{("private",e,j) for j in range(s)} for e in edges}
    if v==3:
        for e in [(0,1),(0,2)]:
            labels[e].pop()
            labels[e].add("red")
    else:
        assert s==1
        for e in [(0,1),(0,2)]:labels[e]={"red"}
        labels[(1,2)]={"blue"}
        if v==4:
            labels[(0,3)]={"blue"}
        else:
            for e in [(0,3),(0,4)]:labels[e]={"green"}
            labels[(3,4)]={"blue"}
    lower=set()
    actual={(x,c) for e in edges for x in e for c in labels[e]}
    orders=set()
    for r in range(1,len(edges)+1):
        for I in combinations(edges,r):
            V=set().union(*I)
            C=set().union(*(labels[e] for e in I))
            sig=len(V)+len(C)-s*r
            assert sig>=2
            if sig==2:
                orders.add(len(V))
                if len(V)<m:lower.update((x,c) for x in V for c in C)
                else:assert len(V)%h==1
    assert len(lower)==2*s*len(edges)-1
    print('seed',v,'s',s,'actual',len(actual),'low',len(lower),'tight orders',sorted(orders))

for s in [1,2,3,10,50]:seed(3,s,3,2)
seed(4,1,4,3)
seed(5,1,5,4)
for s in range(2,101):
    b=3*s-4
    for m in range(3,501):
        missing=3*s-2 if m==3 else (m-2)*(s*comb(m,2)-m)
        assert missing-(b-1)>=m
print("reserve estimates checked for s=2..100 and m=3..500")
for p in range(5,300,2):
    for d in range(3,p):
        cap=p-2 if d==3 else p-d+1
        if d==3:assert cap%2==1
        assert cap+(d-1)<=p
        for a in range(cap+1,p):
            if d==3:assert a%2==0
            else:assert 1<=p-a<=d-2
print("order and reserve ranges checked at odd p=5..299")

def fragments(labels):
    orders=set()
    small=set()
    marked=set()
    for r in range(1,len(labels)+1):
        for I in combinations(labels,r):
            V=set().union(*I)
            C={labels[e] for e in I}
            sigma=len(V)+len(C)-r
            assert sigma>=2
            if sigma!=2: continue
            orders.add(len(V))
            pairs={(v,c) for v in V for c in C}
            marked.update(pairs)
            if len(V)<=3: small.update(pairs)
    assert len(small)==2*len(labels)-1
    return orders,small,marked

def attachments():
    base={(0,1):0,(0,2):0,(1,2):1,(0,3):1,(1,3):2,(2,3):3}
    orders,small,marked=fragments(base)
    assert orders=={2,3,4} and len(marked-small)==5
    for v,c in sorted(marked-small):
        graph=dict(base)
        graph[v,4]=graph[v,5]=4
        graph[4,5]=c
        orders,low,all_pairs=fragments(graph)
        assert orders=={2,3,4,6}
        assert (v,c) in low and low-small=={(v,c),(v,4),(4,4),(5,4),(4,c),(5,c)}
        for j,edge in enumerate(combinations(range(6),2),5):
            if edge not in graph: graph[edge]=j
        orders,low,all_pairs=fragments(graph)
        assert orders=={2,3,4,6} and (v,c) in low
    print("all five K4 attachments checked before and after completion")

attachments()
