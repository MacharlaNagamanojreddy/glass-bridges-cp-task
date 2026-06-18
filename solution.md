# Solution

For a non-adjacent pair `(l, r)`, only the maximum height inside `(l, r)` matters.
The pair is stable exactly when

```text
max(a_{l+1}, ..., a_{r-1}) < (a_l xor a_r).
```

Adjacent pairs have an empty interior, so they always contribute `n - 1`.

## Choosing One Interior Maximum

For every non-adjacent pair, choose the leftmost position `m` where the maximum
inside `(l, r)` is attained. Then:

- every position from `l + 1` to `m - 1` must have value strictly smaller than
  `a_m`;
- every position from `m + 1` to `r - 1` must have value at most `a_m`.

Therefore `l` and `r` must lie in two intervals determined by nearest-greater
positions:

- `prev_ge[m]`: nearest index to the left of `m` with `a_i >= a_m`, or `0` if it
  does not exist;
- `next_g[m]`: nearest index to the right of `m` with `a_i > a_m`, or `n - 1` if
  it does not exist.

Using 0-based indexing, the valid endpoint ranges for which `m` is the leftmost
interior maximum are:

```text
l in [prev_ge[m], m - 1]
r in [m + 1, next_g[m]]
```

For each such pair, the bridge is stable iff

```text
a_l xor a_r > a_m.
```

The asymmetric tie handling is important: `>=` on the left and `>` on the right
assigns every interval with equal maxima to its leftmost maximum exactly once.

## Counting XOR Pairs

For a fixed `m`, we must count pairs across two contiguous ranges:

```text
L = [prev_ge[m], m - 1]
R = [m + 1, next_g[m]]
```

with `a_l xor a_r > a_m`.

Build a persistent binary trie over prefixes of the array. It can answer:

```text
how many values y in a subarray [ql, qr] satisfy x xor y > limit
```

in `O(20)` time, because all values are below `2^20`.

For each `m`, iterate over the smaller of `L` and `R`, and query the trie on the
larger side.

## Complexity

The nearest-greater arrays are computed with monotonic stacks in `O(n)`.

The persistent trie has `O(20n)` nodes.

The total number of iterated endpoints over all `m` is `O(n log n)`: in the
Cartesian-tree view, whenever an index is processed on the smaller side of an
ancestor interval, the interval size containing it at least doubles before it can
be charged again.

Thus the total complexity per test case is:

```text
O(20 n log n) time
O(20 n) memory
```
