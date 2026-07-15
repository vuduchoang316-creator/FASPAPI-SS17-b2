from sqlalchemy import Column,String,Integer,ForeignKey
from database import Base
from sqlalchemy.orm import relationship
from models.patient_medication import patient_medication

class PatientModel(Base):
    __tablename__ = "patient"
    id = Column(Integer,primary_key=True)
    patient_code = Column(String(20),nullable=True,unique=True)
    doctor_id = Column(Integer,ForeignKey('doctor.id'),unique=True)


    doctor = relationship(
        'DoctorModel',
        back_populates='patient',
        uselist=False
    )

    insurance = relationship(
        'InsuranceModel',
        back_populates='patient',
        uselist=False
    )

    medication = relationship(
        'MedicantionModel',
        secondary=patient_medication,
        back_populates='patient'
    )










# id: Khóa chính, kiểu số nguyên.
# patient_code: Mã bệnh nhân, chuỗi ký tự (đảm bảo không trùng lặp).
# doctor_id: Khóa ngoại trỏ tới bảng Bác sĩ.
# Mối quan hệ: * Bệnh nhân thuộc sự quản lý của Một Bác sĩ duy nhất (doctor).
# Sở hữu Một Sổ bảo hiểm y tế chi tiết duy nhất (insurance).
# Được kê và sử dụng Nhiều Loại thuốc điều trị (medications).