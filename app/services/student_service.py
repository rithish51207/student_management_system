'''
LOGICS OF 

GET
POST
PUT
DELETE

ARE HERE'''



from sqlalchemy.orm import Session          # IMPORT THE LBRARIES AND FILKES REQUIRED
from app.models.student import Student
from app.schemas.student import StudentUpdate 




def get_all_students(db:Session):           # RETRIVE ALL STUDENTS
    return db.query(Student).all()






def get_student_by_id(db:Session,Student_id:int):      # RETRIVE STUDENTS BY THEIR ID
    return db.query(Student).filter(Student.id == Student_id).first()






def create_student(db:Session,student_data):            # CREATE A NEW STUDENT
    new_student=Student(name=student_data.name,age=student_data.age,department=student_data.department)

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student




def delete_student(db:Session,student_id: int):         # DELETE A STUDENT BY ID
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        return None

    db.delete(student)
    db.commit()

    return student



#UPDATE A STUDENT USING THE ID

def update_student(db: Session, student_id: int, student_data: StudentUpdate):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        return None

    student.name = student_data.name
    student.age = student_data.age
    student.department = student_data.department

    db.commit()
    db.refresh(student)

    return student