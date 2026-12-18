from fastapi import FastAPI

app = FastAPI(
    title="Task Management API",
    description="My first FastAPI backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to my FastAPI backend!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }