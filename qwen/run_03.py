import sys


def solve_case(a):
    n = len(a)
    ans = 0
    for i in range(n):
        for j in range(i + 1, n):
            if max(a[i], a[j]) < (a[i] ^ a[j]):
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
