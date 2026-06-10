from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from api.routes import router
from utils.logger import logger

app = FastAPI(
    title="Patient Intake & Triage Copilot",
    version="1.0.0"
)

logger.info("Application Started")
# Register API routes
app.include_router(router)

# Templates
templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="chat.html"
    )


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "healthcare-agent"
    }