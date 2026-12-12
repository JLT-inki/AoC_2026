import sys

def main() -> int:
    U, D, L, R = -1, 1, -1j, 1j

    DIRS = {'|':{U,D}, '-':{L,R}, 'F':{D,R}, '7':{D,L},
            'L':{U,R}, 'J':{U,L}, '.':{U,D,L,R}, '#':{}}

    COST = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13,'.':0}

    G = {r+c*1j: {r+c*1j+d for d in DIRS[x]}
            for r, l in enumerate(open('input.txt'))
            for c, x in enumerate(l.strip())}

    for part in 1, 2:
        prev = {}
        while prev != G:
            prev = G.copy()

            for p in G:
                if len(G[p]) == 2: continue

                G[p] = {q for q in G[p] if q in G and p in G[q]}
                done = {q for q in G[p] if len(G[q]) == 2}

                if len(done) == 2:
                    G[p] = done

                if len(done) == 1 and part == 2:
                    a, (b,) = p, done
                    while len(G[b]) == 2:
                        a, (b,) = b, G[b] - {a}

                    G[p] -= {b}

        result = int(sum(COST[d] * (1 + p.real + p.imag*1000)
                      for p in G for d in DIRS
                      if DIRS[d] == {q-p for q in G[p]}))
        print("Task {t}: {x}".format(t = part, x = result))

    return 0


if __name__ == "__main__":
    sys.exit(main())
