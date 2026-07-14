import React from 'react';
export function MetricCard({ label, value }: { label: string; value: number }) {
  return <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 shadow-lg"><div className="text-sm text-slate-400">{label}</div><div className="mt-2 text-3xl font-bold text-white">{value}</div></div>;
}
