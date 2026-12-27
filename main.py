from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Mi primera API de MLOps funcionando!"}

@app.get("/predecir/{x}")
def predecir(x: float):
    # Simulamos la misma fórmula que aprendió tu red neuronal: y = 2x + 1
    resultado = 2 * x + 1
    return {"entrada_x": x, "prediccion_y": resultado}