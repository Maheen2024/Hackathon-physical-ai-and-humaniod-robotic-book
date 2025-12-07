// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Module 1: ROS 2',
      items: [
        'module-1-ros2/01-introduction',
        'module-1-ros2/02-basics',
        'module-1-ros2/03-nodes-and-topics',
        'module-1-ros2/04-services-and-actions',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Gazebo & Unity',
      items: [
        'module-2-gazebo-unity/01-introduction',
        'module-2-gazebo-unity/02-gazebo-setup',
        'module-2-gazebo-unity/03-unity-setup',
        'module-2-gazebo-unity/04-comparison',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: NVIDIA Isaac',
      items: [
        'module-3-nvidia-isaac/01-introduction',
        'module-3-nvidia-isaac/02-isaac-sim-setup',
        'module-3-nvidia-isaac/03-isaac-ros',
        'module-3-nvidia-isaac/04-isaac-lab',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action',
      items: [
        'module-4-vla/01-introduction',
        'module-4-vla/02-architectures',
        'module-4-vla/03-implementation',
        'module-4-vla/04-evaluation',
      ],
    },
    {
      type: 'category',
      label: 'Module 5: Autonomous Humanoid Capstone',
      items: [
        'module-5-autonomous-humanoid/01-introduction',
        'module-5-autonomous-humanoid/02-platforms',
        'module-5-autonomous-humanoid/03-perception',
        'module-5-autonomous-humanoid/04-cognition',
        'module-5-autonomous-humanoid/05-control',
        'module-5-autonomous-humanoid/06-integration',
      ],
    },
  ],
};

module.exports = sidebars;