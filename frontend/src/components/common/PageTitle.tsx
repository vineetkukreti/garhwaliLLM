import React, { ReactNode } from 'react';

type PageTitleProps = {
  eyebrow: string;
  title: string;
  subtitle?: string;
  purpose?: string;
  action?: ReactNode;
};

export const PageTitle: React.FC<PageTitleProps> = ({
  eyebrow,
  title,
  subtitle,
  purpose,
  action
}) => {
  return (
    <div className="page-title">
      <div>
        <div className="eyebrow">{eyebrow}</div>
        <h1>{title}</h1>
        {subtitle && <p>{subtitle}</p>}
        {purpose && (
          <div className="purpose-strip">
            <span className="purpose-tag">PURPOSE</span>
            <span className="purpose-text">{purpose}</span>
          </div>
        )}
      </div>
      {action && <div>{action}</div>}
    </div>
  );
};
