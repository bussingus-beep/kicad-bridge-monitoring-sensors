"""
Vibration Analysis - Modal Response from Accelerometer Data
Real-time structural dynamics monitoring.
Author: Anthony Blake, PE
"""
import math

nx, ny, nz = 50, 25, 30
bridge_length, bridge_width, bridge_height = 120.0, 12.0, 10.0

def modal_shape(x, y, z, mode):
    """Calculate mode shape amplitude."""
    L = bridge_length
    W = bridge_width
    
    if mode == 1:  # First bending mode
        amp = math.sin(math.pi * x / L)
        freq = 2.5  # Hz
    elif mode == 2:  # Second bending mode
        amp = math.sin(2 * math.pi * x / L)
        freq = 6.2
    elif mode == 3:  # First torsional mode
        amp = math.sin(math.pi * x / L) * (y - W/2) / (W/2)
        freq = 8.1
    elif mode == 4:  # Third bending mode
        amp = math.sin(3 * math.pi * x / L)
        freq = 12.5
    else:
        amp, freq = 0, 0
    
    # Vertical distribution
    z_factor = 1 - 0.3 * (z / bridge_height)
    
    return amp * z_factor, freq

# Generate mode shapes
mode1_amp, mode2_amp, mode3_amp = [], [], []
frequency_field = []
damping_ratio = []
vibration_severity = []

dx = bridge_length / (nx - 1)
dy = bridge_width / (ny - 1)
dz = bridge_height / (nz - 1)

for k in range(nz):
    z = k * dz
    for j in range(ny):
        y = j * dy
        for i in range(nx):
            x = i * dx
            
            m1, f1 = modal_shape(x, y, z, 1)
            m2, f2 = modal_shape(x, y, z, 2)
            m3, f3 = modal_shape(x, y, z, 3)
            
            mode1_amp.append(m1)
            mode2_amp.append(m2)
            mode3_amp.append(m3)
            
            # Dominant frequency at point
            total_amp = abs(m1) + abs(m2) + abs(m3)
            if total_amp > 0:
                weighted_freq = (abs(m1)*f1 + abs(m2)*f2 + abs(m3)*f3) / total_amp
            else:
                weighted_freq = 0
            frequency_field.append(weighted_freq)
            
            # Damping ratio (higher at supports)
            support_proximity = min(x / 10, (bridge_length - x) / 10, 1)
            damp = 0.02 + 0.03 * (1 - support_proximity)
            damping_ratio.append(damp)
            
            # Vibration severity index
            severity = math.sqrt(m1**2 + m2**2 + m3**2) * 10
            vibration_severity.append(severity)

with open("vibration_modal_analysis.vtk", "w") as f:
    f.write("# vtk DataFile Version 2.0\nModal Vibration Analysis\nASCII\n")
    f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
    f.write(f"ORIGIN 0 0 0\nSPACING {dx:.4f} {dy:.4f} {dz:.4f}\n")
    f.write(f"POINT_DATA {nx*ny*nz}\n")
    
    for name, data in [("mode1_amplitude", mode1_amp), ("mode2_amplitude", mode2_amp),
                       ("mode3_amplitude", mode3_amp), ("dominant_frequency_Hz", frequency_field),
                       ("damping_ratio", damping_ratio), ("vibration_severity", vibration_severity)]:
        f.write(f"SCALARS {name} float\nLOOKUP_TABLE default\n")
        for v in data:
            f.write(f"{v:.4f}\n")

print("Generated: vibration_modal_analysis.vtk")
print(f"Grid: {nx}x{ny}x{nz} = {nx*ny*nz} points")
