import React, { ReactNode } from 'react';

type StatCardProps = {
  label: string;
  value: string | number;
  hint?: string;
  tone?: 'green' | 'amber' | 'red' | 'blue' | 'violet';
  children?: ReactNode;
};

export const StatCard: React.FC<StatCardProps> = ({
  label,
  value,
  hint,
  tone = 'green',
  children
}) => {
  return (
    <div className="stat-card">
      <div className="stat-top">
        <span>{label}</span>
        <span className={`stat-dot dot-${tone}`} />
      </div>
      <strong>{value}</strong>
      {hint && <small>{hint}</small>}
      {children}
    </div>
  );
};
