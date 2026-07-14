# System Architecture

## Layers
- React frontend for dashboarding, intake, validation, and case management.
- FastAPI backend for APIs, workflow orchestration, impact scoring, and persistence.
- SQLite database via SQLAlchemy models.
- AI service abstraction for GPT-4o, Claude 3.5, or rule-based fallback.

## Validation pipeline
- **L1**: Supply chain relevance.
- **L2**: Supplier validation and tier lookup.
- **L3**: Active orders and current month deliveries.
- **Manual Review**: Human approval before case creation.

## Persistence
Tables included: Supplier, PurchaseOrder, DeliveryPlan, Stakeholder, Alert, ImpactAnalysis, GCRCase, NotificationLog.
