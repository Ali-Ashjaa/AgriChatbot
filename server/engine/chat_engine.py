"""
Intelligent Chat Engine
Processes user queries, extracts intent and entities, and generates
structured, actionable agricultural responses using the knowledge databases.
"""

import re
from server.knowledge.crop_database import get_crop, get_all_crop_names, search_crops_by_season, CROPS
from server.knowledge.disease_database import (
    get_disease, search_diseases_by_crop, search_diseases_by_symptom, DISEASES
)
from server.knowledge.pesticide_database import (
    get_pesticide, search_pesticides_by_disease, search_pesticides_by_crop,
    search_pesticides_by_pest, get_organic_pesticides, PESTICIDES
)


# ── Keyword Maps ──────────────────────────────────────────────

CROP_KEYWORDS = {
    "wheat": ["wheat", "गेहूं", "gehun", "gehu"],
    "rice": ["rice", "चावल", "धान", "chawal", "dhan", "paddy"],
    "maize": ["maize", "corn", "मक्का", "makka"],
    "cotton": ["cotton", "कपास", "kapas"],
    "sugarcane": ["sugarcane", "गन्ना", "ganna"],
    "tomato": ["tomato", "टमाटर", "tamatar"],
    "potato": ["potato", "आलू", "aloo", "aalu"],
    "onion": ["onion", "प्याज", "pyaz", "pyaaz"],
    "mustard": ["mustard", "sarson", "सरसों", "rapeseed"],
    "chickpea": ["chickpea", "gram", "chana", "चना"],
    "soybean": ["soybean", "soya", "सोयाबीन"],
    "groundnut": ["groundnut", "peanut", "मूंगफली", "moongfali"],
    "chilli": ["chilli", "chili", "pepper", "mirch", "मिर्च"],
    "banana": ["banana", "kela", "केला"],
    "turmeric": ["turmeric", "haldi", "हल्दी"],
    "mango": ["mango", "aam", "आम"],
    "cabbage": ["cabbage", "gobhi", "पत्तागोभी", "bandgobhi"],
}

INTENT_KEYWORDS = {
    "disease": ["disease", "blight", "rust", "wilt", "rot", "mildew", "spot", "blast",
                 "infection", "sick", "dying", "रोग", "बीमारी", "झुलसा", "रतुआ", "सड़न"],
    "pest": ["pest", "insect", "bug", "worm", "borer", "fly", "moth", "aphid",
             "thrips", "mite", "कीट", "कीड़े", "मक्खी", "सुंडी", "माहूं"],
    "pesticide": ["pesticide", "fungicide", "insecticide", "spray", "chemical", "medicine",
                  "treatment", "दवा", "दवाई", "कीटनाशक", "फफूंदनाशक", "छिड़काव"],
    "fertilizer": ["fertilizer", "nutrient", "urea", "dap", "npk", "manure", "compost",
                   "उर्वरक", "खाद", "यूरिया"],
    "irrigation": ["water", "irrigation", "irrigate", "सिंचाई", "पानी"],
    "planting": ["plant", "sow", "seed", "nursery", "transplant", "variety",
                 "बुवाई", "बोना", "बीज", "किस्म", "रोपाई"],
    "harvest": ["harvest", "yield", "production", "कटाई", "उपज", "उत्पादन"],
    "soil": ["soil", "land", "ph", "मिट्टी", "भूमि"],
    "weather": ["weather", "rain", "temperature", "climate", "season",
                "मौसम", "बारिश", "तापमान"],
    "market": ["price", "market", "sell", "mandi", "कीमत", "मंडी", "बेचना", "भाव"],
    "organic": ["organic", "bio", "natural", "जैविक", "प्राकृतिक"],
    "symptom": ["yellow", "brown", "wilt", "wilting", "spot", "curl", "dry", "dying",
                "pimple", "powder", "rot", "पीला", "भूरा", "मुरझाना", "धब्बे", "सूखना",
                "मरोड़", "सड़न"],
    "general_info": ["about", "tell", "info", "what is", "how to", "guide", "बताओ",
                     "जानकारी", "कैसे"],
}

