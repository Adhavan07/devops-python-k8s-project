from fastapi import FastAPI
import os
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

app = FastAPI(title="DevOps FastAPI Service")

@app.get("/health")
def health():
    logging.info("Health check hit")
    return {
        "status": "UP",
        "service": os.getenv("SERVICE_NAME", "fastapi-app"),
        "timestamp": time.time()
    }

@app.get("/items")
def items():
    logging.info("Items endpoint called")
    return {"items": ["docker", "kubernetes", "helm", "devops"]}
