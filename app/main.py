from fastapi import FastAPI
from app.routes import tasks

app = FastAPI(title="Market Intelligence System")
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Market Insights API is running"}
