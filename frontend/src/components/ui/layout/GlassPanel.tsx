import React from 'react';

interface GlassPanelProps {
  children: React.ReactNode;
  className?: string;
  id?: string;
  style?: React.CSSProperties;
  role?: string;
  'aria-label'?: string;
  onClick?: React.MouseEventHandler<HTMLDivElement>;
  onKeyDown?: React.KeyboardEventHandler<HTMLDivElement>;
  tabIndex?: number;
}

export function GlassPanel({
  children,
  className = '',
  id,
  style,
  role,
  'aria-label': ariaLabel,
  onClick,
  onKeyDown,
  tabIndex,
}: Readonly<GlassPanelProps>) {
  const handleKeyDown: React.KeyboardEventHandler<HTMLDivElement> | undefined =
    onKeyDown ??
    (onClick
      ? (e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            (e.currentTarget as HTMLDivElement).click();
          }
        }
      : undefined);

  return (
    <div
      id={id}
      style={style}
      role={role ?? (onClick ? 'button' : undefined)}
      aria-label={ariaLabel}
      onClick={onClick}
      onKeyDown={handleKeyDown}
      tabIndex={tabIndex ?? (onClick ? 0 : undefined)}
      data-interactive={onClick ? true : undefined}
      className={`glass-panel ${className}`}
    >
      {children}
    </div>
  );
}
