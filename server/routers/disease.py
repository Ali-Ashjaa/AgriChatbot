"""
Disease Detection API Router
Handles image upload and plant disease analysis.
"""

from fastapi import APIRouter, UploadFile, File, Form
from server.engine.disease_detector import analyze_image

router = APIRouter(prefix="/api/disease", tags=["disease"])


@router.post("/detect")
async def detect_disease(
    image: UploadFile = File(...),
    crop: str = Form(default=None),
    language: str = Form(default="en"),
):
    """
    Upload a plant image for disease detection.
    
    - **image**: Image file (JPEG, PNG) of the affected plant
    - **crop**: Optional crop name to narrow down diagnosis (e.g., 'wheat', 'tomato')
    - **language**: Response language ('en' or 'hi')
    
    Returns top-3 disease predictions with confidence scores,
    symptoms, treatment, and pesticide recommendations.
    """
    contents = await image.read()

    if len(contents) == 0:
        return {"error": "Empty image file", "predictions": []}

    if len(contents) > 10 * 1024 * 1024:  # 10MB limit
        return {"error": "Image too large. Maximum size is 10MB.", "predictions": []}

    result = analyze_image(contents, crop_hint=crop)

    # Localize the response based on language
    if language == "hi" and result.get("predictions"):
        for pred in result["predictions"]:
            pred["disease_name_display"] = pred.get("disease_name_hi", pred["disease_name"])
            pred["symptoms_display"] = pred.get("symptoms", {}).get("hi", [])
            pred["treatment_display"] = pred.get("treatment", {}).get("hi", "")
            pred["prevention_display"] = pred.get("prevention", {}).get("hi", [])
    else:
        for pred in result.get("predictions", []):
            pred["disease_name_display"] = pred["disease_name"]
            pred["symptoms_display"] = pred.get("symptoms", {}).get("en", [])
            pred["treatment_display"] = pred.get("treatment", {}).get("en", "")
            pred["prevention_display"] = pred.get("prevention", {}).get("en", [])

    return result
