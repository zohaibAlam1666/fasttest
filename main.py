from fastapi import FastAPI

app = FastAPI()

@app.get("/get")
def mess():
    return {"message": "hello sir how cna i help you!"}

@app.get("/sayhello")
def hello():
    return{"message": "hello sir"}