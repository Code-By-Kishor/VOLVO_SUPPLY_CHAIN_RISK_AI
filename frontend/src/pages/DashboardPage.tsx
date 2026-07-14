import React, { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { fetchAlerts, fetchSummary } from '../api/services';
import { MetricCard } from '../components/MetricCard';
import type { Alert, DashboardSummary } from '../types';

export function DashboardPage() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  useEffect(() => { fetchSummary().then(setSummary); fetchAlerts().then(setAlerts); }, []);
  const chartData = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL'].map((level) => ({ level, count: alerts.filter((a) => a.severity === level).length }));
  return <div className="space-y-6"><div><h1 className="text-3xl font-bold">Risk dashboard</h1><p className="mt-2 text-slate-400">Monitor alerts, validation flow, and active cases.</p></div><div className="grid gap-4 md:grid-cols-3 xl:grid-cols-6">{summary && <><MetricCard label="Total alerts" value={summary.total_alerts} /><MetricCard label="Open cases" value={summary.open_cases} /><MetricCard label="Pending review" value={summary.pending_manual_reviews} /><MetricCard label="Rejected" value={summary.rejected_alerts} /><MetricCard label="Critical alerts" value={summary.critical_alerts} /><MetricCard label="Suppliers" value={summary.supplier_count} /></>}</div><div className="grid gap-6 xl:grid-cols-[1.4fr_1fr]"><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><h2 className="mb-4 text-xl font-semibold">Severity distribution</h2><div className="h-72"><ResponsiveContainer width="100%" height="100%"><BarChart data={chartData}><XAxis dataKey="level" stroke="#94a3b8" /><YAxis stroke="#94a3b8" /><Tooltip /><Bar dataKey="count" fill="#22d3ee" radius={[8,8,0,0]} /></BarChart></ResponsiveContainer></div></section><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><h2 className="mb-4 text-xl font-semibold">Latest alerts</h2><div className="space-y-3">{alerts.slice(0,5).map((a) => <div key={a.id} className="rounded-xl bg-slate-950/70 p-4"><div className="font-medium">{a.supplier_name || 'Unknown supplier'}</div><div className="text-sm text-slate-400">{a.incident_type} • {a.validation_status}</div></div>)}</div></section></div></div>;
}
