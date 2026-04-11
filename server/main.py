"""
AgriChatbot Backend — FastAPI Application
Main entry point for the agricultural advisory backend.

Run with: python -m uvicorn server.main:app --reload --port 8000
Or:       cd server && python main.py
"""

import sys
import os

# Add project root to path so imports work when running from server/ dir
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from server.routers import chat, disease, weather, market

# ── App Setup ─────────────────────────────────────────────────

app = FastAPI(
    title="AgriAssist AI — Backend API",
    description=(
        "Intelligent agricultural advisory backend for disease detection, "
        "crop management, pesticide recommendations, and farming guidance. "
        "Supports 15+ crops, 30+ diseases, and 40+ pesticides with bilingual (EN/HI) data."
    ),
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# ── CORS ──────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in dev; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────

app.include_router(chat.router)
app.include_router(disease.router)
app.include_router(weather.router)
app.include_router(market.router)

# ── Health Check ──────────────────────────────────────────────

@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    from server.knowledge.crop_database import CROPS
    from server.knowledge.disease_database import DISEASES
    from server.knowledge.pesticide_database import PESTICIDES

    return {
        "status": "healthy",
        "service": "AgriAssist AI Backend",
        "version": "1.0.0",
        "knowledge_base": {
            "crops": len(CROPS),
            "diseases": len(DISEASES),
            "pesticides": len(PESTICIDES),
        },
        "endpoints": [
            "POST /api/chat",
            "POST /api/disease/detect",
            "GET /api/weather",
            "GET /api/market/prices",
            "GET /api/health",
        ]
    }


@app.get("/api/crops")
async def list_crops(language: str = "en"):
    """List all available crops in the knowledge base."""
    from server.knowledge.crop_database import CROPS
    return {
        "crops": [
            {
                "id": key,
                "name": crop["name"][language],
                "season": crop["season"][language],
                "scientific_name": crop["scientific_name"],
            }
            for key, crop in CROPS.items()
        ]
    }


@app.get("/api/crops/{crop_name}")
async def get_crop_detail(crop_name: str, language: str = "en"):
    """Get detailed information about a specific crop."""
    from server.knowledge.crop_database import get_crop
    from server.knowledge.disease_database import search_diseases_by_crop
    from server.knowledge.pesticide_database import search_pesticides_by_crop

    crop = get_crop(crop_name)
    if not crop:
        return {"error": f"Crop '{crop_name}' not found"}

    diseases = search_diseases_by_crop(crop_name)
    pesticides = search_pesticides_by_crop(crop_name)

    return {
        "crop": crop,
        "diseases": [{"id": d.get("id", ""), "name": d["name"][language]} for d in diseases],
        "pesticides": [{"id": p["id"], "name": p["name"][language], "category": p["category"]} for p in pesticides[:10]],
    }


# ── Direct Runner ─────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "server.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
