import numpy as np
import matplotlib.pyplot as plt

def generate_clock_signal(duration_sec=100, sampling_rate=100):
    """
    Generates a clock signal with White Noise and Random Walk (Brownian Motion).
    """
    t = np.linspace(0, duration_sec, duration_sec * sampling_rate)
    n_samples = len(t)
    
    # 1. Ideal Clock (Perfect periodic signal)
    # Frequency = 1 Hz for simplicity
    ideal_signal = np.sin(2 * np.pi * 1.0 * t)
    
    # 2. Add Noise (Simulating Real World Oscillator)
    # White Noise (Thermal noise in electronics)
    white_noise = np.random.normal(0, 0.1, n_samples)
    
    # Random Walk (Frequency drift / Temperature effects)
    # Cumulative sum of small random steps
    random_walk = np.cumsum(np.random.normal(0, 0.002, n_samples))
    
    # Total Noisy Signal
    noisy_signal = ideal_signal + white_noise + random_walk
    
    return t, ideal_signal, noisy_signal, random_walk

def plot_results(t, ideal, noisy, drift):
    plt.figure(figsize=(12, 6))
    
    # Subplot 1: Signal Visualization
    plt.subplot(2, 1, 1)
    plt.plot(t[:500], ideal[:500], label='Ideal Clock', linestyle='--')
    plt.plot(t[:500], noisy[:500], label='Noisy Clock', alpha=0.7)
    plt.title('Clock Signal Simulation (First 5 Seconds)')
    plt.legend()
    plt.grid(True)
    
    # Subplot 2: Stability / Drift Analysis
    plt.subplot(2, 1, 2)
    plt.plot(t, drift, color='red', label='Frequency Drift (Random Walk)')
    plt.title('Time Stability Analysis: Cumulative Drift over Time')
    plt.xlabel('Time (seconds)')
    plt.ylabel('Deviation')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    print("Initializing Clock Simulation...")
    t, ideal, noisy, drift = generate_clock_signal()
    
    print(f"Simulation Complete. Total Samples: {len(t)}")
    print(f"Mean Drift Error: {np.mean(drift):.4f}")
    print(f"Drift Variance: {np.var(drift):.4f}")
    
    plot_results(t, ideal, noisy, drift)
