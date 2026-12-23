import React from 'react';

export default function Logo({ className = '' }) {
  return (
    <div className={`inline-flex items-center gap-2 ${className}`} data-testid="proconnect-logo">
      <div className="w-9 h-9 rounded-lg bg-gradient-to-br from-brand-600 to-indigo-700 flex items-center justify-center text-white font-extrabold text-lg shadow-sm">
        PC
      </div>
      <span className="text-xl font-bold tracking-tight text-slate-900">
        Pro<span className="text-brand-600">Connect</span>
      </span>
    </div>
  );
}
