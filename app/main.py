import fastapi

app = fastapi.FastAPI()



@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}