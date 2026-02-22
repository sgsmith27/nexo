from fastapi import FastAPI

app = FastAPI(title="NEXO API")

@app.get("/health")
def health():
    return {"status": "ok"}