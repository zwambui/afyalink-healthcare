from datetime import date, datetime
from pathlib import Path
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select, func
from sqlalchemy.orm import Session, joinedload
from .database import Base, engine, get_db
from .models import Appointment, Patient

BASE_DIR = Path(__file__).resolve().parent
Base.metadata.create_all(bind=engine)
app = FastAPI(title="AfyaLink Healthcare Management")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    patients = db.scalar(select(func.count()).select_from(Patient)) or 0
    total = db.scalar(select(func.count()).select_from(Appointment)) or 0
    appointments = db.scalars(select(Appointment).options(joinedload(Appointment.patient)).order_by(Appointment.appointment_date.desc()).limit(8)).all()
    return templates.TemplateResponse(request=request, name="dashboard.html", context={"patient_count": patients, "appointment_count": total, "appointments": appointments})

@app.get("/patients", response_class=HTMLResponse)
def patients_page(request: Request, db: Session = Depends(get_db)):
    rows = db.scalars(select(Patient).order_by(Patient.full_name)).all()
    return templates.TemplateResponse(request=request, name="patients.html", context={"patients": rows})

@app.post("/patients")
def create_patient(full_name: str = Form(...), date_of_birth: date = Form(...), phone: str = Form(...), db: Session = Depends(get_db)):
    db.add(Patient(full_name=full_name.strip(), date_of_birth=date_of_birth, phone=phone.strip()))
    db.commit()
    return RedirectResponse("/patients", status_code=303)

@app.get("/appointments", response_class=HTMLResponse)
def appointments_page(request: Request, db: Session = Depends(get_db)):
    patients = db.scalars(select(Patient).order_by(Patient.full_name)).all()
    rows = db.scalars(select(Appointment).options(joinedload(Appointment.patient)).order_by(Appointment.appointment_date.desc())).all()
    return templates.TemplateResponse(request=request, name="appointments.html", context={"patients": patients, "appointments": rows})

@app.post("/appointments")
def create_appointment(patient_id: int = Form(...), appointment_date: datetime = Form(...), reason: str = Form(...), db: Session = Depends(get_db)):
    if db.get(Patient, patient_id) is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    db.add(Appointment(patient_id=patient_id, appointment_date=appointment_date, reason=reason.strip()))
    db.commit()
    return RedirectResponse("/appointments", status_code=303)

@app.post("/appointments/{appointment_id}/status")
def update_status(appointment_id: int, status: str = Form(...), db: Session = Depends(get_db)):
    if status not in {"Scheduled", "Completed", "Cancelled"}:
        raise HTTPException(status_code=400, detail="Invalid status")
    item = db.get(Appointment, appointment_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    item.status = status
    db.commit()
    return RedirectResponse("/appointments", status_code=303)

@app.get("/health")
def health():
    return {"status": "ok", "service": "afyalink"}
