import React, { useEffect, useState } from 'react';
import { fetchAlerts } from '../api/services';
import type { Alert } from '../types';
import { StatusBadge } from '../components/StatusBadge';

export function ImpactAnalysisPage() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  useEffect(() => { fetchAlerts().then(setAlerts); }, []);
  return <div className="space-y-6"><div><h1 className="text-3xl font-bold">Impact analysis</h1><p className="mt-2 text-slate-400">Impact score, delivery exposure, and recommendation.</p></div><div className="grid gap-4">{alerts.filter((a) => a.impact_analysis).map((alert) => <div key={alert.id} className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><div className="flex flex-wrap items-center justify-between gap-3"><div><div className="text-lg font-semibold">{alert.supplier_name || 'Unknown supplier'}</div><div className="text-sm text-slate-400">{alert.impact_analysis?.summary}</div></div><StatusBadge value={alert.impact_analysis?.impact_level || 'LOW'} /></div><div className="mt-4 grid gap-3 md:grid-cols-4"><div className="rounded-xl bg-slate-950 p-4"><div className="text-xs text-slate-400">Score</div><div className="text-2xl font-bold">{alert.impact_analysis?.score}</div></div><div className="rounded-xl bg-slate-950 p-4"><div className="text-xs text-slate-400">Recommendation</div><div className="text-base font-semibold">{alert.impact_analysis?.recommendation}</div></div><div className="rounded-xl bg-slate-950 p-4"><div className="text-xs text-slate-400">Active orders</div><div className="text-2xl font-bold">{alert.impact_analysis?.active_order_count}</div></div><div className="rounded-xl bg-slate-950 p-4"><div className="text-xs text-slate-400">Current month deliveries</div><div className="text-2xl font-bold">{alert.impact_analysis?.current_month_delivery_count}</div></div></div></div>)}</div></div>;
}
