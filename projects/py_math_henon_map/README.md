# Hénon Map

Implementation of the **Hénon Map** in Python using `matplotlib` and `numpy`.  
The Hénon Map is a 2D discrete-time dynamical system that exhibits **chaotic behavior**.

## Equations

\[
x_{n+1} = 1 - a \cdot x_n^2 + y_n
\]  
\[
y_{n+1} = b \cdot x_n
\]

Where:
- \(a, b\) – system parameters  
- \(x_0, y_0\) – initial conditions  
- \(n\) – iteration step  

---

## The Hénon Attractor

With the standard parameters:
- \( a = 1.4 \)  
- \( b = 0.3 \)  

the system produces the famous **Hénon strange attractor**:
- A **fractal**, two-dimensional set of points in the \( (x, y) \) plane.
- Exhibits self-similarity at different scales.
- Emerges after many iterations regardless of initial conditions.

The attractor is visualized after 10,000 iterations as a dense, cloud-like structure.

---

## Installation

This project is part of the **Playground Hub** collection.  
To run this specific module, make sure you have Python installed and required dependencies:

```bash
pip install matplotlib numpy
```

---

## Visualization

- **X-axis**: \( x_n \) values  
- **Y-axis**: \( y_n \) values  
- **Typical ranges**: \( x \in [-1.5, 1.5] \), \( y \in [-0.5, 0.5] \)  
- Grid enabled (dashed lines) for readability

---

## License

MIT License
