import React from 'react';
import { ThemePreference, useTheme } from './ThemeProvider';

const OPTIONS: { value: ThemePreference; glyph: string; label: string }[] = [
  { value: 'light', glyph: '☀', label: 'Light' },
  { value: 'dark', glyph: '☾', label: 'Dark' },
  { value: 'system', glyph: '◐', label: 'System' }
];

type ThemeToggleProps = {
  /** 'switch' is a single icon button; 'segmented' shows all three choices. */
  variant?: 'switch' | 'segmented';
  className?: string;
  floating?: boolean;
};

export const ThemeToggle: React.FC<ThemeToggleProps> = ({
  variant = 'switch',
  className = '',
  floating = false
}) => {
  const { preference, theme, setPreference, toggleTheme } = useTheme();

  if (variant === 'segmented') {
    return (
      <div className={`theme-segmented ${className}`} role="radiogroup" aria-label="Colour theme">
        {OPTIONS.map((option) => (
          <button
            key={option.value}
            type="button"
            role="radio"
            aria-checked={preference === option.value}
            className={preference === option.value ? 'active' : ''}
            onClick={() => setPreference(option.value)}
            title={`${option.label} theme`}
          >
            <span aria-hidden="true">{option.glyph}</span>
            <span>{option.label}</span>
          </button>
        ))}
      </div>
    );
  }

  const next = theme === 'dark' ? 'light' : 'dark';
  return (
    <button
      type="button"
      className={`theme-toggle ${floating ? 'floating' : ''} ${className}`}
      onClick={toggleTheme}
      aria-label={`Switch to ${next} theme`}
      title={
        preference === 'system'
          ? `Following system (${theme}) · click for ${next}`
          : `${theme === 'dark' ? 'Dark' : 'Light'} theme · click for ${next}`
      }
    >
      <span aria-hidden="true">{theme === 'dark' ? '☀' : '☾'}</span>
    </button>
  );
};
