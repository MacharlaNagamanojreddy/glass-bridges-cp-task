<div align="center">

# Glass Bridges

**An original Div1/Div2-level competitive programming problem, complete with statement, optimal solution, brute force, generator and tests.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Difficulty](https://img.shields.io/badge/level-Div1%2FDiv2-7aa2f7?style=flat-square)
![Complexity](https://img.shields.io/badge/time-O(20%20n%20log%20n)-2ea44f?style=flat-square)
![Tests](https://img.shields.io/badge/test%20cases-included-2ea44f?style=flat-square)

[Problem](#problem-summary) · [Contents](#repository-contents) · [Complexity](#complexity) · [Run](#run) · [Validation](#validation)

</div>

An original Div1/Div2-level competitive programming problem package created for
a problemsetter assessment.

The task asks contestants to count pairs of towers whose endpoint XOR is strong
enough to beat every tower strictly between them. The intended solution combines
a leftmost-maximum interval decomposition, monotonic stacks, and a persistent
binary trie for range XOR-threshold counting.

## Problem Summary

For every pair of indices `l < r`, define the bridge strength as:

```text
a_l xor a_r
```

The bridge is stable if every interior value is strictly smaller than that
strength:

```text
max(a_{l+1}, ..., a_{r-1}) < (a_l xor a_r)
```

Adjacent pairs are stable automatically because they have no interior tower.

## Repository Contents

```text
.
|-- qwen/
|   |-- conversations.md
|   |-- run_01.py
|   |-- run_02.py
|   `-- run_03.py
|-- test_cases/
|   |-- 1.in
|   |-- 1.out
|   `-- ...
|-- idea.md
|-- problem.md
|-- solution.md
|-- solution.py
|-- requirements.json
|-- README.md
|-- solution_bf.py
|-- generator.py
`-- glass_bridges_submission.zip
```

## Files

- `problem.md`: full competitive programming statement.
- `solution.md`: explanation of the optimal algorithm and proof idea.
- `solution.py`: accepted Python implementation.
- `solution_bf.py`: brute-force implementation for small-case checking.
- `generator.py`: random test generator.
- `test_cases/`: official sample and stress-style test cases.
- `qwen/`: three intentionally flawed model-style attempts.
- `idea.md`: notes on how the idea was developed and refined.
- `requirements.json`: time and memory limits.

## Constraints

- `1 <= t <= 10^4`
- `1 <= n <= 100000`
- `0 <= a_i < 2^20`
- Sum of `n` over all test cases is at most `100000`

## Complexity

The optimal solution runs in:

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

Generate random tests:

```bash
python3 generator.py 1 20 30 63
```

Compare optimal and brute force on generated small tests:

```bash
python3 generator.py 11 25 18 127 > /tmp/glass_random.in
python3 solution.py < /tmp/glass_random.in > /tmp/glass_fast.out
python3 solution_bf.py < /tmp/glass_random.in > /tmp/glass_bf.out
diff /tmp/glass_fast.out /tmp/glass_bf.out
```

## Validation

The provided solution has been checked against all included test cases and
against randomized small tests using the brute-force implementation.

The three files in `qwen/` are deliberately incorrect attempts that fail the
included tests, useful for demonstrating common mistakes around:

- treating the inequality as non-strict;
- checking endpoint values instead of only the interior maximum;
- ignoring the interval maximum entirely.

## Author

Created by **Macharla Naga Manoj Reddy**.

- GitHub: [MacharlaNagamanojreddy](https://github.com/MacharlaNagamanojreddy)
- LinkedIn: [nagamanoj-reddy-8a9888258](https://www.linkedin.com/in/nagamanoj-reddy-8a9888258/)

## License

This repository is intended for assessment and portfolio use.
