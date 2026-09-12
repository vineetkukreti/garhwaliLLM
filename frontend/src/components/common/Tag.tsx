import React from 'react';

type TagProps = {
  name: string;
  desc?: string;
  color?: string;
};

export const Tag: React.FC<TagProps> = ({ name, desc, color = 'gray' }) => {
  return (
    <span className={`tag tag-${color}`} title={desc}>
      {name}
    </span>
  );
};
