from sqlalchemy import Column,String,Integer,DateTime
from .base import Base
class ReportTable(Base):
    __tablename__="report_table"
    id=Column(Integer,primary_key=True)
    event_time=Column(DateTime)
    data=Column(String(50))
    weekday=Column(Integer,nullable=False)
