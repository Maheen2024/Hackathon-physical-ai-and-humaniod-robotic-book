---
title: Unity Robotics Simulation Setup
sidebar_label: Unity Setup
---

# Unity Robotics Simulation Setup

In this chapter, we'll explore how to set up and configure Unity for robotics simulation. Unity provides a powerful platform for creating high-fidelity simulations with advanced graphics and physics capabilities, making it ideal for training AI systems and testing complex robotic behaviors.

## Installing Unity Hub and Unity Editor

Unity uses Unity Hub as a launcher and project manager. Here's how to get started:

### 1. Download Unity Hub
- Go to https://unity.com/download
- Download and install Unity Hub
- Create a Unity ID if you don't have one

### 2. Install Unity Editor
- Open Unity Hub
- Go to the "Installs" tab
- Click "Add" to install a Unity version
- For robotics applications, we recommend Unity 2022.3 LTS or later
- Make sure to include the "Linux Build Support" and "Windows Build Support" modules

## Unity Robotics Hub

Unity has developed the Robotics Hub specifically for robotics applications. It includes:

### Unity Robotics Package Manager (URP)
- Contains packages for robotics simulation
- Includes ROS-TCP-Connector for ROS integration
- Provides tutorials and sample projects

### Installing Robotics Packages
To install the Unity Robotics packages:

1. Open Unity Hub
2. Create a new 3D project
3. In the Unity Editor, go to Window > Package Manager
4. Click the "+" button and select "Add package from git URL"
5. Add the following packages:
   - `com.unity.robotics.ros-tcp-connector` - For ROS communication
   - `com.unity.robotics.urdf-importer` - For importing URDF files

## Setting Up a Robotics Project

### Creating a New Project
1. Open Unity Hub
2. Click "New Project"
3. Select the "3D (Built-in Render Pipeline)" template
4. Name your project (e.g., "RoboticsSimulation")
5. Click "Create Project"

### Basic Scene Setup
Unity scenes for robotics typically include:
- Physical environment (floor, walls, obstacles)
- Robot models with colliders and rigidbodies
- Lighting and cameras
- UI elements for control and visualization

Here's a basic C# script to control a simple robot in Unity:

```csharp
using UnityEngine;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Geometry;

public class RobotController : MonoBehaviour
{
    public float speed = 5.0f;
    public float rotationSpeed = 100.0f;

    private ROSConnection ros;
    private string topicName = "cmd_vel";

    // Start is called before the first frame update
    void Start()
    {
        ros = ROSConnection.GetOrCreateInstance();
        ros.RegisterPublisher<TwistMsg>(topicName);
    }

    // Update is called once per frame
    void Update()
    {
        float moveHorizontal = Input.GetAxis("Horizontal");
        float moveVertical = Input.GetAxis("Vertical");

        Vector3 movement = new Vector3(moveHorizontal, 0.0f, moveVertical);
        transform.Translate(movement * speed * Time.deltaTime);

        // Send command to ROS
        if (movement.magnitude > 0.1f)
        {
            var twist = new TwistMsg();
            twist.linear.x = moveVertical * speed;
            twist.angular.z = -moveHorizontal * rotationSpeed * Mathf.Deg2Rad;

            ros.Publish(topicName, twist);
        }
    }
}
```

### Advanced Unity-ROS Integration Example

Here's a more comprehensive example showing sensor integration and robot control:

