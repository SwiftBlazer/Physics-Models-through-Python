from matplotlib.widgets import Slider
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

m = 1 # kg
k = 1 # N/m
d = 0 # Unit of d

t = np.linspace(0, 40, 501)
w_d = np.sqrt((4*m*k - d**2)/(4*m**2))
x = np.exp(-d/(2*m) * t) * np.cos(w_d * t)

# - - - Creating a figure and Axis with Additionnal configurations and styling of the plot: - - - #

fig, axis = plt.subplots(1, 2)
plt.subplots_adjust(bottom=0.35)

animated_spring, = axis[0].plot([], [], color='black') # ',' is used because axis.plot returns an array
animated_mass, = axis[0].plot([], [], 'o', markersize=20, color='red') # ',' is used because axis.plot returns an array

axis[0].set_xlim([-2, 2])
axis[0].set_ylim([-2, 2])
axis[0].grid()

animated_disp, = axis[1].plot([], [], color='blue')


axis[1].set_title('Displacement vs Time')
axis[1].set_xlabel('Time (s)')
axis[1].set_ylabel('Displacement (m)')
axis[1].set_xlim([min(t), max(t)])
axis[1].set_ylim([-2, 2])
axis[1].grid()



ax_mass = plt.axes([0.15, 0.25, 0.65, 0.03])
ax_damping = plt.axes([0.15, 0.20, 0.65, 0.03])
ax_spring = plt.axes([0.15, 0.15, 0.65, 0.03])

slider_mass = Slider(ax_mass, 'Mass (kg)', 0.1, 5.0, valinit=1.0)
slider_damping = Slider(ax_damping, 'Damping (d)', 0.0, 5.0, valinit=0.0)
slider_spring = Slider(ax_spring, 'Spring Const (k)', 0.1, 5.0, valinit=1.0)



# - - - Defining our update function - - - #

def update(frame):
    m = slider_mass.val
    d = slider_damping.val
    k = slider_spring.val

    w_d = np.sqrt((4 * m * k - d**2) / (4 * m**2))
    x = np.exp(-d * t / (2 * m)) * np.cos(w_d * t)

    animated_mass.set_data([x[frame]], [0])
    animated_spring.set_data([-2, x[frame]], [0, 0])
    animated_spring.set_linewidth(int(abs(x[frame] - 2) * 2))
    animated_disp.set_data(t[:frame], x[:frame])
    return animated_mass, animated_spring, animated_disp


animation = FuncAnimation(
                    fig=fig,
                    func=update,
                    frames=len(t),
                    interval=25,
                    blit=True,
                ) 
plt.show() 