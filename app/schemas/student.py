from pydantic import BaseModel,ConfigDict

class StudentCreate(BaseModel):                                     # validate the incoming data
    name:str
    age:int
    department:str 

class StudentUpdate(BaseModel):                                     # validate the incoming/updating data
    name:str
    age:int
    department:str 


class StudentResponse(BaseModel):                                   # validating outgoing data
    model_config = ConfigDict(from_attribute=True)
    
    id:int
    name:str
    age:int
    department:str
