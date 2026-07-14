import React, { useEffect, useState } from 'react';
import { analyzeAlert, fetchAlerts } from '../api/services';
import type { Alert } from '../types';
import { demoScenarios } from '../utils/demoScenarios';
import { StatusBadge } from '../components/StatusBadge';
import { ValidationTimeline } from '../components/ValidationTimeline';

export function AlertIntakePage() {
  const [text, setText] = useState(demoScenarios[0]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [selected, setSelected] = useState<Alert | null>(null);
  const load = () => fetchAlerts().then((data) => { setAlerts(data); setSelected(data[0] || null); });
  useEffect(() => { load(); }, []);
  const submit = async () => { const result = await analyzeAlert(text); await load(); setSelected(result); };
  return <div className="grid gap-6 xl:grid-cols-[1.1fr_1fr]"><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><h1 className="text-3xl font-bold">Alert intake</h1><p className="mt-2 text-slate-400">Paste alerts or use a demo scenario.</p><textarea value={text} onChange={(e) => setText(e.target.value)} className="mt-5 h-40 w-full rounded-xl border border-slate-700 bg-slate-950 p-4 text-sm outline-none" /><div className="mt-4 flex flex-wrap gap-2">{demoScenarios.map((scenario) => <button key={scenario} onClick={() => setText(scenario)} className="rounded-full border border-slate-700 px-3 py-2 text-xs text-slate-300 hover:border-cyan-400">Scenario</button>)}</div><button onClick={submit} className="mt-5 rounded-xl bg-cyan-500 px-5 py-3 font-semibold text-slate-950">Analyze alert</button><div className="mt-6 space-y-3">{alerts.map((alert) => <button key={alert.id} onClick={() => setSelected(alert)} className="w-full rounded-xl border border-slate-800 bg-slate-950/70 p-4 text-left"><div className="flex items-center justify-between gap-4"><div><div className="font-semibold">{alert.supplier_name || 'Unknown supplier'}</div><div className="text-sm text-slate-400">{alert.incident_type} • {new Date(alert.created_at).toLocaleString()}</div></div><StatusBadge value={alert.validation_status} /></div></button>)}</div></section><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">{selected ? <><h2 className="text-xl font-semibold">Validation path</h2><div className="mt-3 text-sm text-slate-400">AI provider: {selected.ai_provider} • Severity: {selected.severity}</div><div className="mt-5"><ValidationTimeline steps={selected.validation_trace} /></div></> : <div className="text-slate-400">Analyze an alert to inspect the workflow trace.</div>}</section></div>;
}
