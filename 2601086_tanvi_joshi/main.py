from fastapi import FastAPI, HTTPException, UploadFile, File, Form 
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

# 1. Data shape for Registration (matches your Figma Screen 01)
class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str = "student"  # Default is student

# 2. Data shape for Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Helper function so you don't repeat connection details
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sql@7314", 
        database="resume"
    )

# REGISTER ENDPOINT
@app.post("/register")
def register_user(data: UserRegister):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO users (full_name, email, password, role)
    VALUES (%s, %s, %s, %s)
    """
    values = (data.full_name, data.email, data.password, data.role)
    
    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Registered successfully",
        "full_name": data.full_name,
        "email": data.email,
        "role": data.role
    }

# LOGIN ENDPOINT
@app.post("/login")
def login_user(data: UserLogin):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    # Note: No quotes around email and password column names!
    query = """
    SELECT * FROM users
    WHERE email=%s AND password=%s
    """
    values = (data.email, data.password)
    cursor.execute(query, values)

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return {
        "message": "Login successful",
        "user_id": user["user_id"],
        "full_name": user["full_name"],
        "role": user["role"]
    }
from fastapi.middleware.cors import CORSMiddleware


# Allow your HTML/JS frontend to talk to FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#MODULE -2
import os
from pypdf import PdfReader

# Create a folder to store uploaded PDFs
os.makedirs("uploaded_resumes", exist_ok=True)

@app.post("/upload-resume")
async def upload_resume(student_id: int = Form(...), file: UploadFile = File(...)):
    # 1. Save the PDF file locally
    file_path = f"uploaded_resumes/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # 2. Extract text from the PDF
    reader = PdfReader(file_path)
    extracted_text = ""
    for page in reader.pages:
        extracted_text += page.extract_text() + "\n"

    # 3. Save into your MySQL 'resumes' table
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO resumes (student_id, file_name, file_path, ai_keypoints)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (student_id, file.filename, file_path, extracted_text))
    connection.commit()

    resume_id = cursor.lastrowid
    cursor.close()
    connection.close()

    return {
        "message": "Resume uploaded and scanned successfully",
        "resume_id": resume_id,
        "file_name": file.filename,
        "preview_text": extracted_text[:300]  
    }
