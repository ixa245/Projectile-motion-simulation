
"""Portfolio Q1.ipynb

**Question 1**
"""

# Simulate the trajectory of a projectile using the Euler method.
import numpy as np
import matplotlib.pyplot as plt

import seaborn
seaborn.set_style("whitegrid")

def simulate_projectile(v0=10, theta=30, rx0=0, ry0=0.1, dt=0.01, tf=2):
    """Parameters:
    v0: Initial speed (m/s)
    theta: Angle of inclination (degrees)
    rx0: Initial x position (m)
    ry0: Initial y position (m)
    dt: Time step (s)
    tf: Final time (s)"""

    # Converting the angle to radians
    theta_rad = np.radians(theta)

    # Initial conditions
    t_current = 0
    rx_current = rx0
    ry_current = ry0
    vx_current = v0 * np.cos(theta_rad)
    vy_current = v0 * np.sin(theta_rad)

    g = 9.81    # Gravitational acceleration m/s^2

    # Lists to store time, position, and velocity data
    ts, rxs, rys, vxs, vys = [t_current], [rx_current], [ry_current], [vx_current], [vy_current]

    # Run the simulation using Euler method - approximating functions in small steps
    while t_current < tf:
        # Calculate the new position
        rx_new = rx_current + vx_current * dt
        ry_new = ry_current + vy_current * dt

        # Calculate the new velocity
        vx_new = vx_current
        vy_new = vy_current - g * dt

        # "Step forward" to next timestep (update time)
        t_current += dt

        # Store and keep track of new values for position and time
        ts.append(t_current)
        rxs.append(rx_new)
        rys.append(ry_new)
        vxs.append(vx_new)
        vys.append(vy_new)

        # Break simulation if projectile reaches the ground
        if ry_new < 0:
            break

        # Update current position and velocity for the next iteration
        rx_current, ry_current = rx_new, ry_new
        vx_current, vy_current = vx_new, vy_new

    return np.array(ts), np.array(rxs), np.array(rys), np.array(vxs), np.array(vys)

# Define the parameters
v0 = 10      # Initial velocity (m/s)
theta = 45   # Angle of inclination (degrees)
dt = 0.01    # Time step
tf = 2       # Final time (s)

# Run the projectile simulation
ts, rxs, rys, vxs, vys = simulate_projectile(v0=v0, theta=theta, dt=dt, tf=tf)

# Plot the results onto graphs
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
plt.tight_layout()

# Plot for Y vs X position of Projectile Trajectory
axes[0].plot(rxs, rys)
axes[0].set(xlabel="X Position (m)", ylabel="Y Position (m)", title="Projectile Trajectory")

# Plot of Horizontal position vs time
axes[1].plot(ts, rxs)
axes[1].set(xlabel="Time (s)", ylabel="Horizontal Position (m)", title="Horizontal Position vs Time")

# Plot of Vertical position vs time
axes[2].plot(ts, rys)
axes[2].set(xlabel="Time (s)", ylabel="Vertical Position (m)", title="Vertical Position vs Time")

"""**Question 2**"""

# Simulate the trajectory of a projectile using the Euler method.
import numpy as np
import matplotlib.pyplot as plt

import seaborn
seaborn.set_style("whitegrid")

def simulate_projectile(v0=10, theta=30, rx0=0, ry0=0.1, dt=0.01, tf=2):
    """Parameters:
    v0: Initial speed (m/s)
    theta: Angle of inclination (degrees)
    rx0: Initial x position (m)
    ry0: Initial y position (m)
    dt: Time step (s)
    tf: Final time (s)"""

    # Converting the angle input to radians
    theta_rad = np.radians(theta)

    # Initial conditions
    t_current = 0
    rx_current = rx0
    ry_current = ry0
    vx_current = v0 * np.cos(theta_rad)
    vy_current = v0 * np.sin(theta_rad)

    g = 9.81  # Gravitational acceleration m/s^2

    # Lists to store time, position, and velocity data
    ts, rxs, rys, vxs, vys = [t_current], [rx_current], [ry_current], [vx_current], [vy_current]

    # Run simulation using Euler method - approximating functions in small steps
    while t_current < tf:
        # Calculate the new position
        rx_new = rx_current + vx_current * dt
        ry_new = ry_current + vy_current * dt

        # Calculate the new velocity
        vx_new = vx_current
        vy_new = vy_current - g * dt

        # "Step forward" to next timestep (update time)
        t_current += dt

        # Store and keep track of new values for position and time
        ts.append(t_current)
        rxs.append(rx_new)
        rys.append(ry_new)
        vxs.append(vx_new)
        vys.append(vy_new)

        # Break simulation if projectile reaches the ground
        if ry_new < 0:
            break

        # Update current position and velocity for the next iteration
        rx_current, ry_current = rx_new, ry_new
        vx_current, vy_current = vx_new, vy_new

    return np.array(ts), np.array(rxs), np.array(rys), np.array(vxs), np.array(vys)

