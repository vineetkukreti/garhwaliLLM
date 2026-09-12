import React, { ReactNode } from 'react';

type BadgeProps = {
  children: ReactNode;
  tone?: 'neutral' | 'green' | 'amber' | 'red' | 'blue' | 'violet' | 'teal';
  className?: string;
};

export const Badge: React.FC<BadgeProps> = ({ children, tone = 'neutral', className = '' }) => {
  return <span className={`badge badge-${tone} ${className}`}>{children}</span>;
};
