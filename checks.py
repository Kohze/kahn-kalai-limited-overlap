"""Reproduce the local checks. Python 3.10+, standard library. No network."""
from itertools import product, combinations
from math import log, log1p, exp, expm1, prod
from random import Random

def bits(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]

def check(n, gates, p, price):
    # A gate is the monotone DNF of a nonempty tuple of positive bit masks.
    states = range(1 << n)
    q = [1-v for v in p]
    c = [-v*log(v)/u for u,v in zip(p,q)]
    prob = [prod(p[i] if x>>i&1 else q[i] for i in range(n)) for x in states]
    masks = [sum(1<<i for i in range(n) if any(t>>i&1 for t in gate)) for gate in gates]
    ok = [[any(x&t == t for t in gate) for x in states] for gate in gates]
    f = [all(g[x] for g in ok) for x in states]
    mass = sum(prob[x] for x in states if f[x])
    w = [c[i]*sum(prob[x] for x in states if f[x] and not f[x&~(1<<i)])/mass for i in range(n)]
    M = 0
    for j,u in enumerate(masks):
        intersections = {u&v for k,v in enumerate(masks) if k != j and u&v}
        # Only inclusion-maximal intersections are needed.
        M = max(M,sum(sum(prod(1/q[k] for k in bits(s) if k!=i) for i in bits(s))
                      for s in intersections if not any(s!=t and s&t==s for t in intersections)))
    cert = max(min(t.bit_count() for t in gate) for gate in gates)
    assert cert*price<1
    a = -expm1(-cert*price)
    rho = a*(-log(a))/((1-a)*price*cert)
    lam = 1/(1/rho+price*M/min(c))
    H = sum(1<<i for i in range(n) if w[i]>=price*lam)
    eps = price*lam*M/min(c)
    light = sum(w[i] for i in range(n) if not H>>i&1)
    charged = 0
    chosen = H
    for j,u in enumerate(masks):
        v = u & ~H
        clean = [x for x in states if f[x] and all(g[x&~v] for k,g in enumerate(ok) if k!=j)]
        assert sum(prob[x] for x in clean)/mass >= 1-eps-1e-10
        b = sum(prob[x] for x in states if not ok[j][x|H])
        charged += (1-eps)*(-b*log(b)/(1-b) if b else 0)
        if -log1p(-b) > cert*price:
            chosen |= min(gates[j],key=int.bit_count)
    assert light+1e-10>=charged
    def cost(J):
        return price*J.bit_count()-log(sum(prob[x] for x in states if f[x|J]))
    value = min(cost(J) for J in states)
    assert value<=cost(chosen)+1e-10
    assert lam*cost(chosen)<=sum(w)+1e-10
    mixed = bool(H) and charged > 0 and M>0
    active = M>0 and charged>0 and eps<0.25
    return bool(H), bool(chosen & ~H), value*lam/sum(w), mixed, active

def main():
    count = high = extra = mixed = active = 0
    best = 0
    def run(*args):
        nonlocal count, high, extra, best, mixed, active
        h,e,r,m,a = check(*args)
        mixed += int(m)
        active += int(a)
        count += 1
        high += int(h)
        extra += int(e)
        best = max(best,r)
    # All antichains of nonempty clauses on four bits except the empty formula.
    families = 0
    for size in range(1,7):
        for edges in combinations(range(1,16),size):
            if any(u&v in (u,v) for u,v in combinations(edges,2)):
                continue
            families += 1
            g = [tuple(1<<i for i in bits(u)) for u in edges]
            for p,price in product(([.5]*4,[.12,.39,.61,.8]),(.002,.07,.29)):
                run(4,g,p,price)
    assert families==166
    print("Nonconstant monotone functions on four bits:",families)
    rng = Random(37826)
    for _ in range(900):
        n = rng.randint(3,7)
        gates = []
        for j in range(rng.randint(1,5)):
            u = rng.randint(1,(1<<n)-1)
            opts = [t for t in range(1,u+1) if t&u==t]
            gates.append(tuple(rng.choices(opts,k=rng.randint(1,5))))
        run(n,gates,[rng.uniform(.08,.92) for i in range(n)],rng.choice([.0001,.01,.08,.14]))
    # Two ORs sharing one bit, sometimes with a separate forced bit or a
    # required bit built into one gate. Keep the low-coordinate test active.
    for _ in range(250):
        gates = [(1,2,4,8),(8,16,32,64)]
        mode = rng.randrange(3)
        if mode==1:
            gates.append((128,))
        if mode==2:
            gates[0] = tuple(t|128 for t in gates[0])
        run(8,gates,[rng.uniform(.69,.86) for i in range(8)],rng.uniform(.003,.018))
    # A case with no high coordinates and one paid certificate.
    # Split an OR into two disjoint mandatory ORs as a single gate.
    run(6,[(9,10,12,17,18,20,33,34,36)],[.5]*6,.13)
    # Exact one-clause equality.
    run(4,[(1,2,4,8)],[.5]*4,-log1p(-.5**4))
    print("Checks passed:",count,"with high coordinates:",high,"with extra certificate pins:",extra)
    print("Overlap and positive residual charge, with high pins:",mixed,"with loss under 25%:",active)
    assert mixed and active and extra
    print("Maximum lambda times optimum divided by W:",round(best,12))
    print("Dual tribes lower bound for K(C) divided by exp(C)")
    for C in (10,30,100,300):
        p = C**-2
        ell = int((C-1/C)*(1-p)/p)
        a = exp(ell*log1p(-p))
        D = -log1p(-a)
        actual = ell*p/(1-p)*a/(1-a)/D
        assert actual <= C and 1 <= ell <= C**3
        print("C=%3d width=%8d B/D=%.7f exp(-C)/D=%.9f"%(C,ell,actual,exp(-C)/D))

if __name__ == "__main__":
    main()
