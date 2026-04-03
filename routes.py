from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/transactions")
def create(tx: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, tx)

@router.get("/transactions")
def read(db: Session = Depends(get_db)):
    return crud.get_transactions(db)

@router.delete("/transactions/{tx_id}")
def delete(tx_id: int, db: Session = Depends(get_db)):
    tx = crud.delete_transaction(db, tx_id)
    if not tx:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Deleted"}
