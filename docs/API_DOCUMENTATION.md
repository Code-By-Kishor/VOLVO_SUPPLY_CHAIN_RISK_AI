# API Documentation

## Endpoints
- `POST /api/alerts/analyze`
- `GET /api/alerts`
- `GET /api/suppliers`
- `GET /api/orders/supplier/{supplier_id}`
- `GET /api/impact/{impact_analysis_id}`
- `POST /api/cases/create`
- `POST /api/impact/{impact_analysis_id}/reject`
- `GET /api/cases`
- `GET /api/dashboard/summary`

## Notes
Responses are JSON and validation output is represented as a decision trace so the UI can show exact failure points.
