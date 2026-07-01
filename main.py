from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Student Management API",
    description="API quản lý học viên - Bài tập thực hành 2",
    version="1.0.0"
)

class StudentSchema(BaseModel):
    code: str = Field(..., min_length=2)
    name: str = Field(..., min_length=2)
    email: str = Field(...)
    age: int = Field(..., gt=0)

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

@app.post("/students", tags=["Students"], status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentSchema):
    new_id = max([s["id"] for s in students], default=0) + 1
    new_student = {"id": new_id, **payload.model_dump()}
    students.append(new_student)
    
    return {
        "status_code": 201,
        "message": "Thêm học viên thành công",
        "data": new_student
    }

@app.get("/students", tags=["Students"])
def get_students(
    keyword: str | None = None,
    min_age: int | None = None,
    max_age: int | None = None
):
    result = students
    
    if keyword:
        keyword_lower = keyword.lower()
        result = [
            s for s in result 
            if keyword_lower in s["name"].lower() or 
               keyword_lower in s["code"].lower() or 
               keyword_lower in s["email"].lower()
        ]
        
    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]
        
    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]
        
    return {
        "status_code": 200,
        "message": "Lấy danh sách học viên thành công",
        "data": result
    }

@app.get("/students/{student_id}", tags=["Students"])
def get_student_detail(student_id: int):
    student = next((s for s in students if s["id"] == student_id), None)
    
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy học viên")
        
    return {
        "status_code": 200,
        "message": "Lấy chi tiết học viên thành công",
        "data": student
    }

@app.put("/students/{student_id}", tags=["Students"])
def update_student(student_id: int, payload: StudentSchema):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            students[index].update(payload.model_dump())
            students[index]["id"] = student_id
            return {
                "status_code": 200,
                "message": "Cập nhật học viên thành công",
                "data": students[index]
            }
            
    raise HTTPException(status_code=404, detail="Không tìm thấy học viên")

@app.delete("/students/{student_id}", tags=["Students"], status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            students.pop(index)
            return 
            
    raise HTTPException(status_code=404, detail="Không tìm thấy học viên")