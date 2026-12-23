from fastapi import APIRouter                                        # import the required library
from app.schemas.student import studentcreate                       # import the file from the same folder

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



@router.get("/students")                                    #endpoint to return all the student and their records available
def get_students():
    return students



@router.get("/students/{student_id}")                   # endpoint to return selected student and their record
def get_students(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {
        "Student not found!! "                                  # error handling if no stdents available in the given id
    }



@router.post("/students")                                       # to add a new student in the student list
def add_student(student:studentcreate):                 #studentcreate--validate variable(schema)
    new_student = {
        "id":len(students)+1,
        "name":student.name,
        "age":student.age,
        "department":student.department
    }
    students.append(new_student)




@router.delete("/students/{student_id}")                     # endpoint to delete a student record
def delete_student(student_id:int):
    for student in students:
        if student["id"] == student_id:                     # checks that the given id matched the student id from the list
            students.remove(student)                       # remove the matched id student
            return{
                "student record removed successfully"
            }
    return{
        "student ID not found!!"
    }


@router.put("/students/{student_id}")
def update_student(student_id:int,updated_record:studentcreate):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_record.name
            student["age"] = updated_record.age
            student["department"] = updated_record.department

            return{
                "Student record updated successfully"
            }
    return{
        "Student ID not found!!"
    }