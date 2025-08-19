# Colored Multiplication Table

A colorful **multiplication table generator** written in Python.  
The program uses `colorama` to apply a gradient of colors depending on the size of the result.

---

## Features

- Generates a multiplication table up to **10 × 10** (can be adjusted).
- Row and column headers are separated with a clear border.
- **Dynamic coloring** based on value thresholds:
  - Green – small values
  - Cyan – medium-small values
  - Yellow – medium-large values
  - Bright Red – the largest values
- Thresholds are computed automatically from the distribution of results,  
  so coloring scales properly if you change the table size.

---

## Color Thresholds Explanation

The color mapping is based on **quantile thresholds**:

1. All products from the table (e.g., `1×1` to `n×n`) are collected.  
2. The list is sorted, and **cut-off points** are calculated at 30%, 60% and 90% of the distribution.  
3. Each value is colored according to the interval it falls into:
   - ≤ 30% → Green  
   - ≤ 60% → Cyan  
   - ≤ 90% → Yellow  
   - > 90% → Bright Red  

This ensures that the color gradient is **adaptive**:  
for small tables (like 5×5) or larger ones (like 20×20), the same proportions of values are mapped to the same color groups.

---

## Installation

This project is part of the **Playground Hub** collection.  

---

## Requirements

```bash
pip install colorama
```

---

## Defult Output

```
    │  1   2   3   4   5   6   7   8   9  10 
─── ┼────────────────────────────────────────
  1 │  1   2   3   4   5   6   7   8   9  10
  2 │  2   4   6   8  10  12  14  16  18  20
  3 │  3   6   9  12  15  18  21  24  27  30
  4 │  4   8  12  16  20  24  28  32  36  40
  5 │  5  10  15  20  25  30  35  40  45  50
  6 │  6  12  18  24  30  36  42  48  54  60
  7 │  7  14  21  28  35  42  49  56  63  70
  8 │  8  16  24  32  40  48  56  64  72  80
  9 │  9  18  27  36  45  54  63  72  81  90 
 10 │ 10  20  30  40  50  60  70  80  90 100
 ```

 *(In terminal the numbers are colored according to thresholds.)*

By default the table is **10 × 10**, but you **can change n in the script**
to generate larger or smaller tables.
The **coloring system adapts automatically**.

 ---

## License

MIT License
