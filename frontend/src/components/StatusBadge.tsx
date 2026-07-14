import React from 'react';
export function StatusBadge({ value }: { value: string }) {
  const color = value.includes('FAILED') || value === 'REJECTED' ? 'bg-rose-500/20 text-rose-300' : value.includes('PENDING') ? 'bg-amber-500/20 text-amber-200' : value.includes('CRITICAL') ? 'bg-fuchsia-500/20 text-fuchsia-200' : value.includes('HIGH') ? 'bg-orange-500/20 text-orange-200' : 'bg-emerald-500/20 text-emerald-200';
  return <span className={`rounded-full px-3 py-1 text-xs font-semibold ${color}`}>{value}</span>;
}
