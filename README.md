# 🕰️ Simulation of Noisy Clock Signals & Time Stability Analysis

### 🚀 Project Overview
This project simulates the behavior of a real-world quartz oscillator by modeling timing errors using **Stochastic Differential Equations (SDEs)**. It bridges the gap between **Computational Physics** and **Timing System Engineering**.

The simulation generates a synthetic clock signal and introduces two primary noise sources found in atomic and quartz clocks:
1.  **White Frequency Noise:** Simulating thermal noise in electronics.
2.  **Random Walk Frequency Drift (Brownian Motion):** Simulating long-term instability due to environmental factors (temperature, aging).

---

### 📊 Simulation Results
*(A visual representation of Signal vs. Drift)*

![Simulation Output](output_graph.png)

> **Analysis of the Plot:**
> * **Top Panel:** Shows the ideal clock (blue dashed) vs. the noisy clock (orange). The high-frequency "fuzziness" represents white noise.
> * **Bottom Panel:** Displays the cumulative **Frequency Drift** (Red). This follows a Random Walk pattern, demonstrating how timing errors accumulate over time (Non-stationary process), necessitating correction algorithms like **Kalman Filters**.

---

### 🛠️ Tech Stack & Concepts
* **Language:** Python 3
* **Libraries:** `NumPy` (Numerical computing), `Matplotlib` (Visualization)
* **Physics Concepts:**
    * Stochastic Processes (Random Walk / Wiener Process)
    * Signal-to-Noise Ratio (SNR) analysis
    * Time Deviation & Stability Metrics

---

### 💻 How to Run
Ensure you have Python installed.

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/sdcode2025/clock-simulation.git](https://github.com/sdcode2025/clock-simulation.git)
    cd clock-simulation
    ```

2.  **Install dependencies:**
    ```bash
    pip install numpy matplotlib
    ```

3.  **Run the simulation:**
    ```bash
    python3 clock_sim.py
    ```

---

### 👨‍🔬 About the Author
**Suvankar Das** M.Sc. in Physics | Computational Modeling Enthusiast  
*Connecting Physics principles with System Engineering.*
