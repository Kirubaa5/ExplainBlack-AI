import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging import setup_logging, correlation_id
from app.core.exceptions import register_exception_handlers
from app.api.v1.router import api_router
from app.database.session import engine

setup_logging(debug=settings.app_debug)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: verify database connection or initialize resources
    yield
    # Shutdown: dispose engine
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="ExplainBack AI: Adaptive AI Framework for Conceptual Understanding Assessment",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def correlation_id_middleware(request: Request, call_next):
    req_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    token = correlation_id.set(req_id)
    try:
        response = await call_next(request)
        response.headers["X-Request-ID"] = req_id
        return response
    finally:
        correlation_id.reset(token)


register_exception_handlers(app)
app.include_router(api_router)
