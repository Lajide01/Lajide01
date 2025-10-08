## Installation
#!/bin/sh
#mkdir -p ~/rps2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/Lajide01/swarm_laser_defense_ros2.git
cd ..
colcon build
source install/setup.sh

#rose2 launch swarm_laser_defense_ros2 defense_system.launch.py
