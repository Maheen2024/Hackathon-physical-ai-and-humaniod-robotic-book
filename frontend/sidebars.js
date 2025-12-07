// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',

    {
      type: 'category',
      label: 'Module 1: ROS 2',
      items: [
        'module-1-ros2/introduction',
        'module-1-ros2/basics',
        'module-1-ros2/nodes-and-topics',
        'module-1-ros2/services-and-actions',
      ],
    },

    {
      type: 'category',
      label: 'Module 2: Gazebo & Unity',
      items: [
        'module-2-gazebo-unity/introduction',
        'module-2-gazebo-unity/unity-setup',
        'module-2-gazebo-unity/comparison',
      ],
    },

    {
      type: 'category',
      label: 'Module 3: NVIDIA Isaac',
      items: [
        'module-3-nvidia-isaac/introduction',
        'module-3-nvidia-isaac/isaac-sim-setup',
        'module-3-nvidia-isaac/isaac-ros',
        'module-3-nvidia-isaac/isaac-lab',
      ],
    },

    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action',
      items: [
        'module-4-vla/introduction',
        'module-4-vla/architectures',
        'module-4-vla/implementation',
        'module-4-vla/evaluation',
      ],
    },

    {
      type: 'category',
      label: 'Module 5: Autonomous Humanoid Capstone',
      items: [
        'module-5-autonomous-humanoid/introduction',
        'module-5-autonomous-humanoid/platforms',
        'module-5-autonomous-humanoid/perception',
        'module-5-autonomous-humanoid/cognition',
        'module-5-autonomous-humanoid/control',
        'module-5-autonomous-humanoid/integration',
      ],
    },

  ],
};

module.exports = sidebars;
