import sys

def main() -> int:
    N = [int(n) for n in open('./input.txt')]
    a,b,c,*_,x,y,z = sorted(set(N), key=N.count)

    print("Task 1: {d1}\nTask2: {d2}".format(d1=x*y*z, d2=a*b*c))

    return 0


if __name__ == "__main__":
    sys.exit(main())
