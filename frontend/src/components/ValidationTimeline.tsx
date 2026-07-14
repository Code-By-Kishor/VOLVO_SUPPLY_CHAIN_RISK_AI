import React from 'react';
import type { ValidationStep } from '../types';
import { StatusBadge } from './StatusBadge';

export function ValidationTimeline({ steps }: { steps: ValidationStep[] }) {
  return <div className="space-y-3">{steps.map((step) => <div key={step.level} className="rounded-xl border border-slate-800 bg-slate-900 p-4"><div className="flex items-center justify-between"><div className="font-semibold text-slate-100">{step.level}</div><StatusBadge value={step.status} /></div><div className="mt-2 text-sm text-slate-400">{step.reason}</div></div>)}</div>;
}