# Define parameters
v0 = 10                     # Initial velocity (m/s)
thetas = [30, 60]           # Angle of inclination (degrees)
dts = [0.1, 0.01, 0.001]    # Time step
tf = 2                      # Final time (s)

# Calculate and result the distance travelled for both angle
for theta in thetas:
    ts, rxs, rys, vxs, vys = simulate_projectile(v0=v0, theta=theta, dt=0.01, tf=tf)
    distance_travelled = rxs[-1]
    print(f"Distance travelled for angle of {theta} degrees: {distance_travelled:.2f} meters")

# Create graphs plots
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
plt.tight_layout()

# Plot of the two different angles
for theta in thetas:
    ts, rxs, rys, vxs, vys = simulate_projectile(v0=v0, theta=theta, dt=0.01, tf=tf)
    axes[0].plot(rxs[rys >= 0], rys[rys >= 0], label=f"{theta}°")

axes[0].set_title("Projectiles' Motion for 30 & 60 degrees")
axes[0].set_xlabel("X Position (m)")
axes[0].set_ylabel("Y Position (m)")
axes[0].legend()

# Plot for 60 degrees rys vs time
for dt in dts:
    ts, rxs, rys, vxs, vys = simulate_projectile(v0=v0, theta=60, dt=dt, tf=tf)
    axes[1].plot(ts[rys >= 0], rys[rys >= 0], label=f"dt = {dt}")

axes[1].set_title("60 Degees Vertical Position vs Time")
axes[1].set_xlabel("Time (s)")
axes[1].set_ylabel("y Position (m)")
axes[1].legend()

# Plot for 60 degrees rxs vs time
for dt in dts:
    ts, rxs, rys, vxs, vys = simulate_projectile(v0=v0, theta=60, dt=dt, tf=tf)
    axes[2].plot(ts[rys >= 0], rxs[rys >= 0], label=f"dt = {dt}")

axes[2].set_title("60 Degrees Horizontal Position vs Time")
axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("x Position (m)")
axes[2].legend()

plt.show()

"""**Compared with analytical model for 60 degrees**"""

# Simulate the trajectory of a projectile using the Euler method.
import numpy as np
import matplotlib.pyplot as plt

import seaborn
seaborn.set_style("whitegrid")

def simulate_projectile_euler(v0=10, theta=30, rx0=0, ry0=0, dt=0.01, tf=2):
    """Simulates projectile motion using the Euler method.
    Parameters:
    v0: Initial speed (m/s)
    theta: Angle of inclination (degrees)
    rx0: Initial x position (m)
    ry0: Initial y position (m)
    dt: Time step (s)
    tf: Final time (s)"""

    # Converting the angle input to radians
    theta_rad = np.radians(theta)

    # Initial conditions
    t_current = 0
    rx_current = rx0
    ry_current = ry0
    vx_current = v0 * np.cos(theta_rad)
    vy_current = v0 * np.sin(theta_rad)

    g = 9.81    # Gravitational acceleration m/s^2

    # Lists to store time, position, and velocity data
    ts, rxs, rys, vxs, vys = [t_current], [rx_current], [ry_current], [vx_current], [vy_current]

    # Run simulation using Euler method
    while t_current < tf:
        # Calculate the new position
        rx_new = rx_current + vx_current * dt
        ry_new = ry_current + vy_current * dt

        # Calculate the new velocity
        vx_new = vx_current
        vy_new = vy_current - g * dt

        # Step forward to next timestep (update time)
        t_current += dt

        # Store and keep track of new values for position and time
        ts.append(t_current)
        rxs.append(rx_new)
        rys.append(ry_new)
        vxs.append(vx_new)
        vys.append(vy_new)

        # Break simulation if projectile reaches the ground
        if ry_new < 0:
            break

        # Update current position and velocity for the next iteration
        rx_current, ry_current = rx_new, ry_new
        vx_current, vy_current = vx_new, vy_new

    return np.array(ts), np.array(rxs), np.array(rys), np.array(vxs), np.array(vys)

# Define parameters
v0 = 10               # Initial velocity (m/s)
angles = [60, 30]     # Angle degrees
dt = 0.01             # Time step (s)
tf = 2                # Final time (s)
rx0 = 0               # Initial x position (m)
ry0 = 0               # Initial y position (m)
g = 9.81              # Gravity (m/s^2)

# Create a plot for comparison analytical
plt.figure(figsize=(8, 5))
plt.title("Projectile Trajectories: Euler's method and Analytical Model")
plt.xlabel("x Position (m)")
plt.ylabel("y Position (m)")

