import json
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from app.db.session import get_db
from app.models.models import Alert, Supplier, PurchaseOrder, ImpactAnalysis, GCRCase, Stakeholder, NotificationLog
from app.schemas.schemas import (
    AlertAnalyzeRequest, AlertResponse, SupplierResponse, PurchaseOrderResponse,
    ImpactResponse, CaseCreateRequest, GCRCaseResponse, RejectRequest, DashboardSummary
)
from app.services.ai_service import AIService
from app.services.workflow_engine import WorkflowEngine
from app.services.impact_engine import ImpactEngine

router = APIRouter(prefix='/api')
ai_service = AIService()
workflow_engine = WorkflowEngine()
impact_engine = ImpactEngine()

def serialize_alert(alert: Alert) -> AlertResponse:
    trace = json.loads(alert.validation_trace_json or '[]')
    impact = ImpactResponse.model_validate(alert.impact_analysis) if alert.impact_analysis else None
    return AlertResponse(
        id=alert.id,
        raw_text=alert.raw_text,
        source=alert.source,
        supplier_name=alert.supplier_name,
        incident_type=alert.incident_type,
        location=alert.location,
        injury_count=alert.injury_count,
        production_impact=alert.production_impact,
        severity=alert.severity,
        relevance=alert.relevance,
        status=alert.status,
        validation_status=alert.validation_status,
        validation_trace=trace,
        ai_provider=alert.ai_provider,
        created_at=alert.created_at,
        impact_analysis=impact,
    )

@router.post('/alerts/analyze', response_model=AlertResponse)
def analyze_alert(payload: AlertAnalyzeRequest, db: Session = Depends(get_db)):
    extraction, provider = ai_service.analyze(payload.raw_text)
    supplier, trace, validation_status = workflow_engine.validate(db, extraction.supplier_name, extraction.relevance)
    alert = Alert(
        raw_text=payload.raw_text,
        source=payload.source,
        supplier_name=extraction.supplier_name,
        incident_type=extraction.incident_type,
        location=extraction.location,
        injury_count=extraction.injury_count,
        production_impact=extraction.production_impact,
        severity=extraction.severity,
        relevance=extraction.relevance,
        status='ANALYZED' if validation_status != 'REJECTED' else 'REJECTED',
        validation_status=validation_status,
        validation_trace_json=json.dumps([step.model_dump() for step in trace]),
        ai_provider=provider,
    )
    db.add(alert)
    db.flush()
    score, impact_level, recommendation, active_orders, month_deliveries = impact_engine.calculate(
        db, supplier, extraction.severity, extraction.incident_type, extraction.relevance
    )
    summary = f"{extraction.incident_type} alert for {extraction.supplier_name or 'unknown supplier'} scored {score} with {recommendation}."
    impact = ImpactAnalysis(
        alert_id=alert.id,
        supplier_id=supplier.id if supplier else None,
        score=score,
        impact_level=impact_level,
        recommendation=recommendation,
        summary=summary,
        current_month_delivery_count=month_deliveries,
        active_order_count=active_orders,
        rejected_reason='Validation failed' if validation_status == 'REJECTED' else None,
        manual_review_required=validation_status == 'PENDING_MANUAL_REVIEW',
    )
    db.add(impact)
    db.commit()
    db.refresh(alert)
    return serialize_alert(alert)

@router.get('/alerts', response_model=list[AlertResponse])
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).options(joinedload(Alert.impact_analysis)).order_by(Alert.created_at.desc()).all()
    return [serialize_alert(a) for a in alerts]

@router.get('/suppliers', response_model=list[SupplierResponse])
def get_suppliers(db: Session = Depends(get_db)):
    return db.query(Supplier).order_by(Supplier.name).all()

@router.get('/orders/supplier/{supplier_id}', response_model=list[PurchaseOrderResponse])
def get_supplier_orders(supplier_id: int, db: Session = Depends(get_db)):
    return db.query(PurchaseOrder).filter(PurchaseOrder.supplier_id == supplier_id).order_by(PurchaseOrder.order_date.desc()).all()

