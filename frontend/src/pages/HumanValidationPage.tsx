import React, { useEffect, useState } from 'react';
import { createCase, fetchAlerts, rejectImpact } from '../api/services';
import type { Alert } from '../types';
import { ValidationTimeline } from '../components/ValidationTimeline';

export function HumanValidationPage() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const load = () => fetchAlerts().then((data) => setAlerts(data.filter((a) => a.validation_status === 'PENDING_MANUAL_REVIEW')));
  useEffect(() => { load(); }, []);
  return <div className="space-y-6"><div><h1 className="text-3xl font-bold">Human validation</h1><p className="mt-2 text-slate-400">Approve for case creation or reject with a reason.</p></div><div className="grid gap-4">{alerts.map((alert) => <div key={alert.id} className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><div className="flex flex-wrap items-center justify-between gap-4"><div><div className="text-lg font-semibold">{alert.supplier_name}</div><div className="text-sm text-slate-400">{alert.raw_text}</div></div><div className="flex gap-3"><button onClick={async () => { await createCase(alert.impact_analysis!.id, 'Manual review approved by operator'); load(); }} className="rounded-xl bg-emerald-500 px-4 py-2 font-semibold text-slate-950">Approve</button><button onClick={async () => { await rejectImpact(alert.impact_analysis!.id, 'Rejected during manual review'); load(); }} className="rounded-xl bg-rose-500 px-4 py-2 font-semibold text-white">Reject</button></div></div><div className="mt-4"><ValidationTimeline steps={alert.validation_trace} /></div></div>)}{alerts.length === 0 && <div className="rounded-2xl border border-slate-800 bg-slate-900 p-8 text-slate-400">No items are waiting for manual review.</div>}</div></div>;
}
