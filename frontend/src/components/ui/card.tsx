import React from 'react';

interface CardProps {
  children: React.ReactNode;
  className?: string;
  onClick?: () => void;
}

export const Card = ({ children, className, onClick }: CardProps) => (
  <div
    className={`bg-white rounded-xl border border-slate-200 shadow-sm ${className || ''}`}
    onClick={onClick}
  >
    {children}
  </div>
);

export const CardHeader = ({ children, className }: { children: React.ReactNode; className?: string }) => (
  <div className={`p-4 border-b border-slate-100 ${className || ''}`}>{children}</div>
);

export const CardBody = ({ children, className }: { children: React.ReactNode; className?: string }) => (
  <div className={`p-4 ${className || ''}`}>{children}</div>
);

export const CardFooter = ({ children, className }: { children: React.ReactNode; className?: string }) => (
  <div className={`p-4 border-t border-slate-100 bg-slate-50/50 ${className || ''}`}>{children}</div>
);
