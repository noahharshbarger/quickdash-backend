from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
import logging

from . import models, schemas, crud, database, ai_insights, ai_alerts

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="QuickDash Mini API")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Business endpoints
@app.post("/businesses", response_model=schemas.BusinessResponse)
def create_business(business: schemas.BusinessCreate, db: Session = Depends(get_db)):
    return crud.create_business(db, business)

@app.get("/businesses", response_model=list[schemas.BusinessResponse])
def read_businesses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_businesses(db, skip, limit)

@app.get("/businesses/{business_id}", response_model=schemas.BusinessResponse)
def read_business(business_id: int, db: Session = Depends(get_db)):
    db_business = crud.get_business(db, business_id)
    if not db_business:
        raise HTTPException(status_code=404, detail="Business not found")
    return db_business

# Business (insights) endpoint
@app.get("/businesses/{business_id}/insights")
def get_insights(business_id: int, db: Session = Depends(get_db)):
    db_business = crud.get_business(db, business_id)
    if not db_business:
        raise HTTPException(status_code=404, detail="Business not found")

    metrics = db_business.metrics
    insights = ai_insights.generate_insights(metrics)
    alerts = ai_alerts.generate_alerts(metrics)
    leads = ai_alerts.suggest_leads(metrics)

    return {
        "business": db_business.name,
        "insights": insights,
        "alerts": alerts,
        "lead_suggestions": leads
        }

# Metric endpoints
@app.post("/metrics", response_model=schemas.MetricResponse)
def create_metric(metric: schemas.MetricCreate, db: Session = Depends(get_db)):
    return crud.create_metric(db, metric)

@app.get("/metrics", response_model=list[schemas.MetricResponse])
def read_metrics(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_metrics(db, skip, limit)

# -------------------
# Background job logic
# -------------------
def check_all_businesses():
    db = database.SessionLocal()
    businesses = crud.get_businesses(db)
    for b in businesses:
        metrics = b.metrics
        alerts = ai_alerts.generate_alerts()
        if alerts:
            logging.info(f"Alerts for {b.name}: {alerts}")
        else:
            logging.info(f"No alerts for {b.name}")
    db.close()

# Start background scheduler
scheduler = BackgroundScheduler()
scheduler.add_job(check_all_businesses, "interval", minutes=1) # runs every 1 min
scheduler.start()