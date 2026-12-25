from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import psycopg
app = FastAPI(
    title="E-commerce API",
    description="Backend API for the AI-powered E-commerce Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "E-commerce API is running"}

@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "Application is running"
    }

@app.get("/db-health")
def database_health():
    try:
        database_url = os.getenv("DATABASE_URL")

        with psycopg.connect(database_url) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()

        return {
            "status": "success",
            "database": "connected",
            "test_result": result[0]
        }

    except Exception as e:
        return {
            "status": "error",
            "database": "disconnected",
            "message": str(e)
        }