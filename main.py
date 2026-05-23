from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "API Alerta Vial GT funcionando"}

@app.get("/api/reportes")
def listar_reportes():
    return {"reportes": []}