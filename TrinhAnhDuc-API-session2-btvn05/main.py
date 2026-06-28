from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "He thong quan ly sinh vien"
    }


# 1. Danh sach sinh vien
@app.get("/students")
def get_students():
    return {
        "message": "Danh sach sinh vien"
    }


# 2. Chi tiet sinh vien
@app.get("/students/detail")
def get_student_detail():
    return {
        "message": "Thong tin chi tiet sinh vien"
    }


# 3. Them sinh vien
@app.post("/students")
def create_student():
    return {
        "message": "Them sinh vien thanh cong"
    }


# 4. Cap nhat sinh vien
@app.put("/students/update")
def update_student():
    return {
        "message": "Cap nhat thong tin sinh vien thanh cong"
    }


# 5. Xoa sinh vien
@app.delete("/students/delete")
def delete_student():
    return {
        "message": "Xoa sinh vien thanh cong"
    }


# 6. Thong ke sinh vien
@app.get("/students/statistics")
def get_statistics():
    return {
        "message": "Thong ke sinh vien"
    }


# Endpoint mo rong 1
@app.get("/students/active")
def get_active_students():
    return {
        "message": "Danh sach sinh vien dang hoc"
    }


# Endpoint mo rong 2
@app.get("/students/top")
def get_top_students():
    return {
        "message": "Danh sach sinh vien tieu bieu"
    }