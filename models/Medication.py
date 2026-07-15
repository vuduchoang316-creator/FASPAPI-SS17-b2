from sqlalchemy import Column,String,Integer
from database import Base
from sqlalchemy.orm import relationship
from models.patient_medication import patient_medication
class MedicationModel(Base):
    __tablename__ = "medication"
    id = Column(Integer,primary_key=True)
    name = Column(String(100),nullable=False)



    patient = relationship(
        'PatientModel',
        secondary=patient_medication,
        back_populates='doctor',
    )
