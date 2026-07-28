from fastapi import FastAPI

app = FastAPI(
    title="FinPilot API",
    description="API principal da plataforma FinPilot.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    return {
        "application": "FinPilot API",
        "status": "online",
        "version": "0.1.0",
    }