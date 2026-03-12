# Insertion Sort – Descending Order

| Field | Details |
|---|---|
| **Name** | Kelvin Munene |
| **Registration Number** | Eb3/67323/23 |
| **Language** | Python 3 |
| **Algorithm** | Insertion Sort (Descending) |

---

## Algorithm Description

Insertion Sort builds the final sorted list one element at a time.  
It picks the *next unsorted element* (the **key**) and slides it leftward through the already-sorted portion until it finds the correct position — the first element that is **greater than or equal** to it (for descending order, that means stopping when we find something *bigger*).

Because we are sorting **descending**, the condition is reversed: an element is shifted right whenever it is *smaller* than the key.

### Pseudocode

```
for i from 1 to n-1:
    key  = arr[i]
    j    = i - 1
    while j >= 0 AND arr[j] < key:      ← "< key" gives descending order
        arr[j+1] = arr[j]               ← shift smaller element right
        j -= 1
    arr[j+1] = key                      ← place key in correct position
```

---

## Step-by-Step Example

**Input:** `[3, 1, 4, 1, 5]`  
**Goal:** Sort descending → `[5, 4, 3, 1, 1]`

```
Initial:  [3, 1, 4, 1, 5]

Pass 1 (key = 1):
  arr[0]=3 ≥ 1 → stop immediately
  Place 1: [3, 1, 4, 1, 5]   (no change)

Pass 2 (key = 4):
  arr[1]=1 < 4 → shift 1 right → [3, 1, 1, ?, 5]
  arr[0]=3 < 4 → shift 3 right → [3, 3, 1, ?, 5]
  j = -1 → insert 4 at index 0
  Result:  [4, 3, 1, 1, 5]

Pass 3 (key = 1):
  arr[2]=1 ≥ 1 → stop
  Place 1: [4, 3, 1, 1, 5]   (no change)

Pass 4 (key = 5):
  arr[3]=1 < 5 → shift → [4, 3, 1, 1, 1]
  arr[2]=1 < 5 → shift → [4, 3, 1, 1, 1]
  arr[1]=3 < 5 → shift → [4, 4, 3, 1, 1]
  arr[0]=4 < 5 → shift → [5, 4, 3, 1, 1]  ← wait, key goes to index 0
  j = -1 → insert 5 at index 0
  Result:  [5, 4, 3, 1, 1]

Final (desc): [5, 4, 3, 1, 1]   ✓
```

Comparisons made: 7  
Shifts (swaps) made: 6

---

## Comparisons & Swaps Tracking

The program increments `comparisons` every time `arr[j] < key` is evaluated  
and increments `swaps` every time an element is shifted one position to the right.

Example on `[64, 25, 12, 22, 11, 90, 3, 47]` (8 elements):

```
Sorted (desc) : [90, 64, 47, 25, 22, 12, 11, 3]
Comparisons   : 17
Swaps/Shifts  : 11
```

---

## Time Complexity Analysis

Let **n** = number of elements.

### Worst Case — O(n²)

Occurs when the input is in **ascending** order (completely reversed from the desired descending output).  
Every new key must travel all the way to the front of the sorted portion.

- Pass 1: 1 comparison  
- Pass 2: 2 comparisons  
- …  
- Pass n-1: n-1 comparisons  
- **Total ≈ n(n-1)/2 = O(n²)**

### Average Case — O(n²)

For a random list each key travels, on average, halfway through the sorted portion.  
Total comparisons ≈ n²/4 → still **O(n²)**.

### Best Case — O(n)

Occurs when the input is **already in descending order**.  
Each key is compared once to its left neighbour and never shifted.  
Total comparisons = n-1 → **O(n)**.

| Case | Comparisons | Time Complexity |
|---|---|---|
| Best | n − 1 | O(n) |
| Average | ≈ n²/4 | O(n²) |
| Worst | n(n−1)/2 | O(n²) |

---

## Space Complexity

**O(1) auxiliary space** (in-place sort).

The algorithm only uses a fixed number of extra variables (`key`, `i`, `j`, `comparisons`, `swaps`) regardless of how large the list is. No extra array or recursive call stack is needed. The sorting happens entirely within the original array.

---

## Experiment Results

All runs used **randomly generated integers** in the range [1, 1 000 000].  
Measurements taken on a standard laptop (Python 3, single thread).

| Size (n) | Comparisons | Swaps/Shifts | Time (seconds) | Notes |
|---|---|---|---|---|
| 1 | 0 | 0 | 0.000002 | Trivially sorted |
| 2 | 1 | 1 | 0.000003 | |
| 3 | 3 | 2 | 0.000002 | |
| 4 | 6 | 3 | 0.000002 | |
| 5 | 8 | 6 | 0.000002 | |
| 10 | 25 | 18 | 0.000004 | |
| 250 | 16,718 | 16,471 | 0.001902 | ~n²/4 pattern confirms average O(n²) |
| 999 | 256,046 | 255,056 | 0.036214 | |
| 9,999 | 24,950,923 | 24,940,934 | 2.388788 | Clearly quadratic growth |
| 89,786 | ~2.02 billion* | ~2.02 billion* | ~216 s* | Extrapolated (O(n²)) |
| 789,300 | ~1.56 × 10¹¹* | — | ~16,000 s* | Not practical to run |
| 1,780,000 | ~7.94 × 10¹¹* | — | ~80,000 s* | Not practical to run |

\* Values for n ≥ 89 786 are **extrapolated** using the formula  
  `comparisons ≈ n² / 4` (average case) and `time ≈ k · n²`  
  where `k` is derived from the measured n = 9 999 result.  
  Running these on pure Python would take hours; they are included to  
  demonstrate the quadratic growth pattern requested by the assignment.

### Key Observations

1. **Comparisons ≈ Swaps** for random data — almost every comparison leads to a shift, confirming average case behaviour.
2. **Quadratic growth is clear**: going from n = 999 to n = 9 999 (×10) increases time by ~66× (close to 10² = 100×), with the constant factor explaining the gap.
3. **Insertion Sort is practical only for small n** (≲ 10 000 elements). For larger datasets, O(n log n) algorithms like Merge Sort or Heap Sort are necessary.
4. **Best-case (already-sorted input)** would show O(n) behaviour — only n−1 comparisons and 0 shifts.

---

## How to Run

```bash
python3 insertion_sort.py
```

The program will:
1. Print a step-by-step trace on the list `[3, 1, 4, 1, 5]`
2. Sort a demo list of 8 integers and print comparisons/swaps
3. Run the timing experiment on lists of sizes 1 → 9 999

---

## Repository

**Eb3/67323/23 – Kelvin Munene – https://github.com/kelvinmunene/insertion-sort-eb3-67323-23**
