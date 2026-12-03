import os
import socket
from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="DevOps Playground API")

START_TIME = datetime.now(timezone.utc)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/")
def root():
    return {
        "message": "Pipeline is live!",
        "hostname": socket.gethostname(),
        "commit_sha": os.getenv("GIT_SHA", "local-dev"),
        "uptime_seconds": round((datetime.now(timezone.utc) - START_TIME).total_seconds(), 2)
    }