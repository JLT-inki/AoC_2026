import sys

def main() -> int:
    c = 'oygbvr'
    d = lambda a, b: 6-(c.index(a)-c.index(b))%6

    p = open('./input.txt').read().strip()
    print("Task 1: {d1}\nTask2: {d2}".format(d1=sum(map(d, 'r' + p, p)),
        d2=min(map(c.index, p)) + len(p) * 6 - 5))

    return 0

if __name__ == "__main__":
    sys.exit(main())
