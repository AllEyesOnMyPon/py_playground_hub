# Python Playground Hub

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Status](https://img.shields.io/badge/Status-Learning%20Projects-yellow.svg)
![Platform](https://img.shields.io/badge/Platform-CLI%20%2F%20Plots-orange.svg)

A simple CLI **launcher** that aggregates multiple small Python projects (games, math visualizations, utilities) under one menu.  
Run the hub, pick a project by number, and the launcher will execute it as a subprocess. After each run you can **rerun**, **go back to menu**, or **exit**.

---

## Features

- Centralized **menu** for many small projects
- Each project runs as a **subprocess** (clean isolation)
- **Return to menu / rerun / exit** flow after each run
- Easy to **add/remove** projects (single mapping in code)
- Works with plain Python (no external deps for the hub itself)

---

## Project Structure

```
py_playground_hub/
├─ launcher/
│ └─ main.py # the hub (menu + subprocess runner)
└─ projects/
├─ py_guess_no_game/
│ └─ guess_no_game.py
├─ py_math_logistic_map/
│ └─ math_logistic_map.py
├─ py_math_henon_map/
│ └─ math_henon_map.py
├─ py_math_lorenz_system/
│ └─ math_lorenz_system.py
├─ py_math_sieve_of_eratosthenes/
│ └─ math_sieve_of_eratosthenes.py
├─ py_multiplication_table/
│ └─ multiplication_table.py
├─ py_rangoli/
│ └─ rangoli.py
├─ py_math_calculator/
│ └─ calculator_v2.py
└─ py_task_list_manager/
└─ task_list_manager.py
```


> You can rename project folders freely — just keep the `PROJECTS` mapping in `launcher/main.py` in sync.

---

## Projects

- [Guess Number Game](projects/py_guess_no_game/README.md)  
  Classic CLI game where the player tries to guess the number.

- [Logistic Map](projects/py_math_logistic_map/README.md)  
  Generates a bifurcation diagram of the logistic equation.

- [Hénon Map](projects/py_math_henon_map/README.md)  
  Iterates and visualizes the Hénon strange attractor.

- [Lorenz System](projects/py_math_lorenz_system/README.md)  
  Numerical solution of the Lorenz system with 3D trajectory visualization.

- [Sieve of Eratosthenes](projects/py_math_sieve_of_eratosthenes/README.md)  
  Generates prime numbers up to N via CLI.

- [Multiplication Table](projects/py_multiplication_table/README.md)  
  Color-coded multiplication table displayed in the terminal.

- [Rangoli](projects/py_rangoli/README.md)  
  ASCII art mandala built from alphabet patterns.

- [Math Calculator](projects/py_math_calculator/README.md)  
  Simple command-line calculator (v2).

- [Task List Manager](projects/py_task_list_manager/README.md)  
  Manage tasks with priorities and JSON persistence.

---

## Requirements

- Python 3.10+  
- Individual projects may require their own dependencies (e.g. `matplotlib`, `numpy`, `colorama`, `scipy`).  
  Install them per project as noted in each project’s `README.md`.

---

## Usage

From the repository root:

```bash
python launcher/main.py
```

You will see a menu like:

```javascript
=== Python Playground Hub ===
 1. Guess Number Game  —  Classic 'guess the number' CLI game.
 2. Logistic Map (plot)  —  Draws logistic map / bifurcation orbits.
 3. Hénon Map (plot)  —  Iterates and plots the Hénon attractor.
 ...
 0. Exit
```

Pick an option (e.g. `6`), the launcher will run the selected script.
After the script exits, you can choose:

```css
What next? [R]erun / [M]enu / E[x]it
```

**R** – run the same project again

**M** – go back to the hub menu

**X** – exit the hub

---

## Adding a New Project

1. Create a folder under `projects/`, e.g.:

```bash
projects/py_new_tool/
  └─ new_tool.py
```

2. Edit `launcher/main.py` and add an entry to `PROJECTS`:

```python
"10": {
    "label": "My New Tool",
    "entry": PROJECTS_ROOT / "py_new_tool" / "new_tool.py",
    "desc": "Short description shown in menu.",
},
```

3. (Optional) Add a `README.md` and `LICENSE` inside the project folder.

    Tip: keep labels short and clear; desc should say in one line what the script does.

## Notes & Conventions

- Each child script should **exit with code 0** on success. The **hub treats non-zero exit codes as “abnormal” and prints the code**.

- If a child script needs third-party packages, document them in the project’s own README.md and install them separately:

```bash
pip install -r requirements.txt
# or
pip install matplotlib numpy colorama scipy
```
- The hub itself has **no external dependencies**.

---

## Troubleshooting

- `Entry script not found` – check the path in PROJECTS mapping.

- **Module import errors** – install the required packages for the selected project.

- **Unicode box characters look wrong** – switch your terminal font/encoding or use plain ASCII in the project that prints box drawing.

---

## License

MIT License