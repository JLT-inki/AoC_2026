import sys

def main() -> int:
    f = lambda line: next(p for p in range(1, len(line)+1)
        if all(len({*line[q::p],'?'})<3 for q in range(p)))

    lines = open('input.txt').read().split()

    print("Task 1: {d1}\nTask2: {d2}".format(
        d1=sum(map(f, lines)), d2=f(''.join(lines))))

    return 0


if __name__ == "__main__":
    sys.exit(main())
