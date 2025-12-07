import React from 'react';
import clsx from 'clsx';
import styles from './HomepageFeatures.module.css';

import RobotArm from '@site/static/img/robot-arm.svg';
import InteractiveLearning from '@site/static/img/interactive-learning.svg';
import PersonalizedLearning from '@site/static/img/personalized-learning.svg';

const FeatureList = [
  {
    title: 'Physical AI & Robotics',
    Svg: RobotArm,
    description: (
      <>
        Learn the fundamentals of Physical AI and Humanoid Robotics through
        comprehensive modules covering ROS 2, simulation environments, and
        advanced control systems.
      </>
    ),
  },
  {
    title: 'Interactive Learning',
    Svg: InteractiveLearning,
    description: (
      <>
        Engage with interactive content, hands-on exercises, and AI-powered
        assistance to enhance your understanding of complex robotics concepts.
      </>
    ),
  },
  {
    title: 'Personalized Experience',
    Svg: PersonalizedLearning,
    description: (
      <>
        Content adapts to your skill level and available hardware to provide
        the most relevant learning experience for your specific needs.
      </>
    ),
  },
];

function Feature({ Svg, title, description }) {
  return (
    <div className={clsx('col col--4')}>
      <div className="text--center">
        <Svg className={styles.featureSvg} alt={title} />
      </div>
      <div className="text--center padding-horiz--md">
        <h3>{title}</h3>
        <p>{description}</p>
      </div>
    </div>
  );
}

export default function HomepageFeatures() {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}
