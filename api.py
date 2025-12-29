from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class CalcRequest(BaseModel):
    n: int

def factorial(n):
    if n < 0: raise ValueError("n >= 0")
    result = 1
    for i in range(2, n + 1): result *= i
    return result

@app.get("/")
def root(): return {"msg": "Factorial API v2.0"}

@app.get("/calc")
def calc_get(n: int = 5): return {"n": n, "result": factorial(n)}

@app.post("/calc")
def calc_post(req: CalcRequest): return {"n": req.n, "result": factorial(req.n)}
