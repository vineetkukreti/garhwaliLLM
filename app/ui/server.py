"""Standalone Frontend UI Server.

Can be run independently to serve only the Web UI:
    uvicorn app.ui.server:app --port 3000
"""

from fastapi import FastAPI
from app.ui.views import ui_router

app = FastAPI(title="Garhwali MT Web Interface", docs_url=None, redoc_url=None)
app.include_router(ui_router)
