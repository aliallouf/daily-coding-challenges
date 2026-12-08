# Binary Gap

**Platform:** [Codility](https://app.codility.com/programmers/lessons/1-iterations/binary_gap/) · Lesson 1 – Iterations
**Language:** Python 3

## Problem
A *binary gap* within a positive integer `N` is a maximal sequence of consecutive zeros that is **surrounded by ones at both ends** in the binary representation of `N`.

Return the length of the longest binary gap in `N`, or `0` if there is none.

| N | Binary | Result |
|------|----------------|--------|
| 9 | `1001` | 2 |
| 529 | `1000010001` | 4 |
| 20 | `10100` | 1 |
| 15 | `1111` | 0 |
| 32 | `100000` | 0 |
| 1041 | `10000010001` | 5 |

Constraint: `N` is an integer in the range `[1, 2,147,483,647]`.

## How I thought about it

1. **Work with the binary string.** `bin(N)` returns something like `'0b1001'`, so `[2:]` strips the `0b` prefix and leaves the bits to scan.
2. **Scan left to right, one bit at a time**, keeping three pieces of state:
   - `is_gap`: have I already seen a `1`? A gap can only start after a leading `1`, so zeros before the first `1` don't count (`bin` never has leading zeros, but this makes the logic explicit).
   - `current_gap`: how many zeros since the last `1`.
   - `max_gap`: the longest gap closed so far.
3. **When I read a `1`:**
   - If a gap is open (`is_gap` is true), this `1` closes it, so I update `max_gap = max(max_gap, current_gap)` and reset `current_gap` to 0.
   - Otherwise it's the first `1`, so I just turn `is_gap` on.
4. **When I read a `0`:** if I'm after the first `1`, I extend `current_gap`.
5. **Trailing zeros are never counted.** `max_gap` is only updated when a closing `1` is found, so a run of zeros at the end (like `10100`) is ignored automatically, which is exactly what the problem requires.

### Walkthrough: `N = 1041` → `10000010001`

| bit | action | current_gap | max_gap |
|-----|--------|-------------|---------|
| 1 | first `1`, start tracking | 0 | 0 |
| 0 ×5 | count zeros | 5 | 0 |
| 1 | closes gap, `max_gap = 5` | 0 | 5 |
| 0 ×3 | count zeros | 3 | 5 |
| 1 | closes gap, `max(5, 3)` stays 5 | 0 | 5 |

Result: **5**

## Complexity
- **Time:** O(log N), one pass over the bits of `N` (at most 31 bits here).
- **Space:** O(log N) for the binary string, O(1) beyond that.

## Edge cases checked
- `N = 1` (`1`) → 0, no zeros at all
- `N = 15` (`1111`) → 0, no zeros between the ones
- `N = 32` (`100000`) → 0, zeros are not closed by a `1`
- `N = 2147483647` (all ones) → 0, upper bound

## Running it locally
```bash
echo 1041 | python3 solution.py   # prints 5
```
Codility only needs the `solution(N)` function; the `input()`/`print()` lines at the bottom are for testing locally.
