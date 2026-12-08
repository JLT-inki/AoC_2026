import sys

def main() -> int:
    seed, *nums = (line.split()[-1] for line in open('./input.txt'))
    start, length = map(int, nums)

    def letter(p, l=len(seed)):
        while p > l:
            p = p - l
            c = round((2*p) ** 0.5)
            p = c * (c+1) // 2 - p + c

        return seed[p - 1]

    for start in start, start+100000000000000:
        print(''.join(map(letter, range(start, start+length))))

    return 0


if __name__ == "__main__":
    sys.exit(main())
