import React, { useEffect, useState } from 'react';
import { fetchCases } from '../api/services';
import type { GCRCase } from '../types';

export function CasesPage() {
  const [cases, setCases] = useState<GCRCase[]>([]);
  useEffect(() => { fetchCases().then(setCases); }, []);
  return <div className="space-y-6"><div><h1 className="text-3xl font-bold">Cases</h1><p className="mt-2 text-slate-400">Approved GCR cases and notification trail entry points.</p></div><div className="grid gap-4">{cases.map((c) => <div key={c.id} className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><div className="flex items-center justify-between gap-4"><div><div className="text-lg font-semibold">{c.case_number}</div><div className="text-sm text-slate-400">{c.decision_notes}</div></div><div className="text-sm text-slate-300">{c.status}</div></div></div>)}{cases.length === 0 && <div className="rounded-2xl border border-slate-800 bg-slate-900 p-8 text-slate-400">No cases created yet.</div>}</div></div>;
}
