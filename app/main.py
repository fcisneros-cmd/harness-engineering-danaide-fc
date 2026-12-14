from fastapi import FastAPI

app = FastAPI(title="Mesa de Ayuda")


@app.get("/salud")
def salud():
    return {"estado": "ok"}
