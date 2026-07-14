from datetime import date
from sqlalchemy.orm import Session
from app.models.models import Supplier, PurchaseOrder, DeliveryPlan
from app.schemas.schemas import ValidationStep

class WorkflowEngine:
    def validate(self, db: Session, supplier_name: str | None, relevance: bool):
        trace: list[ValidationStep] = []
        if not relevance:
            trace.append(ValidationStep(level='L1', status='FAILED', reason='Alert not relevant to supply chain operations.'))
            return None, trace, 'REJECTED'
        trace.append(ValidationStep(level='L1', status='PASSED', reason='Alert is relevant to supply chain operations.'))

        supplier = None
        if supplier_name:
            supplier = db.query(Supplier).filter(Supplier.name.ilike(supplier_name)).first()
        if not supplier:
            trace.append(ValidationStep(level='L2', status='FAILED', reason='Supplier not found in approved supplier master.'))
            return None, trace, 'REJECTED'
        trace.append(ValidationStep(level='L2', status='PASSED', reason=f'Supplier validated as tier {supplier.tier}.'))

        today = date.today()
        orders = db.query(PurchaseOrder).filter(PurchaseOrder.supplier_id == supplier.id, PurchaseOrder.status == 'ACTIVE').all()
        order_ids = [o.id for o in orders]
        deliveries = []
        if order_ids:
            deliveries = db.query(DeliveryPlan).filter(
                DeliveryPlan.purchase_order_id.in_(order_ids),
                DeliveryPlan.delivery_date >= date(today.year, today.month, 1)
            ).all()
        if not orders or not deliveries:
            trace.append(ValidationStep(level='L3', status='FAILED', reason='No active orders or current month deliveries found.'))
            return supplier, trace, 'REJECTED'
        trace.append(ValidationStep(level='L3', status='PASSED', reason=f'{len(orders)} active orders and {len(deliveries)} current month deliveries found.'))
        trace.append(ValidationStep(level='MANUAL_REVIEW', status='PENDING', reason='Awaiting human validation before GCR case creation.'))
        return supplier, trace, 'PENDING_MANUAL_REVIEW'
