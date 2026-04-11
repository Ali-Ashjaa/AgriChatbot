"""
Market Prices API Router
Provides crop market price data (mandi bhav).
Currently serves mock data — ready for real API integration (AgMarknet, etc.)
"""

from fastapi import APIRouter, Query
import random

router = APIRouter(prefix="/api/market", tags=["market"])

# Mock market data — structured like real mandi data
MARKET_DATA = [
    {
        "crop": "Wheat",
        "crop_hi": "गेहूं",
        "variety": "HD-2967",
        "market": "Delhi Mandi",
        "market_hi": "दिल्ली मंडी",
        "state": "Delhi",
        "min_price": 2050,
        "max_price": 2275,
        "modal_price": 2150,
        "unit": "quintal",
        "msp": 2275,
        "change_pct": 2.5,
        "trend": "up"
    },
    {
        "crop": "Rice (Basmati)",
        "crop_hi": "चावल (बासमती)",
        "variety": "Pusa-1121",
        "market": "Karnal Mandi",
        "market_hi": "करनाल मंडी",
        "state": "Haryana",
        "min_price": 3000,
        "max_price": 3500,
        "modal_price": 3200,
        "unit": "quintal",
        "msp": 2203,
        "change_pct": -1.2,
        "trend": "down"
    },
    {
        "crop": "Sugarcane",
        "crop_hi": "गन्ना",
        "variety": "Co-0238",
        "market": "Muzaffarnagar Mandi",
        "market_hi": "मुजफ्फरनगर मंडी",
        "state": "Uttar Pradesh",
        "min_price": 340,
        "max_price": 360,
        "modal_price": 350,
        "unit": "quintal",
        "msp": 315,
        "change_pct": 1.8,
        "trend": "up"
    },
    {
        "crop": "Cotton",
        "crop_hi": "कपास",
        "variety": "Medium Staple",
        "market": "Rajkot Mandi",
        "market_hi": "राजकोट मंडी",
        "state": "Gujarat",
        "min_price": 5500,
        "max_price": 6100,
        "modal_price": 5800,
        "unit": "quintal",
        "msp": 6620,
        "change_pct": 3.2,
        "trend": "up"
    },
    {
        "crop": "Mustard",
        "crop_hi": "सरसों",
        "variety": "Pusa Bold",
        "market": "Alwar Mandi",
        "market_hi": "अलवर मंडी",
        "state": "Rajasthan",
        "min_price": 4800,
        "max_price": 5200,
        "modal_price": 5000,
        "unit": "quintal",
        "msp": 5650,
        "change_pct": -0.5,
        "trend": "stable"
    },
    {
        "crop": "Chickpea (Gram)",
        "crop_hi": "चना",
        "variety": "Desi",
        "market": "Indore Mandi",
        "market_hi": "इंदौर मंडी",
        "state": "Madhya Pradesh",
        "min_price": 4500,
        "max_price": 5000,
        "modal_price": 4750,
        "unit": "quintal",
        "msp": 5440,
        "change_pct": 1.5,
        "trend": "up"
    },
    {
        "crop": "Soybean",
        "crop_hi": "सोयाबीन",
        "variety": "Yellow",
        "market": "Indore Mandi",
        "market_hi": "इंदौर मंडी",
        "state": "Madhya Pradesh",
        "min_price": 4200,
        "max_price": 4600,
        "modal_price": 4400,
        "unit": "quintal",
        "msp": 4892,
        "change_pct": -2.1,
        "trend": "down"
    },
    {
        "crop": "Onion",
        "crop_hi": "प्याज",
        "variety": "Red",
        "market": "Lasalgaon Mandi",
        "market_hi": "लासलगांव मंडी",
        "state": "Maharashtra",
        "min_price": 800,
        "max_price": 1500,
        "modal_price": 1100,
        "unit": "quintal",
        "msp": None,
        "change_pct": 8.5,
        "trend": "up"
    },
    {
        "crop": "Potato",
        "crop_hi": "आलू",
        "variety": "Jyoti",
        "market": "Agra Mandi",
        "market_hi": "आगरा मंडी",
        "state": "Uttar Pradesh",
        "min_price": 600,
        "max_price": 900,
        "modal_price": 750,
        "unit": "quintal",
        "msp": None,
        "change_pct": -5.2,
        "trend": "down"
    },
    {
        "crop": "Tomato",
        "crop_hi": "टमाटर",
        "variety": "Hybrid",
        "market": "Kolar Mandi",
        "market_hi": "कोलार मंडी",
        "state": "Karnataka",
        "min_price": 1200,
        "max_price": 2000,
        "modal_price": 1600,
        "unit": "quintal",
        "msp": None,
        "change_pct": 12.3,
        "trend": "up"
    },
    {
        "crop": "Maize",
        "crop_hi": "मक्का",
        "variety": "Yellow",
        "market": "Davangere Mandi",
        "market_hi": "दावणगेरे मंडी",
        "state": "Karnataka",
        "min_price": 1800,
        "max_price": 2100,
        "modal_price": 1950,
        "unit": "quintal",
        "msp": 2090,
        "change_pct": 0.8,
        "trend": "stable"
    },
    {
        "crop": "Groundnut",
        "crop_hi": "मूंगफली",
        "variety": "Bold",
        "market": "Junagadh Mandi",
        "market_hi": "जूनागढ़ मंडी",
        "state": "Gujarat",
        "min_price": 5500,
        "max_price": 6200,
        "modal_price": 5850,
        "unit": "quintal",
        "msp": 6377,
        "change_pct": 2.0,
        "trend": "up"
    }
]


@router.get("/prices")
async def get_market_prices(
    crop: str = Query(default=None, description="Filter by crop name"),
    state: str = Query(default=None, description="Filter by state"),
    language: str = Query(default="en", description="Response language (en/hi)")
):
    """
    Get current market prices for crops.
    
    Supports filtering by crop name and/or state.
    Currently uses mock data. To integrate real API:
    1. Use AgMarknet (https://agmarknet.gov.in) API
    2. Or eNAM (National Agriculture Market) data
    """
    results = MARKET_DATA.copy()

    if crop:
        crop_lower = crop.lower()
        results = [
            r for r in results
            if crop_lower in r["crop"].lower()
            or crop_lower in r.get("crop_hi", "").lower()
        ]

    if state:
        state_lower = state.lower()
        results = [r for r in results if state_lower in r["state"].lower()]

    # Format response based on language
    formatted = []
    for r in results:
        formatted.append({
            "crop": r["crop_hi"] if language == "hi" else r["crop"],
            "variety": r["variety"],
            "market": r["market_hi"] if language == "hi" else r["market"],
            "state": r["state"],
            "min_price": r["min_price"],
            "max_price": r["max_price"],
            "modal_price": r["modal_price"],
            "unit": "क्विंटल" if language == "hi" else r["unit"],
            "msp": r["msp"],
            "change_pct": r["change_pct"],
            "trend": r["trend"],
            "currency": "₹"
        })

    return {
        "prices": formatted,
        "count": len(formatted),
        "disclaimer": "कीमतें सांकेतिक हैं। सटीक दरों के लिए स्थानीय मंडी से संपर्क करें।" if language == "hi"
                      else "Prices are indicative. Contact your local mandi for exact rates.",
        "data_source": "mock (integrate AgMarknet/eNAM for live data)"
    }
