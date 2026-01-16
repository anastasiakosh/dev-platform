from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "Production",
        "message": "Hello from GKE managed by Jenkins CI/CD!",
        "version": "1.0.0"
    }
