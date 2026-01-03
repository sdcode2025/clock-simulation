import numpy as np
import matplotlib.pyplot as plt

def kalman_filter(measurements, process_variance, measurement_variance):
    """
    Simplified 1D Kalman Filter for Clock Signal.
    """
    n = len(measurements)
    post_estimate = np.zeros(n)  # Filtered output
    p = np.zeros(n)             # Error covariance
    
    # Initial guesses
    post_estimate[0] = measurements[0]
    p[0] = 1.0
    
    for k in range(1, n):
        # 1. PREDICT step
        prior_estimate = post_estimate[k-1]
        prior_p = p[k-1] + process_variance
        
        # 2. UPDATE step (Measurement)
        kalman_gain = prior_p / (prior_p + measurement_variance)
        post_estimate[k] = prior_estimate + kalman_gain * (measurements[k] - prior_estimate)
        p[k] = (1 - kalman_gain) * prior_p
        
    return post_estimate

# --- Data Generation (Reusing your previous logic) ---
t = np.linspace(0, 10, 1000)
true_signal = np.sin(2 * np.pi * 1.0 * t)  # Ideal Clock
noise = np.random.normal(0, 0.2, len(t))   # White Noise
drift = np.cumsum(np.random.normal(0, 0.02, len(t))) # Random Walk
noisy_signal = true_signal + noise + drift

# --- Apply Kalman Filter ---
# process_variance (Q): How much we trust our model (Physics)
# measurement_variance (R): How much we trust the noisy sensor
filtered_signal = kalman_filter(noisy_signal, process_variance=1e-4, measurement_variance=0.04)

# --- Visualization ---
plt.figure(figsize=(12, 6))
plt.plot(t, noisy_signal, label='Noisy Measurement', alpha=0.4, color='gray')
plt.plot(t, true_signal, label='True Ideal Signal', linestyle='--', color='blue')
plt.plot(t, filtered_signal, label='Kalman Filtered Output', color='red', linewidth=2)
plt.title('Kalman Filter: Tracking Ideal Clock from Noisy Data')
plt.legend()
plt.grid(True)
plt.show()
