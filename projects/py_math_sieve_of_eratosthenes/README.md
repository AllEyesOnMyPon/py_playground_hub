# Sieve of Eratosthenes

Implementation of the **Sieve of Eratosthenes** in Python.  
This classical algorithm efficiently finds all prime numbers up to a given integer \( n \).

---

## Algorithm

The sieve works by:
1. Creating a list of numbers from 2 up to \( n \).  
2. Iteratively eliminating multiples of each prime \( p \leq \sqrt{n} \).  
3. The remaining numbers that are not crossed out are primes.

Formally:
- Start with \( \text{candidates} = \{2, 3, ..., n\} \).  
- For each \( p \in [2, \sqrt{n}] \), remove all multiples of \( p \) from the candidate list.  
- The final set contains all prime numbers \( \leq n \).

---

## The Prime Attractor

In analogy to chaotic systems where an **attractor** emerges after many iterations,  
the sieve process also converges to a **stable set**:  

- The **prime numbers** up to \( n \).  
- This set is invariant under further sieving: once non-primes are eliminated, only primes remain.  
- The sieve basis (numbers up to \( \sqrt{n} \)) acts like the "generating rules" of the attractor.

Thus, the **prime attractor** is the complete set of primes within the chosen range.

---

## Installation

This project is part of the **Playground Hub** collection.  

---

## Example Output

```less
Enter a number: 30
Sieve Basis: [2, 3, 4, 5]
Final Prime Numbers: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

## License

MIT License

