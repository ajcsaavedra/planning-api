from fastapi import FastAPI

app = FastAPI(title="Planning Constraints API")

@app.get("/health")
def health_check():
    return {"status": "ok"}
