# GreenSWIP – Robotics Assignment

This repository contains the completed GreenSWIP robotics assignment, covering sensor fusion, vision-based robot control, and autonomous navigation using ROS 2.

## Repository Structure

    greenswip_assignment/
    ├── module_a/
    │   ├── config/
    │   │   └── ekf_fixed.yaml
    │   ├── ekf_buggy.yaml
    │   ├── mock_sensors.py
    │   ├── mock_nav2_server.py
    │   └── frames_2026-12-05_00.22.21.pdf
    │
    ├── module_b/
    │   ├── Vision_control_starter.py
    │   └── sample_path.mp4
    │
    ├── module_c/
    │   ├── mock_nav2_server.py
    │   ├── nav2_commander_task.py
    │   └── nav2_params_snippet.yaml
    │
    └── README.md

## Requirements

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3
- OpenCV
- robot_localization
- tf2_ros
- Nav2
- RViz2

Source ROS 2 before executing the modules:

    source /opt/ros/jazzy/setup.bash

---

## Module A – Sensor Fusion and TF

Implements sensor simulation, Extended Kalman Filter configuration, and TF verification.

### Run mock sensors

    cd ~/greenswip_assignment/module_a
    python3 mock_sensors.py

### Run EKF with original configuration

    ros2 run robot_localization ekf_node --ros-args --params-file ekf_buggy.yaml

### Run EKF with corrected configuration

    ros2 run robot_localization ekf_node --ros-args --params-file config/ekf_fixed.yaml

### Verify TF

    ros2 run tf2_ros tf2_echo odom base_footprint

### Visualize TF frames

    ros2 run tf2_tools view_frames

---

## Module B – Vision-Based Robot Control

Implements green-object detection and robot velocity control using OpenCV and ROS 2.

### Features

- HSV-based green-object detection.
- Image processing and object tracking.
- Velocity command generation.
- Publishing velocity commands to `/cmd_vel`.
- Handling object loss and stopping conditions.

### Run

    cd ~/greenswip_assignment/module_b
    python3 Vision_control_starter.py

The script uses `sample_path.mp4` as its input video.

### Verify velocity commands

Open another terminal:

    source /opt/ros/jazzy/setup.bash
    ros2 topic echo /cmd_vel

---

## Module C – Nav2 and Autonomous Navigation

Implements waypoint-based navigation using Nav2 configuration, a mock navigation server, and the Nav2 Commander API.

### Features

- Nav2 parameter configuration.
- Costmap and geometry configuration.
- Waypoint-based navigation.
- Navigation status monitoring.
- Mid-execution abort handling.
- RViz2-based visualization.

### Run mock navigation server

    cd ~/greenswip_assignment/module_c
    python3 mock_nav2_server.py

### Run Nav2 Commander

Open another terminal:

    source /opt/ros/jazzy/setup.bash
    cd ~/greenswip_assignment/module_c
    python3 nav2_commander_task.py

### Configuration

The Nav2 configuration snippet is available at:

    module_c/nav2_params_snippet.yaml

---

## Testing and Verification

| Module | Verification |
|---|---|
| Module A | Sensor output, EKF filtering and TF frames |
| Module B | Green-object detection and `/cmd_vel` publishing |
| Module C | Waypoint navigation, abort handling and RViz2 visualization |

## Development Environment

- OS: Ubuntu 24.04 LTS
- ROS 2: Jazzy
- Language: Python 3
- Computer Vision: OpenCV
- Navigation: Nav2
- Visualization: RViz2
- Version Control: Git

## Repository Contents

The repository includes the completed assignment scripts, configuration files, video input, TF-related documentation, and supporting navigation utilities.