@router.get('/impact/{impact_analysis_id}', response_model=ImpactResponse)
def get_impact(impact_analysis_id: int, db: Session = Depends(get_db)):
    impact = db.query(ImpactAnalysis).filter(ImpactAnalysis.id == impact_analysis_id).first()
    if not impact:
        raise HTTPException(status_code=404, detail='Impact analysis not found')
    return impact

@router.post('/cases/create', response_model=GCRCaseResponse)
def create_case(payload: CaseCreateRequest, db: Session = Depends(get_db)):
    impact = db.query(ImpactAnalysis).filter(ImpactAnalysis.id == payload.impact_analysis_id).first()
    if not impact:
        raise HTTPException(status_code=404, detail='Impact analysis not found')
    alert = db.query(Alert).filter(Alert.id == impact.alert_id).first()
    if alert.validation_status != 'PENDING_MANUAL_REVIEW':
        raise HTTPException(status_code=400, detail='Alert is not awaiting manual review')
    existing = db.query(GCRCase).filter(GCRCase.impact_analysis_id == impact.id).first()
    if existing:
        return existing
    case_number = f"GCR-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
    case = GCRCase(case_number=case_number, impact_analysis_id=impact.id, status='OPEN', created_by=payload.created_by, decision_notes=payload.decision_notes)
    db.add(case)
    alert.validation_status = 'APPROVED'
    alert.status = 'CASE_CREATED'
    trace = json.loads(alert.validation_trace_json)
    trace[-1] = {'level': 'MANUAL_REVIEW', 'status': 'PASSED', 'reason': payload.decision_notes}
    alert.validation_trace_json = json.dumps(trace)
    for stakeholder in db.query(Stakeholder).all():
        db.add(NotificationLog(case_number=case_number, recipient=stakeholder.email, channel='email', message=f'Case {case_number} created for impact {impact.id}', status='SENT'))
    db.commit()
    db.refresh(case)
    return case

@router.post('/impact/{impact_analysis_id}/reject', response_model=ImpactResponse)
def reject_impact(impact_analysis_id: int, payload: RejectRequest, db: Session = Depends(get_db)):
    impact = db.query(ImpactAnalysis).filter(ImpactAnalysis.id == impact_analysis_id).first()
    if not impact:
        raise HTTPException(status_code=404, detail='Impact analysis not found')
    alert = db.query(Alert).filter(Alert.id == impact.alert_id).first()
    impact.rejected_reason = payload.reason
    impact.manual_review_required = False
    alert.validation_status = 'REJECTED'
    alert.status = 'REJECTED'
    trace = json.loads(alert.validation_trace_json)
    if trace and trace[-1]['level'] == 'MANUAL_REVIEW':
        trace[-1] = {'level': 'MANUAL_REVIEW', 'status': 'FAILED', 'reason': payload.reason}
    alert.validation_trace_json = json.dumps(trace)
    db.commit()
    db.refresh(impact)
    return impact

@router.get('/cases', response_model=list[GCRCaseResponse])
def get_cases(db: Session = Depends(get_db)):
    return db.query(GCRCase).order_by(GCRCase.created_at.desc()).all()

@router.get('/dashboard/summary', response_model=DashboardSummary)
def dashboard_summary(db: Session = Depends(get_db)):
    return DashboardSummary(
        total_alerts=db.query(func.count(Alert.id)).scalar() or 0,
        open_cases=db.query(func.count(GCRCase.id)).filter(GCRCase.status == 'OPEN').scalar() or 0,
        pending_manual_reviews=db.query(func.count(Alert.id)).filter(Alert.validation_status == 'PENDING_MANUAL_REVIEW').scalar() or 0,
        rejected_alerts=db.query(func.count(Alert.id)).filter(Alert.status == 'REJECTED').scalar() or 0,
        critical_alerts=db.query(func.count(Alert.id)).filter(Alert.severity == 'CRITICAL').scalar() or 0,
        supplier_count=db.query(func.count(Supplier.id)).scalar() or 0,
    )
