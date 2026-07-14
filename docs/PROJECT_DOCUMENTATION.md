# Project Documentation

This project delivers an AI-assisted supply chain risk analysis platform with a fallback rule engine, multi-stage validation, impact scoring, manual review, and GCR case creation.

## Workflow
1. Alert enters through `/api/alerts/analyze`.
2. AI extraction normalizes supplier, incident, severity, relevance, and impact text.
3. Workflow engine evaluates L1 relevance, L2 supplier validation, and L3 active orders plus current month deliveries.
4. Passing alerts move to Manual Review.
5. Human approval creates a GCR case and simulated notifications.

## Demo scenarios
- Fire at Vista Driveline Motors — passes L1, L2, L3, then waits for manual review.
- Fire at Random Foods Pvt Ltd — fails L2 because supplier is unknown.
- Strike at Nordic Gear Systems — passes to manual review.
- Cyberattack at Pacific Electronics Ltd — passes to manual review with high score.
- Flood near Alpine Logistics Hub — passes to manual review.