# Run simulations and compare for each angle
for theta in angles:
    # Euler method results
    ts_euler, rxs_euler, rys_euler, _, _ = simulate_projectile_euler(v0=v0, theta=theta, dt=dt, tf=tf)

    # Analytical model calculations
    t = np.arange(0, tf, dt)
    theta_rad = np.radians(theta)
    rx_analytical = rx0 + v0 * t * np.cos(theta_rad)
    ry_analytical = ry0 + v0 * t * np.sin(theta_rad) - 0.5 * g * t**2

    # Stop rhe line when projectile reaches the ground
    rx_analytical = rx_analytical[ry_analytical >= 0]
    ry_analytical = ry_analytical[ry_analytical >= 0]

    # Plot both lines
    plt.plot(rxs_euler, rys_euler, label=f"Euler (Angle = {theta})")
    plt.plot(rx_analytical, ry_analytical, linestyle='--', label=f"Analytical Model (Angle = {theta})")

# Show the distances traveled by both
    distance_travelled_euler = rxs_euler[-1]
    distance_travelled_analytical = rx_analytical[-1]
    print(f"Angle = {theta}°:")
    print(f"Distance travelled (Euler Method): {distance_travelled_euler:.2f} meters")
    print(f"Distance travelled (Analytical Model): {distance_travelled_analytical:.2f} meters")

plt.legend()
plt.show()


"""**Question 3**"""

import numpy as np
import matplotlib.pyplot as plt

import seaborn
seaborn.set_style("whitegrid")

def simulate_particle(dt):
    """This simulates a bouncing ball on flat surface using Euler's method."""

    # Physical properties of ball
    g = 9.81                                # Gravitational acceleration (m/s^2)
    rho = 2500                              # Density (kg/m^3)
    radius = 1e-2                           # Radius of ball (m)
    area = np.pi * 4 * radius ** 2          # Cross-sectional area (m^2)
    volume = np.pi * 4 / 3 * radius ** 3    # Volume (m^3)
    mass = volume * rho                     # Mass (kg)
    cor = 0.7                               # Coefficient of restitution

    # Initial conditions - start position and velocity
    rx0, ry0 = 0, 0.5             # Initial horizontal and vertical position (m)
    v, theta = 5, np.radians(60)  # Initial velocty (m/s) and launch angle (in radian)
    vx0, vy0 = v * np.cos(theta), v * np.sin(theta)  # Calculating initial velocity in x and y (m/s)

    # Simulation parameters
    t0, tf = 0, 7  # The start and end time of simulation (s)
    t_current, vx_current, vy_current = t0, vx0, vy0
    rx_current, ry_current = rx0, ry0

    # Lists to store the time, position, and velocity values
    t, vx, vy, rx, ry = [t_current], [vx_current], [vy_current], [rx_current], [ry_current]

    while t_current < tf:
        # Set and calculate the acceleration
        ax_current = 0  # No horizontal force
        ay_current = -g  # Gravitational acceleration only in vertical direction

        # New velocity and position calculated using Eulers method
        vx_next = vx_current + dt * ax_current
        vy_next = vy_current + dt * ay_current
        rx_next = rx_current + dt * vx_current
        ry_next = ry_current + dt * vy_current
        t_next = t_current + dt

        # If the ball hits the ground (at y=0)
        if ry_next < 0:
            vy_next = -cor * vy_next  # Reverse and take or reduce vertical velocity
            ry_next = 0               # Prevent penetration into the ground so negative values

        # Update current values for the next iteration for new data points
        t_current, vx_current, vy_current = t_next, vx_next, vy_next
        rx_current, ry_current = rx_next, ry_next

        # Store the new values in lists
        t.append(t_current)
        vx.append(vx_current)
        vy.append(vy_current)
        rx.append(rx_current)
        ry.append(ry_current)

    return np.array(t), np.array(rx), np.array(ry)

# Set different timestep values so we can test accuracy of simulation and find ideal dt
dts = [0.1, 0.01, 0.001]

# Creating the plots and graphs
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
plt.tight_layout()

# Simulation runs with a default time step of dt = 0.01 if it isn't specified
t, rx, ry = simulate_particle(0.01)

# Plotting horizontal position over time onto graph
axes[0].plot(t, rx, label="rx(t) vs. t")
axes[0].set_xlabel("t (s)")
axes[0].set_ylabel("rx (m)")
axes[0].set_title("Horizontal Position vs Time")
axes[0].legend()

# Plotting vertical position over time onto graph
axes[1].plot(t, ry, label="ry(t) vs. t")
axes[1].set_xlabel("t (s)")
axes[1].set_ylabel("ry (m)")
axes[1].set_title("Vertical Position vs Time")
axes[1].legend()

# Comparison of bouncing ball trajectories for different timestep values which decrease
for dt in dts:
    t, rx, ry = simulate_particle(dt)
    axes[2].plot(rx, ry, label=f"dt={dt}")

axes[2].set_xlabel("rx (m)")
axes[2].set_ylabel("ry (m)")
axes[2].set_title("Hard Sphere Model for Ball Bouncing")
axes[2].legend()

plt.show()
