import sys

def main() -> int:
    def press(d, b):
        match [*b][1:-1]:
            case [A]:      return d * 10 + int(A)
            case ['*', A]: return d * int(A)
            case ['/', A]: return d // int(A)
            case ['b',*_]: return d // 10
            case ['o',*_]: return int(oct(d)[2:])
            case [A,*_,B]: return int(str(d).replace(A,B))

    btns = open('./input.txt').read().split()
    todo, seen = {0}, {0}

    for i in range(100):
        if i == 3: print("Task 1: {d}".format(d = sum(seen)))
        if i == 99: print("Task 2: {d}".format(d = sum(seen)))
        todo = {press(t, b) for t in todo for b in btns
                            if press(t, b) <= 9999} - seen
        seen |= todo

    return 0


if __name__ == "__main__":
    sys.exit(main())