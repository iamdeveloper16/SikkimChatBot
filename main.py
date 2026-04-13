import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from routes.chat import router as chat_router

# Configure base logging format and level
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI application
app = FastAPI(
    title="Sikkim Tourism Chatbot API",
    description="A modular, production-ready backend API for answering queries regarding Sikkim tourism.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS Middleware to allow cross-origin requests from any frontend/mobile app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In a strict prod environment, replace "*" with specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include application routers
app.include_router(chat_router)

# Healthcheck route
@app.get("/health", tags=["System"])
async def health_check():
    """Returns the API health status."""
    return {"status": "ok", "message": "Sikkim Tourism Chatbot API is running efficiently."}

# Global exception handler for unhandled scenarios
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.critical(f"Unhandled exception at {request.url}: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected error occurred. Our engineers have been notified."},
    )

if __name__ == "__main__":
    import uvicorn
    # Entry point for running the application locally via `python main.py`
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
