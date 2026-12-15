"""Small exact checks for Universal conjugacy of minimal homeomorphisms.

Python 3.10+, standard library. These tests exercise the finite identities.
The topological, limiting, and measurable arguments are in paper.pdf.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial

S = tuple(permutations(range(3)))
mul = {(a,b): S.index(tuple(S[a][S[b][i]] for i in range(3)))
       for a,b in product(range(6), repeat=2)}
assert S[0] == (0,1,2)
assert any(mul[x,y] != mul[y,x] for x,y in mul)


def left(g, x):
    return tuple(mul[a,b] for a,b in zip(g,x,strict=True))


def blocks(u, k):
    return Counter(tuple(u[i:i+k]) for i in range(len(u)-k+1))


def splits(total, n):
    if n == 1:
        yield (total,)
        return
    for x in range(total+1):
        for y in splits(total-x,n-1):
            yield (x,)+y


def clopen_transport():
    # Integral units with reserve 61 at each vertex and total dust at most 6.
    # Enumerate every rooted tree of size <=5 up to increasing relabeling.
    count=0
    reserve=61
    for n in range(1,6):
        for parents in product(*(range(i) for i in range(1,n))):
            par=(None,)+parents
            for total in range(7):
                for d,e in product(tuple(splits(total,n)),repeat=2):
                    excess=[x-y for x,y in zip(d,e)]
                    sent=[0]*n
                    received=[0]*n
                    for i in range(n-1,0,-1):
                        j=par[i]
                        flow=excess[i]
                        assert abs(flow)*10<reserve
                        excess[j]+=flow
                        if flow>=0:
                            sent[i]+=flow
                            received[j]+=flow
                        else:
                            sent[j]-=flow
                            received[i]-=flow
                    assert excess[0]==0
                    for i in range(n):
                        assert 10*(sent[i]+received[i])<3*reserve
                        out=reserve-e[i]-sent[i]
                        inc=reserve-d[i]-received[i]
                        assert out==inc and out>=0
                    count+=1
    print('Balanced clopen transport instances',count)


def skew_product_checks():
    # Sorting a block records the original positions of its ranked entries.
    # A permutation of ranks from one time to the next acts on the right.
    # Translation of the ambient block and translation of a repaired word act
    # on the left. The test uses noncommuting permutations.
    checked=0
    G=tuple(product(range(6),repeat=2))
    for sigma,g in product(G,repeat=2):
        for i in range(2):
            for j in range(3):
                assert S[left(sigma,g)[i]][j]==S[sigma[i]][S[g[i]][j]]
        for h in G:
            assert left(sigma,left(g,h))==left(left(sigma,g),h)
            checked+=1
    print('Equivariant skew and replacement identities',checked)


def coding_checks():
    # The first coordinate of each rational grid is the distance to K.
    codes = inverse = 0
    edges = set()
    for b,u in product((F(i,8) for i in range(9)),repeat=2):
        d=b+u
        for r,s in product(range(-3,4),repeat=2):
            if r==s==0:
                continue
            length=F(1,1)/max(2*abs(r),(abs(s)-r)/(F(1,2)+b))
            assert isinstance(length,F)
            a,t = F(1,2)+r*length,s*length
            assert 0<=a<=1 and abs(t)<=a+b
            assert a in (0,1) or abs(t)==a+b
            codes+=1
        for v in (F(i,8) for i in range(-8,9)):
            t=d*v
            h=t*abs(t)/d if d else F(0)
            assert h==d*v*abs(v)
            if h!=t:
                assert 0 < abs(h) < abs(t)
                edges.add(((b,u,d if v>0 else -d),(b,u,0)))
                inverse+=1
    fwd,bwd=defaultdict(set),defaultdict(set)
    for a,t in edges:
        fwd[a].add(t)
        bwd[t].add(a)
    assert {len(v) for v in fwd.values()}=={1}
    assert {len(v) for v in bwd.values()}=={2}
    print('Radial boundary checks',codes)
    print('Nonfixed signed-square samples', inverse)
    print('Finite endpoint incidence pairs',len(edges))


def marked_motions():
    total=0
    for s in range(1,21):
        edges=set()
        for j in range(s):
            a=-1+F(2*j,s)
            center=a+F(1,s)
            b=center+F(1,s)
            for v in (F(r,8) for r in range(-8,9)):
                z=center+v/s
                h=center+v*abs(v)/s
                assert abs(h-z) <= F(2,s)
                if abs(v) in (0,1):
                    assert z==h
                elif v<0:
                    assert a<z<h<center
                    edges.add((a,center))
                else:
                    assert center<h<z<b
                    edges.add((b,center))
                total+=1
        starts=Counter(a for a,b in edges)
        ends=Counter(b for a,b in edges)
        assert not set(starts).intersection(ends)
        assert len(edges)==2*s
        assert list(starts.values()).count(1)==2
        assert set(ends.values())=={2}
        # In a fixed finite normalized fiber, the graph is exactly one path.
        nodes=sorted(set(starts).union(ends))
        assert len(nodes)==2*s+1
        assert all((a,b) in edges or (b,a) in edges for a,b in zip(nodes,nodes[1:]))
    print('Marked motion checks',total)


def visits_and_powers():
    # A finite sequence of sample times, not actual return times.
    marks=[1+(m-1)%20 for m in range(1,101)]
    gaps=[factorial(m)**2+s for m,s in enumerate(marks,start=1)]
    visits=0
    for m,(s,n) in enumerate(zip(marks,gaps),start=1):
        assert (n-s) % factorial(m)==0
        if m<10:
            continue
        assert n > gaps[m-2]
        for i,j in product(range(-12,13),repeat=2):
            for sign in (1,-1):
                a=sign*n+i-j
                first={i,a+j}
                second={t-a for t in first}
                assert second=={i-a,j}
                assert a+j-i==sign*n
                assert (a>0)==(sign>0)
                visits+=1
    power=divisibility=signs=0
    for p,q in product(range(-20,21), repeat=2):
        if not p*q:
            continue
        times=[n for n,s in zip(gaps[20:],marks[20:]) if s==abs(p)]
        assert len(times)==4
        for n in times:
            assert n%p==0
            assert (p%q==0 and q%p==0 and p*q>0) == (p==q)
            power+=1
            for speed in (1,2,3):
                assert (q*(n//p)*speed>0)==(p*q>0)
                signs+=1
            for a in times:
                assert (a%q==0) == (p%q==0)
                divisibility+=1
    print('Orbit-inclusion residue tests',divisibility)
    print('Signed visit changes',visits)
    print('Integer power tests',power)
    print('Speedup sign tests',signs)


def cyclic_counts(word, k):
    return blocks(word+word[:k-1], k)


def cut_and_interpolation_checks():
    # A start belongs to the column containing its first letter. Compare
    # a whole cyclic word with independent column counts at every boundary.
    separation = 0
    for n in range(5, 14):
        for H in range(2, min(6, n) + 1):
            for mask in range(1, 1 << n):
                cuts = [i for i in range(n) if mask >> i & 1]
                gaps = [y-x for x,y in zip(cuts, cuts[1:]+[n+cuts[0]])]
                if min(gaps)<H:
                    continue
                if any(all(min(abs(j-x), n-abs(j-x))>=H for x in cuts)
                       for j in range(n)):
                    continue
                assert all(H <= l <= 2*H-1 for l in gaps)
                separation += 1
    print('Maximal separated subsets of cyclic intervals',separation)

    comparisons = mixtures = 0
    # The three options have proportions 1/2, 1/3, 1/6. Offsets rotate
    # the option chosen on six copies of each column independently.
    choices=(0,0,0,1,1,2)
    for n in (2,3):
        for labels in product(range(2),repeat=n):
            prefix=[(a,1-a,a) for a in labels]
            col=[]
            for j in range(n):
                mid=[(0,)*(2+j),(1,)*(2+j),tuple(t%2 for t in range(2+j))]
                col.append([prefix[j]+v for v in mid])
            for k in range(1,5):
                target=Counter()
                for v in choices:
                    target.update(cyclic_counts(sum((c[v] for c in col),()),k))
                for offsets in product(range(6),repeat=n):
                    observed=Counter()
                    for r in range(6):
                        words=[c[choices[(r+s)%6]] for c,s in zip(col,offsets)]
                        by_column=Counter()
                        for j,piece in enumerate(words):
                            by_column.update(blocks(piece+prefix[(j+1)%n][:k-1],k))
                        whole=cyclic_counts(sum(words,()),k)
                        assert by_column==whole
                        observed.update(whole)
                        comparisons+=1
                    assert observed==target
                    mixtures+=1
    # If both prefixes are allowed to vary, splitting the columns in
    # equal proportions need not preserve the proposed pair distribution.
    separate=cyclic_counts((0,0,0,0),2)+cyclic_counts((1,1,1,1),2)
    swapped=cyclic_counts((0,0,1,1),2)+cyclic_counts((1,1,0,0),2)
    assert separate!=swapped
    print('Cyclic boundary comparisons',comparisons)
    print('Exact mixtures of column types',mixtures)
    print('Negative control with moving prefixes',separate!=swapped)


def rational_slice_checks():
    # Stationary binary pairs are parametrized by Pr(1)=x, Pr(01)=Pr(10)=y.
    # The projection keeps only x. Give the default law a small error in x.
    # Correct it with three nearby laws and prescribe the new y exactly.
    def pair(x,y):
        return (1-x-y,y,y,x-y)
    triangle=(pair(F(3,8),F(1,6)),pair(F(5,8),F(1,6)),pair(F(1,2),F(1,3)))
    delta=F(1,4)
    total=0
    for e,f,t in product(range(-4,5),repeat=3):
        x=F(1,2)+F(e,2000)
        y=F(1,4)+F(f,2000)
        target=F(1,4)+F(t,2000)
        a=(F(1,2)-(1-delta)*x)/delta
        b=(target-(1-delta)*y)/delta
        theta2=6*b-1
        theta1=(1-theta2)/2+4*(a-F(1,2))
        theta=(1-theta2-theta1,theta1,theta2)
        assert sum(theta)==1 and min(theta)>0
        out=tuple((1-delta)*p+delta*sum(q*w for q,w in zip(column,theta))
                  for p,column in zip(pair(x,y),zip(*triangle)))
        assert out==pair(F(1,2),target)
        assert out[2]+out[3]==F(1,2) and min(out)>0
        total+=1
    print('Exact rational projections with positive barycentric weights',total)


def entropy_marks():
    # A finite initial segment of the diagonal enumeration of (d,j).
    assignment={}
    for diagonal in range(2,24):
        for d in range(1,diagonal):
            j=diagonal-d
            s=d
            while s in assignment:
                s+=d
            assignment[s]=j
    masks=tuple(product((0,1),repeat=6))
    count=0
    for d in range(1,17):
        chosen=[next(s for s,j in assignment.items() if j==i and s%d==0)
                for i in range(1,7)]
        for a,b in product(masks,repeat=2):
            left_tags=[2*s+a[assignment[s]-1] for s in chosen]
            right_tags=[2*s+b[assignment[s]-1] for s in chosen]
            assert (left_tags==right_tags)==(a==b)
            assert all(divmod(tag,2)==(s,bit) for tag,s,bit in zip(left_tags,chosen,a))
            count+=1
    print('Power-restricted entropy mark comparisons',count)


# Auxiliary tests retained for comparison with preliminary word constructions.
def separated_cuts():
    # Cyclic lists with six old cuts. Only maximal separated subsets are tested.
    # The circumference is taken at least as large as the separation radius.
    count=0
    masks=[tuple(i for i in range(6) if m>>i&1) for m in range(1,64)]
    for h in (1,2):
        for widths in product((h,2*h,3*h),repeat=6):
            period=sum(widths)
            points=[sum(widths[:i]) for i in range(6)]
            for H in (3*h,4*h,6*h):
                adj=[{j for j,y in enumerate(points) if i!=j and
                      min(abs(x-y),period-abs(x-y))<H}
                     for i,x in enumerate(points)]
                for mask in masks:
                    if any(not adj[i].isdisjoint(mask) for i in mask):
                        continue
                    if any(adj[i].isdisjoint(mask) for i in range(6) if i not in mask):
                        continue
                    pos=[points[i] for i in mask]+[period+points[mask[0]]]
                    assert all(H<=b-a<=2*H+3*h<=3*H for a,b in zip(pos,pos[1:]))
                    count+=1
    print('Maximal separated cut systems',count)


def word_repair():
    # For every possible left and right trim length up to the old gap bound,
    # count how many k-block starts could change, before and after splicing.
    bounds=0
    for i,h in product(range(1,9),range(1,11)):
        H=(20*h+4*i)*2**(i+1)+1
        for left_gap,right_gap in product(range(3*h),repeat=2):
            trim=left_gap+h+right_gap
            q,r=divmod(trim,h)
            padding=[h+r]+[h]*(q-1)
            assert h<=trim<=7*h
            assert sum(padding)==trim and all(h<=s<=3*h for s in padding)
            for n in (H,H+1,3*H):
                for k in range(1,i+1):
                    common=max(n-trim-k+1,0)
                    moved=2*(n-k+1-common)
                    assert moved<=14*h+2*i
                    assert moved*2**(i+1)<n
                    bounds+=1
    # Test the occurrence counts with explicit binary words on small buffers.
    edits=0
    for old in product(range(2),repeat=9):
        for l,r in product(range(3),range(1,4)):
            new=old[l:len(old)-r]+(0,)*(l+r)
            for k in range(1,5):
                a,b=blocks(old,k),blocks(new,k)
                assert (a-b).total()+(b-a).total()<=2*(l+r)
                edits+=1
    print('Column repair and tolerance bounds',bounds)
    print('Explicit binary word repairs',edits)


def auxiliary_translated_words():
    word = [(0,)]
    translation_checks = frequency_checks = 0
    lengths = []
    alignments = 0
    for m in (1,2):
        translations = tuple(product(range(6), repeat=m))
        distinct = [[left(g,x) for x in word] for g in translations]
        pieces = [p for p in distinct for _ in range(3)]
        output = [x for p in distinct for x in p+p+[(0,)*m]+p]
        lifted = [x+(0,) for x in output]
        assert [x[:-1] for x in lifted[:len(word)]] == word
        assert len(lifted) == (3*len(word)+1)*6**m
        lengths.append(len(lifted))
        for h in translations:
            assert {left(h,g) for g in translations} == set(translations)
            for j in range(m):
                for v in range(3):
                    for g in translations:
                        assert S[mul[h[j],g[j]]][v] == S[h[j]][S[g[j]][v]]
                        translation_checks += 1
        w=len(word)
        for h in translations:
            row = [left(h,x[:-1]) for x in lifted]
            for j in range(len(translations)):
                start=j*(3*w+1)
                assert row[start:start+w] == row[start+w:start+2*w]
                assert row[start+2*w] == h
                assert row[start+w:start+2*w] == row[start+2*w+1:start+3*w+1]
            for radius in range(min(3,(w+1)//2)):
                for lag in (w,w+1):
                    matches = sum(row[i-radius:i+radius+1]==row[i+lag-radius:i+lag+radius+1]
                                  for i in range(radius,len(row)-radius-lag))
                    assert matches >= len(translations)*(w-2*radius)
                    alignments += 1
            for k in range(1, min(5,w)+1):
                internal = Counter()
                for piece in pieces:
                    internal.update(blocks(piece,k))
                all_blocks = blocks(row,k)
                assert internal <= all_blocks
                omitted = (all_blocks-internal).total()
                assert omitted <= (k-1)*len(pieces)+len(translations)
                assert F(omitted, len(row)) <= F(k,w)
                frequency_checks += 1
        word = lifted
    print('Word lengths after two extensions', lengths)
    print('Left action identities',translation_checks)
    print('Internal frequency comparisons',frequency_checks)
    print('Repeated-window lower bounds',alignments)



if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled.')
    clopen_transport()
    cut_and_interpolation_checks()
    rational_slice_checks()
    skew_product_checks()
    coding_checks()
    marked_motions()
    visits_and_powers()
    entropy_marks()
    print('Supplementary tests for alternative finite word constructions')
    separated_cuts()
    word_repair()
    auxiliary_translated_words()
