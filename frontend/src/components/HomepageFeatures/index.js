import clsx from 'clsx';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

const FeatureList = [
  {
    title: 'Advanced Robotics',
    Svg: require('@site/static/img/book-robotics.svg').default,
    description: (
      <>
        Deep dive into humanoid robotics, kinematics, dynamics, and control systems
        with practical examples and real-world applications.
      </>
    ),
  },
  {
    title: 'Physical AI Fundamentals',
    Svg: require('@site/static/img/book-ai.svg').default,
    description: (
      <>
        Master the principles of artificial intelligence applied to physical systems,
        including perception, decision-making, and embodied cognition.
      </>
    ),
  },
  {
    title: 'Practical Applications',
    Svg: require('@site/static/img/book-applications.svg').default,
    description: (
      <>
        Real-world case studies, hands-on projects, and implementation guides
        to apply your knowledge in actual robotics projects.
      </>
    ),
  },
];

function Feature({Svg, title, description}) {
  return (
    <div className={clsx('col col--4')}>
      <div className={styles.featureCard}>
        <div className="text--center">
          <Svg className={styles.featureSvg} role="img" />
        </div>
        <div className="text--center">
          <Heading as="h3" className={styles.featureTitle}>{title}</Heading>
          <p className={styles.featureDescription}>{description}</p>
        </div>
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
