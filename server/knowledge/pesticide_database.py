from __future__ import annotations

"""
Comprehensive Pesticide & Agrochemical Database
Covers 40+ pesticides including fungicides, insecticides, herbicides, and bio-agents.
Each entry includes: active ingredient, brand names, targets, dosage, safety, and alternatives.
"""

PESTICIDES = {
    # ── FUNGICIDES ───────────────────────────────────────────
    "mancozeb_75wp": {
        "name": {"en": "Mancozeb 75% WP", "hi": "मैंकोजेब 75% WP"},
        "category": "fungicide",
        "type": "contact",
        "active_ingredient": "Mancozeb",
        "chemical_group": "Dithiocarbamate",
        "brand_names": ["Dithane M-45", "Indofil M-45", "Manzate", "Uthane M-45"],
        "target_diseases": ["early_blight", "late_blight", "brown_spot", "alternaria", "downy_mildew", "rust", "purple_blotch"],
        "target_crops": ["tomato", "potato", "wheat", "rice", "onion", "mustard", "chilli", "cabbage", "grape"],
        "dosage": {
            "spray": {"en": "2.5 g/litre water (500-600 litres water/hectare)", "hi": "2.5 ग्राम/लीटर पानी (500-600 लीटर पानी/हेक्टेयर)"},
            "frequency": {"en": "Repeat every 10-14 days, maximum 6 sprays per season", "hi": "हर 10-14 दिन दोहराएं, प्रति मौसम अधिकतम 6 छिड़काव"}
        },
        "application_method": {
            "en": "Foliar spray — ensure thorough coverage of both leaf surfaces. Use with sticker/spreader for better adhesion.",
            "hi": "पत्ती पर छिड़काव — दोनों सतहों पर अच्छी तरह से लगाएं। बेहतर चिपकाव के लिए स्टिकर/स्प्रेडर का उपयोग करें।"
        },
        "pre_harvest_interval_days": 16,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {
            "en": ["Wear gloves and mask during spraying", "Avoid spraying during windy conditions", "Do not eat, drink, or smoke during application", "Wash hands thoroughly after spraying", "Keep away from water bodies"],
            "hi": ["छिड़काव के दौरान दस्ताने और मास्क पहनें", "हवा के दौरान छिड़काव से बचें", "छिड़काव के दौरान खाना, पीना या धूम्रपान न करें", "छिड़काव के बाद हाथ अच्छी तरह धोएं", "जल स्रोतों से दूर रखें"]
        },
        "organic_alternative": {
            "en": "Bordeaux mixture (1%), Trichoderma viride, Neem oil",
            "hi": "बोर्डो मिश्रण (1%), ट्राइकोडर्मा विरिडे, नीम तेल"
        },
        "price_range": "₹200-350 per kg",
        "shelf_life": "2 years (sealed)"
    },

    "propiconazole_25ec": {
        "name": {"en": "Propiconazole 25% EC", "hi": "प्रोपिकोनाजोल 25% EC"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Propiconazole",
        "chemical_group": "Triazole",
        "brand_names": ["Tilt", "Bumper", "Propicon", "Radar"],
        "target_diseases": ["rust", "powdery_mildew", "leaf_blight", "sheath_blight", "bunt"],
        "target_crops": ["wheat", "rice", "maize", "groundnut", "soybean"],
        "dosage": {
            "spray": {"en": "1 ml/litre water (500 litres water/hectare)", "hi": "1 मिली/लीटर पानी (500 लीटर पानी/हेक्टेयर)"},
            "frequency": {"en": "1-2 sprays, repeat after 15-20 days if needed", "hi": "1-2 छिड़काव, आवश्यकता पर 15-20 दिन बाद दोहराएं"}
        },
        "application_method": {
            "en": "Foliar spray. Absorbed by plant and translocated. Best applied at early disease stage.",
            "hi": "पत्ती पर छिड़काव। पौधे द्वारा अवशोषित और स्थानांतरित। प्रारंभिक रोग अवस्था में सबसे अच्छा।"
        },
        "pre_harvest_interval_days": 30,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {
            "en": ["Wear protective clothing", "Avoid contact with skin and eyes", "Do not spray near flowering — toxic to bees", "Follow label instructions strictly"],
            "hi": ["सुरक्षात्मक कपड़े पहनें", "त्वचा और आंखों से संपर्क से बचें", "फूल आने पर छिड़काव न करें — मधुमक्खियों के लिए विषैला", "लेबल निर्देशों का सख्ती से पालन करें"]
        },
        "organic_alternative": {
            "en": "Neem oil, Sulphur WP, Pseudomonas fluorescens",
            "hi": "नीम तेल, सल्फर WP, स्यूडोमोनास फ्लोरेसेंस"
        },
        "price_range": "₹400-600 per litre",
        "shelf_life": "2 years"
    },

    "carbendazim_50wp": {
        "name": {"en": "Carbendazim 50% WP", "hi": "कार्बेन्डाज़िम 50% WP"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Carbendazim",
        "chemical_group": "Benzimidazole",
        "brand_names": ["Bavistin", "Derosal", "Carbendazim"],
        "target_diseases": ["blast", "wilt", "rot", "blight", "anthracnose", "powdery_mildew"],
        "target_crops": ["rice", "wheat", "tomato", "chilli", "mango", "banana", "sugarcane"],
        "dosage": {
            "spray": {"en": "1 g/litre water for spray, 2 g/litre for soil drench", "hi": "छिड़काव के लिए 1 ग्राम/लीटर, मिट्टी भिगोने के लिए 2 ग्राम/लीटर"},
            "seed_treatment": {"en": "2 g/kg seed", "hi": "2 ग्राम/किग्रा बीज"},
            "frequency": {"en": "2-3 sprays at 15-day intervals", "hi": "15 दिन के अंतराल पर 2-3 छिड़काव"}
        },
        "application_method": {
            "en": "Versatile — seed treatment, foliar spray, soil drench, or sett/tuber dip. Absorbed and translocated upward.",
            "hi": "बहुमुखी — बीज उपचार, पत्ती छिड़काव, मिट्टी भिगोना, या टुकड़ा/कंद डुबाना। ऊपर की ओर अवशोषित और स्थानांतरित।"
        },
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {
            "en": ["Wear protective gear", "Avoid inhaling spray mist", "Keep away from food and feed", "Wash spraying equipment thoroughly after use"],
            "hi": ["सुरक्षा उपकरण पहनें", "छिड़काव की धुंध सांस में लेने से बचें", "खाने और चारे से दूर रखें", "उपयोग के बाद छिड़काव उपकरण अच्छी तरह धोएं"]
        },
        "organic_alternative": {
            "en": "Trichoderma viride, Pseudomonas fluorescens, Bordeaux mixture",
            "hi": "ट्राइकोडर्मा विरिडे, स्यूडोमोनास फ्लोरेसेंस, बोर्डो मिश्रण"
        },
        "price_range": "₹250-400 per 500g",
        "shelf_life": "2 years"
    },

    "metalaxyl_mancozeb": {
        "name": {"en": "Metalaxyl 8% + Mancozeb 64% WP", "hi": "मेटालैक्सिल 8% + मैंकोजेब 64% WP"},
        "category": "fungicide",
        "type": "systemic + contact",
        "active_ingredient": "Metalaxyl + Mancozeb",
        "chemical_group": "Phenylamide + Dithiocarbamate",
        "brand_names": ["Ridomil Gold", "Matco", "Master"],
        "target_diseases": ["late_blight", "downy_mildew", "white_rust", "damping_off"],
        "target_crops": ["potato", "tomato", "onion", "mustard", "cabbage", "grape"],
        "dosage": {
            "spray": {"en": "2.5 g/litre water", "hi": "2.5 ग्राम/लीटर पानी"},
            "frequency": {"en": "2-3 sprays at 10-14 day intervals", "hi": "10-14 दिन के अंतराल पर 2-3 छिड़काव"}
        },
        "application_method": {
            "en": "Foliar spray or soil drench. Has both protective (contact) and curative (systemic) action.",
            "hi": "पत्ती छिड़काव या मिट्टी भिगोना। सुरक्षात्मक (संपर्क) और उपचारात्मक (प्रणालीगत) दोनों क्रिया।"
        },
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {
            "en": ["Wear protective gear", "Do not use near water sources", "Maximum 3 sprays per season to avoid resistance", "Follow resistance management guidelines"],
            "hi": ["सुरक्षा उपकरण पहनें", "जल स्रोतों के पास उपयोग न करें", "प्रतिरोध से बचने के लिए प्रति मौसम अधिकतम 3 छिड़काव", "प्रतिरोध प्रबंधन दिशानिर्देशों का पालन करें"]
        },
        "organic_alternative": {
            "en": "Bordeaux mixture (1%), Copper hydroxide",
            "hi": "बोर्डो मिश्रण (1%), कॉपर हाइड्रॉक्साइड"
        },
        "price_range": "₹500-800 per kg",
        "shelf_life": "2 years"
    },

    "tricyclazole_75wp": {
        "name": {"en": "Tricyclazole 75% WP", "hi": "ट्राइसाइक्लाज़ोल 75% WP"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Tricyclazole",
        "chemical_group": "Triazolobenzothiazole",
        "brand_names": ["Beam", "Trooper", "Baan"],
        "target_diseases": ["rice_blast"],
        "target_crops": ["rice"],
        "dosage": {
            "spray": {"en": "0.6 g/litre water", "hi": "0.6 ग्राम/लीटर पानी"},
            "seed_treatment": {"en": "1 g/kg seed", "hi": "1 ग्राम/किग्रा बीज"},
            "frequency": {"en": "Preventive: at tillering + booting. Max 2 sprays", "hi": "निवारक: कल्ले + बूटिंग पर। अधिकतम 2 छिड़काव"}
        },
        "application_method": {
            "en": "Preventive foliar spray. Most effective BEFORE infection occurs. Absorbed and protects new growth.",
            "hi": "निवारक पत्ती छिड़काव। संक्रमण होने से पहले सबसे प्रभावी। अवशोषित होकर नई वृद्धि की रक्षा करता है।"
        },
        "pre_harvest_interval_days": 21,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {
            "en": ["Apply preventively — poor curative action", "Wear mask during spraying", "Not to be mixed with alkaline pesticides"],
            "hi": ["निवारक रूप से लगाएं — उपचारात्मक क्रिया कम", "छिड़काव के दौरान मास्क पहनें", "क्षारीय कीटनाशकों के साथ न मिलाएं"]
        },
        "organic_alternative": {"en": "Silicon application, resistant varieties, Pseudomonas fluorescens", "hi": "सिलिकॉन, प्रतिरोधी किस्में, स्यूडोमोनास फ्लोरेसेंस"},
        "price_range": "₹600-900 per 500g",
        "shelf_life": "2 years"
    },

    "hexaconazole_5ec": {
        "name": {"en": "Hexaconazole 5% EC", "hi": "हेक्साकोनाज़ोल 5% EC"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Hexaconazole",
        "chemical_group": "Triazole",
        "brand_names": ["Contaf", "Sitara", "Hexacon"],
        "target_diseases": ["sheath_blight", "powdery_mildew", "rust", "leaf_spot"],
        "target_crops": ["rice", "mango", "grape", "groundnut", "chilli"],
        "dosage": {
            "spray": {"en": "2 ml/litre water", "hi": "2 मिली/लीटर पानी"},
            "frequency": {"en": "2 sprays at 15-day intervals", "hi": "15 दिन के अंतराल पर 2 छिड़काव"}
        },
        "application_method": {"en": "Foliar spray with thorough coverage.", "hi": "पत्ती पर संपूर्ण कवरेज के साथ छिड़काव।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Standard PPE required", "Keep away from bees during flowering", "Do not contaminate water"], "hi": ["मानक सुरक्षा उपकरण आवश्यक", "फूल आने पर मधुमक्खियों से दूर रखें", "पानी दूषित न करें"]},
        "organic_alternative": {"en": "Sulphur WP, Neem oil", "hi": "सल्फर WP, नीम तेल"},
        "price_range": "₹350-500 per litre",
        "shelf_life": "2 years"
    },

    "tebuconazole_25ec": {
        "name": {"en": "Tebuconazole 25% EC", "hi": "टेबुकोनाज़ोल 25% EC"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Tebuconazole",
        "chemical_group": "Triazole",
        "brand_names": ["Folicur", "Orius", "Toledo"],
        "target_diseases": ["rust", "powdery_mildew", "leaf_spot", "blight", "purple_blotch"],
        "target_crops": ["wheat", "rice", "onion", "soybean", "groundnut"],
        "dosage": {"spray": {"en": "1 ml/litre water", "hi": "1 मिली/लीटर पानी"}, "frequency": {"en": "1-2 sprays at 15-day intervals", "hi": "15 दिन के अंतराल पर 1-2 छिड़काव"}},
        "application_method": {"en": "Foliar spray at early disease stage for best results.", "hi": "सर्वोत्तम परिणामों के लिए प्रारंभिक रोग अवस्था में पत्ती छिड़काव।"},
        "pre_harvest_interval_days": 21,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Standard PPE", "Toxic to fish — keep away from water bodies", "Max 2 sprays per season"], "hi": ["मानक सुरक्षा उपकरण", "मछलियों के लिए विषैला — जल स्रोतों से दूर रखें", "प्रति मौसम अधिकतम 2 छिड़काव"]},
        "organic_alternative": {"en": "Neem oil, Trichoderma", "hi": "नीम तेल, ट्राइकोडर्मा"},
        "price_range": "₹500-700 per litre",
        "shelf_life": "2 years"
    },

    "sulphur_80wp": {
        "name": {"en": "Sulphur 80% WP (Wettable Sulphur)", "hi": "सल्फर 80% WP (गीला सल्फर)"},
        "category": "fungicide",
        "type": "contact",
        "active_ingredient": "Sulphur",
        "chemical_group": "Inorganic",
        "brand_names": ["Sulfex", "Thiovit Jet", "Microthiol", "Merck Sulphur"],
        "target_diseases": ["powdery_mildew", "rust", "scab"],
        "target_crops": ["wheat", "mango", "grape", "chilli", "pea", "apple"],
        "dosage": {"spray": {"en": "3 g/litre water", "hi": "3 ग्राम/लीटर पानी"}, "frequency": {"en": "Repeat every 10-14 days, 3-4 sprays", "hi": "हर 10-14 दिन दोहराएं, 3-4 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Do NOT apply when temp > 35°C — causes leaf burn. Best for cooler weather.", "hi": "पत्ती छिड़काव। 35°C से अधिक तापमान पर न लगाएं — पत्ती जलन का कारण। ठंडे मौसम में सबसे अच्छा।"},
        "pre_harvest_interval_days": 7,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Avoid spraying above 35°C", "Incompatible with oil sprays — gap of 3 weeks required", "Low toxicity to humans but avoid inhalation"], "hi": ["35°C से ऊपर छिड़काव से बचें", "तेल छिड़काव से असंगत — 3 सप्ताह का अंतर आवश्यक", "मनुष्यों के लिए कम विषैला लेकिन सांस लेने से बचें"]},
        "organic_alternative": {"en": "Approved for organic farming! Also use milk spray, baking soda.", "hi": "जैविक खेती के लिए स्वीकृत! दूध छिड़काव, बेकिंग सोडा भी उपयोग करें।"},
        "price_range": "₹150-250 per kg",
        "shelf_life": "3 years"
    },

    "copper_oxychloride_50wp": {
        "name": {"en": "Copper Oxychloride 50% WP", "hi": "कॉपर ऑक्सीक्लोराइड 50% WP"},
        "category": "fungicide",
        "type": "contact",
        "active_ingredient": "Copper Oxychloride",
        "chemical_group": "Inorganic Copper",
        "brand_names": ["Blitox", "Fytolan", "Blue Copper"],
        "target_diseases": ["bacterial_blight", "downy_mildew", "leaf_spot", "anthracnose", "canker"],
        "target_crops": ["rice", "cotton", "tomato", "potato", "chilli", "citrus", "mango"],
        "dosage": {"spray": {"en": "3 g/litre water", "hi": "3 ग्राम/लीटर पानी"}, "frequency": {"en": "3-4 sprays at 10-15 day intervals", "hi": "10-15 दिन के अंतराल पर 3-4 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Effective against bacterial diseases. Protective/contact action only.", "hi": "पत्ती छिड़काव। जीवाणु रोगों के खिलाफ प्रभावी। केवल सुरक्षात्मक/संपर्क क्रिया।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Moderately Hazardous)",
        "safety_precautions": {"en": ["Can cause leaf burn on tender foliage", "Do not mix with lime at high concentration", "Toxic to fish — keep away from ponds", "Wash sprayer thoroughly after use"], "hi": ["कोमल पत्तियों पर जलन कर सकता है", "उच्च सांद्रता पर चूने के साथ न मिलाएं", "मछलियों के लिए विषैला — तालाबों से दूर रखें", "उपयोग के बाद स्प्रेयर अच्छी तरह धोएं"]},
        "organic_alternative": {"en": "Bordeaux mixture (homemade copper + lime)", "hi": "बोर्डो मिश्रण (घर पर बना तांबा + चूना)"},
        "price_range": "₹300-450 per kg",
        "shelf_life": "2 years"
    },

    "vitavax_power": {
        "name": {"en": "Vitavax Power (Carboxin 37.5% + Thiram 37.5%)", "hi": "वाइटावैक्स पावर (कार्बोक्सिन 37.5% + थीरम 37.5%)"},
        "category": "fungicide",
        "type": "systemic + contact (seed treatment)",
        "active_ingredient": "Carboxin + Thiram",
        "chemical_group": "Oxathiin + Dithiocarbamate",
        "brand_names": ["Vitavax Power", "Vitavax 200"],
        "target_diseases": ["bunt", "smut", "seedling_blight", "root_rot", "damping_off"],
        "target_crops": ["wheat", "rice", "maize", "soybean", "groundnut", "pea"],
        "dosage": {"seed_treatment": {"en": "2.5 g/kg seed", "hi": "2.5 ग्राम/किग्रा बीज"}},
        "application_method": {"en": "Seed treatment only. Mix seed with required quantity, ensure uniform coating. Treat just before sowing.", "hi": "केवल बीज उपचार। बीज को आवश्यक मात्रा में मिलाएं, समान लेप सुनिश्चित करें। बुवाई से ठीक पहले उपचारित करें।"},
        "pre_harvest_interval_days": 0,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Treated seeds should NOT be used for food or feed", "Keep away from children", "Store in cool, dry place"], "hi": ["उपचारित बीज खाने या चारे के लिए उपयोग न करें", "बच्चों से दूर रखें", "ठंडी, सूखी जगह रखें"]},
        "organic_alternative": {"en": "Trichoderma viride @ 5g/kg + Pseudomonas fluorescens @ 5g/kg seed", "hi": "ट्राइकोडर्मा विरिडे @ 5 ग्राम/किग्रा + स्यूडोमोनास फ्लोरेसेंस @ 5 ग्राम/किग्रा बीज"},
        "price_range": "₹200-350 per 250g",
        "shelf_life": "2 years"
    },

    "validamycin_3l": {
        "name": {"en": "Validamycin 3% L", "hi": "वैलिडामाइसिन 3% L"},
        "category": "fungicide",
        "type": "antibiotic",
        "active_ingredient": "Validamycin",
        "chemical_group": "Antibiotic (microbial origin)",
        "brand_names": ["Sheathmar", "Validacin", "Vivall"],
        "target_diseases": ["sheath_blight"],
        "target_crops": ["rice"],
        "dosage": {"spray": {"en": "2.5 ml/litre water", "hi": "2.5 मिली/लीटर पानी"}, "frequency": {"en": "1-2 sprays directed at infected sheath area", "hi": "संक्रमित आवरण क्षेत्र पर 1-2 निर्देशित छिड़काव"}},
        "application_method": {"en": "Direct spray at sheath region (lower canopy). Ensure spray reaches base of plant.", "hi": "आवरण क्षेत्र (निचली छतरी) पर सीधा छिड़काव। छिड़काव पौधे के आधार तक पहुंचे सुनिश्चित करें।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Very safe to beneficial organisms", "Standard precautions during spraying", "Biodegradable"], "hi": ["लाभकारी जीवों के लिए बहुत सुरक्षित", "छिड़काव के दौरान मानक सावधानियां", "जैव-अपघटनीय"]},
        "organic_alternative": {"en": "Trichoderma harzianum soil + sheath application", "hi": "ट्राइकोडर्मा हार्जियानम मिट्टी + आवरण पर"},
        "price_range": "₹350-500 per litre",
        "shelf_life": "2 years"
    },

    "azoxystrobin_23sc": {
        "name": {"en": "Azoxystrobin 23% SC", "hi": "एज़ोक्सीस्ट्रोबिन 23% SC"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Azoxystrobin",
        "chemical_group": "Strobilurin",
        "brand_names": ["Amistar", "Heritage", "Quadris"],
        "target_diseases": ["early_blight", "late_blight", "anthracnose", "leaf_spot", "powdery_mildew"],
        "target_crops": ["tomato", "chilli", "mango", "grape", "rice"],
        "dosage": {"spray": {"en": "1 ml/litre water", "hi": "1 मिली/लीटर पानी"}, "frequency": {"en": "2 sprays at 10-14 day intervals", "hi": "10-14 दिन के अंतराल पर 2 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Broad-spectrum with preventive and curative action.", "hi": "पत्ती छिड़काव। निवारक और उपचारात्मक क्रिया के साथ व्यापक-स्पेक्ट्रम।"},
        "pre_harvest_interval_days": 7,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Rotate with other MOA groups to prevent resistance", "Max 3 strobilurin sprays per season", "Toxic to aquatic organisms"], "hi": ["प्रतिरोध रोकने के लिए अन्य MOA समूहों के साथ बारी-बारी", "प्रति मौसम अधिकतम 3 स्ट्रोबिलुरिन छिड़काव", "जलीय जीवों के लिए विषैला"]},
        "organic_alternative": {"en": "Trichoderma, Pseudomonas, Neem oil", "hi": "ट्राइकोडर्मा, स्यूडोमोनास, नीम तेल"},
        "price_range": "₹800-1200 per 250ml",
        "shelf_life": "2 years"
    },

    # ── INSECTICIDES ───────────────────────────────────────────
    "imidacloprid_17_8sl": {
        "name": {"en": "Imidacloprid 17.8% SL", "hi": "इमिडाक्लोप्रिड 17.8% SL"},
        "category": "insecticide",
        "type": "systemic",
        "active_ingredient": "Imidacloprid",
        "chemical_group": "Neonicotinoid",
        "brand_names": ["Confidor", "Admire", "Tatamida", "Imida"],
        "target_pests": ["whitefly", "aphid", "jassid", "thrips", "brown_planthopper", "termite", "mango_hopper"],
        "target_crops": ["cotton", "rice", "tomato", "chilli", "mango", "wheat", "sugarcane"],
        "dosage": {
            "spray": {"en": "0.3 ml/litre water", "hi": "0.3 मिली/लीटर पानी"},
            "seed_treatment": {"en": "5 ml/kg seed (as Imidacloprid 600 FS)", "hi": "5 मिली/किग्रा बीज (इमिडाक्लोप्रिड 600 FS के रूप में)"},
            "soil_application": {"en": "250 ml/hectare through drip", "hi": "ड्रिप द्वारा 250 मिली/हेक्टेयर"},
            "frequency": {"en": "1-2 sprays. Do not repeat more than 2 times per season.", "hi": "1-2 छिड़काव। प्रति मौसम 2 बार से अधिक न दोहराएं।"}
        },
        "application_method": {"en": "Foliar spray, seed treatment, or soil/drip application. Absorbed systemically.", "hi": "पत्ती छिड़काव, बीज उपचार, या मिट्टी/ड्रिप। प्रणालीगत रूप से अवशोषित।"},
        "pre_harvest_interval_days": 21,
        "toxicity_class": "II (Moderately Hazardous)",
        "safety_precautions": {
            "en": ["HIGHLY TOXIC TO BEES — never spray during flowering", "Use only as last resort in IPM", "Avoid runoff into water bodies", "Do not use on crops visited by pollinators during bloom", "Maximum 2 applications per season"],
            "hi": ["मधुमक्खियों के लिए अत्यधिक विषैला — फूल आने पर कभी न छिड़कें", "IPM में केवल अंतिम उपाय के रूप में उपयोग करें", "जल स्रोतों में बहाव से बचें", "खिलते समय परागणकों वाली फसलों पर उपयोग न करें", "प्रति मौसम अधिकतम 2 बार"]
        },
        "organic_alternative": {"en": "Neem oil 5ml/litre, Yellow sticky traps, Beauveria bassiana, Verticillium lecanii", "hi": "नीम तेल 5 मिली/लीटर, पीले चिपचिपे जाल, बीवेरिया बैसियाना, वर्टिसिलियम लेकानी"},
        "price_range": "₹300-500 per 250ml",
        "shelf_life": "2 years"
    },

    "thiamethoxam_25wg": {
        "name": {"en": "Thiamethoxam 25% WG", "hi": "थायमेथोक्सम 25% WG"},
        "category": "insecticide",
        "type": "systemic",
        "active_ingredient": "Thiamethoxam",
        "chemical_group": "Neonicotinoid",
        "brand_names": ["Actara", "Cruiser"],
        "target_pests": ["whitefly", "aphid", "jassid", "thrips", "brown_planthopper"],
        "target_crops": ["cotton", "rice", "tomato", "chilli", "sugarcane", "mango"],
        "dosage": {"spray": {"en": "0.3 g/litre water", "hi": "0.3 ग्राम/लीटर पानी"}, "frequency": {"en": "1-2 sprays, alternate with other groups", "hi": "1-2 छिड़काव, अन्य समूहों के साथ बारी-बारी"}},
        "application_method": {"en": "Foliar spray or soil application. Rapid systemic uptake.", "hi": "पत्ती छिड़काव या मिट्टी में। तेजी से प्रणालीगत अवशोषण।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Toxic to bees — avoid flowering spray", "Alternate with other insecticide groups", "Maximum 2 sprays per season"], "hi": ["मधुमक्खियों के लिए विषैला — फूल पर छिड़काव से बचें", "अन्य कीटनाशक समूहों के साथ बारी-बारी", "प्रति मौसम अधिकतम 2 छिड़काव"]},
        "organic_alternative": {"en": "Neem oil, Beauveria bassiana, Verticillium lecanii", "hi": "नीम तेल, बीवेरिया बैसियाना, वर्टिसिलियम लेकानी"},
        "price_range": "₹350-550 per 100g",
        "shelf_life": "2 years"
    },

    "chlorpyrifos_20ec": {
        "name": {"en": "Chlorpyrifos 20% EC", "hi": "क्लोरपायरीफॉस 20% EC"},
        "category": "insecticide",
        "type": "contact + stomach",
        "active_ingredient": "Chlorpyrifos",
        "chemical_group": "Organophosphate",
        "brand_names": ["Dursban", "Lorsban", "Tafaban", "Classic"],
        "target_pests": ["termite", "stem_borer", "cut_worm", "white_grub", "soil_insects"],
        "target_crops": ["sugarcane", "wheat", "rice", "groundnut", "cotton"],
        "dosage": {"spray": {"en": "2.5 ml/litre water", "hi": "2.5 मिली/लीटर पानी"}, "soil_drench": {"en": "5 litres/hectare in irrigation water for termites", "hi": "दीमक के लिए सिंचाई पानी में 5 लीटर/हेक्टेयर"}, "frequency": {"en": "1-2 applications", "hi": "1-2 बार"}},
        "application_method": {"en": "Soil drench for termites, stem injection for borers, foliar spray for caterpillars.", "hi": "दीमक के लिए मिट्टी भिगोना, बोरर के लिए तना इंजेक्शन, सुंडियों के लिए पत्ती छिड़काव।"},
        "pre_harvest_interval_days": 21,
        "toxicity_class": "II (Moderately Hazardous)",
        "safety_precautions": {"en": ["HIGHLY TOXIC — strict PPE required", "Toxic to fish, crustaceans, and bees", "Do not use near water bodies", "Keep children and animals away from treated areas", "Not recommended on vegetables close to harvest"], "hi": ["अत्यधिक विषैला — सख्त सुरक्षा उपकरण आवश्यक", "मछली, क्रस्टेशियन और मधुमक्खियों के लिए विषैला", "जल स्रोतों के पास उपयोग न करें", "उपचारित क्षेत्रों से बच्चों और जानवरों को दूर रखें", "कटाई के करीब सब्जियों पर अनुशंसित नहीं"]},
        "organic_alternative": {"en": "Neem cake in soil, Metarhizium anisopliae for white grubs, Trichogramma for borers", "hi": "मिट्टी में नीम खली, सफेद ग्रब के लिए मेटारहिजियम एनिसोप्लाई, बोरर के लिए ट्राइकोग्रामा"},
        "price_range": "₹250-400 per litre",
        "shelf_life": "2 years"
    },

    "fipronil_5sc": {
        "name": {"en": "Fipronil 5% SC", "hi": "फिप्रोनिल 5% SC"},
        "category": "insecticide",
        "type": "contact + stomach + systemic",
        "active_ingredient": "Fipronil",
        "chemical_group": "Phenylpyrazole",
        "brand_names": ["Regent", "Prince", "Fipro"],
        "target_pests": ["stem_borer", "brown_planthopper", "gall_midge", "thrips", "termite"],
        "target_crops": ["rice", "sugarcane", "cabbage", "onion", "maize"],
        "dosage": {"spray": {"en": "2 ml/litre water", "hi": "2 मिली/लीटर पानी"}, "granule": {"en": "Fipronil 0.3% G @ 20 kg/ha for rice stem borer", "hi": "फिप्रोनिल 0.3% G @ 20 किग्रा/हेक्टेयर धान के तना छेदक के लिए"}, "frequency": {"en": "1-2 applications", "hi": "1-2 बार"}},
        "application_method": {"en": "Foliar spray, granular soil application, or seed treatment.", "hi": "पत्ती छिड़काव, दानेदार मिट्टी में, या बीज उपचार।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "II (Moderately Hazardous)",
        "safety_precautions": {"en": ["Highly toxic to bees — do not spray on flowers", "Effective at low doses — don't overdose", "Contaminated soil persists — use judiciously"], "hi": ["मधुमक्खियों के लिए अत्यधिक विषैला — फूलों पर न छिड़कें", "कम खुराक पर प्रभावी — अधिक मात्रा न दें", "दूषित मिट्टी बनी रहती है — विवेकपूर्ण उपयोग करें"]},
        "organic_alternative": {"en": "Trichogramma cards for stem borer, Neem oil for BPH, Beauveria for soil pests", "hi": "तना छेदक के लिए ट्राइकोग्रामा कार्ड, BPH के लिए नीम तेल, मिट्टी कीटों के लिए बीवेरिया"},
        "price_range": "₹350-500 per 250ml",
        "shelf_life": "2 years"
    },

    "spinosad_45sc": {
        "name": {"en": "Spinosad 45% SC", "hi": "स्पिनोसैड 45% SC"},
        "category": "insecticide",
        "type": "contact + stomach (microbial origin)",
        "active_ingredient": "Spinosad",
        "chemical_group": "Spinosyn (microbial - derived from Saccharopolyspora spinosa)",
        "brand_names": ["Tracer", "Success", "SpinTor"],
        "target_pests": ["diamond_back_moth", "fruit_borer", "leaf_miner", "thrips", "fall_armyworm"],
        "target_crops": ["cabbage", "tomato", "chilli", "cotton", "maize"],
        "dosage": {"spray": {"en": "0.3 ml/litre water", "hi": "0.3 मिली/लीटर पानी"}, "frequency": {"en": "2-3 sprays at 7-10 day intervals", "hi": "7-10 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray targeting the pest. Acts on insect nervous system. Safe for beneficials.", "hi": "कीट को लक्षित करते हुए पत्ती छिड़काव। कीट तंत्रिका तंत्र पर कार्य करता है। लाभकारी जीवों के लिए सुरक्षित।"},
        "pre_harvest_interval_days": 3,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Very safe for beneficial insects and pollinators (after spray dries)", "Approved for organic farming in many countries", "Very short pre-harvest interval"], "hi": ["लाभकारी कीटों और परागणकों के लिए बहुत सुरक्षित (छिड़काव सूखने के बाद)", "कई देशों में जैविक खेती के लिए स्वीकृत", "बहुत कम पूर्व-कटाई अंतराल"]},
        "organic_alternative": {"en": "This IS a bio-origin insecticide! Also use Bt (Bacillus thuringiensis), NPV", "hi": "यह स्वयं जैव-उत्पत्ति कीटनाशक है! Bt (बैसिलस थुरिंजिएन्सिस), NPV भी उपयोग करें"},
        "price_range": "₹500-800 per 75ml",
        "shelf_life": "2 years"
    },

    "cypermethrin_25ec": {
        "name": {"en": "Cypermethrin 25% EC", "hi": "साइपरमेथ्रिन 25% EC"},
        "category": "insecticide",
        "type": "contact + stomach",
        "active_ingredient": "Cypermethrin",
        "chemical_group": "Synthetic Pyrethroid",
        "brand_names": ["Cymbush", "Ripcord", "Basathrin"],
        "target_pests": ["bollworm", "pod_borer", "caterpillars", "leaf_eating_beetles", "fruit_borer"],
        "target_crops": ["cotton", "chickpea", "tomato", "cabbage", "soybean"],
        "dosage": {"spray": {"en": "1 ml/litre water", "hi": "1 मिली/लीटर पानी"}, "frequency": {"en": "2-3 sprays at need-based intervals", "hi": "आवश्यकता-आधारित अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Quick knockdown action. Spray during evening for better results.", "hi": "पत्ती छिड़काव। तेज नॉकडाउन क्रिया। बेहतर परिणामों के लिए शाम को छिड़काव करें।"},
        "pre_harvest_interval_days": 7,
        "toxicity_class": "II (Moderately Hazardous)",
        "safety_precautions": {"en": ["Toxic to fish and aquatic organisms", "Kills beneficial insects — use only when needed", "Use PPE strictly", "Night spray preferred to protect bees"], "hi": ["मछली और जलीय जीवों के लिए विषैला", "लाभकारी कीटों को मारता है — केवल जरूरत पर उपयोग", "सख्ती से सुरक्षा उपकरण उपयोग करें", "मधुमक्खियों की सुरक्षा के लिए रात का छिड़काव बेहतर"]},
        "organic_alternative": {"en": "Bt (Bacillus thuringiensis), NPV, Neem oil, Trichogramma", "hi": "Bt (बैसिलस थुरिंजिएन्सिस), NPV, नीम तेल, ट्राइकोग्रामा"},
        "price_range": "₹200-350 per litre",
        "shelf_life": "2 years"
    },

    # ── ANTIBIOTICS (for bacterial diseases) ───────────────────
    "streptomycin_sulphate": {
        "name": {"en": "Streptomycin Sulphate 9% + Tetracycline 1% (Streptocycline)", "hi": "स्ट्रेप्टोमाइसिन सल्फेट 9% + टेट्रासाइक्लिन 1% (स्ट्रेप्टोसाइक्लिन)"},
        "category": "bactericide",
        "type": "systemic antibiotic",
        "active_ingredient": "Streptomycin + Tetracycline",
        "chemical_group": "Aminoglycoside + Tetracycline",
        "brand_names": ["Streptocycline", "Paushamycin"],
        "target_diseases": ["bacterial_blight", "bacterial_wilt", "canker", "soft_rot"],
        "target_crops": ["rice", "cotton", "tomato", "chilli", "potato", "citrus", "pomegranate"],
        "dosage": {"spray": {"en": "0.5 g/litre water (often combined with Copper oxychloride 3g/litre)", "hi": "0.5 ग्राम/लीटर पानी (अक्सर कॉपर ऑक्सीक्लोराइड 3 ग्राम/लीटर के साथ)"}, "frequency": {"en": "2-3 sprays at 10-day intervals", "hi": "10 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray or soil drench. Always combine with copper for enhanced effect.", "hi": "पत्ती छिड़काव या मिट्टी भिगोना। बेहतर प्रभाव के लिए हमेशा तांबे के साथ मिलाएं।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Use judiciously — antibiotic resistance is a concern", "Combine with copper fungicide", "Do not use on crops meant for immediate consumption"], "hi": ["विवेकपूर्ण उपयोग करें — एंटीबायोटिक प्रतिरोध चिंता का विषय", "कॉपर फफूंदनाशक के साथ मिलाएं", "तत्काल खपत वाली फसलों पर उपयोग न करें"]},
        "organic_alternative": {"en": "Pseudomonas fluorescens, Bacillus subtilis, Copper-based sprays", "hi": "स्यूडोमोनास फ्लोरेसेंस, बैसिलस सबटिलिस, तांबा-आधारित छिड़काव"},
        "price_range": "₹150-250 per 15g",
        "shelf_life": "2 years"
    },

    # ── BIO-AGENTS / ORGANIC ───────────────────────────────────
    "trichoderma_viride": {
        "name": {"en": "Trichoderma viride / T. harzianum", "hi": "ट्राइकोडर्मा विरिडे / टी. हार्जियानम"},
        "category": "bio-fungicide",
        "type": "biological",
        "active_ingredient": "Trichoderma viride / T. harzianum (beneficial fungus)",
        "chemical_group": "Bio-agent",
        "brand_names": ["Niprot", "Bioderma", "Tricho-Guard", "Sun Bio Trichoderma"],
        "target_diseases": ["wilt", "root_rot", "collar_rot", "damping_off", "seed_borne_diseases"],
        "target_crops": ["all crops"],
        "dosage": {
            "seed_treatment": {"en": "5-10 g/kg seed", "hi": "5-10 ग्राम/किग्रा बीज"},
            "soil_application": {"en": "2.5 kg mixed with 100 kg FYM per hectare", "hi": "2.5 किग्रा 100 किग्रा गोबर खाद में मिलाकर प्रति हेक्टेयर"},
            "nursery": {"en": "10 g/litre water for seedling root dip", "hi": "पौध जड़ डुबाने के लिए 10 ग्राम/लीटर पानी"},
            "frequency": {"en": "Once as seed treatment + once as soil application", "hi": "एक बार बीज उपचार + एक बार मिट्टी में"}
        },
        "application_method": {"en": "Seed treatment, soil application mixed with FYM, or nursery root dip. Apply in evening/cloudy weather. Keep soil moist.", "hi": "बीज उपचार, गोबर खाद में मिलाकर मिट्टी में, या नर्सरी जड़ डुबाना। शाम/बादल मौसम में लगाएं। मिट्टी नम रखें।"},
        "pre_harvest_interval_days": 0,
        "toxicity_class": "Safe (Non-toxic)",
        "safety_precautions": {"en": ["100% safe for humans, animals, and environment", "Do not mix with chemical fungicides", "Store in cool place, use within 6 months of manufacture", "Apply in evening — UV light kills spores"], "hi": ["मनुष्यों, जानवरों और पर्यावरण के लिए 100% सुरक्षित", "रासायनिक फफूंदनाशकों के साथ न मिलाएं", "ठंडी जगह रखें, निर्माण के 6 महीने के भीतर उपयोग करें", "शाम को लगाएं — UV प्रकाश बीजाणुओं को मारता है"]},
        "organic_alternative": {"en": "This IS an organic/bio agent! Recommended as first line of defense.", "hi": "यह स्वयं जैविक/जैव एजेंट है! रक्षा की पहली पंक्ति के रूप में अनुशंसित।"},
        "price_range": "₹80-150 per 250g",
        "shelf_life": "6 months (refrigerated)"
    },

    "pseudomonas_fluorescens": {
        "name": {"en": "Pseudomonas fluorescens", "hi": "स्यूडोमोनास फ्लोरेसेंस"},
        "category": "bio-fungicide + bio-bactericide",
        "type": "biological",
        "active_ingredient": "Pseudomonas fluorescens (beneficial bacteria)",
        "chemical_group": "Bio-agent",
        "brand_names": ["Sudo", "Bactofil", "Fluoromone"],
        "target_diseases": ["wilt", "blight", "blast", "root_rot", "bacterial_diseases"],
        "target_crops": ["all crops"],
        "dosage": {
            "seed_treatment": {"en": "10 g/kg seed", "hi": "10 ग्राम/किग्रा बीज"},
            "soil_application": {"en": "2.5 kg/hectare mixed with 100 kg FYM", "hi": "2.5 किग्रा/हेक्टेयर 100 किग्रा गोबर खाद में मिलाकर"},
            "foliar_spray": {"en": "5 g/litre water", "hi": "5 ग्राम/लीटर पानी"},
            "frequency": {"en": "Seed treatment + soil application + 2 foliar sprays", "hi": "बीज उपचार + मिट्टी में + 2 पत्ती छिड़काव"}
        },
        "application_method": {"en": "Seed treatment, soil drench, or foliar spray. Works by colonizing root zone and producing antibiotics.", "hi": "बीज उपचार, मिट्टी भिगोना, या पत्ती छिड़काव। जड़ क्षेत्र में बसकर और एंटीबायोटिक बनाकर काम करता है।"},
        "pre_harvest_interval_days": 0,
        "toxicity_class": "Safe (Non-toxic)",
        "safety_precautions": {"en": ["Completely safe", "Don't mix with chemical pesticides (gap of 3-5 days)", "Store in cool, dark place", "Use within shelf life"], "hi": ["पूर्णतः सुरक्षित", "रासायनिक कीटनाशकों के साथ न मिलाएं (3-5 दिन का अंतर)", "ठंडी, अंधेरी जगह रखें", "शेल्फ लाइफ के भीतर उपयोग करें"]},
        "organic_alternative": {"en": "This IS an organic bio-agent!", "hi": "यह स्वयं जैविक जैव एजेंट है!"},
        "price_range": "₹80-150 per 250g",
        "shelf_life": "6 months"
    },

    "neem_oil": {
        "name": {"en": "Neem Oil / Azadirachtin", "hi": "नीम तेल / एज़ाडिरेक्टिन"},
        "category": "bio-pesticide",
        "type": "botanical",
        "active_ingredient": "Azadirachtin (from Azadirachta indica)",
        "chemical_group": "Botanical / Limonoid",
        "brand_names": ["Neemazal", "Achook", "Multineem", "Neemarin"],
        "target_pests": ["whitefly", "aphid", "thrips", "mites", "caterpillars", "leaf_miner"],
        "target_diseases": ["powdery_mildew", "leaf_spot"],
        "target_crops": ["all crops"],
        "dosage": {
            "spray": {"en": "3-5 ml/litre water + liquid soap as spreader", "hi": "3-5 मिली/लीटर पानी + तरल साबुन स्प्रेडर के रूप में"},
            "frequency": {"en": "Every 7-10 days, 3-4 sprays", "hi": "हर 7-10 दिन, 3-4 छिड़काव"}
        },
        "application_method": {"en": "Foliar spray — coat both leaf surfaces. Acts as antifeedant, growth regulator, and repellent. Best applied in evening.", "hi": "पत्ती छिड़काव — दोनों सतहों पर लगाएं। भक्षण रोधक, वृद्धि नियामक और विकर्षक के रूप में काम करता है। शाम को लगाना सबसे अच्छा।"},
        "pre_harvest_interval_days": 1,
        "toxicity_class": "Safe (Non-toxic to mammals)",
        "safety_precautions": {"en": ["Safe for humans, animals, and beneficial insects", "Approved for organic farming", "Biodegradable — no residue issues", "Can cause slight leaf burn in full sun — spray in evening"], "hi": ["मनुष्यों, जानवरों और लाभकारी कीटों के लिए सुरक्षित", "जैविक खेती के लिए स्वीकृत", "जैव-अपघटनीय — कोई अवशेष समस्या नहीं", "तेज धूप में हल्की पत्ती जलन हो सकती है — शाम को छिड़काव करें"]},
        "organic_alternative": {"en": "This IS an organic pesticide! Combine with Panchagavya spray for enhanced effect.", "hi": "यह स्वयं जैविक कीटनाशक है! बेहतर प्रभाव के लिए पंचगव्य छिड़काव के साथ मिलाएं।"},
        "price_range": "₹200-400 per litre (10000ppm Azadirachtin)",
        "shelf_life": "1 year"
    },

    "bt_bacillus_thuringiensis": {
        "name": {"en": "Bt (Bacillus thuringiensis)", "hi": "Bt (बैसिलस थुरिंजिएन्सिस)"},
        "category": "bio-insecticide",
        "type": "biological",
        "active_ingredient": "Bacillus thuringiensis var. kurstaki",
        "chemical_group": "Microbial insecticide",
        "brand_names": ["Dipel", "Halt", "Biobit", "Biolep"],
        "target_pests": ["diamond_back_moth", "pod_borer", "fruit_borer", "caterpillars", "army_worm"],
        "target_crops": ["cabbage", "tomato", "chilli", "cotton", "chickpea", "maize"],
        "dosage": {"spray": {"en": "1-2 g/litre water", "hi": "1-2 ग्राम/लीटर पानी"}, "frequency": {"en": "3-4 sprays at 7-day intervals, during caterpillar activity", "hi": "7 दिन के अंतराल पर 3-4 छिड़काव, सुंडी गतिविधि के दौरान"}},
        "application_method": {"en": "Foliar spray – target young caterpillars (early instars). Spray in evening. Must be ingested by pest to work.", "hi": "पत्ती छिड़काव — छोटी सुंडियों (प्रारंभिक अवस्था) को लक्षित करें। शाम को छिड़काव करें। काम करने के लिए कीट द्वारा खाया जाना चाहिए।"},
        "pre_harvest_interval_days": 0,
        "toxicity_class": "Safe (Non-toxic)",
        "safety_precautions": {"en": ["100% safe for humans, animals, fish, and bees", "Organic certified", "Target specific — only kills caterpillars", "UV sensitive — apply in evening/cloudy weather", "Store in cool, dry place"], "hi": ["मनुष्यों, जानवरों, मछली और मधुमक्खियों के लिए 100% सुरक्षित", "जैविक प्रमाणित", "लक्ष्य-विशिष्ट — केवल सुंडियां मारता है", "UV संवेदनशील — शाम/बादल मौसम में लगाएं", "ठंडी, सूखी जगह रखें"]},
        "organic_alternative": {"en": "This IS the top organic insecticide! Also combine with NPV for Helicoverpa.", "hi": "यह शीर्ष जैविक कीटनाशक है! हेलीकोवर्पा के लिए NPV के साथ भी मिलाएं।"},
        "price_range": "₹250-400 per 250g",
        "shelf_life": "1 year (refrigerated)"
    },

    # ── Additional herbicide for reference ───────────────────
    "glyphosate_41sl": {
        "name": {"en": "Glyphosate 41% SL", "hi": "ग्लाइफोसेट 41% SL"},
        "category": "herbicide",
        "type": "systemic non-selective",
        "active_ingredient": "Glyphosate (Isopropylamine salt)",
        "chemical_group": "Phosphonoglycine",
        "brand_names": ["Roundup", "Glycel", "Excel Mera 71"],
        "target_pests": ["all weeds (non-selective)"],
        "target_crops": ["Pre-planting in all crops, orchards (directed spray), non-crop areas"],
        "dosage": {"spray": {"en": "10-15 ml/litre water for annuals, 15-20 ml for perennials", "hi": "वार्षिक के लिए 10-15 मिली/लीटर, बहुवर्षीय के लिए 15-20 मिली/लीटर"}, "frequency": {"en": "Single application, 10-15 days before planting", "hi": "एकल उपयोग, रोपण से 10-15 दिन पहले"}},
        "application_method": {"en": "Directed/hood spray on weeds. DO NOT spray on crop. Zero-tillage farming. Apply on actively growing weeds.", "hi": "खरपतवारों पर निर्देशित/हुड छिड़काव। फसल पर न छिड़कें। शून्य-जुताई खेती। सक्रिय रूप से बढ़ते खरपतवारों पर लगाएं।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["NON-SELECTIVE — will kill any green plant it contacts", "Never spray on standing crop", "Use hood/shield to protect crop during orchard use", "Wear full PPE", "Controversial health concerns — minimize exposure"], "hi": ["गैर-चयनात्मक — किसी भी हरे पौधे को मार देगा जिसे छूता है", "खड़ी फसल पर कभी न छिड़कें", "बागान में फसल बचाने के लिए हुड/ढाल का उपयोग करें", "पूर्ण सुरक्षा उपकरण पहनें", "विवादास्पद स्वास्थ्य चिंताएं — संपर्क कम करें"]},
        "organic_alternative": {"en": "Manual weeding, mulching, cover crops, stale seedbed technique", "hi": "मैन्युअल निराई, मल्चिंग, आवरण फसलें, बासी बीज-क्यारी तकनीक"},
        "price_range": "₹350-600 per litre",
        "shelf_life": "3 years"
    },

    "cymoxanil_mancozeb": {
        "name": {"en": "Cymoxanil 8% + Mancozeb 64% WP", "hi": "साइमोक्सानिल 8% + मैंकोजेब 64% WP"},
        "category": "fungicide",
        "type": "systemic + contact",
        "active_ingredient": "Cymoxanil + Mancozeb",
        "chemical_group": "Cyanoacetamide + Dithiocarbamate",
        "brand_names": ["Curzate M-8", "Equation Pro"],
        "target_diseases": ["late_blight", "downy_mildew"],
        "target_crops": ["potato", "tomato", "grape", "onion"],
        "dosage": {"spray": {"en": "3 g/litre water", "hi": "3 ग्राम/लीटर पानी"}, "frequency": {"en": "2-3 sprays at 7-10 day intervals during disease pressure", "hi": "रोग दबाव के दौरान 7-10 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Curative + protective action. Apply at first symptoms of late blight.", "hi": "पत्ती छिड़काव। उपचारात्मक + सुरक्षात्मक क्रिया। लेट ब्लाइट के पहले लक्षणों पर लगाएं।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Moderately Hazardous)",
        "safety_precautions": {"en": ["Alternate with other fungicide groups", "Standard PPE required", "Max 3 sprays per season"], "hi": ["अन्य फफूंदनाशक समूहों के साथ बारी-बारी", "मानक सुरक्षा उपकरण आवश्यक", "प्रति मौसम अधिकतम 3 छिड़काव"]},
        "organic_alternative": {"en": "Bordeaux mixture, Copper hydroxide", "hi": "बोर्डो मिश्रण, कॉपर हाइड्रॉक्साइड"},
        "price_range": "₹500-700 per 500g",
        "shelf_life": "2 years"
    },

    "chlorothalonil_75wp": {
        "name": {"en": "Chlorothalonil 75% WP", "hi": "क्लोरोथालोनिल 75% WP"},
        "category": "fungicide",
        "type": "contact",
        "active_ingredient": "Chlorothalonil",
        "chemical_group": "Chloronitrile",
        "brand_names": ["Kavach", "Daconil", "Bravo"],
        "target_diseases": ["early_blight", "leaf_spot", "anthracnose", "downy_mildew"],
        "target_crops": ["tomato", "potato", "chilli", "groundnut"],
        "dosage": {"spray": {"en": "2 g/litre water", "hi": "2 ग्राम/लीटर पानी"}, "frequency": {"en": "3-4 sprays at 10-14 day intervals", "hi": "10-14 दिन के अंतराल पर 3-4 छिड़काव"}},
        "application_method": {"en": "Foliar spray — broad spectrum protective fungicide. Apply before infection for best results.", "hi": "पत्ती छिड़काव — व्यापक स्पेक्ट्रम सुरक्षात्मक फफूंदनाशक। सर्वोत्तम परिणामों के लिए संक्रमण से पहले लगाएं।"},
        "pre_harvest_interval_days": 7,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Good resistance management partner — rotate with systemic fungicides", "Slightly irritating to eyes", "Standard PPE"], "hi": ["अच्छा प्रतिरोध प्रबंधन साथी — प्रणालीगत फफूंदनाशकों के साथ बारी-बारी", "आंखों में हल्की जलन", "मानक सुरक्षा उपकरण"]},
        "organic_alternative": {"en": "Bordeaux mixture, Trichoderma, Neem oil", "hi": "बोर्डो मिश्रण, ट्राइकोडर्मा, नीम तेल"},
        "price_range": "₹400-600 per 500g",
        "shelf_life": "2 years"
    },

    "isoprothiolane_40ec": {
        "name": {"en": "Isoprothiolane 40% EC", "hi": "आइसोप्रोथिओलेन 40% EC"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Isoprothiolane",
        "chemical_group": "Dithiolane",
        "brand_names": ["Fujione", "Fujisan"],
        "target_diseases": ["rice_blast"],
        "target_crops": ["rice"],
        "dosage": {"spray": {"en": "1.5 ml/litre water", "hi": "1.5 मिली/लीटर पानी"}, "frequency": {"en": "1-2 sprays at 15-day intervals", "hi": "15 दिन के अंतराल पर 1-2 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Both preventive and curative against blast. Good for neck blast.", "hi": "पत्ती छिड़काव। ब्लास्ट के खिलाफ निवारक और उपचारात्मक दोनों। गर्दन ब्लास्ट के लिए अच्छा।"},
        "pre_harvest_interval_days": 21,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Standard PPE during application", "Safe to predatory fish", "Well-established safety profile"], "hi": ["उपयोग के दौरान मानक सुरक्षा उपकरण", "मांसाहारी मछलियों के लिए सुरक्षित", "स्थापित सुरक्षा प्रोफ़ाइल"]},
        "organic_alternative": {"en": "Tricyclazole is systemic alternative. Bio: Pseudomonas fluorescens, silicon application.", "hi": "ट्राइसाइक्लाजोल प्रणालीगत विकल्प। जैविक: स्यूडोमोनास फ्लोरेसेंस, सिलिकॉन।"},
        "price_range": "₹450-650 per litre",
        "shelf_life": "2 years"
    },

    "dimethomorph_50wp": {
        "name": {"en": "Dimethomorph 50% WP", "hi": "डायमेथोमॉर्फ 50% WP"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Dimethomorph",
        "chemical_group": "Morpholine",
        "brand_names": ["Acrobat", "Forum"],
        "target_diseases": ["late_blight", "downy_mildew"],
        "target_crops": ["potato", "tomato", "grape"],
        "dosage": {"spray": {"en": "1 g/litre water", "hi": "1 ग्राम/लीटर पानी"}, "frequency": {"en": "2-3 sprays at 7-10 day intervals", "hi": "7-10 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Good activity against Metalaxyl-resistant Phytophthora strains.", "hi": "पत्ती छिड़काव। मेटालैक्सिल-प्रतिरोधी फाइटोफ्थोरा उपभेदों के खिलाफ अच्छी गतिविधि।"},
        "pre_harvest_interval_days": 7,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Use when Metalaxyl resistance suspected", "Standard PPE", "Alternate with other groups"], "hi": ["मेटालैक्सिल प्रतिरोध का संदेह होने पर उपयोग करें", "मानक सुरक्षा उपकरण", "अन्य समूहों के साथ बारी-बारी"]},
        "organic_alternative": {"en": "Copper hydroxide, Bordeaux mixture", "hi": "कॉपर हाइड्रॉक्साइड, बोर्डो मिश्रण"},
        "price_range": "₹600-900 per 250g",
        "shelf_life": "2 years"
    },

    "iprodione_50wp": {
        "name": {"en": "Iprodione 50% WP", "hi": "इप्रोडियोन 50% WP"},
        "category": "fungicide",
        "type": "contact",
        "active_ingredient": "Iprodione",
        "chemical_group": "Dicarboximide",
        "brand_names": ["Rovral", "Chiprodione"],
        "target_diseases": ["brown_spot", "leaf_spot", "grey_mould", "sclerotinia"],
        "target_crops": ["rice", "groundnut", "tomato", "onion"],
        "dosage": {"spray": {"en": "2 g/litre water", "hi": "2 ग्राम/लीटर पानी"}, "frequency": {"en": "2-3 sprays at 10-15 day intervals", "hi": "10-15 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Good for controlling Botrytis and brown spot.", "hi": "पत्ती छिड़काव। बोट्राइटिस और भूरे धब्बे के नियंत्रण के लिए अच्छा।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Standard PPE", "Safe to most beneficial insects", "Rotate with systemic fungicides"], "hi": ["मानक सुरक्षा उपकरण", "अधिकांश लाभकारी कीटों के लिए सुरक्षित", "प्रणालीगत फफूंदनाशकों के साथ बारी-बारी"]},
        "organic_alternative": {"en": "Trichoderma harzianum, Pseudomonas fluorescens", "hi": "ट्राइकोडर्मा हार्जियानम, स्यूडोमोनास फ्लोरेसेंस"},
        "price_range": "₹500-700 per 500g",
        "shelf_life": "2 years"
    },

    "myclobutanil_10wp": {
        "name": {"en": "Myclobutanil 10% WP", "hi": "माइक्लोब्यूटानिल 10% WP"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Myclobutanil",
        "chemical_group": "Triazole",
        "brand_names": ["Systhane", "Index"],
        "target_diseases": ["powdery_mildew", "rust", "scab"],
        "target_crops": ["apple", "mango", "grape", "chilli"],
        "dosage": {"spray": {"en": "1 g/litre water", "hi": "1 ग्राम/लीटर पानी"}, "frequency": {"en": "2-3 sprays at 10-14 day intervals", "hi": "10-14 दिन के अंतराल पर 2-3 छिड़काव"}},
        "application_method": {"en": "Foliar spray. Effective against powdery mildew in fruit crops.", "hi": "पत्ती छिड़काव। फल फसलों में चूर्णिल आसिता के खिलाफ प्रभावी।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "III (Slightly Hazardous)",
        "safety_precautions": {"en": ["Standard PPE", "Rotate with non-triazole fungicides"], "hi": ["मानक सुरक्षा उपकरण", "गैर-ट्राइजोल फफूंदनाशकों के साथ बारी-बारी"]},
        "organic_alternative": {"en": "Sulphur, milk spray, baking soda + soap", "hi": "सल्फर, दूध छिड़काव, बेकिंग सोडा + साबुन"},
        "price_range": "₹400-600 per 250g",
        "shelf_life": "2 years"
    },

    "thiophanate_methyl_70wp": {
        "name": {"en": "Thiophanate Methyl 70% WP", "hi": "थियोफैनेट मिथाइल 70% WP"},
        "category": "fungicide",
        "type": "systemic",
        "active_ingredient": "Thiophanate-methyl",
        "chemical_group": "Benzimidazole",
        "brand_names": ["Topsin-M", "Roko"],
        "target_diseases": ["wilt", "root_rot", "powdery_mildew", "sclerotinia"],
        "target_crops": ["tomato", "chilli", "sugarcane", "rice", "groundnut"],
        "dosage": {"spray": {"en": "1 g/litre water", "hi": "1 ग्राम/लीटर पानी"}, "soil_drench": {"en": "1 g/litre water — drench around plant base", "hi": "1 ग्राम/लीटर पानी — पौधे के आधार के चारों ओर भिगोएं"}, "frequency": {"en": "2-3 applications at 15-day intervals", "hi": "15 दिन के अंतराल पर 2-3 बार"}},
        "application_method": {"en": "Foliar spray, soil drench, or seed treatment. Similar mode of action to Carbendazim but often better penetration.", "hi": "पत्ती छिड़काव, मिट्टी भिगोना, या बीज उपचार। कार्बेन्डाज़िम जैसी क्रिया विधि लेकिन अक्सर बेहतर प्रवेश।"},
        "pre_harvest_interval_days": 14,
        "toxicity_class": "IV (Slightly Hazardous)",
        "safety_precautions": {"en": ["Do not use consecutively with Carbendazim (cross-resistance)", "Standard PPE", "Alternate with different MOA groups"], "hi": ["कार्बेन्डाज़िम के साथ लगातार उपयोग न करें (क्रॉस-प्रतिरोध)", "मानक सुरक्षा उपकरण", "विभिन्न MOA समूहों के साथ बारी-बारी"]},
        "organic_alternative": {"en": "Trichoderma viride + Pseudomonas fluorescens", "hi": "ट्राइकोडर्मा विरिडे + स्यूडोमोनास फ्लोरेसेंस"},
        "price_range": "₹400-600 per 500g",
        "shelf_life": "2 years"
    },
}


def get_pesticide(pesticide_id: str) -> dict | None:
    """Look up a pesticide by its ID."""
    return PESTICIDES.get(pesticide_id)


def search_pesticides_by_disease(disease_keywords: list[str]) -> list[dict]:
    """Find pesticides that target given disease keywords."""
    results = []
    for pid, p in PESTICIDES.items():
        target_str = " ".join(p.get("target_diseases", [])).lower()
        if any(kw.lower() in target_str for kw in disease_keywords):
            results.append({"id": pid, **p})
    return results


def search_pesticides_by_pest(pest_keywords: list[str]) -> list[dict]:
    """Find pesticides that target given pest keywords."""
    results = []
    for pid, p in PESTICIDES.items():
        target_str = " ".join(p.get("target_pests", [])).lower()
        if any(kw.lower() in target_str for kw in pest_keywords):
            results.append({"id": pid, **p})
    return results


def search_pesticides_by_crop(crop_name: str) -> list[dict]:
    """Find pesticides registered for a given crop."""
    crop_lower = crop_name.lower()
    return [
        {"id": pid, **p}
        for pid, p in PESTICIDES.items()
        if any(crop_lower in c.lower() for c in p.get("target_crops", []))
    ]


def get_organic_pesticides() -> list[dict]:
    """Return all organic/bio pesticides."""
    return [
        {"id": pid, **p}
        for pid, p in PESTICIDES.items()
        if p["category"] in ("bio-fungicide", "bio-insecticide", "bio-pesticide", "bio-fungicide + bio-bactericide")
    ]


def get_pesticides_by_category(category: str) -> list[dict]:
    """Get pesticides by category (fungicide, insecticide, herbicide, bio-fungicide, etc.)."""
    return [
        {"id": pid, **p}
        for pid, p in PESTICIDES.items()
        if p["category"] == category.lower()
    ]
