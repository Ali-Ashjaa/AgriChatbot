"""
Image-based Disease Detection Engine
Uses color analysis, pattern detection, and heuristics to identify plant diseases.
This is a rule-based v1 — can be upgraded to ML model (TFLite/ONNX) later.
"""

import io
import numpy as np
from PIL import Image

from server.knowledge.disease_database import DISEASES, search_diseases_by_crop


def analyze_image(image_bytes: bytes, crop_hint: str = None) -> dict:
    """
    Analyze a plant image and return disease predictions.
    
    Args:
        image_bytes: Raw image bytes
        crop_hint: Optional crop name to narrow down diseases
    
    Returns:
        dict with predictions list, each containing:
        - disease_id, disease_name, confidence, symptoms, treatment, pesticides
    """
    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception as e:
        return {
            "error": f"Could not process image: {str(e)}",
            "predictions": []
        }

    # Resize for consistent analysis
    img_resized = img.resize((256, 256))
    pixels = np.array(img_resized, dtype=np.float32) / 255.0

    # ── Color Channel Analysis ────────────────────────────────
    r_mean = float(np.mean(pixels[:, :, 0]))
    g_mean = float(np.mean(pixels[:, :, 1]))
    b_mean = float(np.mean(pixels[:, :, 2]))

    r_std = float(np.std(pixels[:, :, 0]))
    g_std = float(np.std(pixels[:, :, 1]))
    b_std = float(np.std(pixels[:, :, 2]))

    # Derived features
    brightness = (r_mean + g_mean + b_mean) / 3
    greenness = g_mean - (r_mean + b_mean) / 2
    yellowness = (r_mean + g_mean) / 2 - b_mean
    brownness = r_mean - g_mean if r_mean > g_mean else 0
    color_variance = (r_std + g_std + b_std) / 3

    # ── Spot/Pattern Detection ────────────────────────────────
    # Simple edge/contrast detection for spots
    gray = np.mean(pixels, axis=2)
    # Count high-contrast regions (potential spots/lesions)
    local_mean = _local_average(gray, 8)
    contrast = np.abs(gray - local_mean)
    high_contrast_ratio = float(np.mean(contrast > 0.15))

    # ── Disease Scoring ───────────────────────────────────────
    scores = {}

    # Get candidate diseases
    if crop_hint:
        candidates = search_diseases_by_crop(crop_hint)
    else:
        candidates = [{"id": did, **d} for did, d in DISEASES.items()]

    for disease in candidates:
        did = disease.get("id", "")
        indicators = disease.get("image_indicators", {})
        if not indicators:
            continue

        score = 0.0
        primary_color = indicators.get("primary_color", "").lower()
        pattern = indicators.get("pattern", "").lower()

        # Color-based scoring
        if "yellow" in primary_color:
            score += yellowness * 2.0
            score += max(0, r_mean - 0.4) * 1.5
        if "brown" in primary_color:
            score += brownness * 2.5
            score += max(0, r_mean - g_mean) * 1.5
        if "orange" in primary_color:
            score += yellowness * 1.5
            score += max(0, r_mean - 0.5) * 1.5
        if "white" in primary_color:
            score += max(0, brightness - 0.6) * 2.0
        if "grey" in primary_color or "gray" in primary_color:
            score += max(0, 1.0 - color_variance * 10) * 1.0
        if "black" in primary_color or "dark" in primary_color:
            score += max(0, 0.4 - brightness) * 2.0
        if "red" in primary_color:
            score += max(0, r_mean - g_mean - 0.1) * 2.0
        if "purple" in primary_color:
            score += max(0, (r_mean + b_mean) / 2 - g_mean) * 1.5
        if "green" in primary_color:
            score += max(0, greenness) * 1.0

        # Pattern-based scoring
        if "spot" in pattern or "lesion" in pattern or "pustule" in pattern:
            score += high_contrast_ratio * 3.0
        if "powdery" in pattern or "coating" in pattern:
            score += max(0, brightness - 0.55) * 2.0
            score += max(0, 1.0 - color_variance * 8) * 1.0
        if "curling" in pattern or "wilt" in pattern:
            # Hard to detect from color alone, give moderate base score
            score += 0.3
        if "stripe" in pattern:
            score += high_contrast_ratio * 2.0

        # Greenness penalty: very green images are probably healthy
        if greenness > 0.1:
            score *= 0.7

        # Normalize / cap
        score = min(score, 5.0) / 5.0
        if score > 0.1:
            scores[did] = score

    # Sort by score and build predictions
    sorted_diseases = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    predictions = []
    for did, score in sorted_diseases[:3]:
        disease = DISEASES.get(did, {})
        if not disease:
            continue

        # Build pesticide recommendations from treatment
        pesticide_recs = []
        treatment = disease.get("treatment", {})
        for chem in treatment.get("chemical", [])[:2]:
            from server.knowledge.pesticide_database import get_pesticide
            pest_data = get_pesticide(chem["pesticide"])
            if pest_data:
                pesticide_recs.append({
                    "id": chem["pesticide"],
                    "name": pest_data["name"]["en"],
                    "name_hi": pest_data["name"]["hi"],
                    "brands": pest_data.get("brand_names", [])[:3],
                    "dosage": chem.get("dosage", ""),
                    "timing": chem.get("timing", ""),
                    "price_range": pest_data.get("price_range", ""),
                    "safety": pest_data.get("toxicity_class", ""),
                })

        confidence = round(max(0.45, min(0.95, score * 0.85 + 0.35)) * 100, 1)

        predictions.append({
            "disease_id": did,
            "disease_name": disease["name"]["en"],
            "disease_name_hi": disease["name"]["hi"],
            "confidence": confidence,
            "type": disease.get("type", "unknown"),
            "causal_organism": disease.get("causal_organism", ""),
            "symptoms": {
                "en": disease.get("symptoms", {}).get("en", [])[:4],
                "hi": disease.get("symptoms", {}).get("hi", [])[:4],
            },
            "treatment": {
                "en": treatment.get("organic", {}).get("en", ""),
                "hi": treatment.get("organic", {}).get("hi", ""),
            },
            "prevention": {
                "en": disease.get("prevention", {}).get("en", [])[:4],
                "hi": disease.get("prevention", {}).get("hi", [])[:4],
            },
            "pesticides": pesticide_recs,
            "severity": disease.get("severity", "medium"),
        })

    # If no predictions, provide a default message
    if not predictions:
        predictions.append({
            "disease_id": "unknown",
            "disease_name": "Unable to identify specific disease",
            "disease_name_hi": "विशिष्ट रोग की पहचान नहीं हो सकी",
            "confidence": 0,
            "type": "unknown",
            "causal_organism": "",
            "symptoms": {"en": ["Image analysis inconclusive"], "hi": ["छवि विश्लेषण अनिर्णायक"]},
            "treatment": {
                "en": "Please take a clearer, closer photo of the affected leaf/plant part. Ensure good lighting and focus on the diseased area.",
                "hi": "कृपया प्रभावित पत्ती/पौधे के हिस्से की स्पष्ट, करीबी फोटो लें। अच्छी रोशनी सुनिश्चित करें और रोगग्रस्त क्षेत्र पर ध्यान दें।"
            },
            "prevention": {"en": [], "hi": []},
            "pesticides": [],
            "severity": "unknown",
        })

    # Image stats for debugging
    image_stats = {
        "r_mean": round(r_mean, 3),
        "g_mean": round(g_mean, 3),
        "b_mean": round(b_mean, 3),
        "brightness": round(brightness, 3),
        "greenness": round(greenness, 3),
        "yellowness": round(yellowness, 3),
        "brownness": round(brownness, 3),
        "contrast_ratio": round(high_contrast_ratio, 3),
    }

    return {
        "predictions": predictions,
        "image_analysis": image_stats,
        "crop_hint": crop_hint,
    }


def _local_average(image: np.ndarray, block_size: int) -> np.ndarray:
    """Compute local average using block mean (simple pooling)."""
    h, w = image.shape
    result = np.zeros_like(image)
    for i in range(0, h, block_size):
        for j in range(0, w, block_size):
            block = image[i:min(i+block_size, h), j:min(j+block_size, w)]
            result[i:min(i+block_size, h), j:min(j+block_size, w)] = np.mean(block)
    return result
