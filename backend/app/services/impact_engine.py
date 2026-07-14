from datetime import date
from sqlalchemy.orm import Session
from app.models.models import Supplier, PurchaseOrder, DeliveryPlan

class ImpactEngine:
    def calculate(self, db: Session, supplier: Supplier | None, severity: str, incident_type: str | None, relevance: bool):
        score = 0
        active_orders = 0
        current_month_deliveries = 0
        today = date.today()
        if relevance:
            score += 15
        sev_map = {'LOW': 10, 'MEDIUM': 25, 'HIGH': 40, 'CRITICAL': 55}
        score += sev_map.get(severity, 10)
        if supplier:
            score += 10 if supplier.tier == 1 else 5
            score += 12 if supplier.criticality == 'HIGH' else 6
            orders = db.query(PurchaseOrder).filter(PurchaseOrder.supplier_id == supplier.id, PurchaseOrder.status == 'ACTIVE').all()
            active_orders = len(orders)
            score += min(active_orders * 4, 16)
            if orders:
                po_ids = [o.id for o in orders]
                current_month_deliveries = db.query(DeliveryPlan).filter(
                    DeliveryPlan.purchase_order_id.in_(po_ids),
                    DeliveryPlan.delivery_date >= date(today.year, today.month, 1)
                ).count()
                score += min(current_month_deliveries * 5, 20)
        if incident_type in {'fire', 'explosion', 'cyberattack', 'flood', 'logistics disruption'}:
            score += 10
        score = min(score, 100)
        if score >= 85:
            level = 'CRITICAL'
            recommendation = 'Immediate GCR Case'
        elif score >= 65:
            level = 'HIGH'
            recommendation = 'Risk Case'
        elif score >= 40:
            level = 'MEDIUM'
            recommendation = 'Manual Review'
        else:
            level = 'LOW'
            recommendation = 'Monitor'
        return score, level, recommendation, active_orders, current_month_deliveries
