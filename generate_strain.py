"""
Strain Monitoring - Time-History Response
Continuous strain gauge data acquisition system.
Author: Anthony Blake, PE
"""
import math

nx, ny, nz = 55, 28, 22
bridge_length, bridge_width, bridge_height = 100.0, 10.0, 6.0

# Time-varying load (traffic simulation)
def traffic_load(x, t, vehicle_speed=20):
    """Moving point load simulation."""
    vehicle_pos = (vehicle_speed * t) % bridge_length
    vehicle_weight = 150  # kN (heavy truck)
    
    # Load influence
    dist = abs(x - vehicle_pos)
    if dist < 5:
        load = vehicle_weight * (1 - dist / 5)
    else:
        load = 0
    return load

def calculate_strain_response(x, y, z, t):
    """Calculate strain at point and time."""
    L = bridge_length
    E = 200e9
    I = 0.3
    
    load = traffic_load(x, t)
    
    # Influence line for moment
    if 0 < x < L:
        a = x
        b = L - x
        moment_influence = a * b / L
    else:
        moment_influence = 0
    
    moment = load * moment_influence
    
    # Strain calculation
    h = bridge_height
    y_offset = (y - bridge_width/2) / (bridge_width/2) * 0.5  # Lateral distribution
    z_fiber = (z - h/2)  # Distance from neutral axis
    
    if I > 0:
        stress = moment * 1000 * z_fiber / I / 1e6
        strain = stress / 200 * 1000  # microstrain
    else:
        strain = 0
    
    return strain, stress, moment

# Generate for specific time snapshots
time_points = [0, 2, 4, 6]

dx = bridge_length / (nx - 1)
dy = bridge_width / (ny - 1)
dz = bridge_height / (nz - 1)

for t_idx, t in enumerate(time_points):
    strain_data = []
    stress_data = []
    moment_data = []
    fatigue_cycles = []
    
    for k in range(nz):
        z = k * dz
        for j in range(ny):
            y = j * dy
            for i in range(nx):
                x = i * dx
                
                strain, stress, moment = calculate_strain_response(x, y, z, t)
                strain_data.append(strain)
                stress_data.append(stress)
                moment_data.append(moment)
                
                # Fatigue cycle accumulation
                if abs(strain) > 50:
                    fatigue = abs(strain) / 1000
                else:
                    fatigue = 0
                fatigue_cycles.append(fatigue)
    
    filename = f"strain_response_t{t}s.vtk"
    with open(filename, "w") as f:
        f.write(f"# vtk DataFile Version 2.0\nStrain Response at t={t}s\nASCII\n")
        f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
        f.write(f"ORIGIN 0 0 0\nSPACING {dx:.4f} {dy:.4f} {dz:.4f}\n")
        f.write(f"POINT_DATA {nx*ny*nz}\n")
        
        f.write("SCALARS strain_microstrain float\nLOOKUP_TABLE default\n")
        for v in strain_data:
            f.write(f"{v:.3f}\n")
        
        f.write("SCALARS stress_MPa float\nLOOKUP_TABLE default\n")
        for v in stress_data:
            f.write(f"{v:.3f}\n")
        
        f.write("SCALARS bending_moment_kNm float\nLOOKUP_TABLE default\n")
        for v in moment_data:
            f.write(f"{v:.3f}\n")
        
        f.write("SCALARS fatigue_damage float\nLOOKUP_TABLE default\n")
        for v in fatigue_cycles:
            f.write(f"{v:.5f}\n")
    
    print(f"Generated: {filename}")

print(f"\nTotal grid: {nx}x{ny}x{nz} = {nx*ny*nz} points per timestep")