SYMPTOM_KEYWORDS = {
    "yellowing": ["yellow", "yellowing", "chlorosis", "पीला", "पीलापन"],
    "wilting": ["wilt", "wilting", "drooping", "मुरझाना", "सूखना"],
    "spots": ["spot", "spots", "lesion", "blotch", "धब्बे", "दाग"],
    "curling": ["curl", "curling", "cupping", "मरोड़", "मुड़ना"],
    "browning": ["brown", "browning", "necrosis", "भूरा", "भूरापन"],
    "powdery": ["powder", "powdery", "white", "dust", "पाउडर", "सफेद", "चूर्ण"],
    "rotting": ["rot", "rotting", "decay", "smelly", "सड़न", "गलना"],
    "stunting": ["stunted", "dwarf", "small", "short", "बौना", "छोटा"],
}


def extract_entities(message: str) -> dict:
    """Extract crops, intents, and symptoms from user message."""
    msg_lower = message.lower().strip()

    entities = {
        "crops": [],
        "intents": [],
        "symptoms": [],
        "raw_message": message,
    }

    # Extract crops — match against raw lowercase message
    for crop_key, keywords in CROP_KEYWORDS.items():
        if any(kw in msg_lower for kw in keywords):
            entities["crops"].append(crop_key)

    # Extract intents
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(kw in msg_lower for kw in keywords):
            entities["intents"].append(intent)

    # Extract symptoms
    for symptom, keywords in SYMPTOM_KEYWORDS.items():
        if any(kw in msg_lower for kw in keywords):
            entities["symptoms"].append(symptom)

    return entities


