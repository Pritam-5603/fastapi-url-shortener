from sqlalchemy import Column,Integer,String
from database import   Base

class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key= True , autoincrement = True)
    original_url = Column(String(1024) , nullable= False)
    short_code = Column(String(10) , unique= True , nullable= False)
    clicks = Column(Integer , default= 0 , nullable= False )