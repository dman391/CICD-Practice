from fastapi import FastAPI

app = FastAPI()

VERSION = "1.0.0"


@app.get("/")
def root():
    return {"message": "Welcome to the Calculator API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}


@app.get("/multiply")
def multiply(a: float, b: float):
    return {"result": a * b}


@app.get("/version")
def version():
    return {"version": VERSION}


#this is a test ssss

def test()
    pass