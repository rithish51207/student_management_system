from fastapi import APIRouter,HTTPException,Depends                  # import the required library
from sqlalchemy.orm import Session

from app.schemas.student import StudentCreate,StudentResponse,StudentUpdate       # import the file from the same folder                 
from app.db.database import get_db
from app.services import student_service






router = APIRouter()                                                # creating an object for APIRouter class

students = [                                                        # creating a list for storing students record
    {
        "id": 1,
        "name": "Arun",
        "age" : 18,
        "department": "AI & DS"
    },                                                              # using dictionaries to access the values using keys
    {
        "id": 2,
        "name": "Priya",
        "age" : 19,
        "department": "CSE"
    },
    {
        "id": 3,
        "name": "Rahul",
        "age" : 20,
        "department": "ECE"
    }
]


# APPLICATION STARTING POINT

@router.get("/")
def application_start():
    return{
        "message":"Application started successfully"
    }




# RETRIVE ALL STUDENTS

@router.get("/students",response_model=list[StudentResponse])                                    #endpoint to return all the student and their records available
def get_students(db:Session=Depends(get_db)):
    return student_service.get_all_students(db)




# RETRIVE STUDENT BY ID

@router.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = student_service.get_student_by_id(db, student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student




#CREATE A NEW STUDENT

@router.post("/students",response_model=StudentResponse,status_code=201)
def create_student(student_data:StudentCreate, db:Session=Depends(get_db)):
    new_student = student_service.create_student(db,student_data)

    return new_student






# DELETE A STUDENT BY ID

@router.delete("/students/{student_id}")
def delete_student(student_id:int,db:Session=Depends(get_db)):
    deleted_student = student_service.delete_student(db,student_id)

    if deleted_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found!!"
        )
    return{
        "message":"student deleted successfully!!"
    }






#UPDATE A STUDENT USING THE ID

@router.put("/students/{student_id}",response_model=StudentResponse)
def update_student(student_id:int,student_data:StudentUpdate,db:Session=Depends(get_db)):
    updated_student = student_service.update_student(db,student_id,student_data)
    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found!!"
        )
    return updated_student