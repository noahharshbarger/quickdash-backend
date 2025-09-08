from sqlalchemy.orm import Session
from . import models, schemas

# Metrics
def create_metric(db: Session, metric: schemas.MetricCreate):
    db_metric = models.Metric(**metric.dict())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

def get_metrics(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Metric).offset(skip).limit(limit).all()

# Businesses
def create_business(db: Session, business: schemas.BusinessCreate):
    db_business = models.Business(**business.dict())
    db.add(db_business)
    db.commit()
    db.refresh(db_businesses)
    return db_business

def get_businesses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Business).offset(skip).limit(limit).all()

def get_business(db: Session, business_id: int):
    return db.query(models.Business).filter(models.Business.id == business.id).first()