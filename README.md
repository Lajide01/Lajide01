# Swarm Laser Defense Rose Simulation

An Autonomous defense system that uses swarm intelligence and high energy laser
to neutralize incoming swarms of attack drones

## Overview

Tis ROS2 package simulates a muulti-agent system tha detects, tracks and neutralize incoming swarms of attack drones

## Architecture
- **Drone Spawners*: Simulates incoming drone swarms
- **SensorFusion Node**: Aggregates radar, EO/IR, and RF data
- **Swarm Controler**: Assigns agents to targets using Particle Swarm Optimization--PSO-inspired logic
- **Laser Targeting Node**: Computes aimpoints and simulates laser engagement
- **Visulalizer Node**: Displays Simulation in RViz/Gazebo

## Installation
#!/bin/sh
mkdir -p ~/rps2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/Lajide01/swarm_laser_defense_ros2.git
cd ..
colcon build
source install/setup.sh

rose2 launch swarm_laser_defense_ros2 defense_system.launch.py
