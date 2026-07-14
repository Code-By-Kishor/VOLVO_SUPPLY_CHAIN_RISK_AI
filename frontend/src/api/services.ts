import { api } from './client';
import type { Alert, DashboardSummary, GCRCase, ImpactAnalysis, PurchaseOrder, Supplier } from '../types';

export const fetchSummary = async () => (await api.get<DashboardSummary>('/dashboard/summary')).data;
export const fetchAlerts = async () => (await api.get<Alert[]>('/alerts')).data;
export const analyzeAlert = async (raw_text: string) => (await api.post<Alert>('/alerts/analyze', { raw_text, source: 'ui' })).data;
export const fetchSuppliers = async () => (await api.get<Supplier[]>('/suppliers')).data;
export const fetchOrdersBySupplier = async (supplierId: number) => (await api.get<PurchaseOrder[]>(`/orders/supplier/${supplierId}`)).data;
export const fetchImpact = async (id: number) => (await api.get<ImpactAnalysis>(`/impact/${id}`)).data;
export const createCase = async (impact_analysis_id: number, decision_notes: string) => (await api.post<GCRCase>('/cases/create', { impact_analysis_id, decision_notes })).data;
export const rejectImpact = async (impact_analysis_id: number, reason: string) => (await api.post<ImpactAnalysis>(`/impact/${impact_analysis_id}/reject`, { reason })).data;
export const fetchCases = async () => (await api.get<GCRCase[]>('/cases')).data;
