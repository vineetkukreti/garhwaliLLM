import React, { ReactNode } from 'react';

type SectionProps = {
  title: string;
  action?: ReactNode;
  children: ReactNode;
  className?: string;
};

export const Section: React.FC<SectionProps> = ({
  title,
  action,
  children,
  className = ''
}) => {
  return (
    <section className={`panel ${className}`}>
      <div className="section-head">
        <h2>{title}</h2>
        {action}
      </div>
      {children}
    </section>
  );
};
