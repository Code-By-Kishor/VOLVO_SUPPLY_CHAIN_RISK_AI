# volvo-supply-chain-risk-ai

AI-powered supply chain risk analysis system with a multi-level validation workflow: L1 → L2 → L3 → Manual Review.

## Stack
- Frontend: React, Vite, TypeScript, Tailwind CSS, React Router, Axios, Recharts, lucide-react
- Backend: FastAPI, SQLAlchemy, SQLite, Pydantic v2, Uvicorn, python-dotenv
- AI Layer: OpenAI GPT-4o or Anthropic Claude 3.5 when API keys are present, otherwise a local rule engine

## Features
- Natural language alert analysis into structured JSON
- Multi-stage validation with decision trace
- Impact scoring and recommendation engine
- Human validation workflow
- GCR case creation and notification simulation
- Seeded demo data and five ready demo scenarios

## Quick start
### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Demo alert to try first
Use **“Fire at Vista Driveline Motors in Gothenburg disrupted axle housing production and injured 3 workers.”**
