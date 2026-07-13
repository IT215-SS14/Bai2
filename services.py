from fastapi import HTTPException
from app.models.student import Student

def get_students(db):
    return db.query(Student).all()

def get_student(db, student_id):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

def create_student(db, data):
    student = Student(
        full_name=data.full_name,
        email=data.email,
        major=data.major,
        gpa=data.gpa
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student

def update_student(db, student_id, data):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.full_name = data.full_name
    student.email = data.email
    student.major = data.major
    student.gpa = data.gpa

    db.commit()
    db.refresh(student)

    return student

def delete_student(db, student_id):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {
        "message": "Delete success"
    }