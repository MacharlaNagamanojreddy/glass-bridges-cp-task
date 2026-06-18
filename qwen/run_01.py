import sys


def solve_case(a):
    n = len(a)
    ans = 0
    for l in range(n):
        mx = a[l]
        for r in range(l + 1, n):
            if a[r] > mx:
                mx = a[r]
            if mx < (a[l] ^ a[r]):
                ans += 1
    return ans


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    pos = 1
    out = []
    for _ in range(t):
        n = data[pos]
        pos += 1
        a = data[pos : pos + n]
        pos += n
        out.append(str(solve_case(a)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
