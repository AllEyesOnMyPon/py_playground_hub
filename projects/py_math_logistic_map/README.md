# Logistic Map – Bifurcation Diagram

This project generates a bifurcation diagram of the **logistic map**, a classic example showing how simple nonlinear dynamical systems can lead to complex and chaotic behavior.

The logistic equation is defined as:

\[
x_{n+1} = r \cdot x_n \cdot (1 - x_n)
\]

Where:
- \( r \) — growth rate parameter,  
- \( x_n \) — population proportion (or state variable) in the range \( 0 < x < 1 \),  
- \( n \) — iteration index.  

The bifurcation diagram visualizes how steady-state values of \( x \) evolve as the parameter \( r \) increases.

---

## Features

- **Explores the transition from order to chaos:** Plots bifurcations as \( r \) varies.  
- **Range of \( r \):** from **2.5 to 4.0**, covering stability, period-doubling, and chaos.  
- **Iteration count:** 1000 iterations per \( r \) value.  
- **Focus on attractors:** Only the last 100 iterations are plotted to remove transients.  
- **High-resolution plotting:** Figure resolution set to `dpi=300`.  
- **Readable visualization:** Custom ticks and grid lines for clarity.  

---

## The Logistic Map Attractor
For each growth rate parameter \( r \) (in the range 2.5–4.0), the logistic equation

\[
x_{n+1} = r \cdot x_n \cdot (1 - x_n)
\]

settles into different **long-term behaviors**:

- For \( 2.5 < r < 3.0 \): the system converges to a single fixed point (stable attractor).
- For \( 3.0 < r < 3.45 \): period-doubling occurs — the attractor alternates between 2, 4, 8… points.
- For \( 3.57 < r < 4.0 \): the system enters **chaos**, producing a dense set of attractor points.
- The plotted **bifurcation diagram** shows these attractors as the accumulation of the last 100 iterations for each \( r \).

---

## Installation

This project is part of the **Playground Hub** collection.  
To run this specific module, make sure you have Python installed and required dependencies:

```sh
pip install matplotlib numpy
```

---

## Example Output

The generated figure displays:

Stable regions for lower \( r \),

Period-doubling bifurcations as \( r \) increases,

Chaotic regimes interspersed with islands of periodicity for high \( r \) .

---

## License

MIT License