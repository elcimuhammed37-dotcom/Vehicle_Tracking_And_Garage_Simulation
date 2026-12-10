# Vehicle Tracking & Garage Simulation

A console-based Python project built primarily for **learning and practicing Object-Oriented Programming (OOP)**.

## Purpose
This repository is a hands-on study project developed step by step to reinforce core Python OOP concepts—such as encapsulation, class design, and object interaction—rather than a production application.

## Current Features
- **`Vehicle` Class**
  - Encapsulated attributes using `@property`: validated `fuel_level` (0–100) and a read-only `km` counter.
  - Engine controls (`start_engine`, `stop_engine`) and automatic license plate normalization.
  - Driving simulation (`drive`) with fuel consumption logic and validation checks.
  - Refueling (`refuel`) with tank capacity and engine-off safety rules.
- **`Garage` Class**
  - Dictionary-based storage mapping normalized license plates to `Vehicle` objects.
  - Capacity enforcement and duplicate plate checks (`add_vehicle`).
  - Plate-based search and removal (`find_vehicle`, `remove_vehicle`).
  - Occupancy rate reporting and vehicle listing (`list_garage`).

## Next Learning Step
- Extending the system with Inheritance and Polymorphism (e.g., `ElectricVehicle` and `Truck` subclasses).

## Usage
Run the script with Python 3:

```bash
python Vehicle_Tracking_Simulation.py
```
