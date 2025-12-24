from fastapi import FastAPI
from starlette.responses import FileResponse
from starlette.staticfiles import StaticFiles

app = FastAPI()

app.mount("/view",StaticFiles(directory="view"),name="view")

@app.get("/")
def main():
    return FileResponse("/view/index.html")

@app.get("/one")
def steop_one():
    return{"step":"one"}

@app.get("/two")
def steop_two():
    return{"step":"two"}

@app.get("/three")
def steop_three():
    return{"step":"three"}