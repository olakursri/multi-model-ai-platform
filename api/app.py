from fastapi import FastAPI
from router.router import route

app = FastAPI()

@app.post("/generate")
def generate(prompt: str, task_type: str):
    return {"response": route(prompt, task_type)}