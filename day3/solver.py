import sys

def main() -> int:
    T = {(x,y) for x,r in enumerate(open('input.txt'))
               for y,c in enumerate(r) if c == '#'}
    S = [ a==c for a,b in T for c,d in T-{(a,b)}
               if {(a+d-b,b+a-c), (c+d-b,d+a-c)}<T]

    print("Task 1: {d1}\nTask2: {d2}".format(d1=sum(S)//2, d2=len(S)//4))

    return 0


if __name__ == "__main__":
    sys.exit(main())
