"""
PID Motor Control Simulation
Author: Bochra Oudha
Date: October 2025
Description:
    This simulation demonstrates how a PID controller (Proportional, Integral, Derivative)
    can control the speed of a DC motor. The system starts with zero speed and tries to 
    reach a target (setpoint) speed using feedback control.
"""

import numpy as np
import matplotlib.pyplot as plt

# PID parameters
Kp = 0.8   # Proportional gain
Ki = 0.4   # Integral gain
Kd = 0.05  # Derivative gain

# Simulation parameters
dt = 0.01                     # Time step
time = np.arange(0, 10, dt)   # 10 seconds
setpoint = 1.0                # Desired speed (normalized)
speed = 0.0                   # Initial motor speed
integral = 0.0
previous_error = 0.0

speeds = []
controls = []

# Simulation loop
for t in time:
    # Calculate error
    error = setpoint - speed
    
    # Integrate error
    integral += error * dt
    
    # Derivative of error
    derivative = (error - previous_error) / dt
    
    # PID control law
    control = Kp * error + Ki * integral + Kd * derivative
    
    # Simple motor model (speed response)
    speed += (control - 0.2 * speed) * dt
    
    # Save data
    previous_error = error
    speeds.append(speed)
    controls.append(control)

# Plot results
plt.figure(figsize=(10, 6))

# Speed vs Time
plt.subplot(2, 1, 1)
plt.plot(time, [setpoint]*len(time), 'r--', label='Setpoint')
plt.plot(time, speeds, 'b', label='Motor Speed')
plt.title('PID Motor Speed Control Simulation')
plt.xlabel('Time [s]')
plt.ylabel('Speed')
plt.legend()
plt.grid()

# Control signal
plt.subplot(2, 1, 2)
plt.plot(time, controls, 'g', label='Control Signal')
plt.xlabel('Time [s]')
plt.ylabel('Control Effort')
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

