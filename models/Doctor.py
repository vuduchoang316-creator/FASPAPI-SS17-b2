from sqlalchemy import Column,String,Integer
from database import Base
from sqlalchemy.orm import relationship

class DoctorModel(Base):
    __tablename__ = "doctor"
    id = Column(Integer,primary_key=True)
    name = Column(String(100),nullable=False)
    specialty = Column(String(100),nullable=False)

    patient = relationship(
        'PatientModel',
        back_populates='doctor',
    )

    

# id: Khóa chính, kiểu số nguyên.
# name: Họ và tên bác sĩ, chuỗi ký tự.
# specialty: Chuyên khoa (ví dụ: Nội khoa, Ngoại khoa), chuỗi ký tự.
# Mối quan hệ: Một Bác sĩ có thể thăm khám và quản lý Nhiều Bệnh nhân (patients).