from datetime import datetime, date
from sqlalchemy import String, Integer, Float, Boolean, DateTime, Date, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base

class Supplier(Base):
    __tablename__ = 'suppliers'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    tier: Mapped[int] = mapped_column(Integer)
    location: Mapped[str] = mapped_column(String(200))
    category: Mapped[str] = mapped_column(String(100))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    criticality: Mapped[str] = mapped_column(String(50), default='MEDIUM')
    orders: Mapped[list['PurchaseOrder']] = relationship(back_populates='supplier')

class PurchaseOrder(Base):
    __tablename__ = 'purchase_orders'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    supplier_id: Mapped[int] = mapped_column(ForeignKey('suppliers.id'))
    po_number: Mapped[str] = mapped_column(String(100), unique=True)
    material: Mapped[str] = mapped_column(String(200))
    quantity: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(50))
    order_date: Mapped[date] = mapped_column(Date)
    supplier: Mapped['Supplier'] = relationship(back_populates='orders')
    delivery_plans: Mapped[list['DeliveryPlan']] = relationship(back_populates='purchase_order')

class DeliveryPlan(Base):
    __tablename__ = 'delivery_plans'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    purchase_order_id: Mapped[int] = mapped_column(ForeignKey('purchase_orders.id'))
    delivery_date: Mapped[date] = mapped_column(Date)
    planned_quantity: Mapped[int] = mapped_column(Integer)
    delivery_status: Mapped[str] = mapped_column(String(50))
    month_bucket: Mapped[str] = mapped_column(String(20))
    purchase_order: Mapped['PurchaseOrder'] = relationship(back_populates='delivery_plans')

class Stakeholder(Base):
    __tablename__ = 'stakeholders'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    role: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150))
    team: Mapped[str] = mapped_column(String(100))

class Alert(Base):
    __tablename__ = 'alerts'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    raw_text: Mapped[str] = mapped_column(Text)
    source: Mapped[str] = mapped_column(String(100), default='manual')
    supplier_name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    incident_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    location: Mapped[str | None] = mapped_column(String(200), nullable=True)
    injury_count: Mapped[int] = mapped_column(Integer, default=0)
    production_impact: Mapped[str | None] = mapped_column(Text, nullable=True)
    severity: Mapped[str] = mapped_column(String(50), default='LOW')
    relevance: Mapped[bool] = mapped_column(Boolean, default=False)
    status: Mapped[str] = mapped_column(String(50), default='ANALYZED')
    validation_status: Mapped[str] = mapped_column(String(50), default='PENDING')
    validation_trace_json: Mapped[str] = mapped_column(Text, default='[]')
    ai_provider: Mapped[str] = mapped_column(String(50), default='RULE_ENGINE')
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    impact_analysis: Mapped['ImpactAnalysis'] = relationship(back_populates='alert', uselist=False)

class ImpactAnalysis(Base):
    __tablename__ = 'impact_analyses'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    alert_id: Mapped[int] = mapped_column(ForeignKey('alerts.id'))
    supplier_id: Mapped[int | None] = mapped_column(ForeignKey('suppliers.id'), nullable=True)
    score: Mapped[float] = mapped_column(Float, default=0)
    impact_level: Mapped[str] = mapped_column(String(50), default='LOW')
    recommendation: Mapped[str] = mapped_column(String(100), default='Monitor')
    summary: Mapped[str] = mapped_column(Text)
    current_month_delivery_count: Mapped[int] = mapped_column(Integer, default=0)
    active_order_count: Mapped[int] = mapped_column(Integer, default=0)
    rejected_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    manual_review_required: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    alert: Mapped['Alert'] = relationship(back_populates='impact_analysis')

class GCRCase(Base):
    __tablename__ = 'gcr_cases'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    case_number: Mapped[str] = mapped_column(String(100), unique=True)
    impact_analysis_id: Mapped[int] = mapped_column(ForeignKey('impact_analyses.id'))
    status: Mapped[str] = mapped_column(String(50), default='OPEN')
    created_by: Mapped[str] = mapped_column(String(100), default='system')
    decision_notes: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class NotificationLog(Base):
    __tablename__ = 'notification_logs'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    case_number: Mapped[str] = mapped_column(String(100))
    recipient: Mapped[str] = mapped_column(String(150))
    channel: Mapped[str] = mapped_column(String(50), default='email')
    message: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default='SENT')
    sent_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
