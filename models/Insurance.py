from sqlalchemy import Column,String,Integer,ForeignKey,DateTime
from database import Base
from sqlalchemy.orm import relationship
class InsuranceModel(Base):
    __tablename__ = "insurance"
    id = Column(Integer,primary_key=True)
    insurance_number = Column(String(20),nullable=False)
    specialty = Column(String(100),nullable=False)
    expiry_date = Column(DateTime,nullable=False)
    patient_id = Column(Integer,ForeignKey('patient.id'),unique=True)


    patient = relationship(
        'PatientModel',
        back_populates='insurance',
        uselist=False
    )







# id: Khóa chính, kiểu số nguyên.
# insurance_number: Số thẻ bảo hiểm, chuỗi ký tự.
# expiry_date: Ngày hết hạn, kiểu dữ liệu ngày tháng.
# patient_id: Khóa ngoại liên kết tới bảng Bệnh nhân, bắt buộc có ràng buộc duy nhất (unique=True) để đảm bảo tính độc bản (mỗi bệnh nhân chỉ có 1 thẻ bảo hiểm).
# Mối quan hệ: Tương ứng 1-1 với thực thể Bệnh nhân (patient).