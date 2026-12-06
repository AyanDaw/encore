from fastapi import FastAPI

from encore.api.health import router

app = FastAPI(title="Encore")

app.include_router(router, prefix="/api")