def generate_response(message: str, language: str = "en") -> dict:
    """
    Main entry point: process a user message and return a structured response.
    Returns dict with: response, suggestions, related_diseases, recommended_pesticides
    """
    entities = extract_entities(message)
    crops = entities["crops"]
    intents = entities["intents"]
    symptoms = entities["symptoms"]

    response_parts = []
    suggestions = []
    related_diseases = []
    recommended_pesticides = []

    lang = language if language in ("en", "hi") else "en"

    # ── Priority 1: Specific crop + disease query ─────────────
    if crops and ("disease" in intents or "symptom" in intents or symptoms):
        crop_name = crops[0]
        crop_data = get_crop(crop_name)
        diseases = search_diseases_by_crop(crop_name)

        if symptoms:
            # Try to match symptoms to specific diseases
            symptom_diseases = search_diseases_by_symptom(
                [kw for s in symptoms for kw in SYMPTOM_KEYWORDS.get(s, [])],
                lang
            )
            # Filter to diseases of this crop
            matching = [d for d in symptom_diseases if crop_name in [c.lower() for c in d["affected_crops"]]]
            if matching:
                diseases = matching

        if diseases:
            d = diseases[0]
            crop_display = crop_data["name"][lang] if crop_data else crop_name.title()

            if lang == "hi":
                response_parts.append(f"🦠 **{crop_display}** में पाया गया रोग: **{d['name']['hi']}**")
                response_parts.append(f"\n**कारण:** {d['causal_organism']}")
                response_parts.append(f"\n**लक्षण:**")
                for s in d["symptoms"]["hi"][:4]:
                    response_parts.append(f"  • {s}")
                response_parts.append(f"\n**अनुकूल परिस्थितियां:** {d['favorable_conditions']['hi']}")
            else:
                response_parts.append(f"🦠 **Disease found for {crop_display}:** **{d['name']['en']}**")
                response_parts.append(f"\n**Caused by:** {d['causal_organism']}")
                response_parts.append(f"\n**Symptoms:**")
                for s in d["symptoms"]["en"][:4]:
                    response_parts.append(f"  • {s}")
                response_parts.append(f"\n**Favorable conditions:** {d['favorable_conditions']['en']}")

            # Add treatment
            if d.get("treatment"):
                chem = d["treatment"].get("chemical", [])
                if chem:
                    if lang == "hi":
                        response_parts.append(f"\n**💊 रासायनिक उपचार:**")
                    else:
                        response_parts.append(f"\n**💊 Chemical Treatment:**")
                    for t in chem[:3]:
                        pest_data = get_pesticide(t["pesticide"])
                        name = pest_data["name"][lang] if pest_data else t["pesticide"]
                        brands = ", ".join(pest_data.get("brand_names", [])[:2]) if pest_data else ""
                        if lang == "hi":
                            response_parts.append(f"  • **{name}** ({brands}) — {t['dosage']}, {t['timing']}")
                        else:
                            response_parts.append(f"  • **{name}** ({brands}) — {t['dosage']}, {t['timing']}")
                        if pest_data:
                            recommended_pesticides.append({
                                "id": t["pesticide"],
                                "name": pest_data["name"][lang],
                                "dosage": t["dosage"],
                                "brands": pest_data.get("brand_names", [])[:3]
                            })

                organic = d["treatment"].get("organic", {})
                if organic:
                    if lang == "hi":
                        response_parts.append(f"\n**🌿 जैविक उपचार:** {organic.get('hi', organic.get('en', ''))}")
                    else:
                        response_parts.append(f"\n**🌿 Organic Treatment:** {organic.get('en', '')}")

            # Add prevention
            if d.get("prevention"):
                if lang == "hi":
                    response_parts.append(f"\n**🛡️ रोकथाम:**")
                    for p in d["prevention"]["hi"][:4]:
                        response_parts.append(f"  • {p}")
                else:
                    response_parts.append(f"\n**🛡️ Prevention:**")
                    for p in d["prevention"]["en"][:4]:
                        response_parts.append(f"  • {p}")

            related_diseases = [{"id": dd.get("id", ""), "name": dd["name"][lang]} for dd in diseases[:5]]

            if len(diseases) > 1:
                other_names = [dd["name"][lang] for dd in diseases[1:4]]
                if lang == "hi":
                    suggestions.append(f"अन्य संभावित रोग: {', '.join(other_names)}")
                else:
                    suggestions.append(f"Other possible diseases: {', '.join(other_names)}")
            if lang == "hi":
                suggestions.append("रोग की पहचान के लिए फोटो अपलोड करें")
            else:
                suggestions.append("Upload a photo for more accurate diagnosis")

    # ── Priority 2: Pesticide/chemical query ──────────────────
    elif "pesticide" in intents or "pest" in intents:
        if crops:
            crop_name = crops[0]
            crop_data = get_crop(crop_name)
            crop_display = crop_data["name"][lang] if crop_data else crop_name.title()
            pesticides = search_pesticides_by_crop(crop_name)

            if lang == "hi":
                response_parts.append(f"💊 **{crop_display}** के लिए अनुशंसित कीटनाशक/फफूंदनाशक:")
            else:
                response_parts.append(f"💊 **Recommended pesticides/fungicides for {crop_display}:**")

            for p in pesticides[:6]:
                name = p["name"][lang]
                brands = ", ".join(p.get("brand_names", [])[:2])
                category = p["category"]
                price = p.get("price_range", "")
                if lang == "hi":
                    response_parts.append(f"\n  • **{name}** ({brands})")
                    response_parts.append(f"    श्रेणी: {category} | कीमत: {price}")
                else:
                    response_parts.append(f"\n  • **{name}** ({brands})")
                    response_parts.append(f"    Category: {category} | Price: {price}")
                recommended_pesticides.append({
                    "id": p["id"],
                    "name": name,
                    "brands": p.get("brand_names", [])[:3],
                    "category": category
                })

            # Always suggest organic options
            organic = get_organic_pesticides()
            if organic:
                if lang == "hi":
                    response_parts.append(f"\n\n🌿 **जैविक विकल्प:**")
                    for o in organic[:3]:
                        response_parts.append(f"  • {o['name']['hi']} — {o.get('price_range', '')}")
                else:
                    response_parts.append(f"\n\n🌿 **Organic alternatives:**")
                    for o in organic[:3]:
                        response_parts.append(f"  • {o['name']['en']} — {o.get('price_range', '')}")
        else:
            if "organic" in intents:
                organic = get_organic_pesticides()
                if lang == "hi":
                    response_parts.append("🌿 **उपलब्ध जैविक कीटनाशक/फफूंदनाशक:**")
                else:
                    response_parts.append("🌿 **Available organic/bio pesticides:**")
                for o in organic:
                    name = o["name"][lang]
                    brands = ", ".join(o.get("brand_names", [])[:2])
                    if lang == "hi":
                        response_parts.append(f"\n  • **{name}** ({brands})")
                        response_parts.append(f"    लक्ष्य: {', '.join(o.get('target_diseases', o.get('target_pests', []))[:4])}")
                        response_parts.append(f"    कीमत: {o.get('price_range', 'N/A')}")
                    else:
                        response_parts.append(f"\n  • **{name}** ({brands})")
                        response_parts.append(f"    Targets: {', '.join(o.get('target_diseases', o.get('target_pests', []))[:4])}")
                        response_parts.append(f"    Price: {o.get('price_range', 'N/A')}")
            else:
                if lang == "hi":
                    response_parts.append("कृपया बताएं कि किस फसल या कीट/रोग के लिए कीटनाशक चाहिए। उदाहरण: 'टमाटर के लिए कीटनाशक' या 'सफेद मक्खी का इलाज'")
                else:
                    response_parts.append("Please specify which crop or pest/disease you need pesticide for. Example: 'pesticide for tomato' or 'treatment for whitefly'")

    # ── Priority 3: Crop-specific advice ──────────────────────
    elif crops:
        crop_name = crops[0]
        crop_data = get_crop(crop_name)

        if crop_data:
            if "fertilizer" in intents:
                _add_crop_section(response_parts, crop_data, "fertilizer", lang)
            elif "irrigation" in intents:
                _add_crop_section(response_parts, crop_data, "irrigation", lang)
            elif "planting" in intents:
                _add_crop_section(response_parts, crop_data, "planting", lang)
            elif "harvest" in intents:
                _add_crop_section(response_parts, crop_data, "harvest", lang)
            elif "soil" in intents:
                _add_crop_section(response_parts, crop_data, "soil", lang)
            else:
                # General crop info
                _add_crop_overview(response_parts, crop_data, lang)

            # Add tips
            if crop_data.get("tips"):
                if lang == "hi":
                    response_parts.append(f"\n\n💡 **मुख्य सुझाव:**")
                    for tip in crop_data["tips"]["hi"][:3]:
                        response_parts.append(f"  • {tip}")
                else:
                    response_parts.append(f"\n\n💡 **Key Tips:**")
                    for tip in crop_data["tips"]["en"][:3]:
                        response_parts.append(f"  • {tip}")

            suggestions = [
                f"Ask about {crop_data['name']['en']} diseases" if lang == "en" else f"{crop_data['name']['hi']} के रोगों के बारे में पूछें",
                f"Ask about {crop_data['name']['en']} pesticides" if lang == "en" else f"{crop_data['name']['hi']} के कीटनाशकों के बारे में पूछें",
                f"Ask about {crop_data['name']['en']} fertilizer" if lang == "en" else f"{crop_data['name']['hi']} के उर्वरक के बारे में पूछें",
            ]

    # ── Priority 4: Symptom-only query ────────────────────────
    elif symptoms and not crops:
        symptom_diseases = search_diseases_by_symptom(
            [kw for s in symptoms for kw in SYMPTOM_KEYWORDS.get(s, [])],
            lang
        )
        if symptom_diseases:
            if lang == "hi":
                response_parts.append(f"🔍 आपके लक्षणों ({', '.join(symptoms)}) के आधार पर संभावित रोग:")
            else:
                response_parts.append(f"🔍 Based on symptoms ({', '.join(symptoms)}), possible diseases:")
            for d in symptom_diseases[:5]:
                response_parts.append(f"\n  • **{d['name'][lang]}** — affects: {', '.join(d['affected_crops'][:3])}")
            if lang == "hi":
                suggestions.append("किस फसल में यह समस्या है बताएं तो बेहतर सलाह दे सकता हूं")
                suggestions.append("सटीक निदान के लिए फोटो अपलोड करें")
            else:
                suggestions.append("Tell me which crop is affected for better advice")
                suggestions.append("Upload a photo for accurate diagnosis")
        else:
            if lang == "hi":
                response_parts.append("मुझे आपकी समस्या की पहचान करने में मदद चाहिए। कृपया बताएं:\n• किस फसल में समस्या है?\n• क्या लक्षण दिख रहे हैं?\n• या प्रभावित पत्ती/पौधे की फोटो अपलोड करें")
            else:
                response_parts.append("I need more details to identify the issue. Please tell me:\n• Which crop is affected?\n• What symptoms do you see?\n• Or upload a photo of the affected plant")

    # ── Priority 5: General agricultural topics ───────────────
    elif "soil" in intents:
        if lang == "hi":
            response_parts.append("🌱 **मिट्टी स्वास्थ्य प्रबंधन:**\n\n"
                "1. **मिट्टी परीक्षण:** हर 2-3 साल में मिट्टी की जांच कराएं — pH, NPK, सूक्ष्म पोषक तत्व\n"
                "2. **जैविक पदार्थ:** गोबर खाद, कंपोस्ट, हरी खाद नियमित रूप से डालें\n"
                "3. **फसल चक्र:** दलहन-अनाज चक्र अपनाएं — नाइट्रोजन स्थिरीकरण\n"
                "4. **जुताई:** अत्यधिक जुताई से बचें — मिट्टी संरचना बिगड़ती है\n"
                "5. **मल्चिंग:** मिट्टी ढकी रखें — नमी बचती है, तापमान स्थिर रहता है\n"
                "6. **जल निकासी:** जलभराव से बचें — जड़ सड़न का कारण\n\n"
                "💡 स्वस्थ मिट्टी = स्वस्थ फसल = अधिक उत्पादन!")
        else:
            response_parts.append("🌱 **Soil Health Management:**\n\n"
                "1. **Soil Testing:** Test soil every 2-3 years — pH, NPK, micronutrients\n"
                "2. **Organic Matter:** Add FYM, compost, green manure regularly\n"
                "3. **Crop Rotation:** Follow legume-cereal rotation — nitrogen fixation\n"
                "4. **Tillage:** Avoid excessive tillage — damages soil structure\n"
                "5. **Mulching:** Keep soil covered — conserves moisture, stabilizes temperature\n"
                "6. **Drainage:** Prevent waterlogging — causes root rot\n\n"
                "💡 Healthy soil = Healthy crops = Higher production!")

    elif "organic" in intents:
        organic = get_organic_pesticides()
        if lang == "hi":
            response_parts.append("🌿 **जैविक खेती के प्रमुख साधन:**\n")
        else:
            response_parts.append("🌿 **Key Organic Farming Inputs:**\n")
        for o in organic:
            name = o["name"][lang]
            targets = ", ".join(o.get("target_diseases", o.get("target_pests", []))[:3])
            if lang == "hi":
                response_parts.append(f"  • **{name}** — लक्ष्य: {targets}")
            else:
                response_parts.append(f"  • **{name}** — targets: {targets}")

    elif "weather" in intents:
        if lang == "hi":
            response_parts.append("🌤️ मौसम की जानकारी के लिए वेदर सेक्शन देखें। मैं आपको मौसम-आधारित खेती सलाह दे सकता हूं — बताएं कौन सी फसल है?")
        else:
            response_parts.append("🌤️ Check the Weather section for current conditions. I can give you weather-based farming advice — tell me which crop you're growing?")

    elif "market" in intents:
        if lang == "hi":
            response_parts.append("💰 मंडी भावों के लिए मार्केट सेक्शन देखें। किस फसल की कीमत जानना चाहते हैं?")
        else:
            response_parts.append("💰 Check the Market section for current prices. Which crop's price do you want to know?")

    # ── Greeting detection ────────────────────────────────────
    elif _is_greeting(message):
        if lang == "hi":
            response_parts.append("🙏 नमस्ते! मैं आपका कृषि AI सहायक हूं। मैं आपकी इन विषयों पर मदद कर सकता हूं:\n\n"
                "🌾 **फसलों की जानकारी** — बुवाई, सिंचाई, उर्वरक\n"
                "🦠 **रोग पहचान** — लक्षण बताएं या फोटो भेजें\n"
                "💊 **कीटनाशक सलाह** — दवा, खुराक, सुरक्षा\n"
                "🌿 **जैविक खेती** — जैव एजेंट, प्राकृतिक उपचार\n\n"
                f"मुझसे किसी भी फसल के बारे में पूछें: {', '.join(get_all_crop_names('hi')[:6])}...")
        else:
            response_parts.append("🙏 Hello! I'm your Agricultural AI Assistant. I can help you with:\n\n"
                "🌾 **Crop Information** — planting, irrigation, fertilizer\n"
                "🦠 **Disease Identification** — describe symptoms or upload photo\n"
                "💊 **Pesticide Advice** — recommendations, dosage, safety\n"
                "🌿 **Organic Farming** — bio-agents, natural remedies\n\n"
                f"Ask me about any crop: {', '.join(get_all_crop_names('en')[:6])}...")

    # ── Fallback ──────────────────────────────────────────────
    else:
        if lang == "hi":
            response_parts.append("मैं आपकी मदद करने के लिए तैयार हूं! कृपया मुझसे पूछें:\n\n"
                "• किसी फसल के बारे में (उदा: 'गेहूं की बुवाई कैसे करें')\n"
                "• रोग/कीट की समस्या (उदा: 'टमाटर पर पीले धब्बे')\n"
                "• कीटनाशक की जानकारी (उदा: 'धान के लिए फफूंदनाशक')\n"
                "• जैविक खेती के तरीके\n\n"
                "या प्रभावित पौधे की फोटो अपलोड करें!")
        else:
            response_parts.append("I'm here to help! You can ask me about:\n\n"
                "• Any crop (e.g., 'how to grow wheat')\n"
                "• Disease/pest problems (e.g., 'yellow spots on tomato')\n"
                "• Pesticide information (e.g., 'fungicide for rice')\n"
                "• Organic farming methods\n\n"
                "Or upload a photo of the affected plant for diagnosis!")

    return {
        "response": "\n".join(response_parts),
        "suggestions": suggestions[:4],
        "related_diseases": related_diseases[:5],
        "recommended_pesticides": recommended_pesticides[:5],
        "detected_entities": {
            "crops": crops,
            "intents": intents,
            "symptoms": symptoms,
        }
    }


