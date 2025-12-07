---
title: ROS 2 Basics
sidebar_label: Basics
---

# ROS 2 Basics

In this chapter, we'll explore the fundamental concepts of ROS 2 and set up your development environment.

## Setting Up Your Environment

Before we dive into ROS 2, you'll need to set up your development environment. This section covers the installation process and basic configuration.

### Installing ROS 2

ROS 2 supports multiple operating systems, but the most common setup is on Ubuntu Linux. Here are the basic steps:

1. Set up your sources.list:
```bash
sudo apt update && sudo apt install curl gnupg lsb-release
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

2. Install ROS 2 packages:
```bash
sudo apt update
sudo apt install ros-humble-desktop
```

3. Environment setup:
```bash
source /opt/ros/humble/setup.bash
```

### Creating a Workspace

A ROS 2 workspace is a directory where you will develop and build ROS packages. Here's how to create one:

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
colcon build
source install/setup.bash
```

## Core Concepts

### Nodes

A node is an executable that uses ROS 2 to communicate with other nodes. You can think of a node as a process that performs computation. Nodes are organized in a graph and communicate with each other using messages.

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1
```

### Packages

A package is the basic building block of ROS. It contains nodes, libraries, and other resources needed for a specific function. A package can contain multiple nodes and libraries.

## Learning Objectives

By the end of this chapter, you will be able to:
- Set up a ROS 2 development environment
- Create and build a basic ROS 2 workspace
- Understand the concept of nodes and packages
- Create a simple publisher node

## Hands-on Exercise

Try creating your first ROS 2 package:

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_first_package
```

This command creates a new package called `my_first_package` using the ament_python build system.

## Next Steps

In the next chapter, we'll explore nodes and topics in more detail.

---

### TODO Items
- [ ] Add more detailed code examples
- [ ] Include diagrams of the ROS 2 architecture
- [ ] Add troubleshooting tips for common installation issues
- [ ] Create exercises for hands-on practice
- [ ] Add diagram: ROS 2 workspace structure
- [ ] Add diagram: Package creation process
- [ ] Add diagram: Node lifecycle states