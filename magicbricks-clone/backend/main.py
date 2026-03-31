from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import models, schemas
from database import engine, get_db
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MagicBricks Clone API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/properties", response_model=List[schemas.Property])
def get_properties(
    city: Optional[str] = None,
    listing_type: Optional[str] = None,
    property_type: Optional[str] = None,
    min_budget: Optional[float] = None,
    max_budget: Optional[float] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Property)
    if city:
        query = query.filter(models.Property.city.ilike(city))
    if listing_type:
        query = query.filter(models.Property.listing_type.ilike(listing_type))
    if property_type:
        query = query.filter(models.Property.property_type.ilike(property_type))
    if min_budget is not None:
        query = query.filter(models.Property.price >= min_budget)
    if max_budget is not None:
        query = query.filter(models.Property.price <= max_budget)
    
    return query.all()
