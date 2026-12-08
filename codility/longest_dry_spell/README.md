# Longest Dry Spell (Direct Variation of Binary Gap)

**Platform:** Practice variation of the Codility [Binary Gap](../binary_gap/) problem
**Language:** Python 3

## Problem
You are given an array `A` of `N` integers representing daily rainfall measurements (`0` means no rain, any positive integer means rain).

A **dry spell** is a maximal sequence of consecutive dry days (`0`s) that is **bounded by rainy days on both ends**.

Write a function `def solution(A)` that returns the length of the longest dry spell, or `0` if none exists.

| A | Result | Why |
|---|--------|-----|
| `[0, 0, 4, 0, 0, 0, 2, 0, 5, 0]` | 3 | the zeros between `4` and `2`; leading and trailing zeros are unclosed |
| `[1, 0, 0, 2, 0, 0, 0, 0, 9]` | 4 | the second spell is longer |
| `[3, 0, 3]` | 1 | a single dry day between two rainy days |
| `[5, 0, 0, 0]` | 0 | trailing zeros, never closed by rain |
| `[0, 0, 7]` | 0 | leading zeros, not opened by rain |
| `[1, 2, 3]` / `[0, 0, 0]` | 0 | no dry days / no rainy days |

## How I thought about it
This is the **same problem as Binary Gap** with one change: instead of scanning the characters `'0'`/`'1'` of a binary string, I scan the numbers in the array.

| Binary Gap | Dry Spell |
|-----------|-----------|
| bit `1` | any rainy day (`!= 0`) |
| bit `0` | dry day (`== 0`) |
| bits of `bin(N)` | elements of `A` |

So the same one-pass state machine applies:

1. `in_gap` tells me whether I've already seen a rainy day. Dry days before the first rain are **leading zeros** and must not count.
2. `current_gap` counts dry days since the last rainy day.
3. `max_gap` stores the longest spell that has been **closed** by a rainy day.
4. **Rainy day (`!= 0`):** if a spell is open, it ends here, so I update `max_gap` and reset `current_gap`. If it's the first rainy day, I just switch `in_gap` on.
5. **Dry day (`== 0`):** if `in_gap` is true, extend `current_gap`.
6. Trailing zeros are ignored automatically, because `max_gap` is only updated when a closing rainy day is found.

One difference worth noting: in Binary Gap the input was an integer that I first converted to a string. Here the input is already a sequence, so no conversion is needed and I use `digit != 0` rather than `== '1'`. This also means any positive value counts as rain, not just `1`.

### Walkthrough: `[0, 0, 4, 0, 0, 0, 2, 0, 5, 0]`

| value | action | in_gap | current_gap | max_gap |
|-------|--------|--------|-------------|---------|
| 0 | leading zero, ignored | F | 0 | 0 |
| 0 | leading zero, ignored | F | 0 | 0 |
| 4 | first rain, start tracking | T | 0 | 0 |
| 0 ×3 | count dry days | T | 3 | 0 |
| 2 | closes spell, `max_gap = 3` | T | 0 | 3 |
| 0 | count dry day | T | 1 | 3 |
| 5 | closes spell, `max(3, 1)` stays 3 | T | 0 | 3 |
| 0 | trailing zero, never closed | T | 1 | 3 |

Result: **3**

## Complexity
- **Time:** O(N), a single pass over the array.
- **Space:** O(1), only three variables.

## Running it locally
```bash
echo "0 0 4 0 0 0 2 0 5 0" | python3 solution.py   # prints 3
```
Input is space-separated integers. Only the `solution(A)` function is needed for an online judge; the last two lines are for local testing.
