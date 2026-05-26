<div align="center">

# 104neutrinos
### Epitech - Mathematics | Year 1

![Language](https://img.shields.io/badge/language-Python-blue?style=for-the-badge)
![Year](https://img.shields.io/badge/year-2023-lightgrey?style=for-the-badge)
![Grade](https://img.shields.io/badge/grade-9%2F25_tests-orange?style=for-the-badge)

</div>

A running statistics calculator. You give it an initial state (count, arithmetic mean, harmonic mean, standard deviation), then feed it values one at a time. After each input it recomputes and prints all five statistics for the updated dataset, stopping when you type `END`.

## Usage

```bash
./104neutrinos n a h sd
```

```
$ ./104neutrinos 0 0 0 0
Enter next value: 10
        Numbers of values:      1
        Standard deviation:     0.0
        Arithmetic mean:        10.0
        Root mean square:       10.0
        Harmonic mean:          10.0

Enter next value: END
```

## Statistics computed

- **Arithmetic mean** — `(a * n + x) / (n + 1)`
- **Harmonic mean** — `(n + 1) / (n/h + 1/x)`
- **Standard deviation** — online update from the previous variance and the new value
- **Root mean square** — square root of the mean of squares

All four are recomputed incrementally from the previous state — no list of values is kept in memory.

## How it works

The program starts with the provided initial state and calls `neutrinos()` recursively, reading one value per call from stdin. Each call updates all statistics and prints them before recursing with the new state. Typing `END` exits cleanly.

## A few things worth noting

The low score came down to a bug in the standard deviation formula: `a` is updated to the new mean before it's used in the SD calculation, so the formula ends up mixing the old and new means. The correct approach is to save the old mean first and use it in the variance update.

The recursive structure also hits Python's default recursion limit for long input sequences. An iterative loop with a `while True` would have been safer.

The `is_num` validation accepts any string that contains at least one digit — so inputs like `"abc5"` would pass. A proper check would reject anything that isn't a valid integer.

---

Built as part of my Epitech curriculum (Promo 2028).
Check the rest of my projects at [github.com/FLOWleplusbeau](https://github.com/FLOWleplusbeau).
