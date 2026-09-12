import React from 'react';

type ProgressProps = {
  value: number;
  tone?: string;
  max?: number;
};

export const Progress: React.FC<ProgressProps> = ({ value, tone = 'green', max = 100 }) => {
  const pct = Math.min(100, Math.max(0, (value / max) * 100));
  return (
    <div className="progress">
      <div className={`progress-fill fill-${tone}`} style={{ width: `${pct}%` }} />
    </div>
  );
};
