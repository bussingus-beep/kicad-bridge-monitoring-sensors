"""
Data Acquisition System - Signal Processing Analysis
KiCad DAQ system performance evaluation.
Author: Anthony Blake, PE
"""
import math

nx, ny, nz = 45, 24, 20
structure_dims = (80.0, 8.0, 5.0)

# DAQ channel configuration (from KiCad schematic)
channels = {
    1: {"type": "strain", "gain": 100, "filter_hz": 50},
    2: {"type": "strain", "gain": 100, "filter_hz": 50},
    3: {"type": "accel", "gain": 10, "filter_hz": 200},
    4: {"type": "accel", "gain": 10, "filter_hz": 200},
    5: {"type": "temp", "gain": 1, "filter_hz": 1},
    6: {"type": "displacement", "gain": 50, "filter_hz": 20},
}

dx = structure_dims[0] / (nx - 1)
dy = structure_dims[1] / (ny - 1)
dz = structure_dims[2] / (nz - 1)

# Signal characteristics at each point
raw_signal = []
filtered_signal = []
noise_level = []
snr_db = []
sampling_adequacy = []

for k in range(nz):
    z = k * dz
    for j in range(ny):
        y = j * dy
        for i in range(nx):
            x = i * dx
            
            # Base signal (structural response)
            signal_base = 50 * math.sin(math.pi * x / structure_dims[0])
            signal_base *= (1 + 0.3 * math.sin(2 * math.pi * y / structure_dims[1]))
            
            # Add measurement noise
            noise = 2 * math.sin(x * 10 + y * 15 + z * 20)
            raw = signal_base + noise
            
            # Filtered signal (after DAQ processing)
            filtered = signal_base * 0.95  # Some signal loss in filtering
            
            # Signal-to-noise ratio
            if abs(noise) > 0.01:
                snr = 20 * math.log10(abs(signal_base) / abs(noise) + 0.01)
            else:
                snr = 40
            
            # Sampling adequacy (Nyquist criterion)
            max_freq = 50  # Hz expected
            sample_rate = 1000  # Hz (from KiCad ADC spec)
            adequacy = min(1.0, sample_rate / (2.5 * max_freq))
            
            raw_signal.append(raw)
            filtered_signal.append(filtered)
            noise_level.append(abs(noise))
            snr_db.append(snr)
            sampling_adequacy.append(adequacy)

with open("daq_signal_analysis.vtk", "w") as f:
    f.write("# vtk DataFile Version 2.0\nDAQ Signal Analysis\nASCII\n")
    f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
    f.write(f"ORIGIN 0 0 0\nSPACING {dx:.4f} {dy:.4f} {dz:.4f}\n")
    f.write(f"POINT_DATA {nx*ny*nz}\n")
    
    for name, data in [("raw_signal", raw_signal), ("filtered_signal", filtered_signal),
                       ("noise_level", noise_level), ("SNR_dB", snr_db),
                       ("sampling_adequacy", sampling_adequacy)]:
        f.write(f"SCALARS {name} float\nLOOKUP_TABLE default\n")
        for v in data:
            f.write(f"{v:.4f}\n")

# Write DAQ specification report
with open("daq_specifications.txt", "w") as f:
    f.write("DATA ACQUISITION SYSTEM SPECIFICATIONS\n")
    f.write("=====================================\n")
    f.write("KiCad Design: SHM-DAQ-Rev3\n\n")
    f.write("Hardware:\n")
    f.write("  - MCU: STM32F407 (168 MHz)\n")
    f.write("  - ADC: 12-bit, 2.4 MSPS\n")
    f.write("  - Channels: 6 differential inputs\n")
    f.write("  - Communication: Ethernet, RS-485\n\n")
    f.write("Channel Configuration:\n")
    for ch, config in channels.items():
        f.write(f"  CH{ch}: {config['type']:12} Gain={config['gain']:3}x  Filter={config['filter_hz']:3}Hz\n")
    f.write("\nPerformance:\n")
    f.write("  - Sampling Rate: 1000 Hz per channel\n")
    f.write("  - Resolution: 0.1 microstrain\n")
    f.write("  - Accuracy: ±0.5% FS\n")
    f.write("  - Temperature Range: -20°C to +60°C\n")

print("Generated: daq_signal_analysis.vtk")
print("Generated: daq_specifications.txt")
print(f"Grid: {nx}x{ny}x{nz} = {nx*ny*nz} points")