def _is_greeting(message: str) -> bool:
    """Check if the message is a greeting."""
    greetings = ["hello", "hi", "hey", "good morning", "good evening", "namaste",
                 "नमस्ते", "नमस्कार", "हेलो", "हाय"]
    msg_lower = message.lower().strip()
    return any(g in msg_lower for g in greetings)


def _add_crop_overview(parts: list, crop: dict, lang: str):
    """Add general crop overview to response."""
    name = crop["name"][lang]
    if lang == "hi":
        parts.append(f"🌾 **{name}** ({crop['scientific_name']})")
        parts.append(f"\n**मौसम:** {crop['season']['hi']}")
        parts.append(f"**बुवाई:** {crop['sowing_time']['hi']}")
        parts.append(f"**कटाई:** {crop['harvest_time']['hi']}")
        parts.append(f"**अवधि:** {crop['duration_days']} दिन")
        parts.append(f"\n**मिट्टी:** {crop['soil']['type']['hi']} (pH: {crop['soil']['ph_range']})")
        parts.append(f"**बीज दर:** {crop['seed']['rate']['hi']}")
        if crop['seed'].get('varieties'):
            parts.append(f"**अनुशंसित किस्में:** {', '.join(crop['seed']['varieties']['hi'][:4])}")
    else:
        parts.append(f"🌾 **{name}** ({crop['scientific_name']})")
        parts.append(f"\n**Season:** {crop['season']['en']}")
        parts.append(f"**Sowing:** {crop['sowing_time']['en']}")
        parts.append(f"**Harvest:** {crop['harvest_time']['en']}")
        parts.append(f"**Duration:** {crop['duration_days']} days")
        parts.append(f"\n**Soil:** {crop['soil']['type']['en']} (pH: {crop['soil']['ph_range']})")
        parts.append(f"**Seed rate:** {crop['seed']['rate']['en']}")
        if crop['seed'].get('varieties'):
            parts.append(f"**Recommended varieties:** {', '.join(crop['seed']['varieties']['en'][:4])}")


