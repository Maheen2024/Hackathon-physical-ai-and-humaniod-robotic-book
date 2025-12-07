---
title: Services and Actions in ROS 2
sidebar_label: Services and Actions
---

# Services and Actions in ROS 2

In addition to the publisher-subscriber pattern, ROS 2 provides two other communication patterns: services and actions. These patterns are useful for different types of interactions between nodes.

## Services

Services provide a request-response communication pattern, which is synchronous and blocking. A service client sends a request to a service server, which processes the request and returns a response.

### Service Architecture

In the service communication pattern:
- Service server: Provides a specific service and responds to requests
- Service client: Requests the service and waits for the response

### Creating a Service

First, you need to define the service interface using a .srv file:

```
# Request
string name
int32 age
---
# Response
bool success
string message
```

This service definition would be saved in a file like `GetUserInfo.srv`.

### Service Server Example

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsService(Node):

    def __init__(self):
        super().__init__('add_two_ints_service')
        self.srv = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.add_two_ints_callback
        )

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    add_two_ints_service = AddTwoIntsService()

    try:
        rclpy.spin(add_two_ints_service)
    except KeyboardInterrupt:
        pass
    finally:
        add_two_ints_service.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Service Client Example

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsClient(Node):

    def __init__(self):
        super().__init__('add_two_ints_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    add_two_ints_client = AddTwoIntsClient()
    response = add_two_ints_client.send_request(2, 3)
    add_two_ints_client.get_logger().info(f'Result: {response.sum}')
    add_two_ints_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Actions

Actions are used for long-running tasks that require feedback and the ability to cancel. They combine the features of services and topics, providing:
- Goal requests
- Feedback during execution
- Result responses
- Cancellation capability

### Action Architecture

Actions have three parts:
- Goal: Request to start a long-running task
- Feedback: Updates on the progress of the task
- Result: Final outcome of the task

### Action Example

```python
import rclpy
import time
from rclpy.action import ActionServer, CancelResponse
from rclpy.node import Node
from example_interfaces.action import Fibonacci

class FibonacciActionServer(Node):

    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            Fibonacci,
            'fibonacci',
            execute_callback=self.execute_callback,
            cancel_callback=self.cancel_callback)

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')

        feedback_msg = Fibonacci.Feedback()
        feedback_msg.sequence = [0, 1]

        for i in range(1, goal_handle.request.order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return Fibonacci.Result()

            feedback_msg.sequence.append(
                feedback_msg.sequence[i] + feedback_msg.sequence[i-1])

            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1)  # Simulate work

        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = feedback_msg.sequence
        self.get_logger().info('Returning result: {0}'.format(result.sequence))
        return result

def main(args=None):
    rclpy.init(args=args)
    fibonacci_action_server = FibonacciActionServer()

    try:
        rclpy.spin(fibonacci_action_server)
    except KeyboardInterrupt:
        pass
    finally:
        fibonacci_action_server.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## When to Use Each Pattern

- **Topics (Publish/Subscribe)**: Use for continuous data streams, sensor data, status updates
- **Services**: Use for single request/response interactions, configuration changes, simple computations
- **Actions**: Use for long-running tasks, operations that provide feedback, tasks that might be canceled

## Learning Objectives

By the end of this chapter, you will be able to:
- Implement service servers and clients in ROS 2
- Create and use actions for long-running tasks
- Choose the appropriate communication pattern for different scenarios
- Understand the differences between topics, services, and actions

## Hands-on Exercise

Create a service that calculates the factorial of a number and an action that performs a complex calculation with feedback.

## Summary

This module has introduced you to the core concepts of ROS 2:
- Basic setup and workspace creation
- Nodes and their lifecycle
- Topics and message passing
- Services and actions

With this foundation, you're ready to explore more advanced topics in robotics software development.

---

### TODO Items
- [ ] Add more practical examples of services and actions
- [ ] Include diagrams showing service and action communication patterns
- [ ] Add exercises for hands-on practice
- [ ] Include C++ examples alongside Python examples
- [ ] Add diagram: Service request-response pattern
- [ ] Add diagram: Action feedback-flow architecture
- [ ] Add diagram: Communication pattern comparison