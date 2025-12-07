---
title: Nodes and Topics in ROS 2
sidebar_label: Nodes and Topics
---

# Nodes and Topics in ROS 2

This chapter explores two of the most fundamental concepts in ROS 2: nodes and topics. Understanding these concepts is crucial for building distributed robotic systems.

## Understanding Nodes

A node is an executable that uses ROS 2 to communicate with other nodes. Nodes are organized in a graph and communicate with each other using messages. In ROS 2, nodes are more isolated than in ROS 1, with better support for multi-robot systems.

### Node Lifecycle

In ROS 2, nodes follow a lifecycle pattern that allows for more controlled state management:

1. **Unconfigured**: Initial state when the node is created
2. **Inactive**: Node is configured but not executing callbacks
3. **Active**: Node is executing callbacks and participating in communications
4. **Finalized**: Node is shutting down

### Creating a Node

Here's a more detailed example of creating a node in Python:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TalkerNode(Node):

    def __init__(self):
        super().__init__('talker')

        # Create a publisher
        self.publisher = self.create_publisher(String, 'chatter', 10)

        # Create a timer to publish messages periodically
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Counter for messages
        self.i = 0

        self.get_logger().info('Talker node started')

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)

    talker = TalkerNode()

    try:
        rclpy.spin(talker)
    except KeyboardInterrupt:
        pass
    finally:
        talker.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Topics and Message Passing

Topics are named buses over which nodes exchange messages. A node can publish messages to a topic or subscribe to messages from a topic. This creates a many-to-many relationship where multiple nodes can publish to and subscribe from the same topic.

### Publisher-Subscriber Pattern

The publisher-subscriber pattern in ROS 2 allows for loose coupling between nodes:

- Publishers send messages to topics without knowing who (if anyone) is subscribed
- Subscribers receive messages from topics without knowing who (if anyone) is publishing
- This enables flexible system design and easy component replacement

### Creating a Subscriber

Here's an example of creating a subscriber node:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ListenerNode(Node):

    def __init__(self):
        super().__init__('listener')

        # Create a subscription
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

        self.get_logger().info('Listener node started')

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)

    listener = ListenerNode()

    try:
        rclpy.spin(listener)
    except KeyboardInterrupt:
        pass
    finally:
        listener.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Advanced Publisher-Subscriber with Custom Message

Here's an example using a custom message for robotics applications:

```python
# Custom message definition (save as MyRobot.msg)
# float64 position_x
# float64 position_y
# float64 orientation
# string status

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from my_robot_interfaces.msg import RobotState  # Custom message

class RobotStatePublisher(Node):

    def __init__(self):
        super().__init__('robot_state_publisher')
        self.publisher = self.create_publisher(RobotState, 'robot_state', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = RobotState()
        msg.position_x = 1.0 + self.i * 0.1
        msg.position_y = 2.0 + self.i * 0.1
        msg.orientation = 0.0
        msg.status = 'active'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: x={msg.position_x}, y={msg.position_y}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    robot_state_publisher = RobotStatePublisher()

    try:
        rclpy.spin(robot_state_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        robot_state_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Quality of Service (QoS) Settings

ROS 2 introduces Quality of Service settings that allow you to configure how messages are delivered:

- **Reliability**: Best effort vs. reliable delivery
- **Durability**: Volatile vs. transient local
- **History**: Keep last N messages vs. keep all messages
- **Depth**: Size of the message queue

## Learning Objectives

By the end of this chapter, you will be able to:
- Create publisher and subscriber nodes in ROS 2
- Understand the publisher-subscriber communication pattern
- Configure Quality of Service settings for topics
- Implement a simple publisher-subscriber system

## Hands-on Exercise

Create a simple publisher-subscriber system:

1. Create a publisher that sends temperature readings
2. Create a subscriber that logs these readings
3. Configure appropriate QoS settings for the topic

## Next Steps

In the next chapter, we'll explore services and actions, which provide different communication patterns in ROS 2.

---

### TODO Items
- [ ] Add more detailed examples of QoS configurations
- [ ] Include diagrams showing publisher-subscriber architecture
- [ ] Add exercises for hands-on practice
- [ ] Include C++ examples alongside Python examples
- [ ] Add diagram: Publisher-subscriber communication pattern
- [ ] Add diagram: QoS settings impact on communication
- [ ] Add diagram: Message queue architecture