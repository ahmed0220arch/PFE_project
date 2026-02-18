from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"states":"active", "message":"I AM THE SERVER!"}

@app.get("/login")
def login():
    return {"login":["log","log2","log3"]}