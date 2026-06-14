# NeuroNav: Neuromorphic Reflex-Based Obstacle Avoidance Robot

## Overview

NeuroNav is an autonomous robot simulation inspired by biological reflex systems. The robot continuously senses its environment using five directional sensors and makes real-time navigation decisions to avoid obstacles while moving toward a target goal.

Unlike traditional path-planning approaches that require a complete map of the environment, NeuroNav uses reflex-based navigation, allowing it to react immediately to obstacles and dynamically adapt its movement.

---

## Problem Statement

**Obstacle Avoidance Robot Simulation**

Design and simulate a robot that learns navigation patterns similarly to reflex actions in humans.

---

## Features

* Autonomous robot navigation
* Five-direction obstacle sensing
* Reflex-based obstacle avoidance
* Goal-seeking behavior
* Real-time environment interaction
* Dynamic steering decisions
* Performance metrics dashboard
* Autonomous target acquisition

---

## System Architecture

Environment
→ Sensor Layer
→ Reflex Processing Layer
→ Direction Selection Module
→ Goal Seeking Module
→ Motion Controller
→ Robot Movement

---

## Sensor Configuration

The robot uses five directional sensors:

* Far Left (-90°)
* Left (-45°)
* Front (0°)
* Right (+45°)
* Far Right (+90°)

These sensors continuously measure free space around the robot and help determine the safest movement direction.

---

## Working Principle

### Goal Seeking

The robot continuously calculates the direction of the target goal and adjusts its heading toward it.

### Reflex-Based Navigation

When an obstacle is detected within a critical distance:

1. The robot evaluates all sensor readings.
2. The safest direction is identified.
3. The robot performs an immediate steering correction.
4. Navigation continues toward the goal.

This behavior mimics biological reflexes, where rapid responses occur without extensive planning.

---

## Technologies Used

* Python
* Pygame

---

## Project Structure

```text
NeuroNav/
│
├── main.py
├── environment.py
├── config.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd NeuroNav
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulation:

```bash
python main.py
```

---

## Performance Metrics

The simulation tracks:

* Goals Reached
* Distance Travelled
* Obstacles Avoided
* Current Navigation Mode

  * GOAL SEEK
  * REFLEX

---

## Results

The robot successfully:

* Detects obstacles in real time
* Selects safe navigation directions
* Avoids collisions
* Reaches dynamically generated goals
* Demonstrates reflex-inspired autonomous behavior

---

## Future Improvements

* Reinforcement Learning
* Spiking Neural Networks
* Dynamic Environment Generation
* Drone Integration
* Multi-Agent Navigation
* Real Hardware Deployment

---

## Authors

Shaik Md Suraim
Ananya
Niyaz

Mohan Babu University

Department of Computer Science and Engineering

---

## License

This project is developed for educational and hackathon purposes.
