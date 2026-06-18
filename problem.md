# Glass Bridges

There are `n` towers in a row. Tower `i` has height `a_i`.

For every pair of different towers `l < r`, engineers can try to place a glass
bridge directly from tower `l` to tower `r`. The strength of this bridge is

```text
a_l xor a_r
```

where `xor` is the bitwise exclusive-or operation.

The bridge is stable if every tower strictly between its endpoints is lower than
the bridge strength. In other words, for all `k` with `l < k < r`,

```text
a_k < (a_l xor a_r)
```

If there is no tower strictly between `l` and `r`, the bridge is stable
automatically.

Count the number of stable bridges.

## Input

The first line contains an integer `t` (`1 <= t <= 10^4`) - the number of test
cases.

Each test case consists of two lines:

- the first line contains an integer `n` (`1 <= n <= 100000`);
- the second line contains `n` integers `a_1, a_2, ..., a_n`
  (`0 <= a_i < 2^20`).

It is guaranteed that the sum of `n` over all test cases does not exceed
`100000`.

## Output

For each test case, print one integer: the number of stable bridges.

## Example

### Input

```text
3
3
1 2 3
5
7 7 7 7 7
5
5 1 7 2 3
```

### Output

```text
2
4
6
```

## Note

In the first test case, the adjacent pairs are stable. The bridge from tower `1`
to tower `3` has strength `1 xor 3 = 2`, but the tower between them has height
`2`, so it is not stable because the inequality is strict.
