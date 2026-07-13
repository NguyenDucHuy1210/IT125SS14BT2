from sqlalchemy import Column, Integer, String, Float
from my_fastapi_project.app.database import Base

class CreateTable(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(50), nullable=False)
    email = Column(String(50),unique=True, nullable=False)
    major = Column(String(20), nullable=False)
    gpa = Column(Float, nullable=False)