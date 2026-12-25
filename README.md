# PID Control Lab

A hands-on controls engineering project exploring the modeling, simulation, and tuning of an industrial temperature control system.

## Overview

This project simulates a heated chamber and develops feedback controllers to regulate its temperature under changing operating conditions. The objective is to build a practical understanding of process dynamics, control loop tuning, and PLC implementation.

## System Model

- Process variable (PV): chamber temperature
- Setpoint (SP): desired temperature
- Manipulated variable (MV): heater power
- Process dynamics: first-order thermal response
- Disturbance: changes in ambient temperature

```text
Setpoint → Controller → Heater → Thermal Process
               ↑                      │
               └── Temperature Sensor ┘
```

## Development Roadmap

1. Open-loop process modeling and step-response analysis
2. Proportional (P) control
3. Proportional-integral (PI) control
4. Proportional-integral-derivative (PID) control
5. Disturbance rejection, saturation, and anti-windup
6. PLC implementation using IEC 61131-3 Structured Text

## Performance Metrics

- Rise time
- Settling time
- Percentage overshoot
- Steady-state error
- Recovery time following a disturbance

## Technology Stack

- Python
- NumPy and Matplotlib for numerical analysis and visualization
- PLC Structured Text (planned)

## Project Status

In development. Simulation results, controller comparisons, plots, and verification tests will be documented as each phase is completed.

## Disclaimer

This is an independent educational simulation. It does not use proprietary industrial control logic, plant data, or equipment parameters and is not intended to control real equipment.
