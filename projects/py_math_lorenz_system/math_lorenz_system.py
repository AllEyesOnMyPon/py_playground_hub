import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

# Lorenz system definition
def lorenz_system(state, t, sigma, beta, rho):
    x, y, z = state
    dxdt = sigma * (y - x)
    dydt = x * (rho - z) - y
    dzdt = x * y - beta * z
    return [dxdt, dydt, dzdt]

# Parameters
sigma = 10.0
beta = 8.0 / 3.0
rho = 28.0
initial_state = [1.0, 1.0, 1.0]
t = np.linspace(0, 50, 1000)

# Solve system
solution = odeint(lorenz_system, initial_state, t, args=(sigma, beta, rho))
x, y, z = solution.T  # Transpose for easier use

# Create 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Labels and axis limits
ax.set_title("Lorenz Attractor (Animated)")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_xlim(min(x), max(x))
ax.set_ylim(min(y), max(y))
ax.set_zlim(min(z), max(z))

# Plot line (initially empty)
line, = ax.plot([], [], [], lw=0.5, color='blue')

# Animation update function
def update(num):
    line.set_data(x[:num], y[:num])
    line.set_3d_properties(z[:num])
    return line,

# Animate
ani = FuncAnimation(fig, update, frames=len(t), interval=2, blit=False)

plt.show()