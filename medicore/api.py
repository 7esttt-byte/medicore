"""
FastAPI Routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel

from .models import Patient, Appointment, Doctor, MedicalRecord

router = APIRouter()


# Pydantic schemas
class PatientCreate(BaseModel):
    name: str
    species: str
    breed: str = None
    age: float = None
    weight: float = None
    owner_name: str
    owner_phone: str
    owner_email: str = None


class PatientResponse(BaseModel):
    id: int
    name: str
    species: str
    owner_name: str

    class Config:
        from_attributes = True


# Routes
@router.post("/patients/", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    """Create a new patient"""
    db_patient = Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


@router.get("/patients/", response_model=List[PatientResponse])
def get_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all patients"""
    patients = db.query(Patient).offset(skip).limit(limit).all()
    return patients


@router.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    """Get a specific patient"""
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.post("/appointments/")
def create_appointment(appointment: dict, db: Session = Depends(get_db)):
    """Create a new appointment"""
    db_appointment = Appointment(**appointment)
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment


@router.get("/doctors/")
def get_doctors(db: Session = Depends(get_db)):
    """Get all doctors"""
    doctors = db.query(Doctor).all()
    return doctors


# Dependency
def get_db():
    from .database import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
