import React from 'react';
import { Link, NavLink, Outlet } from 'react-router-dom';
import { ShieldAlert, LayoutDashboard, FileWarning, Users, FolderKanban, ClipboardCheck, Briefcase } from 'lucide-react';

const nav = [
  { to: '/', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/intake', label: 'Alert Intake', icon: FileWarning },
  { to: '/impact', label: 'Impact Analysis', icon: ShieldAlert },
  { to: '/validation', label: 'Human Validation', icon: ClipboardCheck },
  { to: '/suppliers', label: 'Suppliers', icon: Users },
  { to: '/cases', label: 'Cases', icon: Briefcase },
];

export function AppLayout() {
  return (
    <div className="grid min-h-screen md:grid-cols-[280px_1fr] bg-slate-950 text-slate-100">
      <aside className="border-r border-slate-800 bg-slate-950 p-6">
        <Link to="/" className="mb-8 flex items-center gap-3">
          <svg viewBox="0 0 64 64" className="h-10 w-10 text-cyan-400" fill="none" stroke="currentColor" strokeWidth="4" aria-label="Project logo"><path d="M10 44 24 18l8 14 8-14 14 26H10Z"/><path d="M24 44h16"/></svg>
          <div>
            <div className="text-xs uppercase tracking-[0.3em] text-slate-500">Volvo Risk AI</div>
            <div className="text-lg font-semibold">Supply Chain Control</div>
          </div>
        </Link>
        <nav className="space-y-2">
          {nav.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} className={({ isActive }) => `flex items-center gap-3 rounded-xl px-4 py-3 text-sm ${isActive ? 'bg-cyan-500/15 text-cyan-200' : 'text-slate-300 hover:bg-slate-900'}`}>
              <Icon className="h-4 w-4" />{label}
            </NavLink>
          ))}
        </nav>
      </aside>
      <main className="p-6 md:p-8"><Outlet /></main>
    </div>
  );
}
