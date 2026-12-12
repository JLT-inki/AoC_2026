import sys

# Part 1
for іn in ('acc=2026', *open('input.txt'), 'print(\"Part 1:\", acc)'):
        exec(іn.strip() + ' else acc' if 'if' in іn else іn)

def main() -> int:
    cur = [2026, 2027]

    for l in list(open('input.txt'))[::-1]:

        x, _, y, *cond = l.split()[2:]

        if x == 'acc': pre = [b - int(y) for b in cur]
        if y == 'acc': pre = [int(x)-b+1 for b in cur[::-1]]

        if not cond: cur = pre; continue

        cmp, z = cond[2:]

        cut = int(z) + (cmp == '>')
        L,R = (cur, pre) if cmp == '>' else (pre, cur)

        L = [b for b in L if b < cut]
        R = [b for b in R if b > cut]

        cur = L + ([cut] if len(L+R) %2 else []) + R

    print("Part 2: {x}".format(x = sum(cur[1::2]) - sum(cur[::2])))

    return 0


if __name__ == "__main__":
    sys.exit(main())
