# Alphabet Rangoli Generator

This project generates a **rangoli-style pattern** in the terminal using letters of the alphabet.  
The output is a symmetric diamond-like design created by arranging letters with dashes (`-`) as padding.

---

## How It Works

- User provides the **size** (e.g., 3, 4, 5).
- The script calculates:
  - **Height** of the pattern: `2 × size – 1`
  - **Width** of the pattern: `4 × size – 3`
- Letters are taken from the alphabet in reverse order (`z → a`), limited by the chosen size.
- Each row is mirrored to form a symmetric pattern.

---

## Pattern Structure

- The rangoli always **grows outward from the center with the letter `a`**.  
- Each next layer adds the next alphabet letter (`b`, `c`, `d`, …).  
- The **outermost boundary** of the rangoli corresponds to the letter at position `n` in the English alphabet,  
  where `n` is the chosen size.
- Example:
  - For `size = 3` → center = `a`, edges = `c`
  - For `size = 5` → center = `a`, edges = `e`

---

## Example

For `size = 3` the output is:

```
----c----
--c-b-c--
c-b-a-b-c
--c-b-c--
----c----
```

For `size = 5`:

```
--------e--------
------e-d-e------
----e-d-c-d-e----
--e-d-c-b-c-d-e--
e-d-c-b-a-b-c-d-e
--e-d-c-b-c-d-e--
----e-d-c-d-e----
------e-d-e------
--------e--------
```

---

## Features

- Generates **perfectly centered rangoli** of any size (within alphabet limits).
- Works up to size **26** (full alphabet).
- Output adapts dynamically based on size.

---

## Installation

This project is part of the **Playground Hub** collection.  

---

## Notes

- The design is based on **alphabet symmetry**, not numbers or colors.

- **Pattern size scales linearly**: bigger size → more complex and visually striking rangoli.

- Maximum supported size = **26**.

---

## License

MIT License