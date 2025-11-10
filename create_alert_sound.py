"""
Generate alert sound for the Driver Monitoring System
Creates a simple beep sound if no alert sound exists
"""

import os
import numpy as np
from scipy.io import wavfile

def generate_alert_sound():
    """
    Generate a simple alert beep sound
    """
    # Create sounds directory
    os.makedirs("sounds", exist_ok=True)
    
    output_path = "sounds/alert.wav"
    
    # Check if sound already exists
    if os.path.exists(output_path):
        print(f"[INFO] Alert sound already exists at: {output_path}")
        return
    
    # Sound parameters
    sample_rate = 44100  # Hz
    duration = 0.5  # seconds
    frequency = 1000  # Hz (beep frequency)
    
    # Generate time array
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # Generate beep sound (sine wave)
    beep = np.sin(2 * np.pi * frequency * t)
    
    # Apply fade in/out to avoid clicking
    fade_samples = int(0.01 * sample_rate)  # 10ms fade
    beep[:fade_samples] *= np.linspace(0, 1, fade_samples)
    beep[-fade_samples:] *= np.linspace(1, 0, fade_samples)
    
    # Create three beeps with gaps
    gap = np.zeros(int(0.1 * sample_rate))  # 100ms gap
    alert = np.concatenate([beep, gap, beep, gap, beep])
    
    # Convert to 16-bit integer
    alert = np.int16(alert * 32767)
    
    # Save as WAV file
    wavfile.write(output_path, sample_rate, alert)
    
    print(f"[SUCCESS] Alert sound created at: {output_path}")
    print(f"[INFO] Duration: {len(alert)/sample_rate:.2f} seconds")

if __name__ == "__main__":
    try:
        generate_alert_sound()
    except Exception as e:
        print(f"[ERROR] Failed to generate alert sound: {e}")
        print("[INFO] You can manually place an alert.wav file in the 'sounds/' directory")