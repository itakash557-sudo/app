from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

usage_data = {}

class Data(BaseModel):
    app: str
    time: float

@app.post("/track")
def track(data: Data):
    if data.app in usage_data:
        usage_data[data.app] += data.time
    else:
        usage_data[data.app] = data.time

    return {"message": "Data received"}

@app.get("/data")
def get_data():
    return usage_data