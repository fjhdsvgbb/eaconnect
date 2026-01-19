from fastapi import FastAPI

app = FastAPI(title="EAConnect API")


@app.get("/")
def root():
    return {"message": "EAConnect API is running"}
