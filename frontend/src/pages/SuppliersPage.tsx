import React, { useEffect, useState } from 'react';
import { fetchOrdersBySupplier, fetchSuppliers } from '../api/services';
import type { PurchaseOrder, Supplier } from '../types';

export function SuppliersPage() {
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [orders, setOrders] = useState<PurchaseOrder[]>([]);
  useEffect(() => { fetchSuppliers().then(async (data) => { setSuppliers(data); if (data[0]) setOrders(await fetchOrdersBySupplier(data[0].id)); }); }, []);
  return <div className="grid gap-6 xl:grid-cols-[1fr_1.1fr]"><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><h1 className="text-3xl font-bold">Suppliers</h1><div className="mt-5 space-y-3">{suppliers.map((s) => <button key={s.id} onClick={async () => setOrders(await fetchOrdersBySupplier(s.id))} className="w-full rounded-xl border border-slate-800 bg-slate-950/70 p-4 text-left"><div className="font-semibold">{s.name}</div><div className="text-sm text-slate-400">Tier {s.tier} • {s.location} • {s.category}</div></button>)}</div></section><section className="rounded-2xl border border-slate-800 bg-slate-900 p-5"><h2 className="text-xl font-semibold">Purchase orders</h2><div className="mt-5 overflow-auto"><table className="min-w-full text-left text-sm"><thead className="text-slate-400"><tr><th className="pb-3">PO</th><th className="pb-3">Material</th><th className="pb-3">Qty</th><th className="pb-3">Status</th></tr></thead><tbody>{orders.map((o) => <tr key={o.id} className="border-t border-slate-800"><td className="py-3">{o.po_number}</td><td>{o.material}</td><td>{o.quantity}</td><td>{o.status}</td></tr>)}</tbody></table></div></section></div>;
}
