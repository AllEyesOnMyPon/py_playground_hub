import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = ROOT / "projects"

# mapping menu → name + sorce to starting scrip
PROJECTS = {
    "1": {
        "label": "Guess Number Game",
        "entry": PROJECTS_ROOT / "py_guess_no_game" / "guess_no_game.py",
        "desc": "Classic 'guess the number' CLI game.",
    },
    "2": {
        "label": "Logistic Map (plot)",
        "entry": PROJECTS_ROOT / "py_math_logistic_map" / "math_logistic_map.py",
        "desc": "Draws logistic map / bifurcation orbits.",
    },
    "3": {
        "label": "Hénon Map (plot)",
        "entry": PROJECTS_ROOT / "py_math_henon_map" / "math_henon_map.py",
        "desc": "Iterates and plots the Hénon attractor.",
    },
    "4": {
        "label": "Lorenz System (plot)",
        "entry": PROJECTS_ROOT / "py_math_lorenz_system" / "math_lorenz_system.py",
        "desc": "Integrates Lorenz ODEs and plots trajectory.",
    },
    "5": {
        "label": "Sieve of Eratosthenes (CLI)",
        "entry": PROJECTS_ROOT / "py_math_sieve_of_eratosthenes" / "math_sieve_of_eratosthenes.py",
        "desc": "Generates primes up to N.",
    },
    "6": {
        "label": "Multiplication Table (CLI)",
        "entry": PROJECTS_ROOT / "py_multiplication_table" / "multiplication_table.py",
        "desc": "Prints multiplication tables.",
    },
    "7": {
        "label": "Rangoli (ASCII art)",
        "entry": PROJECTS_ROOT / "py_rangoli" / "rangoli.py",
        "desc": "Builds alphabet rangoli pattern.",
    },
    "8": {
        "label": "Math Calculator",
        "entry": PROJECTS_ROOT / "py_math_calculator" / "calculator_v2.py",
        "desc": "Simple CLI calculator (v2).",
    },
    "9": {
        "label": "Task List Manager",
        "entry": PROJECTS_ROOT / "py_task_list_manager" / "task_list_manager.py",
        "desc": "Basic CLI task list manager.",
    },
}

def show_menu():
    print("\n=== Python Playground Hub ===")
    for k in sorted(PROJECTS.keys(), key=lambda x: int(x)):
        p = PROJECTS[k]
        print(f" {k}. {p['label']}  —  {p['desc']}")
    print(" 0. Exit")

def run_once(entry_path: Path) -> int:
    """Runs the specified script as a subprocess and returns an exit code."""
    if not entry_path.exists():
        print(f"\n[!] Entry script not found:\n    {entry_path}\n"
              f"    (Adjust path in launcher/main.py → PROJECTS)")
        return 127
    try:
        result = subprocess.run([sys.executable, str(entry_path)])
        return result.returncode
    except KeyboardInterrupt:
        print("\n[Hub] Interrupted by user.")
        return 130

def run_entry_loop(project_key: str):
    proj = PROJECTS[project_key]
    label = proj["label"]
    entry = proj["entry"]

    while True:
        print(f"\n--- Running: {label} ---\n")
        code = run_once(entry)
        if code not in (0, 130):
            print(f"[Hub] Process exited with code {code}.")

        while True:
            nxt = input("\nWhat next? [R]erun / [M]enu / E[x]it: ").strip().lower()
            if nxt in ("r", "m", "x"):
                break
            print("Please type R, M, or X.")

        if nxt == "r":
            continue      # run same subprocess (project)
        if nxt == "m":
            return        # returning to luncher menu
        if nxt == "x":
            print("Bye!")
            sys.exit(0)

def main():
    while True:
        show_menu()
        choice = input("Select: ").strip()
        if choice == "0":
            print("Bye!")
            sys.exit(0)
        elif choice in PROJECTS:
            run_entry_loop(choice)
        else:
            print("Unknown option.")

if __name__ == "__main__":
    main()
