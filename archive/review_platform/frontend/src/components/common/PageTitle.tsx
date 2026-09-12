import React, { ReactNode } from 'react';

type PageTitleProps = {
  eyebrow: string;
  title: string;
  subtitle?: string;
  action?: ReactNode;
};

export const PageTitle: React.FC<PageTitleProps> = ({
  eyebrow,
  title,
  subtitle,
  action
}) => {
  return (
    <div className="page-title">
      <div>
        <div className="eyebrow">{eyebrow}</div>
        <h1>{title}</h1>
        {subtitle && <p>{subtitle}</p>}
      </div>
      {action && <div>{action}</div>}
    </div>
  );
};
