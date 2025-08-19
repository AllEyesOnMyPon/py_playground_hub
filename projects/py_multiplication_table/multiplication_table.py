from colorama import Fore, Style, init
init(autoreset=True)

n = 10  # rozmiar tabliczki

def thresholds_shifted(n: int):
    vals = [i * j for i in range(1, n + 1) for j in range(1, n + 1)]
    vals.sort()
    m = len(vals)
    def at(p):
        idx = max(0, min(m - 1, int(round(p * m)) - 1))
        return vals[idx]
    return at(0.30), at(0.60), at(0.90)

q1, q2, q3 = thresholds_shifted(n)

def color_for(val: int):
    if val <= q1:
        return Fore.GREEN
    elif val <= q2:
        return Fore.CYAN
    elif val <= q3:
        return Fore.YELLOW
    else:
        return Fore.RED + Style.BRIGHT

cell_width = 3  # szerokość komórki (do 100)

print()  # odstęp od promptu

# --- nagłówek jako string ---
header = f"{'':>3} │" + "".join(f"{col:>{cell_width}} " for col in range(1, n + 1))
print(header)

# --- separator: ten sam rozmiar co header, bez „dziur” ---
sep = "─" * 3 + " " + "┼" + "─" * (len(header) - (3 + 1 + 1))
print(sep)

# --- wiersze ---
for i in range(1, n + 1):
    print(f"{i:>3} │", end="")
    for j in range(1, n + 1):
        val = i * j
        c = color_for(val)
        print(f"{c}{val:>{cell_width}}{Style.RESET_ALL} ", end="")  # stały 1-znakowy margines
    print()

print(f"\nThresholds: Green≤{q1}, Blue≤{q2}, Yellow≤{q3}, Red>{q3}")