```csharp
using System.Collections;
using UnityEngine;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Sensor;
using RosMessageTypes.Geometry;
using Unity.Robotics.ROSTCPConnector.ROSGeometry;

public class AdvancedRobotController : MonoBehaviour
{
    [Header("Robot Configuration")]
    public float maxLinearVelocity = 1.0f;
    public float maxAngularVelocity = 1.0f;
    public Transform baseLink;
    public Transform laserLink;

    [Header("Sensors")]
    public Camera rgbCamera;
    public int imageWidth = 640;
    public int imageHeight = 480;

    private ROSConnection ros;
    private float linearVelocity = 0f;
    private float angularVelocity = 0f;

    // Publishers
    private string cmdVelTopic = "/cmd_vel";
    private string laserScanTopic = "/scan";
    private string rgbImageTopic = "/camera/rgb/image_raw";
    private string cameraInfoTopic = "/camera/rgb/camera_info";

    // Subscribers
    private string odomTopic = "/odom";

    void Start()
    {
        ros = ROSConnection.GetOrCreateInstance();

        // Register publishers
        ros.RegisterPublisher<TwistMsg>(cmdVelTopic);
        ros.RegisterPublisher<LaserScanMsg>(laserScanTopic);
        ros.RegisterPublisher<Unity.RosMessageTypes.Sensor.Image>(rgbImageTopic);
        ros.RegisterPublisher<Unity.RosMessageTypes.Sensor.CameraInfo>(cameraInfoTopic);

        // Register subscribers
        ros.Subscribe<Unity.RosMessageTypes.Geometry.Twist>(cmdVelTopic, OnCmdVelReceived);

        StartCoroutine(PublishSensors());
    }

    void Update()
    {
        // Apply differential drive kinematics
        if (baseLink != null)
        {
            // Convert twist command to differential drive
            float linearX = linearVelocity;
            float angularZ = angularVelocity;

            // Simple differential drive model
            float dt = Time.deltaTime;
            Vector3 forward = baseLink.forward * linearX * dt;
            baseLink.Translate(forward, Space.World);

            Vector3 rotation = new Vector3(0, angularZ * Mathf.Rad2Deg * dt, 0);
            baseLink.Rotate(rotation, Space.World);
        }
    }

    void OnCmdVelReceived(Unity.RosMessageTypes.Geometry.Twist msg)
    {
        linearVelocity = Mathf.Clamp((float)msg.linear.x, -maxLinearVelocity, maxLinearVelocity);
        angularVelocity = Mathf.Clamp((float)msg.angular.z, -maxAngularVelocity, maxAngularVelocity);
    }

    IEnumerator PublishSensors()
    {
        while (true)
        {
            // Publish laser scan
            PublishLaserScan();

            // Publish RGB image
            PublishRGBImage();

            // Publish camera info
            PublishCameraInfo();

            yield return new WaitForSeconds(0.1f); // 10Hz
        }
    }

    void PublishLaserScan()
    {
        // Create a simulated laser scan
        var laserScan = new LaserScanMsg
        {
            header = new std_msgs.Header
            {
                stamp = new builtin_interfaces.Time(ROSConnection.GetNodeTime()),
                frame_id = laserLink.name
            },
            angle_min = -Mathf.PI / 2,
            angle_max = Mathf.PI / 2,
            angle_increment = Mathf.PI / 180, // 1 degree
            time_increment = 0,
            scan_time = 0.1f,
            range_min = 0.1f,
            range_max = 10.0f
        };

        // Simulate some ranges (in this example, 180 points)
        int numRanges = 181;
        laserScan.ranges = new float[numRanges];
        for (int i = 0; i < numRanges; i++)
        {
            // Simulate distances with some obstacles
            float angle = laserScan.angle_min + i * laserScan.angle_increment;
            laserScan.ranges[i] = 2.0f + Mathf.Sin(angle * 3) * 0.5f; // Simulated environment
        }

        ros.Publish(laserScanTopic, laserScan);
    }

    void PublishRGBImage()
    {
        // Capture image from camera
        RenderTexture currentRT = RenderTexture.active;
        RenderTexture.active = rgbCamera.targetTexture;

        Texture2D imageTex = new Texture2D(rgbCamera.targetTexture.width, rgbCamera.targetTexture.height);
        imageTex.ReadPixels(new Rect(0, 0, rgbCamera.targetTexture.width, rgbCamera.targetTexture.height), 0, 0);
        imageTex.Apply();

        RenderTexture.active = currentRT;

        // Convert to ROS image format
        byte[] imageData = imageTex.EncodeToPNG();
        Destroy(imageTex);

        var imageMsg = new Unity.RosMessageTypes.Sensor.Image
        {
            header = new std_msgs.Header
            {
                stamp = new builtin_interfaces.Time(ROSConnection.GetNodeTime()),
                frame_id = rgbCamera.name
            },
            height = (uint)imageWidth,
            width = (uint)imageHeight,
            encoding = "rgb8",
            is_bigendian = 0,
            step = (uint)(imageWidth * 3), // 3 bytes per pixel (RGB)
            data = imageData
        };

        ros.Publish(rgbImageTopic, imageMsg);
    }

    void PublishCameraInfo()
    {
        var cameraInfo = new Unity.RosMessageTypes.Sensor.CameraInfo
        {
            header = new std_msgs.Header
            {
                stamp = new builtin_interfaces.Time(ROSConnection.GetNodeTime()),
                frame_id = rgbCamera.name
            },
            height = (uint)imageHeight,
            width = (uint)imageWidth,
            distortion_model = "plumb_bob",
            D = new double[5] { 0, 0, 0, 0, 0 }, // No distortion
            K = new double[9] {
                525, 0, imageWidth / 2.0,  // fx, 0, cx
                0, 525, imageHeight / 2.0, // 0, fy, cy
                0, 0, 1                   // 0, 0, 1
            },
            R = new double[9] { 1, 0, 0, 0, 1, 0, 0, 0, 1 }, // Identity rotation
            P = new double[12] {
                525, 0, imageWidth / 2.0, 0,  // fx, 0, cx, Tx
                0, 525, imageHeight / 2.0, 0, // 0, fy, cy, Ty
                0, 0, 1, 0                   // 0, 0, 1, Tz
            }
        };

        ros.Publish(cameraInfoTopic, cameraInfo);
    }
}
```

## ROS Integration

Unity Robotics provides excellent integration with ROS through the ROS-TCP-Connector:

### Setting up ROS Connection
1. Add the ROSConnection component to your scene
2. Configure the IP address and port to match your ROS setup
3. Use the provided message types for communication

### Publishing and Subscribing
Unity can both publish to and subscribe from ROS topics, allowing for seamless integration between your Unity simulation and ROS nodes.

## Physics in Unity

Unity's physics engine is highly configurable and suitable for robotics applications:

- Rigidbody components for physical simulation
- Colliders for collision detection
- Joints for connecting parts of robots
- Custom physics materials for realistic interactions

## Learning Objectives

By the end of this chapter, you will be able to:
- Install Unity Hub and Unity Editor
- Set up Unity for robotics applications
- Import and configure robot models in Unity
- Establish communication between Unity and ROS
- Create basic robot control scripts in Unity

## Hands-on Exercise

Create a simple Unity scene with a robot model that can be controlled via keyboard input. Set up basic physics and collision detection.

## Next Steps

In the next chapter, we'll compare Gazebo and Unity for robotics applications and discuss when to use each platform.

---

### TODO Items
- [ ] Add more detailed examples of Unity robotics setup
- [ ] Include screenshots of Unity interface
- [ ] Add exercises for hands-on practice
- [ ] Include more C# examples for Unity robotics
- [ ] Add diagram: Unity robotics architecture
- [ ] Add diagram: ROS-TCP-Connector workflow
- [ ] Add diagram: Unity physics system