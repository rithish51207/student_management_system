from pydantic import BaseModel

class studentcreate(BaseModel):
    name:str
    age:int
    department:str 