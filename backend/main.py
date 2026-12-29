import os
import json


from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from starlette.concurrency import run_in_threadpool

from ml.scam_detector import detect_scam
from ml.url_detector import analyze_url
from ml.ocr_detector import extract_text, MAX_FILE_SIZE

ROOT = Path(__file__).resolve().parents[1]

app = FastAPI(
    title="ScamLens AI",
    description="Intelligent digital scam detection API",
    version="1.0.0"
)

allowed_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

production_origins = os.getenv("FRONTEND_URL", "")

allowed_origins.extend(
    origin.strip().rstrip("/")
    for origin in production_origins.split(",")
    if origin.strip()
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


class TextRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)


class URLRequest(BaseModel):
    url: str = Field(min_length=1, max_length=4096)


@app.get("/")
def home():

    return {
        "name": "ScamLens AI",
        "version": "1.0.0",
        "status": "online"
    }


@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "service": "ScamLens AI"
    }


@app.post("/api/scan/text")
def scan_text(request: TextRequest):

    try:
        return detect_scam(request.message)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


@app.post("/api/scan/url")
def scan_url(request: URLRequest):

    try:
        return analyze_url(request.url)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


@app.post("/api/scan/image")
async def scan_image(file: UploadFile = File(...)):

    allowed_types = {
        "image/png",
        "image/jpeg",
        "image/webp"
    }

    try:
        if file.content_type not in allowed_types:
            raise HTTPException(
                status_code=415,
                detail="Only PNG, JPEG and WEBP images are supported."
            )

        image_bytes = await file.read(MAX_FILE_SIZE + 1)

        if len(image_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Maximum image size is 5 MB."
            )

        text = await run_in_threadpool(
            extract_text,
            image_bytes
        )

        result = await run_in_threadpool(
            detect_scam,
            text
        )

        return {
            "filename": file.filename,
            "extracted_text": text,
            "analysis": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail="OCR processing failed or timed out."
        ) from error

    finally:
        await file.close()


@app.get("/api/metrics")
def get_metrics():

    metrics_path = ROOT / "docs" / "metrics.json"

    if not metrics_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Model evaluation metrics not found."
        )

    with open(metrics_path, "r") as file:
        return json.load(file)