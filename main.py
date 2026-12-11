from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
from database import Base, engine, get_db
import models
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="A simple REST API to create, read, update and delete student records.",
    version="1.0.0",
    contact={"name": "Hemant Banjara", "url": "https://github.com/Hemant8c0"},
)

@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Student Management API is running",
        "docs": "/docs",
        "redoc": "/redoc",
        "version": "1.0.0",
    }

@app.post("/students/", response_model=schemas.Student, status_code=status.HTTP_201_CREATED, tags=["Students"])
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    try:
        db.commit()
        db.refresh(db_student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="A student with this email already exists")
    return db_student

@app.get("/students/", response_model=List[schemas.Student], tags=["Students"])
def list_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if skip < 0 or limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail="skip must be >= 0 and limit must be between 1 and 100")
    return db.query(models.Student).offset(skip).limit(limit).all()

@app.get("/students/{student_id}", response_model=schemas.Student, tags=["Students"])
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}", response_model=schemas.Student, tags=["Students"])
def update_student(student_id: int, changes: schemas.StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    for field, value in changes.model_dump(exclude_unset=True).items():
        setattr(student, field, value)
    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="A student with this email already exists")
    return student

@app.delete("/students/{student_id}", tags=["Students"])
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully", "id": student_id}
