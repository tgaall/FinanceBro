from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.backend.database.db import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.engine = engine
    try:
        yield
    finally:
        await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
