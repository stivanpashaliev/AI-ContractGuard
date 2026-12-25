from fastapi import FastAPI

from app.controllers.health import router as health_router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="REST API for contract analysis, risk identification, comparison, and drafting.",
    debug=settings.debug,
    docs_url="/docs",
    openapi_url="/openapi.json",
)
app.include_router(health_router)
