from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
# from app.api.router import auth

app = FastAPI()

# CORS settings
origins = [
    "http://localhost:3000",
    "http://localhost:8080",
    "http://localhost:5173",
]

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
# 

class Student(BaseModel):
    name: str
    age: int

@app.get("/")
def read_root():
    return {"message": "Welcome to GIDE AFRICA API"}

@app.post("/users/")
def read_users(data: Student):
    return {"message": data.name, "age": data.age}