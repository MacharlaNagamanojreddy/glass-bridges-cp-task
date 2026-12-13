<div align="center">

# Glass Bridges

**An original Div1/Div2-level competitive programming problem, complete with statement, optimal solution, brute force, generator and tests.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Level](https://img.shields.io/badge/level-Div1%2FDiv2-7aa2f7?style=flat-square)
![Complexity](https://img.shields.io/badge/time-O(20%20n%20log%20n)-2ea44f?style=flat-square)
![Tests](https://img.shields.io/badge/included%20tests-8%2F8%20pass-2ea44f?style=flat-square)

[Problem](#the-problem) · [Example](#worked-example) · [Solution](#the-solution) · [Results](#results-at-a-glance) · [Contents](#repository-contents) · [Run](#run) · [Validation](#validation)

</div>

An original competitive programming problem created for a problemsetter assessment. Contestants count pairs of towers whose endpoint XOR is strong enough to beat every tower strictly between them. The intended solution combines a leftmost-maximum interval decomposition, monotonic stacks and a persistent binary trie for range XOR-threshold counting.

**Stack:** Python 3 · monotonic stacks · persistent binary trie

## The problem

For every pair of indices `l < r`, define the bridge strength as:

```text
a_l xor a_r
```

The bridge is stable if every interior value is strictly smaller than that strength:

```text
max(a_{l+1}, ..., a_{r-1}) < (a_l xor a_r)
```

Adjacent pairs are stable automatically because they have no interior tower. The task is to count the stable pairs.

**Constraints**

- `1 <= t <= 10^4`
- `1 <= n <= 100000`
- `0 <= a_i < 2^20`
- The sum of `n` over all test cases is at most `100000`

**Limits** (from [`requirements.json`](requirements.json)): 5 seconds and 256 MB.

## Worked example

The first included test has four cases:

| Towers `a` | Stable pairs | Why |
|---|:---:|---|
| `[0]` | **0** | One tower, so no pairs |
| `[5, 5]` | **1** | The only pair is adjacent |
| `[0, 0, 0]` | **2** | Two adjacent pairs. The pair `(0, 0)` at the ends has interior max 0 and XOR 0, and `0 < 0` is false |
| `[1, 2, 3]` | **2** | Two adjacent pairs. The ends have interior max 2 and XOR `1 xor 3 = 2`, and `2 < 2` is false |

Expected output (`test_cases/1.out`): `0 1 2 2`, one per line.

## The solution

For a non-adjacent pair, only the maximum height inside it matters. Choosing the leftmost position `m` where that maximum is attained splits the problem into two endpoint ranges found with monotonic stacks. A persistent binary trie then counts, for each `m`, the endpoint pairs whose XOR exceeds `a_m`.

```mermaid
flowchart LR
    A["Heights a"] --> B["Monotonic stacks<br/>prev_ge and next_g per position"]
    B --> C["For each m:<br/>l in [prev_ge, m-1]<br/>r in [m+1, next_g]"]
    C --> D["Persistent binary trie<br/>count pairs with<br/>a_l xor a_r greater than a_m"]
    D --> E["Add n - 1 adjacent pairs"]
```

The full derivation and proof idea are in [`solution.md`](solution.md).

## Results at a glance

| | |
|---|---|
| **Included tests** | `solution.py` passes **8 of 8** |
| **Brute-force cross-check** | 0 mismatches over 12 random seeds of 25 small tests each |
| **Largest input** | n = 100,000 with values below 2^20 runs in **1.8 s** on a MacBook (limit 5 s) |
| **Flawed attempts** | Each of the three files in `qwen/` fails 6 of the 8 included tests |

The timing is one run on the author's machine with Python 3.11, not an official judge result.

## Repository contents

```text
.
├── problem.md              # Full problem statement
├── solution.md             # Explanation of the optimal algorithm and proof idea
├── solution.py             # Accepted Python implementation
├── solution_bf.py          # Brute force for small-case checking
├── generator.py            # Random test generator
├── test_cases/             # Included tests (1.in/1.out ... 8.in/8.out)
├── qwen/                   # Three deliberately flawed attempts and notes
├── idea.md                 # How the idea was developed and refined
├── requirements.json       # Time and memory limits
└── glass_bridges_submission.zip
```

## Complexity

```text
O(20 n log n) time
O(20 n) memory
```

The factor `20` comes from the value bound `a_i < 2^20`.

## Run

Run the optimal solution:

```bash
python3 solution.py < test_cases/1.in
```

Run the brute-force checker on small tests:

```bash
python3 solution_bf.py < test_cases/1.in
```

Generate random tests (arguments: seed, number of tests, max n, max value):

```bash
python3 generator.py 1 20 30 63
```

Compare the optimal solution with brute force on generated small tests:

```bash
python3 generator.py 11 25 18 127 > /tmp/glass_random.in
python3 solution.py < /tmp/glass_random.in > /tmp/glass_fast.out
python3 solution_bf.py < /tmp/glass_random.in > /tmp/glass_bf.out
diff /tmp/glass_fast.out /tmp/glass_bf.out
```

`solution.py` does not print a trailing newline, so `diff` against a `.out` file reports one missing newline even when every answer matches. Compare with `diff <(python3 solution.py < test_cases/1.in; echo) test_cases/1.out`.

## Validation

The provided solution matches all included test cases and a brute-force implementation on randomized small tests.

The three files in `qwen/` are deliberately incorrect attempts, useful for showing common mistakes:

- treating the inequality as non-strict;
- checking endpoint values instead of only the interior maximum;
- ignoring the interval maximum entirely.

## Author

Created by **Macharla Naga Manoj Reddy** · [GitHub](https://github.com/MacharlaNagamanojreddy) · [LinkedIn](https://www.linkedin.com/in/nagamanoj-reddy-8a9888258/)

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Macharla Naga Manoj Reddy.
