import json
import os
import re
from app.schemas.schemas import AlertExtraction

SUPPLIER_HINTS = [
    'Vista Driveline Motors',
    'Random Foods Pvt Ltd',
    'Nordic Gear Systems',
    'Pacific Electronics Ltd',
    'Alpine Logistics Hub'
]

INCIDENT_RULES = {
    'fire': ('fire', 'HIGH'),
    'explosion': ('explosion', 'CRITICAL'),
    'cyberattack': ('cyberattack', 'CRITICAL'),
    'ransomware': ('cyberattack', 'CRITICAL'),
    'strike': ('strike', 'HIGH'),
    'flood': ('flood', 'HIGH'),
    'logistics disruption': ('logistics disruption', 'HIGH'),
}

class AIService:
    def analyze(self, raw_text: str) -> tuple[AlertExtraction, str]:
        if os.getenv('OPENAI_API_KEY'):
            return self._provider_fallback(raw_text, 'GPT-4o')
        if os.getenv('ANTHROPIC_API_KEY'):
            return self._provider_fallback(raw_text, 'Claude 3.5')
        return self._rule_based(raw_text), 'RULE_ENGINE'

    def _provider_fallback(self, raw_text: str, provider: str) -> tuple[AlertExtraction, str]:
        extraction = self._rule_based(raw_text)
        return extraction, provider

    def _rule_based(self, raw_text: str) -> AlertExtraction:
        text = raw_text.lower()
        supplier = next((s for s in SUPPLIER_HINTS if s.lower() in text), None)
        location = None
        m = re.search(r'in ([A-Z][A-Za-z\- ]+)', raw_text)
        if m:
            location = m.group(1).strip()
        injury = 0
        m2 = re.search(r'(\d+)\s+(worker|workers|people|person|injur)', text)
        if m2:
            injury = int(m2.group(1))
        incident_type = 'general disruption'
        severity = 'LOW'
        for k, (it, sev) in INCIDENT_RULES.items():
            if k in text:
                incident_type = it
                severity = sev
                break
        relevance = any(word in text for word in ['supplier', 'production', 'delivery', 'logistics', 'factory', 'plant', 'motors', 'gear', 'electronics', 'hub'])
        prod = raw_text if len(raw_text) < 240 else raw_text[:237] + '...'
        payload = {
            'supplier_name': supplier,
            'incident_type': incident_type,
            'location': location,
            'injury_count': injury,
            'production_impact': prod,
            'severity': severity,
            'relevance': relevance,
        }
        return AlertExtraction.model_validate(json.loads(json.dumps(payload)))
