from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.seed.data_seed import seed
from app.models import models  # noqa: F401

app = FastAPI(title='Volvo Supply Chain Risk AI', version='1.0.0')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(router)

@app.on_event('startup')
def startup_event():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed(db)
    finally:
        db.close()

@app.get('/')
def root():
    return {'message': 'Volvo Supply Chain Risk AI backend is running'}
