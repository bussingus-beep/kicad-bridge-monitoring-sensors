"""
Structural Health Monitoring - Sensor Network Analysis
KiCad-integrated sensor placement for bridge monitoring system.
Author: Anthony Blake, PE
Structural Engineer | Georgia Tech MS
"""
import math

# Bridge geometry (meters)
bridge_length = 120.0
bridge_width = 12.0
bridge_height = 8.0

# Grid parameters (larger for detailed analysis)
nx, ny, nz = 60, 30, 25
spacing_x = bridge_length / (nx - 1)
spacing_y = bridge_width / (ny - 1)
spacing_z = bridge_height / (nz - 1)

# Sensor locations (from KiCad PCB network design)
sensors = [
    {"id": "S01", "pos": (10, 6, 0), "type": "strain", "channel": 1},
    {"id": "S02", "pos": (30, 6, 0), "type": "strain", "channel": 2},
    {"id": "S03", "pos": (60, 6, 0), "type": "strain", "channel": 3},
    {"id": "S04", "pos": (90, 6, 0), "type": "strain", "channel": 4},
    {"id": "S05", "pos": (110, 6, 0), "type": "strain", "channel": 5},
    {"id": "S06", "pos": (30, 6, 4), "type": "accelerometer", "channel": 6},
    {"id": "S07", "pos": (60, 6, 4), "type": "accelerometer", "channel": 7},
    {"id": "S08", "pos": (90, 6, 4), "type": "accelerometer", "channel": 8},
    {"id": "S09", "pos": (60, 3, 0), "type": "displacement", "channel": 9},
    {"id": "S10", "pos": (60, 9, 0), "type": "displacement", "channel": 10},
]

def get_structural_response(x, y, z, load_case="traffic"):
    """Calculate structural response at point."""
    
    # Simply supported beam deflection model
    L = bridge_length
    w = 50  # kN/m distributed load
    E = 200e9  # Steel modulus (Pa)
    I = 0.5  # Moment of inertia (m^4)
    
    # Deflection (simplified beam theory)
    if 0 < x < L:
        deflection = (w * x * (L**3 - 2*L*x**2 + x**3)) / (24 * E * I)
        deflection *= 1000  # Convert to mm
    else:
        deflection = 0
    
    # Bending moment
    moment = w * x * (L - x) / 2  # kN·m
    
    # Stress (at bottom fiber, assuming rectangular section)
    h = bridge_height
    stress = moment * 1000 * (h/2) / I / 1e6  # MPa
    
    # Add dynamic effect for traffic load
    if load_case == "traffic":
        dynamic_factor = 1 + 0.2 * math.sin(2 * math.pi * x / 20)
        stress *= dynamic_factor
        deflection *= dynamic_factor
    
    # Strain (microstrain)
    strain = stress / 200000 * 1e6  # με
    
    return deflection, moment, stress, strain

def distance_to_nearest_sensor(x, y, z):
    """Find distance to nearest sensor."""
    min_dist = float('inf')
    nearest_id = None
    for s in sensors:
        d = math.sqrt((x - s["pos"][0])**2 + 
                      (y - s["pos"][1])**2 + 
                      (z - s["pos"][2])**2)
        if d < min_dist:
            min_dist = d
            nearest_id = s["id"]
    return min_dist, nearest_id

# Generate structural response field
deflection_field = []
moment_field = []
stress_field = []
strain_field = []
sensor_coverage = []
signal_quality = []

for k in range(nz):
    z = k * spacing_z
    for j in range(ny):
        y = j * spacing_y
        for i in range(nx):
            x = i * spacing_x
            
            defl, mom, stress, strain = get_structural_response(x, y, z)
            deflection_field.append(defl)
            moment_field.append(mom)
            stress_field.append(stress)
            strain_field.append(strain)
            
            # Sensor coverage analysis
            dist, _ = distance_to_nearest_sensor(x, y, z)
            coverage = max(0, 1 - dist / 30)  # 30m effective range
            sensor_coverage.append(coverage)
            
            # Signal quality (affected by distance and interference)
            signal = coverage * (1 - 0.1 * abs(z - 4) / 4)
            signal_quality.append(max(0, signal))

# Write main structural response file
with open("bridge_structural_response.vtk", "w") as f:
    f.write("# vtk DataFile Version 2.0\nBridge Structural Health Monitoring\nASCII\n")
    f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
    f.write(f"ORIGIN 0 0 0\nSPACING {spacing_x:.4f} {spacing_y:.4f} {spacing_z:.4f}\n")
    f.write(f"POINT_DATA {nx*ny*nz}\n")
    
    f.write("SCALARS deflection_mm float\nLOOKUP_TABLE default\n")
    for v in deflection_field:
        f.write(f"{v:.4f}\n")
    
    f.write("SCALARS bending_moment_kNm float\nLOOKUP_TABLE default\n")
    for v in moment_field:
        f.write(f"{v:.2f}\n")
    
    f.write("SCALARS stress_MPa float\nLOOKUP_TABLE default\n")
    for v in stress_field:
        f.write(f"{v:.2f}\n")
    
    f.write("SCALARS strain_microstrain float\nLOOKUP_TABLE default\n")
    for v in strain_field:
        f.write(f"{v:.2f}\n")
    
    f.write("SCALARS sensor_coverage float\nLOOKUP_TABLE default\n")
    for v in sensor_coverage:
        f.write(f"{v:.3f}\n")
    
    f.write("SCALARS signal_quality float\nLOOKUP_TABLE default\n")
    for v in signal_quality:
        f.write(f"{v:.3f}\n")

print("Generated: bridge_structural_response.vtk")
print(f"Grid: {nx}x{ny}x{nz} = {nx*ny*nz} points")
print(f"Sensors: {len(sensors)} monitoring points")
