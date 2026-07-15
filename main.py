from fastapi import FastAPI
from database import Base,engine,get_db
from models.patient_medication import patient_medication
from models.Doctor import DoctorModel
from models.Insurance import InsuranceModel
from models.patient import PatientModel
from models.Medication import MedicationModel

app = FastAPI()
Base.metadata.create_all(bind=engine)