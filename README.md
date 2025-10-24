# ⚙️ PID Motor Control Simulation in Python

This project simulates a **PID controller** (Proportional–Integral–Derivative) that regulates the speed of a DC motor using Python.  
It demonstrates how feedback control helps achieve stability and accuracy in dynamic systems.

---

## 🎯 Objective
To simulate a PID control loop that drives a DC motor to reach a target speed (setpoint) with minimal overshoot and steady-state error.

---

## 🧠 Description
The simulation models:
- A simple first-order DC motor response.
- A PID controller adjusting the control signal based on proportional, integral, and derivative terms.

The program plots both the motor speed and control effort over time to visualize how the PID stabilizes the system.

---

## 🧰 Tools & Libraries
- **Python 3.x (Spyder / Anaconda)**
- **NumPy**
- **Matplotlib**

---

## 📂 Project Structure

pid-motor-control-simulation/
├─ src/
│ └─ pid_control.py
├─ images/
│ └─ speed_response.png
├─ docs/
│ └─ PID_Motor_Control_Report.pdf
├─ README.md
└─ LICENSE



---

## 📊 Results
The PID controller successfully drives the motor speed to match the setpoint while keeping the response smooth and stable.  
The control signal decreases as the motor approaches the target, demonstrating feedback efficiency.

![PID Simulation Result](images/speed_response.png)

---

## 🧾 Report
A detailed report is available in  
[`docs/PID_Motor_Control_Report.pdf`](docs/PID_Motor_Control_Report.pdf)

---

## 👩‍💻 Author
**Bochra Oudha**  
Master’s Student in Embedded Systems  
October 2025

---

## 📜 License
This project is released under the **MIT License**.







