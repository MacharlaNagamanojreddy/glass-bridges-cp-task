import sys
from array import array


LOG = 20


def solve_case(a):
    n = len(a)
    if n < 2:
        return 0

    prev_ge = [0] * n
    st = []
    for i, x in enumerate(a):
        while st and a[st[-1]] < x:
            st.pop()
        prev_ge[i] = st[-1] if st else 0
        st.append(i)

    next_g = [n - 1] * n
    st.clear()
    for i in range(n - 1, -1, -1):
        x = a[i]
        while st and a[st[-1]] <= x:
            st.pop()
        next_g[i] = st[-1] if st else n - 1
        st.append(i)

    left = array("i", [0])
    right = array("i", [0])
    cnt = array("i", [0])
    roots = [0] * (n + 1)

    append_left = left.append
    append_right = right.append
    append_cnt = cnt.append

    def insert(root, value):
        append_left(left[root])
        append_right(right[root])
        append_cnt(cnt[root] + 1)
        new_root = len(cnt) - 1
        old = root
        cur = new_root
        for bit in range(LOG - 1, -1, -1):
            if (value >> bit) & 1:
                child = right[old]
                append_left(left[child])
                append_right(right[child])
                append_cnt(cnt[child] + 1)
                nxt = len(cnt) - 1
                right[cur] = nxt
            else:
                child = left[old]
                append_left(left[child])
                append_right(right[child])
                append_cnt(cnt[child] + 1)
                nxt = len(cnt) - 1
                left[cur] = nxt
            old = child
            cur = nxt
        return new_root

    for i, x in enumerate(a):
        roots[i + 1] = insert(roots[i], x)

    bits = range(LOG - 1, -1, -1)
    left_arr = left
    right_arr = right
    cnt_arr = cnt

    def count_xor_greater(root_r, root_l, x, limit):
        ans = 0
        ur = root_r
        ul = root_l
        for bit in bits:
            xb = (x >> bit) & 1
            if (limit >> bit) & 1:
                if xb:
                    ur = left_arr[ur]
                    ul = left_arr[ul]
                else:
                    ur = right_arr[ur]
                    ul = right_arr[ul]
            else:
                if xb:
                    take_r = left_arr[ur]
                    take_l = left_arr[ul]
                    ans += cnt_arr[take_r] - cnt_arr[take_l]
                    ur = right_arr[ur]
                    ul = right_arr[ul]
                else:
                    take_r = right_arr[ur]
                    take_l = right_arr[ul]
                    ans += cnt_arr[take_r] - cnt_arr[take_l]
                    ur = left_arr[ur]
                    ul = left_arr[ul]
            if ur == 0 and ul == 0:
                break
        return ans

    answer = n - 1
    for mid, height in enumerate(a):
        l_bound = prev_ge[mid]
        r_bound = next_g[mid]
        left_len = mid - l_bound
        right_len = r_bound - mid
        if left_len == 0 or right_len == 0:
            continue

        if left_len <= right_len:
            root_r = roots[r_bound + 1]
            root_l = roots[mid + 1]
            for i in range(l_bound, mid):
                answer += count_xor_greater(root_r, root_l, a[i], height)
        else:
            root_r = roots[mid]
            root_l = roots[l_bound]
            for j in range(mid + 1, r_bound + 1):
                answer += count_xor_greater(root_r, root_l, a[j], height)

    return answer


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
