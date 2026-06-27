# Code ban đầu
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/student")
def get_student():
    return students[0]

# 5. Yêu cầu bài tập
# Phần 1: Phân tích lỗi

# Endpoint hiện tại trong source code là gì?
#     GET /student

# Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
#     Vì trong code hiện tại không phải get("/students")

# Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
#     Vì tên "student" thể hiện nó là số ít, mà yêu cầu bài là lấy danh sách sinh viên tức là lấy hết

# Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
#     Vì nó chỉ lấy ra phần tử đầu tiên

# API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
#     GET /students

# Phần 2: Sửa lỗi
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_student():
    return students