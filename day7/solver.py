import sys

def main() -> int:
    C, P, Z = lambda s: complex(*eval(s)), {}, 'ZZZZZ'

    for line in [*open('./input.txt'), 'SHOVEL', 'X']:
        match line.split():
            case a,_,_,c:     E = {a: 1,       Z: C(c)}
            case a,_,c,_,b:   E = {a: 1, b:-1, Z: C(c)}
            case a,_,_,b,_,c: E = {a: 2, b:-1, c:-1}
            case a,:          E = {a:-1}

        while (p := min(E, default=Z)) < Z:
            F = P.setdefault(p, E)
            E = {q: v for q in E | F if q != p and (
                    v := E.get(q, 0) - F.get(q, 0) * E[p] / F[p])}

        if line in ('SHOVEL'):
            print("Task 1: {x},{y}".format(
                x=int(E[Z].real), y = int(E[Z].imag)))
        if line in ('X'):
            print("Task 2: {x},{y}".format(
                x=int(E[Z].real), y = int(E[Z].imag)))

    return 0


if __name__ == "__main__":
    sys.exit(main())