def _add_crop_section(parts: list, crop: dict, section: str, lang: str):
    """Add specific crop section to response."""
    name = crop["name"][lang]

    if section == "fertilizer":
        fert = crop.get("fertilizer", {})
        if lang == "hi":
            parts.append(f"🧪 **{name} — उर्वरक अनुशंसा:**\n")
            parts.append(f"**आधार खुराक:** {fert.get('basal', {}).get('hi', 'N/A')}")
            if fert.get('top_dressing'):
                parts.append(f"\n**टॉप ड्रेसिंग:**")
                for td in fert['top_dressing']:
                    parts.append(f"  • {td.get('hi', td.get('en', ''))}")
            if fert.get('micronutrients'):
                parts.append(f"\n**सूक्ष्म पोषक तत्व:** {fert['micronutrients'].get('hi', '')}")
        else:
            parts.append(f"🧪 **{name} — Fertilizer Recommendation:**\n")
            parts.append(f"**Basal dose:** {fert.get('basal', {}).get('en', 'N/A')}")
            if fert.get('top_dressing'):
                parts.append(f"\n**Top dressing:**")
                for td in fert['top_dressing']:
                    parts.append(f"  • {td.get('en', '')}")
            if fert.get('micronutrients'):
                parts.append(f"\n**Micronutrients:** {fert['micronutrients'].get('en', '')}")

    elif section == "irrigation":
        irr = crop.get("irrigation", {})
        if lang == "hi":
            parts.append(f"💧 **{name} — सिंचाई कार्यक्रम:**\n")
            parts.append(f"**कुल पानी:** {irr.get('total_water', {}).get('hi', 'N/A')}")
            parts.append(f"**विधि:** {irr.get('method', {}).get('hi', 'N/A')}")
            if irr.get('schedule'):
                parts.append(f"\n**सिंचाई अवस्थाएं:**")
                for s in irr['schedule']:
                    critical = " ⚠️ महत्वपूर्ण" if s.get("critical") else ""
                    parts.append(f"  • {s['stage']['hi']} ({s['days']} दिन){critical}")
        else:
            parts.append(f"💧 **{name} — Irrigation Schedule:**\n")
            parts.append(f"**Total water:** {irr.get('total_water', {}).get('en', 'N/A')}")
            parts.append(f"**Method:** {irr.get('method', {}).get('en', 'N/A')}")
            if irr.get('schedule'):
                parts.append(f"\n**Irrigation stages:**")
                for s in irr['schedule']:
                    critical = " ⚠️ CRITICAL" if s.get("critical") else ""
                    parts.append(f"  • {s['stage']['en']} ({s['days']} DAS){critical}")

    elif section == "planting":
        if lang == "hi":
            parts.append(f"🌱 **{name} — बुवाई/रोपाई मार्गदर्शिका:**\n")
            parts.append(f"**मौसम:** {crop['season']['hi']}")
            parts.append(f"**बुवाई समय:** {crop['sowing_time']['hi']}")
            parts.append(f"**बीज दर:** {crop['seed']['rate']['hi']}")
            parts.append(f"**अंतराल:** {crop['seed']['spacing']['hi']}")
            parts.append(f"**बीज उपचार:** {crop['seed']['treatment']['hi']}")
            parts.append(f"**मिट्टी तैयारी:** {crop['soil']['preparation']['hi']}")
            if crop['seed'].get('varieties'):
                parts.append(f"\n**अनुशंसित किस्में:** {', '.join(crop['seed']['varieties']['hi'][:5])}")
        else:
            parts.append(f"🌱 **{name} — Planting Guide:**\n")
            parts.append(f"**Season:** {crop['season']['en']}")
            parts.append(f"**Sowing time:** {crop['sowing_time']['en']}")
            parts.append(f"**Seed rate:** {crop['seed']['rate']['en']}")
            parts.append(f"**Spacing:** {crop['seed']['spacing']['en']}")
            parts.append(f"**Seed treatment:** {crop['seed']['treatment']['en']}")
            parts.append(f"**Soil preparation:** {crop['soil']['preparation']['en']}")
            if crop['seed'].get('varieties'):
                parts.append(f"\n**Recommended varieties:** {', '.join(crop['seed']['varieties']['en'][:5])}")

    elif section == "harvest":
        if lang == "hi":
            parts.append(f"🌾 **{name} — कटाई:**\n")
            parts.append(f"**कटाई समय:** {crop['harvest_time']['hi']}")
            parts.append(f"**अवधि:** {crop['duration_days']} दिन")
        else:
            parts.append(f"🌾 **{name} — Harvest:**\n")
            parts.append(f"**Harvest time:** {crop['harvest_time']['en']}")
            parts.append(f"**Duration:** {crop['duration_days']} days")

    elif section == "soil":
        if lang == "hi":
            parts.append(f"🌍 **{name} — मिट्टी की आवश्यकता:**\n")
            parts.append(f"**मिट्टी प्रकार:** {crop['soil']['type']['hi']}")
            parts.append(f"**pH सीमा:** {crop['soil']['ph_range']}")
            parts.append(f"**तैयारी:** {crop['soil']['preparation']['hi']}")
        else:
            parts.append(f"🌍 **{name} — Soil Requirements:**\n")
            parts.append(f"**Soil type:** {crop['soil']['type']['en']}")
            parts.append(f"**pH range:** {crop['soil']['ph_range']}")
            parts.append(f"**Preparation:** {crop['soil']['preparation']['en']}")
