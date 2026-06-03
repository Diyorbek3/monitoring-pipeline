import time
import logging
import json
import os
import httpx
from datetime import datetime, timezone
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

class JSONFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
        })

handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
logger.addHandler(handler)
logger.propagate = False

app = FastAPI(title="Monitoring Pipeline", version="1.0.0")
START_TIME = time.time()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    logger.info(f"{request.method} {request.url.path} {response.status_code} {round((time.time()-start)*1000,2)}ms")
    return response

@app.get("/")
async def root():
    return {"message": "Monitoring Pipeline ishlamoqda 🚀"}

@app.get("/health")
async def health():
    data = {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "version": "1.0.0",
        "checks": {"api": "ok"}
    }
    logger.info("Health check passed")
    return JSONResponse(content=data)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
