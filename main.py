from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import io
import csv

app = FastAPI()

# CORS middleware
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

# Database setup
def get_db_connection():
    # check_same_thread=False giúp tránh lỗi khi dùng sqlite3 với FastAPI
    conn = sqlite3.connect('students.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

class Student(BaseModel):
    student_id: str
    name: str
    birth_year: int
    major: str
    gpa: float
    class_id: str

# Create tables
with get_db_connection() as conn:
    # Cập nhật bảng students thêm class_id
    conn.execute('''CREATE TABLE IF NOT EXISTS students (
        student_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        birth_year INTEGER NOT NULL,
        major TEXT NOT NULL,
        gpa REAL NOT NULL,
        class_id TEXT NOT NULL
    )''')
    
    conn.execute('''CREATE TABLE IF NOT EXISTS classes (
        class_id TEXT PRIMARY KEY,
        class_name TEXT NOT NULL,
        advisor TEXT NOT NULL
    )''')
    conn.commit()

# Add student
@app.post("/students/", response_model=Student)
def add_student(student: Student):
    try:
        with get_db_connection() as conn:
            conn.execute('INSERT INTO students (student_id, name, birth_year, major, gpa, class_id) VALUES (?, ?, ?, ?, ?, ?)',
                         (student.student_id, student.name, student.birth_year, student.major, student.gpa, student.class_id))
            conn.commit()
        return student
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Mã sinh viên đã tồn tại")

# List students & Search
@app.get("/students/", response_model=List[Student])
def list_students(search: Optional[str] = ""):
    with get_db_connection() as conn:
        if search:
            # Tìm kiếm theo tên có chứa chuỗi search
            students = conn.execute("SELECT * FROM students WHERE name LIKE ?", (f'%{search}%',)).fetchall()
        else:
            students = conn.execute('SELECT * FROM students').fetchall()
    return [dict(student) for student in students]

# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    with get_db_connection() as conn:
        cursor = conn.execute('DELETE FROM students WHERE student_id = ?', (student_id,))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}

# Statistics Endpoint
@app.get("/statistics/")
def get_statistics():
    with get_db_connection() as conn:
        # Tổng sinh viên
        total = conn.execute("SELECT COUNT(student_id) FROM students").fetchone()[0]
        # GPA trung bình
        avg_gpa = conn.execute("SELECT AVG(gpa) FROM students").fetchone()[0]
        # Số sinh viên theo ngành
        majors = conn.execute("SELECT major, COUNT(student_id) as count FROM students GROUP BY major").fetchall()
        
    return {
        "total_students": total or 0,
        "average_gpa": avg_gpa or 0.0,
        "students_by_major": [{"major": row["major"], "count": row["count"]} for row in majors]
    }

# Export CSV Endpoint
@app.get("/export/")
def export_csv():
    with get_db_connection() as conn:
        students = conn.execute("SELECT * FROM students").fetchall()
        
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Student ID", "Name", "Birth Year", "Major", "GPA", "Class ID"])
    for s in students:
        writer.writerow([s["student_id"], s["name"], s["birth_year"], s["major"], s["gpa"], s["class_id"]])
    
    output.seek(0)
    return StreamingResponse(output, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=students.csv"})