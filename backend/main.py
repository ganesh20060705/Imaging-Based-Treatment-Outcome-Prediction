from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from routes import router as api_router

app = FastAPI(title="VisionCure – Imaging Outcome Prediction")

# Serve static frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include API routes
app.include_router(api_router)

@app.get("/", response_class=HTMLResponse)
def root():
    with open("static/dashboard.html", "r", encoding="utf-8") as f:
        return f.read()
