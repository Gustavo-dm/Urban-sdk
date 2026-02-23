from fastapi import FastAPI
from app.api.routers import aggregates, patterns

app = FastAPI()

app.include_router(aggregates.router)
app.include_router(patterns.router)