---
title: Gazebo Simulation Environment Setup
sidebar_label: Gazebo Setup
---

# Gazebo Simulation Environment Setup

In this chapter, we'll explore how to set up and configure the Gazebo simulation environment for robotics applications. Gazebo provides a realistic physics simulation that's essential for testing robotic algorithms before deployment on real hardware.

## Installing Gazebo

Gazebo can be installed in several ways depending on your system. The most common installation methods include:

### Installing from Package Manager (Ubuntu)

For Ubuntu systems, Gazebo can be installed using the apt package manager:

```bash
sudo apt update
sudo apt install gazebo libgazebo-dev
```

### Installing with ROS 2

If you're using ROS 2 (as covered in Module 1), Gazebo is often included in the installation. You can install the ROS 2 Gazebo packages:

```bash
sudo apt install ros-humble-gazebo-ros-pkgs ros-humble-gazebo-plugins
```

## Basic Gazebo Concepts

### Worlds
A world file defines the environment in which your robot will operate. It includes the physics properties, lighting, and static objects in the scene. Worlds are typically defined in SDF (Simulation Description Format) format.

### Models
Models represent the objects in your simulation, including robots, obstacles, and other entities. Models are also defined in SDF format and include visual, collision, and inertial properties.

### Plugins
Gazebo plugins provide additional functionality such as sensor simulation, physics control, and ROS 2 integration. Common plugins include:
- `libgazebo_ros_diff_drive.so` - Differential drive controller
- `libgazebo_ros_joint_state_publisher.so` - Joint state publisher
- `libgazebo_ros_imu.so` - IMU sensor simulation

## Creating Your First Gazebo World

Here's a basic example of a simple world file:

```xml
<?xml version="1.0" ?>
<sdf version="1.6">
  <world name="simple_world">
    <!-- Include a default ground plane -->
    <include>
      <uri>model://ground_plane</uri>
    </include>

    <!-- Include a default sun -->
    <include>
      <uri>model://sun</uri>
    </include>

    <!-- Add a simple box -->
    <model name="box">
      <pose>0 0 0.5 0 0 0</pose>
      <link name="link">
        <collision name="collision">
          <geometry>
            <box>
              <size>1 1 1</size>
            </box>
          </geometry>
        </collision>
        <visual name="visual">
          <geometry>
            <box>
              <size>1 1 1</size>
          </geometry>
        </visual>
        <inertial>
          <mass>1.0</mass>
          <inertia>
            <ixx>0.1667</ixx>
            <ixy>0</ixy>
            <ixz>0</ixz>
            <iyy>0.1667</iyy>
            <iyz>0</iyz>
            <izz>0.1667</izz>
          </inertia>
        </inertial>
      </link>
    </model>
  </world>
</sdf>
```

## Working with Robot Models

To simulate a robot in Gazebo, you need to define it using URDF (Unified Robot Description Format) and convert it to SDF if needed. Here's how to spawn a robot in Gazebo:

```bash
# Launch Gazebo with a specific world
gazebo --verbose worlds/simple_world.world

# Or launch through ROS 2
ros2 launch gazebo_ros gazebo.launch.py world:=/path/to/world.world
```

## ROS 2 Integration

Gazebo integrates seamlessly with ROS 2 through the `gazebo_ros` packages. This integration provides:

- Publisher/subscriber interfaces for sensor data
- Service interfaces for simulation control
- TF broadcasting for coordinate transforms
- Robot state publishing

### Gazebo-ROS Integration Example

Here's a complete example of launching a robot in Gazebo with ROS 2 control:

```xml
<!-- launch/gazebo_robot.launch.py -->
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # Launch Gazebo with a world
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            ])
        ]),
        launch_arguments={
            'world': PathJoinSubstitution([
                FindPackageShare('my_robot_gazebo'),
                'worlds',
                'simple_room.world'
            ])
        }.items()
    )

    # Spawn robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'my_robot',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.5'
        ],
        output='screen'
    )

    # Robot state publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'use_sim_time': True}]
    )

    return LaunchDescription([
        gazebo,
        spawn_entity,
        robot_state_publisher
    ])
```

### Robot Control in Gazebo

Here's an example of controlling a differential drive robot in Gazebo:

```python
# scripts/differential_drive_controller.py
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import math

class DifferentialDriveController(Node):
    def __init__(self):
        super().__init__('differential_drive_controller')

        # Create subscribers and publishers
        self.cmd_vel_sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )

        self.odom_pub = self.create_publisher(
            Odometry,
            '/odom',
            10
        )

        # Timer for control loop
        self.timer = self.create_timer(0.01, self.control_loop)  # 100Hz

        # Robot parameters
        self.wheel_base = 0.3  # meters
        self.wheel_radius = 0.05  # meters

        # Robot state
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.linear_vel = 0.0
        self.angular_vel = 0.0

    def cmd_vel_callback(self, msg):
        self.linear_vel = msg.linear.x
        self.angular_vel = msg.angular.z

    def control_loop(self):
        # Update robot pose based on differential drive kinematics
        dt = 0.01  # 100Hz

        # Calculate new pose
        self.theta += self.angular_vel * dt
        self.x += self.linear_vel * math.cos(self.theta) * dt
        self.y += self.linear_vel * math.sin(self.theta) * dt

        # Publish odometry
        odom_msg = Odometry()
        odom_msg.header.stamp = self.get_clock().now().to_msg()
        odom_msg.header.frame_id = 'odom'
        odom_msg.child_frame_id = 'base_link'

        odom_msg.pose.pose.position.x = self.x
        odom_msg.pose.pose.position.y = self.y
        odom_msg.pose.pose.orientation.z = math.sin(self.theta / 2.0)
        odom_msg.pose.pose.orientation.w = math.cos(self.theta / 2.0)

        odom_msg.twist.twist.linear.x = self.linear_vel
        odom_msg.twist.twist.angular.z = self.angular_vel

        self.odom_pub.publish(odom_msg)

def main(args=None):
    rclpy.init(args=args)
    controller = DifferentialDriveController()

    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Learning Objectives

By the end of this chapter, you will be able to:
- Install and configure Gazebo on your system
- Create and modify basic world files
- Understand the structure of Gazebo models
- Integrate Gazebo with ROS 2
- Launch simulation environments with custom worlds

## Hands-on Exercise

Create a simple world with a robot model and spawn it in Gazebo. Use ROS 2 to control the robot and observe its behavior in the simulated environment.

## Next Steps

In the next chapter, we'll explore Unity's approach to robotics simulation and how to set up the Unity Robotics environment.

---

### TODO Items
- [ ] Add more detailed examples of world files
- [ ] Include screenshots of Gazebo interface
- [ ] Add exercises for hands-on practice
- [ ] Include C++ examples alongside Python examples
- [ ] Add diagram: Gazebo world structure
- [ ] Add diagram: Model composition in SDF
- [ ] Add diagram: ROS-Gazebo integration