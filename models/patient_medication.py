from sqlalchemy import Column,Integer,ForeignKey,Table
from database import Base


patient_medication = Table(
    'patient_medication',
    Base.metadata,
    Column('patient_id',Integer,ForeignKey('patient.id'),primary_key=True),
    Column('medication_id',Integer,ForeignKey('medication.id'),primary_key=True)
)