from datetime import datetime, date
from typing import Literal
from pydantic import BaseModel, Field

Severity = Literal['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
ImpactLevel = Literal['LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
ValidationOutcome = Literal['PASSED', 'FAILED', 'PENDING']

class ValidationStep(BaseModel):
    level: Literal['L1', 'L2', 'L3', 'MANUAL_REVIEW']
    status: ValidationOutcome
    reason: str

class AlertAnalyzeRequest(BaseModel):
    raw_text: str = Field(min_length=10)
    source: str = 'manual'

class AlertExtraction(BaseModel):
    supplier_name: str | None = None
    incident_type: str | None = None
    location: str | None = None
    injury_count: int = 0
    production_impact: str | None = None
    severity: Severity = 'LOW'
    relevance: bool = False

class ImpactResponse(BaseModel):
    id: int
    alert_id: int
    supplier_id: int | None
    score: float
    impact_level: ImpactLevel
    recommendation: str
    summary: str
    current_month_delivery_count: int
    active_order_count: int
    rejected_reason: str | None
    manual_review_required: bool
    created_at: datetime

    model_config = {'from_attributes': True}

class AlertResponse(BaseModel):
    id: int
    raw_text: str
    source: str
    supplier_name: str | None
    incident_type: str | None
    location: str | None
    injury_count: int
    production_impact: str | None
    severity: Severity
    relevance: bool
    status: str
    validation_status: str
    validation_trace: list[ValidationStep]
    ai_provider: str
    created_at: datetime
    impact_analysis: ImpactResponse | None = None

class SupplierResponse(BaseModel):
    id: int
    name: str
    tier: int
    location: str
    category: str
    active: bool
    criticality: str
    model_config = {'from_attributes': True}

class PurchaseOrderResponse(BaseModel):
    id: int
    supplier_id: int
    po_number: str
    material: str
    quantity: int
    status: str
    order_date: date
    model_config = {'from_attributes': True}

class CaseCreateRequest(BaseModel):
    impact_analysis_id: int
    created_by: str = 'human-validator'
    decision_notes: str = 'Approved after manual review'

class RejectRequest(BaseModel):
    reason: str

class GCRCaseResponse(BaseModel):
    id: int
    case_number: str
    impact_analysis_id: int
    status: str
    created_by: str
    decision_notes: str
    created_at: datetime
    model_config = {'from_attributes': True}

class DashboardSummary(BaseModel):
    total_alerts: int
    open_cases: int
    pending_manual_reviews: int
    rejected_alerts: int
    critical_alerts: int
    supplier_count: int
