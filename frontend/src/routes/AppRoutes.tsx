import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AppLayout } from '../layouts/AppLayout';
import { DashboardPage } from '../pages/DashboardPage';
import { AlertIntakePage } from '../pages/AlertIntakePage';
import { ImpactAnalysisPage } from '../pages/ImpactAnalysisPage';
import { HumanValidationPage } from '../pages/HumanValidationPage';
import { SuppliersPage } from '../pages/SuppliersPage';
import { CasesPage } from '../pages/CasesPage';
import { CaseDetailsPage } from '../pages/CaseDetailsPage';

export function AppRoutes() {
  return <BrowserRouter><Routes><Route path="/" element={<AppLayout />}><Route index element={<DashboardPage />} /><Route path="intake" element={<AlertIntakePage />} /><Route path="impact" element={<ImpactAnalysisPage />} /><Route path="validation" element={<HumanValidationPage />} /><Route path="suppliers" element={<SuppliersPage />} /><Route path="cases" element={<CasesPage />} /><Route path="cases/:id" element={<CaseDetailsPage />} /></Route></Routes></BrowserRouter>;
}
