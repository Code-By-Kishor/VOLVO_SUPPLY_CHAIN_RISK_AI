from datetime import date, timedelta
from sqlalchemy.orm import Session
from app.models.models import Supplier, PurchaseOrder, DeliveryPlan, Stakeholder

def seed(db: Session):
    if db.query(Supplier).count() > 0:
        return
    suppliers = [
        Supplier(name='Vista Driveline Motors', tier=1, location='Gothenburg', category='Powertrain', active=True, criticality='HIGH'),
        Supplier(name='Nordic Gear Systems', tier=1, location='Oslo', category='Transmission', active=True, criticality='HIGH'),
        Supplier(name='Pacific Electronics Ltd', tier=2, location='Taipei', category='ECU', active=True, criticality='HIGH'),
        Supplier(name='Alpine Logistics Hub', tier=2, location='Innsbruck', category='Logistics', active=True, criticality='MEDIUM'),
        Supplier(name='Baltic Fasteners AB', tier=3, location='Riga', category='Hardware', active=True, criticality='LOW'),
    ]
    db.add_all(suppliers)
    db.flush()
    today = date.today()
    orders = [
        PurchaseOrder(supplier_id=suppliers[0].id, po_number='PO-1001', material='Axle Housing', quantity=500, status='ACTIVE', order_date=today - timedelta(days=12)),
        PurchaseOrder(supplier_id=suppliers[1].id, po_number='PO-1002', material='Gear Assembly', quantity=350, status='ACTIVE', order_date=today - timedelta(days=20)),
        PurchaseOrder(supplier_id=suppliers[2].id, po_number='PO-1003', material='Control Unit', quantity=900, status='ACTIVE', order_date=today - timedelta(days=8)),
        PurchaseOrder(supplier_id=suppliers[3].id, po_number='PO-1004', material='Inbound Consolidation', quantity=100, status='ACTIVE', order_date=today - timedelta(days=15)),
        PurchaseOrder(supplier_id=suppliers[4].id, po_number='PO-1005', material='Bolt Kit', quantity=2200, status='CLOSED', order_date=today - timedelta(days=45)),
    ]
    db.add_all(orders)
    db.flush()
    plans = [
        DeliveryPlan(purchase_order_id=orders[0].id, delivery_date=today + timedelta(days=2), planned_quantity=200, delivery_status='PLANNED', month_bucket=today.strftime('%Y-%m')),
        DeliveryPlan(purchase_order_id=orders[0].id, delivery_date=today + timedelta(days=10), planned_quantity=300, delivery_status='PLANNED', month_bucket=today.strftime('%Y-%m')),
        DeliveryPlan(purchase_order_id=orders[1].id, delivery_date=today + timedelta(days=5), planned_quantity=150, delivery_status='PLANNED', month_bucket=today.strftime('%Y-%m')),
        DeliveryPlan(purchase_order_id=orders[2].id, delivery_date=today + timedelta(days=4), planned_quantity=450, delivery_status='PLANNED', month_bucket=today.strftime('%Y-%m')),
        DeliveryPlan(purchase_order_id=orders[3].id, delivery_date=today + timedelta(days=6), planned_quantity=100, delivery_status='PLANNED', month_bucket=today.strftime('%Y-%m')),
    ]
    db.add_all(plans)
    stakeholders = [
        Stakeholder(name='Anna Risk', role='Risk Manager', email='anna.risk@volvo.example', team='GCR'),
        Stakeholder(name='Leo Supply', role='Supply Planner', email='leo.supply@volvo.example', team='Planning'),
        Stakeholder(name='Mira Ops', role='Operations Lead', email='mira.ops@volvo.example', team='Operations'),
    ]
    db.add_all(stakeholders)
    db.commit()
