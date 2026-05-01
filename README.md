# Structural Health Monitoring System - KiCad Integration
**Author: Anthony Blake, PE**  
**Structural Engineer | Georgia Institute of Technology, MS**  
**TRS Staffing Solutions | Former AECOM**

---

## Project Overview

Complete structural health monitoring (SHM) system integrating KiCad-designed sensor networks with real-time data acquisition and ParaView visualization. This project demonstrates the bridge between electronic design and structural engineering for smart infrastructure monitoring.

---

## Contents (8 VTK files)

### sensor-network/
**Bridge Sensor Placement Optimization**
- `bridge_structural_response.vtk` - 45,000 point structural analysis

| Scalar | Description |
|--------|-------------|
| deflection_mm | Vertical displacement |
| bending_moment_kNm | Internal forces |
| stress_MPa | Material stress |
| strain_microstrain | Deformation |
| sensor_coverage | Monitoring effectiveness |
| signal_quality | Data reliability |

### vibration-analysis/
**Modal Response Monitoring**
- `vibration_modal_analysis.vtk` - 37,500 point modal analysis

| Mode | Frequency | Type |
|------|-----------|------|
| Mode 1 | 2.5 Hz | 1st Bending |
| Mode 2 | 6.2 Hz | 2nd Bending |
| Mode 3 | 8.1 Hz | 1st Torsional |

### strain-monitoring/
**Time-History Response**
- `strain_response_t0s.vtk` through `strain_response_t6s.vtk`
- 33,880 points × 4 time steps

### data-acquisition/
**DAQ System Performance**
- `daq_signal_analysis.vtk` - Signal processing analysis
- `daq_specifications.txt` - Hardware specifications

---

## KiCad Design Integration

### PCB Components
```
┌─────────────────────────────────────┐
│  SHM-DAQ-Rev3 Data Acquisition      │
│  ┌─────┐  ┌─────┐  ┌─────┐         │
│  │STM32│──│ADC  │──│ETH  │         │
│  │F407 │  │12bit│  │PHY  │         │
│  └─────┘  └─────┘  └─────┘         │
│     │        │                      │
│  ┌──┴────────┴──┐                   │
│  │ 6-CH INPUT   │                   │
│  │ CONDITIONING │                   │
│  └──────────────┘                   │
└─────────────────────────────────────┘
```

### Sensor Network
- 10 sensors across bridge span
- Strain gauges, accelerometers, displacement transducers
- RS-485 communication bus
- Ethernet data uplink

---

## ParaView Visualization

### Sensor Coverage Analysis
```
1. Open bridge_structural_response.vtk
2. Threshold → sensor_coverage > 0.5
3. Color by: stress_MPa or strain_microstrain
4. Identifies monitoring gaps
```

### Modal Animation
```
1. Open vibration_modal_analysis.vtk
2. Warp By Scalar → mode1_amplitude
3. Scale factor: 100
4. Animate to show vibration shape
```

### Time-Series Analysis
```
1. Open all strain_response_t*.vtk files
2. Use temporal interpolation
3. Plot Over Time filter for AUC
```

---

## Engineering Standards

| Standard | Application |
|----------|-------------|
| ASCE 7 | Load combinations |
| ACI 318 | Concrete design |
| AISC 360 | Steel design |
| FHWA | Bridge inspection |

---

## Technical Skills Demonstrated

- KiCad PCB design for sensor systems
- Structural dynamics and modal analysis
- Python automation for engineering
- Real-time data acquisition
- Fatigue life assessment
- FEA visualization workflows

---

## Requirements
- ParaView 5.x
- Python 3.x
- KiCad 6.x (for schematic review)

---

## Contact
**Anthony Blake, PE**  
Bussingus@gmail.com

## License
MIT License - See LICENSE file
