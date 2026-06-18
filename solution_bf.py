import sys


def solve_case(a):
    n = len(a)
    ans = 0
    for l in range(n):
        interior_max = -1
        for r in range(l + 1, n):
            if interior_max < (a[l] ^ a[r]):
                ans += 1
            if a[r] > interior_max:
                interior_max = a[r]
    return ans


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    pos = 1
    out = []
    for _ in range(t):
        n = data[pos]
        pos += 1
        a = data[pos : pos + n]
        pos += n
        out.append(str(solve_case(a)))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
