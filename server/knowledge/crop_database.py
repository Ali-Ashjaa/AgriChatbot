from __future__ import annotations

"""
Comprehensive Crop Knowledge Database
Covers 15+ major Indian crops with bilingual (EN/HI) data.
Each crop entry includes: growing info, soil, irrigation, fertilizer, diseases, and pesticides.
"""

CROPS = {
    "wheat": {
        "name": {"en": "Wheat", "hi": "गेहूं"},
        "scientific_name": "Triticum aestivum",
        "season": {"en": "Rabi (Winter)", "hi": "रबी (सर्दी)"},
        "sowing_time": {"en": "October - December", "hi": "अक्टूबर - दिसंबर"},
        "harvest_time": {"en": "March - April", "hi": "मार्च - अप्रैल"},
        "duration_days": "120-150",
        "soil": {
            "type": {"en": "Well-drained loamy soil", "hi": "अच्छी जल निकासी वाली दोमट मिट्टी"},
            "ph_range": "6.0 - 7.5",
            "preparation": {
                "en": "Deep ploughing followed by 2-3 harrowings. Apply FYM 10-15 tonnes/hectare before last ploughing.",
                "hi": "गहरी जुताई के बाद 2-3 हैरो चलाएं। अंतिम जुताई से पहले 10-15 टन/हेक्टेयर गोबर खाद डालें।"
            }
        },
        "seed": {
            "rate": {"en": "100-125 kg/hectare", "hi": "100-125 किग्रा/हेक्टेयर"},
            "treatment": {
                "en": "Treat seeds with Vitavax Power (Carboxin 37.5% + Thiram 37.5%) @ 2.5g/kg seed",
                "hi": "बीजों को वाइटावैक्स पावर (कार्बोक्सिन 37.5% + थीरम 37.5%) @ 2.5 ग्राम/किग्रा बीज से उपचारित करें"
            },
            "spacing": {"en": "Row spacing: 20-22.5 cm, Seed depth: 4-5 cm", "hi": "पंक्ति अंतराल: 20-22.5 सेमी, बीज गहराई: 4-5 सेमी"},
            "varieties": {
                "en": ["HD-2967", "HD-3086", "PBW-550", "WH-1105", "DBW-17"],
                "hi": ["एचडी-2967", "एचडी-3086", "पीबीडब्ल्यू-550", "डब्ल्यूएच-1105", "डीबीडब्ल्यू-17"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Crown Root Initiation", "hi": "मुकुट जड़ निर्माण"}, "days": "20-25", "critical": True},
                {"stage": {"en": "Tillering", "hi": "कल्ले निकलना"}, "days": "40-45", "critical": False},
                {"stage": {"en": "Jointing", "hi": "गांठ बनना"}, "days": "60-65", "critical": True},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "80-85", "critical": True},
                {"stage": {"en": "Grain Filling", "hi": "दाना भरना"}, "days": "100-105", "critical": True},
                {"stage": {"en": "Dough Stage", "hi": "आटा अवस्था"}, "days": "115-120", "critical": False}
            ],
            "total_water": {"en": "400-450 mm", "hi": "400-450 मिमी"},
            "method": {"en": "Flood irrigation or sprinkler", "hi": "बाढ़ सिंचाई या स्प्रिंकलर"}
        },
        "fertilizer": {
            "basal": {
                "en": "120 kg N + 60 kg P₂O₅ + 40 kg K₂O per hectare. Apply full P, K and 1/2 N at sowing.",
                "hi": "120 किग्रा नाइट्रोजन + 60 किग्रा फास्फोरस + 40 किग्रा पोटाश प्रति हेक्टेयर। पूरा P, K और आधा N बुवाई के समय दें।"
            },
            "top_dressing": [
                {"en": "1/4 N at first irrigation (21 DAS)", "hi": "1/4 N पहली सिंचाई पर (21 DAS)"},
                {"en": "1/4 N at second irrigation (45 DAS)", "hi": "1/4 N दूसरी सिंचाई पर (45 DAS)"}
            ],
            "micronutrients": {
                "en": "Apply ZnSO₄ @ 25 kg/ha if zinc deficient. Foliar spray of 0.5% FeSO₄ for iron deficiency.",
                "hi": "जिंक की कमी पर ZnSO₄ @ 25 किग्रा/हेक्टेयर डालें। लोहे की कमी पर 0.5% FeSO₄ का छिड़काव करें।"
            }
        },
        "common_diseases": ["wheat_rust", "wheat_bunt", "wheat_powdery_mildew", "wheat_leaf_blight", "wheat_ear_cockle"],
        "common_pests": ["aphid", "termite", "army_worm", "pink_stem_borer"],
        "tips": {
            "en": [
                "Ensure proper seed treatment before sowing to prevent soil-borne diseases",
                "Maintain 20-22.5cm row spacing for optimal tillering",
                "Apply balanced fertilizers based on soil test results",
                "First irrigation is critical — delay causes 30-40% yield loss",
                "Harvest when grain moisture is below 20%"
            ],
            "hi": [
                "मिट्टी जनित रोगों से बचने के लिए बुवाई से पहले उचित बीज उपचार सुनिश्चित करें",
                "इष्टतम कल्लों के लिए 20-22.5 सेमी पंक्ति अंतराल बनाए रखें",
                "मिट्टी परीक्षण के आधार पर संतुलित उर्वरक डालें",
                "पहली सिंचाई महत्वपूर्ण है — देरी से 30-40% उपज हानि होती है",
                "जब दाने की नमी 20% से कम हो तब कटाई करें"
            ]
        }
    },

    "rice": {
        "name": {"en": "Rice", "hi": "चावल / धान"},
        "scientific_name": "Oryza sativa",
        "season": {"en": "Kharif (Monsoon)", "hi": "खरीफ (मानसून)"},
        "sowing_time": {"en": "June - July (transplanting)", "hi": "जून - जुलाई (रोपाई)"},
        "harvest_time": {"en": "October - November", "hi": "अक्टूबर - नवंबर"},
        "duration_days": "120-150",
        "soil": {
            "type": {"en": "Clay to clay loam with good water retention", "hi": "अच्छी जल धारण क्षमता वाली चिकनी दोमट मिट्टी"},
            "ph_range": "5.5 - 6.5",
            "preparation": {
                "en": "Puddling with 2-3 ploughings in standing water. Level the field for uniform water distribution.",
                "hi": "खड़े पानी में 2-3 जुताई के साथ गारा तैयार करें। समान पानी वितरण के लिए खेत को समतल करें।"
            }
        },
        "seed": {
            "rate": {"en": "40-50 kg/hectare (transplanting), 80-100 kg/hectare (direct seeding)", "hi": "40-50 किग्रा/हेक्टेयर (रोपाई), 80-100 किग्रा/हेक्टेयर (सीधी बुवाई)"},
            "treatment": {
                "en": "Treat with Carbendazim 50% WP @ 2g/kg seed or Tricyclazole @ 1g/kg seed",
                "hi": "कार्बेन्डाज़िम 50% WP @ 2 ग्राम/किग्रा बीज या ट्राइसाइक्लाज़ोल @ 1 ग्राम/किग्रा बीज से उपचारित करें"
            },
            "spacing": {"en": "20x15 cm (row x plant), 2-3 seedlings per hill", "hi": "20x15 सेमी (पंक्ति x पौधा), प्रति गड्ढे 2-3 पौधे"},
            "varieties": {
                "en": ["Pusa Basmati-1121", "Pusa-44", "PR-126", "Samba Mahsuri", "Swarna"],
                "hi": ["पूसा बासमती-1121", "पूसा-44", "पीआर-126", "सांबा महसूरी", "स्वर्णा"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Transplanting", "hi": "रोपाई"}, "days": "0", "critical": True},
                {"stage": {"en": "Tillering", "hi": "कल्ले निकलना"}, "days": "25-30", "critical": True},
                {"stage": {"en": "Panicle Initiation", "hi": "बाली निकलना"}, "days": "55-60", "critical": True},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "75-80", "critical": True},
                {"stage": {"en": "Grain Filling", "hi": "दाना भरना"}, "days": "90-100", "critical": True}
            ],
            "total_water": {"en": "1200-1400 mm", "hi": "1200-1400 मिमी"},
            "method": {"en": "Maintain 2-5 cm standing water. Drain 10 days before harvest. Use AWD to save 20-30% water.", "hi": "2-5 सेमी खड़ा पानी बनाए रखें। कटाई से 10 दिन पहले निकासी करें। AWD से 20-30% पानी बचाएं।"}
        },
        "fertilizer": {
            "basal": {
                "en": "120 kg N + 60 kg P₂O₅ + 60 kg K₂O per hectare. Apply full P, K and 1/3 N at transplanting.",
                "hi": "120 किग्रा N + 60 किग्रा P₂O₅ + 60 किग्रा K₂O प्रति हेक्टेयर। पूरा P, K और 1/3 N रोपाई के समय दें।"
            },
            "top_dressing": [
                {"en": "1/3 N at tillering (25-30 DAT)", "hi": "1/3 N कल्ले निकलने पर (25-30 DAT)"},
                {"en": "1/3 N at panicle initiation (55-60 DAT)", "hi": "1/3 N बाली निकलने पर (55-60 DAT)"}
            ],
            "micronutrients": {
                "en": "Apply ZnSO₄ @ 25 kg/ha at puddling. Foliar spray of 2% Urea + 1% KCl at grain filling.",
                "hi": "गारा तैयार करते समय ZnSO₄ @ 25 किग्रा/हेक्टेयर डालें। दाना भरने पर 2% यूरिया + 1% KCl का छिड़काव करें।"
            }
        },
        "common_diseases": ["rice_blast", "rice_bacterial_blight", "rice_sheath_blight", "rice_brown_spot", "rice_false_smut"],
        "common_pests": ["stem_borer", "brown_planthopper", "leaf_folder", "gall_midge"],
        "tips": {
            "en": [
                "Transplant 25-30 day old seedlings for best results",
                "Maintain 2-5cm water level during vegetative growth",
                "Use certified seeds from reliable sources",
                "Control weeds within first 30 days — critical for yield",
                "Practice alternate wetting and drying to save water"
            ],
            "hi": [
                "सर्वोत्तम परिणामों के लिए 25-30 दिन पुराने पौधों की रोपाई करें",
                "वानस्पतिक वृद्धि के दौरान 2-5 सेमी पानी का स्तर बनाए रखें",
                "विश्वसनीय स्रोतों से प्रमाणित बीजों का उपयोग करें",
                "पहले 30 दिनों में खरपतवार नियंत्रण करें — उपज के लिए महत्वपूर्ण",
                "पानी बचाने के लिए बारी-बारी से गीला और सूखा करें"
            ]
        }
    },

    "maize": {
        "name": {"en": "Maize / Corn", "hi": "मक्का"},
        "scientific_name": "Zea mays",
        "season": {"en": "Kharif & Rabi (both seasons)", "hi": "खरीफ और रबी (दोनों मौसम)"},
        "sowing_time": {"en": "Kharif: June-July, Rabi: October-November", "hi": "खरीफ: जून-जुलाई, रबी: अक्टूबर-नवंबर"},
        "harvest_time": {"en": "Kharif: Sept-Oct, Rabi: March-April", "hi": "खरीफ: सित-अक्टू, रबी: मार्च-अप्रैल"},
        "duration_days": "90-120",
        "soil": {
            "type": {"en": "Well-drained sandy loam to loam", "hi": "अच्छी जल निकासी वाली बलुई दोमट से दोमट"},
            "ph_range": "5.5 - 7.5",
            "preparation": {
                "en": "Deep ploughing + 2 harrowings + planking. Prepare raised beds in heavy soils.",
                "hi": "गहरी जुताई + 2 हैरो + पाटा। भारी मिट्टी में उठी क्यारियां बनाएं।"
            }
        },
        "seed": {
            "rate": {"en": "20-25 kg/hectare", "hi": "20-25 किग्रा/हेक्टेयर"},
            "treatment": {
                "en": "Treat with Imidacloprid 70% WS @ 10g/kg seed against shoot fly",
                "hi": "शूट फ्लाई के खिलाफ इमिडाक्लोप्रिड 70% WS @ 10 ग्राम/किग्रा बीज से उपचारित करें"
            },
            "spacing": {"en": "60x20 cm (row x plant)", "hi": "60x20 सेमी (पंक्ति x पौधा)"},
            "varieties": {
                "en": ["HQPM-1", "Vivek QPM-9", "DHM-117", "Bio-9681", "Pioneer 30V92"],
                "hi": ["एचक्यूपीएम-1", "विवेक क्यूपीएम-9", "डीएचएम-117", "बायो-9681", "पायनियर 30V92"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Knee High", "hi": "घुटने तक ऊंचाई"}, "days": "25-30", "critical": True},
                {"stage": {"en": "Tasseling", "hi": "नर पुष्प"}, "days": "45-55", "critical": True},
                {"stage": {"en": "Silking", "hi": "मादा पुष्प"}, "days": "55-65", "critical": True},
                {"stage": {"en": "Grain Filling", "hi": "दाना भरना"}, "days": "70-85", "critical": True}
            ],
            "total_water": {"en": "500-600 mm", "hi": "500-600 मिमी"},
            "method": {"en": "Furrow irrigation preferred. Avoid waterlogging.", "hi": "नाली सिंचाई बेहतर। जलभराव से बचें।"}
        },
        "fertilizer": {
            "basal": {
                "en": "150 kg N + 60 kg P₂O₅ + 40 kg K₂O per hectare. Apply full P, K and 1/3 N at sowing.",
                "hi": "150 किग्रा N + 60 किग्रा P₂O₅ + 40 किग्रा K₂O प्रति हेक्टेयर। पूरा P, K और 1/3 N बुवाई के समय।"
            },
            "top_dressing": [
                {"en": "1/3 N at knee-high stage (25-30 DAS)", "hi": "1/3 N घुटने तक ऊंचाई पर (25-30 DAS)"},
                {"en": "1/3 N at tasseling (45-50 DAS)", "hi": "1/3 N नर पुष्प निकलने पर (45-50 DAS)"}
            ],
            "micronutrients": {
                "en": "Apply ZnSO₄ @ 25 kg/ha. Foliar spray of Borax 0.2% at tasseling stage.",
                "hi": "ZnSO₄ @ 25 किग्रा/हेक्टेयर डालें। नर पुष्प अवस्था पर बोरेक्स 0.2% का छिड़काव करें।"
            }
        },
        "common_diseases": ["maize_leaf_blight", "maize_downy_mildew", "maize_stalk_rot", "maize_rust"],
        "common_pests": ["stem_borer", "fall_armyworm", "shoot_fly", "aphid"],
        "tips": {
            "en": [
                "Plant in raised beds to prevent waterlogging",
                "Tasseling and silking stages are most water-sensitive",
                "Detassel 50% male flowers for hybrid seed production",
                "Fall armyworm is a major threat — scout regularly",
                "Harvest when kernels show black layer at base"
            ],
            "hi": [
                "जलभराव रोकने के लिए उठी क्यारियों में बोएं",
                "नर और मादा पुष्प अवस्था सबसे अधिक पानी-संवेदनशील हैं",
                "संकर बीज उत्पादन के लिए 50% नर फूल हटाएं",
                "फॉल आर्मीवर्म एक बड़ा खतरा है — नियमित निगरानी करें",
                "जब दानों के आधार पर काली परत दिखे तब कटाई करें"
            ]
        }
    },

    "cotton": {
        "name": {"en": "Cotton", "hi": "कपास"},
        "scientific_name": "Gossypium hirsutum",
        "season": {"en": "Kharif (Monsoon)", "hi": "खरीफ (मानसून)"},
        "sowing_time": {"en": "April - May", "hi": "अप्रैल - मई"},
        "harvest_time": {"en": "October - January", "hi": "अक्टूबर - जनवरी"},
        "duration_days": "150-180",
        "soil": {
            "type": {"en": "Deep black cotton soil or alluvial soil", "hi": "गहरी काली मिट्टी या जलोढ़ मिट्टी"},
            "ph_range": "6.0 - 8.0",
            "preparation": {
                "en": "Deep ploughing in summer + 2-3 harrowings. Apply FYM 10 tonnes/ha.",
                "hi": "गर्मियों में गहरी जुताई + 2-3 हैरो। 10 टन/हेक्टेयर गोबर खाद डालें।"
            }
        },
        "seed": {
            "rate": {"en": "2.5-3 kg/hectare (Bt hybrid)", "hi": "2.5-3 किग्रा/हेक्टेयर (Bt हाइब्रिड)"},
            "treatment": {
                "en": "Treat with Imidacloprid 48 FS @ 5ml/kg seed + Trichoderma viride @ 10g/kg seed",
                "hi": "इमिडाक्लोप्रिड 48 FS @ 5 मिली/किग्रा बीज + ट्राइकोडर्मा विरिडे @ 10 ग्राम/किग्रा बीज से उपचारित करें"
            },
            "spacing": {"en": "90x60 cm (row x plant)", "hi": "90x60 सेमी (पंक्ति x पौधा)"},
            "varieties": {
                "en": ["Bollgard-II varieties", "RCH-2", "MECH-162", "Suraj", "Ankur-651"],
                "hi": ["बॉलगार्ड-II किस्में", "आरसीएच-2", "एमईसीएच-162", "सूरज", "अंकुर-651"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Squaring", "hi": "कली बनना"}, "days": "35-40", "critical": True},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "50-65", "critical": True},
                {"stage": {"en": "Boll Development", "hi": "टिंडे का विकास"}, "days": "70-90", "critical": True},
                {"stage": {"en": "Boll Opening", "hi": "टिंडा खुलना"}, "days": "100-120", "critical": False}
            ],
            "total_water": {"en": "700-900 mm", "hi": "700-900 मिमी"},
            "method": {"en": "Drip irrigation is most efficient. Avoid waterlogging.", "hi": "ड्रिप सिंचाई सबसे कुशल। जलभराव से बचें।"}
        },
        "fertilizer": {
            "basal": {
                "en": "150 kg N + 60 kg P₂O₅ + 60 kg K₂O per hectare for hybrids.",
                "hi": "हाइब्रिड के लिए 150 किग्रा N + 60 किग्रा P₂O₅ + 60 किग्रा K₂O प्रति हेक्टेयर।"
            },
            "top_dressing": [
                {"en": "1/3 N at squaring stage", "hi": "1/3 N कली बनने पर"},
                {"en": "1/3 N at flowering stage", "hi": "1/3 N फूल आने पर"}
            ],
            "micronutrients": {
                "en": "Foliar spray of MgSO₄ 1% + ZnSO₄ 0.5% + Borax 0.2% at flowering.",
                "hi": "फूल आने पर MgSO₄ 1% + ZnSO₄ 0.5% + बोरेक्स 0.2% का छिड़काव करें।"
            }
        },
        "common_diseases": ["cotton_bacterial_blight", "cotton_fusarium_wilt", "cotton_leaf_curl_virus", "cotton_grey_mildew"],
        "common_pests": ["bollworm", "whitefly", "jassid", "aphid", "pink_bollworm"],
        "tips": {
            "en": [
                "Plant Bt cotton to manage bollworm — maintain 20% refuge",
                "Scout for pink bollworm regularly — use pheromone traps",
                "Avoid late-season nitrogen to prevent excessive vegetative growth",
                "Maintain 20% non-Bt refuge area as per guidelines",
                "Pick cotton in 3-4 pickings as bolls open progressively"
            ],
            "hi": [
                "बॉलवर्म प्रबंधन के लिए Bt कपास लगाएं — 20% शरण बनाए रखें",
                "गुलाबी बॉलवर्म की नियमित निगरानी करें — फेरोमोन ट्रैप का उपयोग करें",
                "अत्यधिक वानस्पतिक वृद्धि रोकने के लिए देर से नाइट्रोजन देने से बचें",
                "दिशानिर्देशों के अनुसार 20% गैर-Bt शरण क्षेत्र बनाए रखें",
                "टिंडे धीरे-धीरे खुलने पर 3-4 बार में चुनाई करें"
            ]
        }
    },

    "sugarcane": {
        "name": {"en": "Sugarcane", "hi": "गन्ना"},
        "scientific_name": "Saccharum officinarum",
        "season": {"en": "Annual (planted Oct-Mar)", "hi": "वार्षिक (अक्टूबर-मार्च में बुवाई)"},
        "sowing_time": {"en": "October (autumn) or February-March (spring)", "hi": "अक्टूबर (शरद) या फरवरी-मार्च (वसंत)"},
        "harvest_time": {"en": "November - March (10-12 months)", "hi": "नवंबर - मार्च (10-12 महीने)"},
        "duration_days": "300-365",
        "soil": {
            "type": {"en": "Deep, well-drained loamy soil", "hi": "गहरी, अच्छी जल निकासी वाली दोमट मिट्टी"},
            "ph_range": "6.0 - 7.5",
            "preparation": {
                "en": "Deep ploughing + 3-4 harrowings. Make furrows 90 cm apart, 20-25 cm deep.",
                "hi": "गहरी जुताई + 3-4 हैरो। 90 सेमी अंतराल पर 20-25 सेमी गहरी नालियां बनाएं।"
            }
        },
        "seed": {
            "rate": {"en": "40,000-45,000 three-budded setts per hectare", "hi": "40,000-45,000 तीन आंख वाले टुकड़े प्रति हेक्टेयर"},
            "treatment": {
                "en": "Dip setts in Carbendazim 50% WP @ 2g/litre for 30 minutes",
                "hi": "टुकड़ों को कार्बेन्डाज़िम 50% WP @ 2 ग्राम/लीटर में 30 मिनट डुबोएं"
            },
            "spacing": {"en": "Row spacing: 75-90 cm", "hi": "पंक्ति अंतराल: 75-90 सेमी"},
            "varieties": {
                "en": ["Co-0238", "CoS-8436", "CoJ-64", "Co-86032", "CoLk-94184"],
                "hi": ["सीओ-0238", "सीओएस-8436", "सीओजे-64", "सीओ-86032", "सीओएलके-94184"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Germination", "hi": "अंकुरण"}, "days": "0-30", "critical": True},
                {"stage": {"en": "Tillering", "hi": "कल्ले निकलना"}, "days": "30-120", "critical": True},
                {"stage": {"en": "Grand Growth", "hi": "तीव्र वृद्धि"}, "days": "120-270", "critical": True},
                {"stage": {"en": "Maturity", "hi": "परिपक्वता"}, "days": "270-360", "critical": False}
            ],
            "total_water": {"en": "1800-2200 mm", "hi": "1800-2200 मिमी"},
            "method": {"en": "Furrow or drip irrigation. Stop irrigation 3-4 weeks before harvest.", "hi": "नाली या ड्रिप सिंचाई। कटाई से 3-4 सप्ताह पहले सिंचाई बंद करें।"}
        },
        "fertilizer": {
            "basal": {
                "en": "300 kg N + 80 kg P₂O₅ + 60 kg K₂O per hectare.",
                "hi": "300 किग्रा N + 80 किग्रा P₂O₅ + 60 किग्रा K₂O प्रति हेक्टेयर।"
            },
            "top_dressing": [
                {"en": "1/3 N at 6 weeks + 1/3 N at 12 weeks", "hi": "1/3 N बुवाई के 6 सप्ताह बाद + 1/3 N 12 सप्ताह बाद"},
                {"en": "Full K in 2 splits at planting and earthing up", "hi": "पूरा K 2 बार में बुवाई और मिट्टी चढ़ाने पर"}
            ],
            "micronutrients": {
                "en": "Apply FeSO₄ @ 50 kg/ha if iron deficient. ZnSO₄ @ 25 kg/ha for zinc.",
                "hi": "लोहे की कमी पर FeSO₄ @ 50 किग्रा/हेक्टेयर। जिंक के लिए ZnSO₄ @ 25 किग्रा/हेक्टेयर डालें।"
            }
        },
        "common_diseases": ["sugarcane_red_rot", "sugarcane_smut", "sugarcane_wilt", "sugarcane_leaf_scald"],
        "common_pests": ["top_borer", "stem_borer", "woolly_aphid", "pyrilla"],
        "tips": {
            "en": [
                "Use disease-free seed canes from approved nurseries",
                "Earthing up at 90-120 days prevents lodging",
                "Trash mulching conserves moisture and suppresses weeds",
                "Intercrop with potato, onion, or legumes for extra income",
                "Stop irrigation 3-4 weeks before harvest to increase sugar content"
            ],
            "hi": [
                "स्वीकृत नर्सरी से रोग-मुक्त बीज गन्ना का उपयोग करें",
                "90-120 दिनों पर मिट्टी चढ़ाने से गिरने से बचाव होता है",
                "पत्ती मल्चिंग से नमी बचती है और खरपतवार दबते हैं",
                "अतिरिक्त आय के लिए आलू, प्याज़ या दालों की अंतर-फसल लगाएं",
                "चीनी की मात्रा बढ़ाने के लिए कटाई से 3-4 सप्ताह पहले सिंचाई बंद करें"
            ]
        }
    },

    "tomato": {
        "name": {"en": "Tomato", "hi": "टमाटर"},
        "scientific_name": "Solanum lycopersicum",
        "season": {"en": "All seasons (varies by region)", "hi": "सभी मौसम (क्षेत्र के अनुसार)"},
        "sowing_time": {"en": "Rabi: Aug-Sept, Kharif: Jun-Jul, Summer: Jan-Feb", "hi": "रबी: अग-सित, खरीफ: जून-जुल, गर्मी: जन-फर"},
        "harvest_time": {"en": "60-80 days after transplanting", "hi": "रोपाई के 60-80 दिन बाद"},
        "duration_days": "90-120",
        "soil": {
            "type": {"en": "Well-drained sandy loam to loam, rich in organic matter", "hi": "अच्छी जल निकासी वाली बलुई दोमट, जैविक पदार्थ से भरपूर"},
            "ph_range": "6.0 - 7.0",
            "preparation": {
                "en": "Fine tilth with 2-3 ploughings. Apply 20-25 tonnes FYM/hectare. Raised beds for drainage.",
                "hi": "2-3 जुताई से बारीक तैयारी। 20-25 टन गोबर खाद/हेक्टेयर। जल निकासी के लिए उठी क्यारियां।"
            }
        },
        "seed": {
            "rate": {"en": "400-500g/hectare (nursery transplanting)", "hi": "400-500 ग्राम/हेक्टेयर (नर्सरी-रोपाई)"},
            "treatment": {
                "en": "Treat with Thiram @ 3g/kg seed + Trichoderma viride @ 5g/kg seed",
                "hi": "थीरम @ 3 ग्राम/किग्रा बीज + ट्राइकोडर्मा विरिडे @ 5 ग्राम/किग्रा बीज से उपचारित करें"
            },
            "spacing": {"en": "60x45 cm or 75x60 cm", "hi": "60x45 सेमी या 75x60 सेमी"},
            "varieties": {
                "en": ["Pusa Ruby", "Arka Vikas", "Pusa Rohini", "Namdhari NS-585", "Himsona"],
                "hi": ["पूसा रूबी", "अर्का विकास", "पूसा रोहिणी", "नामधारी NS-585", "हिमसोना"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "After Transplanting", "hi": "रोपाई के बाद"}, "days": "0-3", "critical": True},
                {"stage": {"en": "Vegetative Growth", "hi": "वानस्पतिक वृद्धि"}, "days": "7-10 interval", "critical": False},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "30-40", "critical": True},
                {"stage": {"en": "Fruit Setting", "hi": "फल लगना"}, "days": "40-60", "critical": True}
            ],
            "total_water": {"en": "400-600 mm", "hi": "400-600 मिमी"},
            "method": {"en": "Drip irrigation recommended. Avoid wetting foliage. Mulching helps.", "hi": "ड्रिप सिंचाई अनुशंसित। पत्तियों को गीला करने से बचें। मल्चिंग मदद करती है।"}
        },
        "fertilizer": {
            "basal": {
                "en": "150 kg N + 100 kg P₂O₅ + 100 kg K₂O per hectare.",
                "hi": "150 किग्रा N + 100 किग्रा P₂O₅ + 100 किग्रा K₂O प्रति हेक्टेयर।"
            },
            "top_dressing": [
                {"en": "1/2 N at transplanting, 1/4 N at 30 DAT, 1/4 N at 50 DAT", "hi": "आधा N रोपाई पर, 1/4 N 30 दिन बाद, 1/4 N 50 दिन बाद"},
                {"en": "Apply CaNO₃ @ 10g/litre to prevent blossom end rot", "hi": "फूल सड़न रोकने के लिए CaNO₃ @ 10 ग्राम/लीटर का छिड़काव"}
            ],
            "micronutrients": {
                "en": "Foliar spray of Boron 0.2% at flowering. Calcium spray to prevent fruit cracking.",
                "hi": "फूल आने पर बोरॉन 0.2% का छिड़काव। फल फटने से रोकने के लिए कैल्शियम का छिड़काव।"
            }
        },
        "common_diseases": ["tomato_early_blight", "tomato_late_blight", "tomato_bacterial_wilt", "tomato_leaf_curl_virus", "tomato_fusarium_wilt"],
        "common_pests": ["whitefly", "fruit_borer", "leaf_miner", "aphid", "nematode"],
        "tips": {
            "en": [
                "Stake or cage plants for better air circulation and fruit quality",
                "Remove suckers below first flower cluster for indeterminate varieties",
                "Mulch with straw to conserve moisture and prevent soil splash",
                "Avoid overhead irrigation — drip is best to prevent foliar diseases",
                "Harvest at breaker stage for longer shelf life during transport"
            ],
            "hi": [
                "बेहतर हवा संचार और फल गुणवत्ता के लिए पौधों को सहारा दें",
                "अनिश्चित किस्मों में पहले फूल गुच्छे के नीचे की शाखाएं हटाएं",
                "नमी बचाने और मिट्टी के छींटे रोकने के लिए पुआल से मल्चिंग करें",
                "ऊपर से सिंचाई से बचें — पत्ती रोगों से बचने के लिए ड्रिप सबसे अच्छी",
                "परिवहन में लंबी शेल्फ लाइफ के लिए ब्रेकर अवस्था में तुड़ाई करें"
            ]
        }
    },

    "potato": {
        "name": {"en": "Potato", "hi": "आलू"},
        "scientific_name": "Solanum tuberosum",
        "season": {"en": "Rabi (Winter)", "hi": "रबी (सर्दी)"},
        "sowing_time": {"en": "October - November", "hi": "अक्टूबर - नवंबर"},
        "harvest_time": {"en": "January - March", "hi": "जनवरी - मार्च"},
        "duration_days": "80-120",
        "soil": {
            "type": {"en": "Well-drained sandy loam, loose and friable", "hi": "अच्छी जल निकासी वाली बलुई दोमट, ढीली और भुरभुरी"},
            "ph_range": "5.0 - 6.5",
            "preparation": {
                "en": "Deep ploughing + 3-4 harrowings for fine tilth. Make ridges 60cm apart.",
                "hi": "गहरी जुताई + 3-4 हैरो बारीक तैयारी के लिए। 60 सेमी अंतराल पर मेड़ बनाएं।"
            }
        },
        "seed": {
            "rate": {"en": "25-30 quintals/hectare (whole or cut tubers)", "hi": "25-30 क्विंटल/हेक्टेयर (पूरे या कटे कंद)"},
            "treatment": {
                "en": "Treat cut tubers with Mancozeb 75% WP @ 2.5g/litre dip for 10 minutes",
                "hi": "कटे कंदों को मैंकोजेब 75% WP @ 2.5 ग्राम/लीटर में 10 मिनट डुबोएं"
            },
            "spacing": {"en": "60x20 cm (ridge x tuber), 5-7 cm deep", "hi": "60x20 सेमी (मेड़ x कंद), 5-7 सेमी गहरा"},
            "varieties": {
                "en": ["Kufri Jyoti", "Kufri Pukhraj", "Kufri Bahar", "Kufri Sindhuri", "Kufri Chandramukhi"],
                "hi": ["कुफरी ज्योति", "कुफरी पुखराज", "कुफरी बहार", "कुफरी सिंदूरी", "कुफरी चंद्रमुखी"]
            }
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "After Planting", "hi": "बुवाई के बाद"}, "days": "3-5", "critical": True},
                {"stage": {"en": "Stolon Formation", "hi": "स्टोलन बनना"}, "days": "25-30", "critical": True},
                {"stage": {"en": "Tuber Bulking", "hi": "कंद बढ़ना"}, "days": "45-65", "critical": True},
                {"stage": {"en": "Maturity", "hi": "परिपक्वता"}, "days": "70-80", "critical": False}
            ],
            "total_water": {"en": "350-500 mm", "hi": "350-500 मिमी"},
            "method": {"en": "Furrow irrigation. Stop 10-15 days before harvest.", "hi": "नाली सिंचाई। कटाई से 10-15 दिन पहले बंद करें।"}
        },
        "fertilizer": {
            "basal": {
                "en": "180 kg N + 80 kg P₂O₅ + 100 kg K₂O per hectare.",
                "hi": "180 किग्रा N + 80 किग्रा P₂O₅ + 100 किग्रा K₂O प्रति हेक्टेयर।"
            },
            "top_dressing": [
                {"en": "2/3 N + full P + full K at planting, 1/3 N at earthing up (30 DAP)", "hi": "2/3 N + पूरा P + पूरा K बुवाई पर, 1/3 N मिट्टी चढ़ाने पर (30 DAP)"}
            ],
            "micronutrients": {
                "en": "Apply ZnSO₄ @ 25 kg/ha + Borax @ 10 kg/ha if deficient.",
                "hi": "कमी होने पर ZnSO₄ @ 25 किग्रा/हेक्टेयर + बोरेक्स @ 10 किग्रा/हेक्टेयर डालें।"
            }
        },
        "common_diseases": ["potato_late_blight", "potato_early_blight", "potato_black_scurf", "potato_common_scab", "potato_bacterial_wilt"],
        "common_pests": ["potato_tuber_moth", "aphid", "whitefly", "cut_worm"],
        "tips": {
            "en": [
                "Use certified disease-free seed tubers",
                "Earth up at 30 and 45 days to prevent greening of tubers",
                "Late blight is the most destructive — spray preventively in foggy weather",
                "Dehaulm (cut the vines) 10-15 days before harvest for skin hardening",
                "Store in cold storage at 2-4°C for table use, 10-12°C for seed"
            ],
            "hi": [
                "प्रमाणित रोग-मुक्त बीज कंदों का उपयोग करें",
                "कंदों के हरे होने से रोकने के लिए 30 और 45 दिनों पर मिट्टी चढ़ाएं",
                "लेट ब्लाइट सबसे विनाशकारी है — कोहरे के मौसम में निवारक छिड़काव करें",
                "त्वचा सख्त करने के लिए कटाई से 10-15 दिन पहले बेलें काटें (डिहॉल्मिंग)",
                "खाने के लिए 2-4°C और बीज के लिए 10-12°C पर शीत भंडारण करें"
            ]
        }
    },

    "onion": {
        "name": {"en": "Onion", "hi": "प्याज"},
        "scientific_name": "Allium cepa",
        "season": {"en": "Rabi & Kharif", "hi": "रबी और खरीफ"},
        "sowing_time": {"en": "Rabi: Oct-Nov (nursery), Kharif: May-Jun", "hi": "रबी: अक्टू-नव (नर्सरी), खरीफ: मई-जून"},
        "harvest_time": {"en": "Rabi: Mar-Apr, Kharif: Oct-Nov", "hi": "रबी: मार्च-अप्रैल, खरीफ: अक्टू-नव"},
        "duration_days": "120-150",
        "soil": {
            "type": {"en": "Well-drained sandy loam to clay loam", "hi": "अच्छी जल निकासी वाली बलुई दोमट से चिकनी दोमट"},
            "ph_range": "6.0 - 7.0",
            "preparation": {"en": "Fine tilth with raised beds. Apply 20 tonnes FYM/hectare.", "hi": "उठी क्यारियों के साथ बारीक तैयारी। 20 टन गोबर खाद/हेक्टेयर।"}
        },
        "seed": {
            "rate": {"en": "8-10 kg/hectare (nursery transplanting)", "hi": "8-10 किग्रा/हेक्टेयर (नर्सरी रोपाई)"},
            "treatment": {"en": "Treat with Thiram @ 3g/kg seed", "hi": "थीरम @ 3 ग्राम/किग्रा बीज से उपचारित करें"},
            "spacing": {"en": "15x10 cm on flat beds or ridges", "hi": "समतल क्यारियों या मेड़ों पर 15x10 सेमी"},
            "varieties": {"en": ["Pusa Red", "Nasik Red", "Agrifound Dark Red", "Arka Kalyan", "Bhima Shakti"], "hi": ["पूसा रेड", "नासिक रेड", "एग्रीफाउंड डार्क रेड", "अर्का कल्याण", "भीमा शक्ति"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "After Transplanting", "hi": "रोपाई के बाद"}, "days": "0-3", "critical": True},
                {"stage": {"en": "Bulb Formation", "hi": "कंद बनना"}, "days": "45-75", "critical": True},
                {"stage": {"en": "Maturity", "hi": "परिपक्वता"}, "days": "90-110", "critical": False}
            ],
            "total_water": {"en": "350-550 mm", "hi": "350-550 मिमी"},
            "method": {"en": "Light, frequent irrigation. Stop 10 days before harvest.", "hi": "हल्की, बार-बार सिंचाई। कटाई से 10 दिन पहले बंद करें।"}
        },
        "fertilizer": {
            "basal": {"en": "110 kg N + 40 kg P₂O₅ + 60 kg K₂O per hectare.", "hi": "110 किग्रा N + 40 किग्रा P₂O₅ + 60 किग्रा K₂O प्रति हेक्टेयर।"},
            "top_dressing": [{"en": "1/2 N at transplanting, 1/4 N at 30 DAT, 1/4 N at 45 DAT", "hi": "आधा N रोपाई पर, 1/4 N 30 दिन बाद, 1/4 N 45 दिन बाद"}],
            "micronutrients": {"en": "Sulphur @ 30 kg/ha improves pungency and storage.", "hi": "गंध और भंडारण सुधारने के लिए सल्फर @ 30 किग्रा/हेक्टेयर।"}
        },
        "common_diseases": ["onion_purple_blotch", "onion_stemphylium_blight", "onion_basal_rot", "onion_downy_mildew"],
        "common_pests": ["thrips", "onion_fly", "cut_worm"],
        "tips": {
            "en": [
                "Transplant 6-8 week old seedlings",
                "Thrips are the #1 pest — spray Fipronil at early stage",
                "Cure onions in shade for 7-10 days before storage",
                "Stop irrigation when 50% tops fall over",
                "Don't apply nitrogen after bulb formation"
            ],
            "hi": [
                "6-8 सप्ताह पुराने पौधों की रोपाई करें",
                "थ्रिप्स #1 कीट हैं — प्रारंभिक अवस्था में फिप्रोनिल का छिड़काव करें",
                "भंडारण से पहले प्याज को छाया में 7-10 दिन सुखाएं",
                "जब 50% पत्तियां गिर जाएं तो सिंचाई बंद करें",
                "कंद बनने के बाद नाइट्रोजन न दें"
            ]
        }
    },

    "mustard": {
        "name": {"en": "Mustard / Rapeseed", "hi": "सरसों"},
        "scientific_name": "Brassica juncea",
        "season": {"en": "Rabi (Winter)", "hi": "रबी (सर्दी)"},
        "sowing_time": {"en": "October - November", "hi": "अक्टूबर - नवंबर"},
        "harvest_time": {"en": "February - March", "hi": "फरवरी - मार्च"},
        "duration_days": "110-140",
        "soil": {
            "type": {"en": "Light loam to sandy loam", "hi": "हल्की दोमट से बलुई दोमट"},
            "ph_range": "6.0 - 7.5",
            "preparation": {"en": "Fine tilth with 2-3 ploughings. Ensure good moisture at sowing.", "hi": "2-3 जुताई से बारीक तैयारी। बुवाई के समय अच्छी नमी सुनिश्चित करें।"}
        },
        "seed": {
            "rate": {"en": "4-5 kg/hectare", "hi": "4-5 किग्रा/हेक्टेयर"},
            "treatment": {"en": "Treat with Metalaxyl + Mancozeb @ 6g/kg seed", "hi": "मेटालैक्सिल + मैंकोजेब @ 6 ग्राम/किग्रा बीज से उपचारित करें"},
            "spacing": {"en": "30x10 cm (row x plant)", "hi": "30x10 सेमी (पंक्ति x पौधा)"},
            "varieties": {"en": ["Pusa Bold", "RH-749", "NRCHB-101", "Maya", "Pusa Mustard-28"], "hi": ["पूसा बोल्ड", "आरएच-749", "एनआरसीएचबी-101", "माया", "पूसा सरसों-28"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Pre-flowering", "hi": "फूल से पहले"}, "days": "30-35", "critical": True},
                {"stage": {"en": "Pod Formation", "hi": "फली बनना"}, "days": "60-65", "critical": True}
            ],
            "total_water": {"en": "200-300 mm", "hi": "200-300 मिमी"},
            "method": {"en": "2-3 irrigations usually sufficient. Critical at flowering.", "hi": "2-3 सिंचाई आमतौर पर पर्याप्त। फूल पर सबसे महत्वपूर्ण।"}
        },
        "fertilizer": {
            "basal": {"en": "80 kg N + 40 kg P₂O₅ + 40 kg K₂O + 40 kg S per hectare.", "hi": "80 किग्रा N + 40 किग्रा P₂O₅ + 40 किग्रा K₂O + 40 किग्रा S प्रति हेक्टेयर।"},
            "top_dressing": [{"en": "1/2 N at sowing, 1/2 N at first irrigation", "hi": "आधा N बुवाई पर, आधा N पहली सिंचाई पर"}],
            "micronutrients": {"en": "Sulphur is critical for oil content — apply Gypsum @ 200 kg/ha.", "hi": "तेल की मात्रा के लिए सल्फर महत्वपूर्ण — जिप्सम @ 200 किग्रा/हेक्टेयर डालें।"}
        },
        "common_diseases": ["mustard_alternaria_blight", "mustard_white_rust", "mustard_downy_mildew", "mustard_sclerotinia_rot"],
        "common_pests": ["mustard_aphid", "painted_bug", "saw_fly"],
        "tips": {
            "en": [
                "Timely sowing (Oct 15-25) is key for good yields",
                "Mustard aphid is most destructive — spray when 50+ per plant",
                "Sulphur application increases oil content by 2-3%",
                "Intercrop with wheat or chickpea for better returns",
                "Harvest when 75% pods turn yellow-brown"
            ],
            "hi": [
                "समय पर बुवाई (अक्टू 15-25) अच्छी उपज की कुंजी है",
                "सरसों का माहूं सबसे विनाशकारी — 50+ प्रति पौधे पर छिड़काव करें",
                "सल्फर देने से तेल की मात्रा 2-3% बढ़ती है",
                "बेहतर लाभ के लिए गेहूं या चने के साथ अंतर-फसल लगाएं",
                "जब 75% फलियां पीली-भूरी हों तब कटाई करें"
            ]
        }
    },

    "chickpea": {
        "name": {"en": "Chickpea / Gram", "hi": "चना"},
        "scientific_name": "Cicer arietinum",
        "season": {"en": "Rabi (Winter)", "hi": "रबी (सर्दी)"},
        "sowing_time": {"en": "October - November", "hi": "अक्टूबर - नवंबर"},
        "harvest_time": {"en": "February - March", "hi": "फरवरी - मार्च"},
        "duration_days": "100-130",
        "soil": {
            "type": {"en": "Well-drained light to medium soils", "hi": "अच्छी जल निकासी वाली हल्की से मध्यम मिट्टी"},
            "ph_range": "6.0 - 8.0",
            "preparation": {"en": "Fine tilth with 2-3 ploughings. Avoid heavy, waterlogged soils.", "hi": "2-3 जुताई से बारीक तैयारी। भारी, जलभराव वाली मिट्टी से बचें।"}
        },
        "seed": {
            "rate": {"en": "75-100 kg/hectare (desi), 100-120 kg/hectare (kabuli)", "hi": "75-100 किग्रा/हेक्टेयर (देसी), 100-120 किग्रा/हेक्टेयर (काबुली)"},
            "treatment": {"en": "Rhizobium + PSB inoculation + Trichoderma @ 5g/kg seed", "hi": "राइज़ोबियम + PSB टीकाकरण + ट्राइकोडर्मा @ 5 ग्राम/किग्रा बीज"},
            "spacing": {"en": "30x10 cm (row x plant)", "hi": "30x10 सेमी (पंक्ति x पौधा)"},
            "varieties": {"en": ["Pusa-256", "JG-11", "KAK-2", "GNG-1581", "JG-16"], "hi": ["पूसा-256", "जेजी-11", "केएके-2", "जीएनजी-1581", "जेजी-16"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Pre-flowering", "hi": "फूल से पहले"}, "days": "40-45", "critical": True},
                {"stage": {"en": "Pod Filling", "hi": "फली भरना"}, "days": "65-75", "critical": True}
            ],
            "total_water": {"en": "150-250 mm", "hi": "150-250 मिमी"},
            "method": {"en": "Light irrigation only. Excess water is harmful. Sprinkler works well.", "hi": "केवल हल्की सिंचाई। अधिक पानी हानिकारक। स्प्रिंकलर अच्छा काम करता है।"}
        },
        "fertilizer": {
            "basal": {"en": "20 kg N + 40 kg P₂O₅ + 20 kg K₂O per hectare (as starter dose). Being a legume, chickpea fixes its own nitrogen.", "hi": "20 किग्रा N + 40 किग्रा P₂O₅ + 20 किग्रा K₂O प्रति हेक्टेयर (स्टार्टर खुराक)। दलहन होने के कारण चना अपना नाइट्रोजन स्वयं बनाता है।"},
            "top_dressing": [{"en": "No nitrogen top dressing needed", "hi": "नाइट्रोजन टॉप ड्रेसिंग की आवश्यकता नहीं"}],
            "micronutrients": {"en": "Apply ZnSO₄ @ 25 kg/ha + Sulphur @ 20 kg/ha.", "hi": "ZnSO₄ @ 25 किग्रा/हेक्टेयर + सल्फर @ 20 किग्रा/हेक्टेयर डालें।"}
        },
        "common_diseases": ["chickpea_fusarium_wilt", "chickpea_ascochyta_blight", "chickpea_botrytis_grey_mould", "chickpea_collar_rot"],
        "common_pests": ["pod_borer", "cut_worm", "semi_looper"],
        "tips": {
            "en": [
                "Use wilt-resistant varieties in wilt-prone areas",
                "Seed inoculation with Rhizobium eliminates N fertilizer need",
                "Pod borer (Helicoverpa) is the #1 enemy — use NPV/HaNPV",
                "Avoid excessive irrigation — causes root rot",
                "Harvest when 80% pods turn golden brown"
            ],
            "hi": [
                "उकठा-प्रवण क्षेत्रों में उकठा-प्रतिरोधी किस्में उगाएं",
                "राइज़ोबियम से बीज टीकाकरण N उर्वरक की आवश्यकता समाप्त करता है",
                "फली छेदक (हेलीकोवर्पा) #1 शत्रु — NPV/HaNPV का उपयोग करें",
                "अत्यधिक सिंचाई से बचें — जड़ सड़न होती है",
                "जब 80% फलियां सुनहरी भूरी हों तब कटाई करें"
            ]
        }
    },

    "soybean": {
        "name": {"en": "Soybean", "hi": "सोयाबीन"},
        "scientific_name": "Glycine max",
        "season": {"en": "Kharif (Monsoon)", "hi": "खरीफ (मानसून)"},
        "sowing_time": {"en": "June - July (with onset of monsoon)", "hi": "जून - जुलाई (मानसून के साथ)"},
        "harvest_time": {"en": "September - October", "hi": "सितंबर - अक्टूबर"},
        "duration_days": "85-120",
        "soil": {
            "type": {"en": "Well-drained loam to clay loam", "hi": "अच्छी जल निकासी वाली दोमट से चिकनी दोमट"},
            "ph_range": "6.0 - 7.5",
            "preparation": {"en": "Fine tilth with summer ploughing. Broad bed and furrow system recommended.", "hi": "गर्मियों की जुताई के साथ बारीक तैयारी। चौड़ी क्यारी और नाली प्रणाली अनुशंसित।"}
        },
        "seed": {
            "rate": {"en": "65-75 kg/hectare", "hi": "65-75 किग्रा/हेक्टेयर"},
            "treatment": {"en": "Thiram + Carboxin @ 3g/kg + Rhizobium + PSB inoculation", "hi": "थीरम + कार्बोक्सिन @ 3 ग्राम/किग्रा + राइज़ोबियम + PSB टीकाकरण"},
            "spacing": {"en": "30-45x5 cm (row x plant)", "hi": "30-45x5 सेमी (पंक्ति x पौधा)"},
            "varieties": {"en": ["JS-9560", "JS-2069", "NRC-37", "MACS-1188", "JS-9305"], "hi": ["जेएस-9560", "जेएस-2069", "एनआरसी-37", "मैक्स-1188", "जेएस-9305"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "35-40", "critical": True},
                {"stage": {"en": "Pod Filling", "hi": "फली भरना"}, "days": "55-70", "critical": True}
            ],
            "total_water": {"en": "400-450 mm (mostly from rain)", "hi": "400-450 मिमी (ज्यादातर बारिश से)"},
            "method": {"en": "Usually rainfed. Give life-saving irrigation if dry spell >15 days during flowering.", "hi": "आमतौर पर वर्षा आधारित। फूल आने के दौरान >15 दिन सूखा हो तो जीवनरक्षक सिंचाई दें।"}
        },
        "fertilizer": {
            "basal": {"en": "20 kg N + 60 kg P₂O₅ + 30 kg K₂O + 20 kg S per hectare.", "hi": "20 किग्रा N + 60 किग्रा P₂O₅ + 30 किग्रा K₂O + 20 किग्रा S प्रति हेक्टेयर।"},
            "top_dressing": [{"en": "Foliar spray of 2% DAP + 0.5% ZnSO₄ at pod filling", "hi": "फली भरने पर 2% DAP + 0.5% ZnSO₄ का छिड़काव"}],
            "micronutrients": {"en": "Sulphur and Zinc are critical. Apply as basal.", "hi": "सल्फर और जिंक महत्वपूर्ण। बेसल में दें।"}
        },
        "common_diseases": ["soybean_rust", "soybean_yellow_mosaic", "soybean_charcoal_rot", "soybean_collar_rot"],
        "common_pests": ["girdle_beetle", "stem_fly", "whitefly", "blue_beetle", "defoliators"],
        "tips": {
            "en": [
                "Timely sowing is everything — sow within first 2 weeks of monsoon",
                "Inoculate with Bradyrhizobium japonicum for nitrogen fixation",
                "Girdle beetle is unique to soybean — nip infested plants",
                "Practice broad bed furrow (BBF) system to handle excess rainfall",
                "Harvest at 15-16% moisture when leaves drop and pods turn brown"
            ],
            "hi": [
                "समय पर बुवाई सब कुछ है — मानसून के पहले 2 सप्ताह में बोएं",
                "नाइट्रोजन स्थिरीकरण के लिए ब्रैडीराइज़ोबियम जैपोनिकम से टीकाकरण करें",
                "गर्डल बीटल सोयाबीन में अनोखा है — प्रभावित पौधे तोड़ दें",
                "अतिरिक्त बारिश से निपटने के लिए चौड़ी क्यारी नाली (BBF) प्रणाली अपनाएं",
                "15-16% नमी पर कटाई करें जब पत्तियां गिरें और फलियां भूरी हों"
            ]
        }
    },

    "groundnut": {
        "name": {"en": "Groundnut / Peanut", "hi": "मूंगफली"},
        "scientific_name": "Arachis hypogaea",
        "season": {"en": "Kharif & Summer", "hi": "खरीफ और गर्मी"},
        "sowing_time": {"en": "Kharif: June-July, Summer: Jan-Feb", "hi": "खरीफ: जून-जुलाई, गर्मी: जन-फर"},
        "harvest_time": {"en": "Kharif: Oct-Nov, Summer: May-Jun", "hi": "खरीफ: अक्टू-नव, गर्मी: मई-जून"},
        "duration_days": "100-130",
        "soil": {
            "type": {"en": "Well-drained sandy loam to loam, light-textured", "hi": "अच्छी जल निकासी वाली बलुई दोमट, हल्की बनावट"},
            "ph_range": "5.5 - 7.0",
            "preparation": {"en": "Fine tilth is essential for peg penetration. Deep ploughing + 2-3 harrowings.", "hi": "पेग प्रवेश के लिए बारीक तैयारी आवश्यक। गहरी जुताई + 2-3 हैरो।"}
        },
        "seed": {
            "rate": {"en": "80-100 kg kernels/hectare (bunch), 60-70 kg (spreading)", "hi": "80-100 किग्रा दाने/हेक्टेयर (गुच्छा), 60-70 किग्रा (फैलने वाली)"},
            "treatment": {"en": "Thiram + Carbendazim @ 2+1 g/kg seed + Rhizobium inoculation", "hi": "थीरम + कार्बेन्डाज़िम @ 2+1 ग्राम/किग्रा बीज + राइज़ोबियम टीकाकरण"},
            "spacing": {"en": "30x10 cm (bunch), 45x15 cm (spreading)", "hi": "30x10 सेमी (गुच्छा), 45x15 सेमी (फैलने वाली)"},
            "varieties": {"en": ["TG-37A", "GG-20", "TAG-24", "ICGV-91114", "Kadiri-6"], "hi": ["टीजी-37ए", "जीजी-20", "टीएजी-24", "आईसीजीवी-91114", "कादिरी-6"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "30-40", "critical": True},
                {"stage": {"en": "Pegging", "hi": "पेग बनना"}, "days": "45-55", "critical": True},
                {"stage": {"en": "Pod Development", "hi": "फली विकास"}, "days": "60-80", "critical": True}
            ],
            "total_water": {"en": "400-500 mm", "hi": "400-500 मिमी"},
            "method": {"en": "Light, frequent irrigation. Avoid heavy irrigation at pegging.", "hi": "हल्की, बार-बार सिंचाई। पेग बनने पर भारी सिंचाई से बचें।"}
        },
        "fertilizer": {
            "basal": {"en": "20 kg N + 40 kg P₂O₅ + 40 kg K₂O per hectare. Gypsum @ 500 kg/ha at pegging.", "hi": "20 किग्रा N + 40 किग्रा P₂O₅ + 40 किग्रा K₂O प्रति हेक्टेयर। पेग बनने पर जिप्सम @ 500 किग्रा/हेक्टेयर।"},
            "top_dressing": [{"en": "Gypsum @ 500 kg/ha at 40-45 DAS (pegging)", "hi": "जिप्सम @ 500 किग्रा/हेक्टेयर 40-45 DAS पर (पेग बनना)"}],
            "micronutrients": {"en": "Calcium is critical via gypsum. Iron spray 0.5% FeSO₄ if deficient.", "hi": "जिप्सम से कैल्शियम महत्वपूर्ण। कमी पर 0.5% FeSO₄ का छिड़काव।"}
        },
        "common_diseases": ["groundnut_tikka_disease", "groundnut_collar_rot", "groundnut_rust", "groundnut_stem_rot"],
        "common_pests": ["aphid", "jassid", "leaf_miner", "tobacco_caterpillar", "white_grub"],
        "tips": {
            "en": [
                "Apply gypsum at pegging for better pod filling and oil content",
                "Fine soil tilth is crucial — pegs need to penetrate easily",
                "Last irrigation 10-15 days before harvest",
                "Avoid late-season cultivation that damages pegs",
                "Dry pods to 8-10% moisture for safe storage"
            ],
            "hi": [
                "बेहतर फली भरने और तेल के लिए पेग बनने पर जिप्सम दें",
                "मिट्टी का बारीक होना महत्वपूर्ण — पेग आसानी से प्रवेश करें",
                "कटाई से 10-15 दिन पहले अंतिम सिंचाई",
                "देर से जुताई से बचें जो पेगों को नुकसान पहुंचाती है",
                "सुरक्षित भंडारण के लिए फलियों को 8-10% नमी तक सुखाएं"
            ]
        }
    },

    "chilli": {
        "name": {"en": "Chilli / Hot Pepper", "hi": "मिर्च"},
        "scientific_name": "Capsicum annuum",
        "season": {"en": "Kharif & Rabi", "hi": "खरीफ और रबी"},
        "sowing_time": {"en": "Kharif: May-Jun, Rabi: Sep-Oct", "hi": "खरीफ: मई-जून, रबी: सित-अक्टू"},
        "harvest_time": {"en": "90-120 days after transplanting", "hi": "रोपाई के 90-120 दिन बाद"},
        "duration_days": "150-180",
        "soil": {
            "type": {"en": "Well-drained, fertile loam with good organic matter", "hi": "अच्छी जल निकासी वाली, उपजाऊ, जैविक पदार्थ से भरपूर दोमट"},
            "ph_range": "6.0 - 7.0",
            "preparation": {"en": "Fine tilth on raised beds. Apply 15-20 tonnes FYM/ha.", "hi": "उठी क्यारियों पर बारीक तैयारी। 15-20 टन गोबर खाद/हेक्टेयर।"}
        },
        "seed": {
            "rate": {"en": "750g-1 kg/hectare (through nursery)", "hi": "750 ग्राम-1 किग्रा/हेक्टेयर (नर्सरी द्वारा)"},
            "treatment": {"en": "Treat with Trichoderma viride @ 5g/kg + Imidacloprid @ 5g/kg seed", "hi": "ट्राइकोडर्मा विरिडे @ 5 ग्राम/किग्रा + इमिडाक्लोप्रिड @ 5 ग्राम/किग्रा बीज से उपचारित करें"},
            "spacing": {"en": "60x45 cm or 75x60 cm", "hi": "60x45 सेमी या 75x60 सेमी"},
            "varieties": {"en": ["Pusa Jwala", "Kashmiri Chilli", "Byadagi", "Guntur Sannam", "Arka Lohit"], "hi": ["पूसा ज्वाला", "कश्मीरी मिर्च", "ब्याडगी", "गुंटूर सन्नम", "अर्का लोहित"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "After Transplanting", "hi": "रोपाई के बाद"}, "days": "0-3", "critical": True},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "35-50", "critical": True},
                {"stage": {"en": "Fruit Development", "hi": "फल विकास"}, "days": "50-90", "critical": True}
            ],
            "total_water": {"en": "600-750 mm", "hi": "600-750 मिमी"},
            "method": {"en": "Drip irrigation best. Avoid waterlogging — causes wilting.", "hi": "ड्रिप सिंचाई सबसे अच्छी। जलभराव से बचें — मुरझाने का कारण।"}
        },
        "fertilizer": {
            "basal": {"en": "120 kg N + 60 kg P₂O₅ + 50 kg K₂O per hectare.", "hi": "120 किग्रा N + 60 किग्रा P₂O₅ + 50 किग्रा K₂O प्रति हेक्टेयर।"},
            "top_dressing": [
                {"en": "1/2 N at transplanting, 1/4 N at 30 DAT, 1/4 N at 60 DAT", "hi": "आधा N रोपाई पर, 1/4 N 30 दिन बाद, 1/4 N 60 दिन बाद"}
            ],
            "micronutrients": {"en": "Foliar spray of Boron 0.2% + ZnSO₄ 0.5% at flowering.", "hi": "फूल आने पर बोरॉन 0.2% + ZnSO₄ 0.5% का छिड़काव।"}
        },
        "common_diseases": ["chilli_anthracnose", "chilli_bacterial_wilt", "chilli_leaf_curl_virus", "chilli_powdery_mildew", "chilli_damping_off"],
        "common_pests": ["thrips", "mite", "fruit_borer", "aphid", "whitefly"],
        "tips": {
            "en": [
                "Thrips + mites cause leaf curling — often confused with virus",
                "Anthracnose (fruit rot) is worst in rainy season — spray Mancozeb preventively",
                "Mulching with black plastic reduces weeds and conserves moisture",
                "Pinch off first few flowers for stronger plant structure",
                "Dry red chillies to 10% moisture under shade for best color"
            ],
            "hi": [
                "थ्रिप्स + माइट पत्ती मरोड़ का कारण — अक्सर वायरस से भ्रमित",
                "एन्थ्राक्नोज (फल सड़न) बारिश में सबसे खराब — मैंकोजेब का निवारक छिड़काव करें",
                "काली प्लास्टिक मल्चिंग से खरपतवार कम और नमी बचती है",
                "मजबूत पौधे के लिए पहले कुछ फूल तोड़ दें",
                "बेहतर रंग के लिए लाल मिर्च को छाया में 10% नमी तक सुखाएं"
            ]
        }
    },

    "banana": {
        "name": {"en": "Banana", "hi": "केला"},
        "scientific_name": "Musa spp.",
        "season": {"en": "Year-round (planted Feb-Mar or Jun-Jul)", "hi": "साल भर (फर-मार्च या जून-जुलाई में रोपाई)"},
        "sowing_time": {"en": "February-March or June-July", "hi": "फरवरी-मार्च या जून-जुलाई"},
        "harvest_time": {"en": "11-14 months after planting", "hi": "रोपाई के 11-14 महीने बाद"},
        "duration_days": "330-420",
        "soil": {
            "type": {"en": "Deep, well-drained, fertile loam to clay loam", "hi": "गहरी, अच्छी जल निकासी वाली, उपजाऊ दोमट से चिकनी दोमट"},
            "ph_range": "6.0 - 7.5",
            "preparation": {"en": "Dig pits 45x45x45 cm. Fill with FYM + Neem cake + top soil.", "hi": "45x45x45 सेमी गड्ढे खोदें। गोबर खाद + नीम खली + ऊपरी मिट्टी से भरें।"}
        },
        "seed": {
            "rate": {"en": "1,600-2,500 suckers/tissue culture plants per hectare", "hi": "1,600-2,500 सकर्स/टिश्यू कल्चर पौधे प्रति हेक्टेयर"},
            "treatment": {"en": "Dip suckers in Chlorpyrifos 2.5ml/L + Carbendazim 2g/L for 30 minutes", "hi": "सकर्स को क्लोरपायरीफॉस 2.5 मिली/लीटर + कार्बेन्डाज़िम 2 ग्राम/लीटर में 30 मिनट डुबोएं"},
            "spacing": {"en": "1.8x1.8 m or 2.1x2.1 m", "hi": "1.8x1.8 मी या 2.1x2.1 मी"},
            "varieties": {"en": ["Grand Naine", "Robusta", "Rasthali", "Poovan", "Red Banana"], "hi": ["ग्रैंड नाइन", "रोबस्टा", "रस्थली", "पूवन", "लाल केला"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Vegetative Phase", "hi": "वानस्पतिक अवस्था"}, "days": "0-200", "critical": True},
                {"stage": {"en": "Flowering", "hi": "फूल आना"}, "days": "200-250", "critical": True},
                {"stage": {"en": "Bunch Development", "hi": "गुच्छा विकास"}, "days": "250-350", "critical": True}
            ],
            "total_water": {"en": "1,800-2,000 mm", "hi": "1,800-2,000 मिमी"},
            "method": {"en": "Drip irrigation saves 40% water. 10-15 litres/plant/day.", "hi": "ड्रिप सिंचाई से 40% पानी बचता है। 10-15 लीटर/पौधा/दिन।"}
        },
        "fertilizer": {
            "basal": {"en": "200g N + 60g P₂O₅ + 300g K₂O per plant (split into monthly doses).", "hi": "200 ग्राम N + 60 ग्राम P₂O₅ + 300 ग्राम K₂O प्रति पौधा (मासिक खुराकों में बांटें)।"},
            "top_dressing": [{"en": "Monthly applications of N and K through drip fertigation", "hi": "ड्रिप फर्टिगेशन द्वारा मासिक N और K दें"}],
            "micronutrients": {"en": "Apply FeSO₄ 10g + ZnSO₄ 10g + Borax 5g per plant at 3, 5, 7 months.", "hi": "3, 5, 7 महीनों पर प्रति पौधा FeSO₄ 10 ग्राम + ZnSO₄ 10 ग्राम + बोरेक्स 5 ग्राम दें।"}
        },
        "common_diseases": ["banana_panama_wilt", "banana_sigatoka_leaf_spot", "banana_bunchy_top_virus", "banana_anthracnose"],
        "common_pests": ["banana_stem_weevil", "banana_aphid", "nematode", "pseudostem_borer"],
        "tips": {
            "en": [
                "Use tissue culture plants for disease-free planting material",
                "Remove male flower bud (denaveling) to improve bunch weight",
                "Propping with bamboo prevents bunch dropping",
                "Panama wilt (Fusarium) is soil-borne — rotation is essential",
                "Harvest when fingers are 75% mature for distant markets"
            ],
            "hi": [
                "रोग-मुक्त रोपण सामग्री के लिए टिश्यू कल्चर पौधे उपयोग करें",
                "गुच्छे का वजन बढ़ाने के लिए नर फूल कली हटाएं (डिनेवलिंग)",
                "बांस से सहारा देने से गुच्छा गिरने से बचता है",
                "पानामा विल्ट (फ्यूजेरियम) मिट्टी जनित है — फसल चक्र आवश्यक",
                "दूर के बाजारों के लिए जब फल 75% परिपक्व हों तब काटें"
            ]
        }
    },

    "turmeric": {
        "name": {"en": "Turmeric", "hi": "हल्दी"},
        "scientific_name": "Curcuma longa",
        "season": {"en": "Kharif", "hi": "खरीफ"},
        "sowing_time": {"en": "May - June", "hi": "मई - जून"},
        "harvest_time": {"en": "January - March (7-9 months)", "hi": "जनवरी - मार्च (7-9 महीने)"},
        "duration_days": "210-270",
        "soil": {
            "type": {"en": "Well-drained sandy loam or alluvial soil, rich in humus", "hi": "अच्छी जल निकासी वाली बलुई दोमट या जलोढ़, ह्यूमस से भरपूर"},
            "ph_range": "5.5 - 7.5",
            "preparation": {"en": "Fine tilth on raised beds 15 cm high. Apply 25 tonnes FYM/ha.", "hi": "15 सेमी ऊंची उठी क्यारियों पर बारीक तैयारी। 25 टन गोबर खाद/हेक्टेयर।"}
        },
        "seed": {
            "rate": {"en": "2,500 kg rhizomes/hectare", "hi": "2,500 किग्रा कंद/हेक्टेयर"},
            "treatment": {"en": "Dip rhizomes in Mancozeb 0.3% + Quinalphos 0.075% for 30 minutes", "hi": "कंदों को मैंकोजेब 0.3% + क्विनालफॉस 0.075% में 30 मिनट डुबोएं"},
            "spacing": {"en": "45-60x25 cm, plant at 5-7 cm depth", "hi": "45-60x25 सेमी, 5-7 सेमी गहराई पर लगाएं"},
            "varieties": {"en": ["Suroma", "Roma", "Rajendra Sonia", "Prabha", "Pratibha"], "hi": ["सुरोमा", "रोमा", "राजेंद्र सोनिया", "प्रभा", "प्रतिभा"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Sprouting", "hi": "अंकुरण"}, "days": "15-20", "critical": True},
                {"stage": {"en": "Active Growth", "hi": "सक्रिय वृद्धि"}, "days": "60-180", "critical": True},
                {"stage": {"en": "Maturity", "hi": "परिपक्वता"}, "days": "200+", "critical": False}
            ],
            "total_water": {"en": "1,500-1,800 mm", "hi": "1,500-1,800 मिमी"},
            "method": {"en": "Irrigate at 7-10 day intervals. Stop 20 days before harvest.", "hi": "7-10 दिन के अंतराल पर सिंचाई। कटाई से 20 दिन पहले बंद करें।"}
        },
        "fertilizer": {
            "basal": {"en": "60 kg N + 50 kg P₂O₅ + 120 kg K₂O per hectare.", "hi": "60 किग्रा N + 50 किग्रा P₂O₅ + 120 किग्रा K₂O प्रति हेक्टेयर।"},
            "top_dressing": [{"en": "N in 3 splits at planting, 45 and 90 DAS", "hi": "N को 3 बार में बुवाई, 45 और 90 DAS पर दें"}],
            "micronutrients": {"en": "Apply ZnSO₄ @ 5 kg/ha and FeSO₄ @ 10 kg/ha.", "hi": "ZnSO₄ @ 5 किग्रा/हेक्टेयर और FeSO₄ @ 10 किग्रा/हेक्टेयर दें।"}
        },
        "common_diseases": ["turmeric_rhizome_rot", "turmeric_leaf_blotch", "turmeric_leaf_spot"],
        "common_pests": ["shoot_borer", "rhizome_scale", "leaf_roller"],
        "tips": {
            "en": [
                "Intercrop under coconut/banana/mango for shade and extra income",
                "Thick mulching (15 cm) with leaves is essential after planting",
                "Rhizome rot is most destructive — ensure good drainage",
                "Cure rhizomes: boil 45-60 min, sun dry 10-15 days",
                "Curcumin content increases with potassium application"
            ],
            "hi": [
                "छाया और अतिरिक्त आय के लिए नारियल/केला/आम के नीचे अंतर-फसल लगाएं",
                "बुवाई के बाद पत्तियों से मोटी मल्चिंग (15 सेमी) आवश्यक",
                "कंद सड़न सबसे विनाशकारी — अच्छी जल निकासी सुनिश्चित करें",
                "कंद प्रसंस्करण: 45-60 मिनट उबालें, 10-15 दिन धूप में सुखाएं",
                "पोटेशियम देने से करक्यूमिन की मात्रा बढ़ती है"
            ]
        }
    },

    "mango": {
        "name": {"en": "Mango", "hi": "आम"},
        "scientific_name": "Mangifera indica",
        "season": {"en": "Perennial (fruiting Mar-Jul)", "hi": "बहुवर्षीय (फल मार्च-जुलाई)"},
        "sowing_time": {"en": "July-August (planting grafted saplings)", "hi": "जुलाई-अगस्त (कलमी पौधे लगाना)"},
        "harvest_time": {"en": "March - July (depending on variety)", "hi": "मार्च - जुलाई (किस्म के अनुसार)"},
        "duration_days": "Perennial, bears fruit from 4-5 years",
        "soil": {
            "type": {"en": "Deep, well-drained alluvial or laterite soil", "hi": "गहरी, अच्छी जल निकासी वाली जलोढ़ या लेटराइट मिट्टी"},
            "ph_range": "5.5 - 7.5",
            "preparation": {"en": "Dig pits 1x1x1 m, 6-8 weeks before planting. Fill with FYM + soil.", "hi": "रोपण से 6-8 सप्ताह पहले 1x1x1 मी गड्ढे खोदें। गोबर खाद + मिट्टी से भरें।"}
        },
        "seed": {
            "rate": {"en": "100-125 grafted plants/hectare (10x10m or 8x8m)", "hi": "100-125 कलमी पौधे/हेक्टेयर (10x10 मी या 8x8 मी)"},
            "treatment": {"en": "Dip roots in Chlorpyrifos 0.2% + Carbendazim 0.1% for 10 minutes before planting", "hi": "रोपण से पहले जड़ों को क्लोरपायरीफॉस 0.2% + कार्बेन्डाज़िम 0.1% में 10 मिनट डुबोएं"},
            "spacing": {"en": "10x10 m (traditional), 5x5 m (high density)", "hi": "10x10 मी (पारंपरिक), 5x5 मी (उच्च घनत्व)"},
            "varieties": {"en": ["Alphonso", "Dasheri", "Langra", "Chausa", "Kesar", "Totapuri"], "hi": ["अल्फांसो", "दशहरी", "लंगड़ा", "चौसा", "केसर", "तोतापुरी"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "Young Trees (1-3 yrs)", "hi": "छोटे पेड़ (1-3 वर्ष)"}, "days": "Weekly", "critical": True},
                {"stage": {"en": "Pre-flowering", "hi": "फूल से पहले"}, "days": "Oct-Nov", "critical": False},
                {"stage": {"en": "Fruit Set to Maturity", "hi": "फल लगने से परिपक्वता"}, "days": "March-June", "critical": True}
            ],
            "total_water": {"en": "Variable by age. Stop irrigation 2-3 months before flowering for flower induction.", "hi": "उम्र के अनुसार। फूल प्रेरण के लिए फूल आने से 2-3 महीने पहले सिंचाई बंद करें।"},
            "method": {"en": "Basin or drip irrigation. Stress during Oct-Dec induces flowering.", "hi": "थाला या ड्रिप सिंचाई। अक्टू-दिस में तनाव फूल प्रेरित करता है।"}
        },
        "fertilizer": {
            "basal": {"en": "Age-based: 1kg N + 0.5kg P + 1kg K per year of age per tree (up to 10 years).", "hi": "उम्र आधारित: 1 किग्रा N + 0.5 किग्रा P + 1 किग्रा K प्रति वर्ष उम्र प्रति पेड़ (10 वर्ष तक)।"},
            "top_dressing": [{"en": "Apply in 2 splits: July-Aug (post-monsoon) and Oct-Nov (pre-flowering)", "hi": "2 बार में दें: जुलाई-अगस्त (मानसून बाद) और अक्टू-नव (फूल से पहले)"}],
            "micronutrients": {"en": "Foliar spray of ZnSO₄ 0.5% + Borax 0.3% + MnSO₄ 0.3% at fruit set.", "hi": "फल लगने पर ZnSO₄ 0.5% + बोरेक्स 0.3% + MnSO₄ 0.3% का छिड़काव।"}
        },
        "common_diseases": ["mango_anthracnose", "mango_powdery_mildew", "mango_dieback", "mango_bacterial_canker", "mango_malformation"],
        "common_pests": ["mango_hopper", "fruit_fly", "mango_mealy_bug", "stem_borer"],
        "tips": {
            "en": [
                "Withhold water Oct-Dec to induce flowering (stress-induced)",
                "Spray Imidacloprid at panicle emergence against hoppers",
                "Fruit fly traps (methyl eugenol) can reduce damage by 70%",
                "Prune dead/diseased branches after harvest for good canopy",
                "Calcium ammonium nitrate spray can control malformation"
            ],
            "hi": [
                "फूल प्रेरण के लिए अक्टू-दिस में पानी बंद करें (तनाव-प्रेरित)",
                "हॉपर के खिलाफ बाली निकलने पर इमिडाक्लोप्रिड का छिड़काव करें",
                "फल मक्खी जाल (मिथाइल यूजीनॉल) से 70% नुकसान कम हो सकता है",
                "अच्छी छतरी के लिए कटाई के बाद सूखी/रोगग्रस्त शाखाएं छांटें",
                "कैल्शियम अमोनियम नाइट्रेट छिड़काव से विकृति नियंत्रित हो सकती है"
            ]
        }
    },

    "cabbage": {
        "name": {"en": "Cabbage", "hi": "पत्तागोभी"},
        "scientific_name": "Brassica oleracea var. capitata",
        "season": {"en": "Rabi (Winter)", "hi": "रबी (सर्दी)"},
        "sowing_time": {"en": "September - November (nursery)", "hi": "सितंबर - नवंबर (नर्सरी)"},
        "harvest_time": {"en": "60-90 days after transplanting", "hi": "रोपाई के 60-90 दिन बाद"},
        "duration_days": "90-120",
        "soil": {
            "type": {"en": "Fertile clay loam with good water retention", "hi": "अच्छी जल धारण वाली उपजाऊ चिकनी दोमट"},
            "ph_range": "6.0 - 6.8",
            "preparation": {"en": "Fine tilth with raised beds. Apply 25 tonnes FYM/ha.", "hi": "उठी क्यारियों पर बारीक तैयारी। 25 टन गोबर खाद/हेक्टेयर।"}
        },
        "seed": {
            "rate": {"en": "500g/hectare (through nursery)", "hi": "500 ग्राम/हेक्टेयर (नर्सरी द्वारा)"},
            "treatment": {"en": "Treat with Thiram @ 3g/kg seed + hot water treatment (50°C, 20 min)", "hi": "थीरम @ 3 ग्राम/किग्रा बीज + गर्म पानी उपचार (50°C, 20 मिनट)"},
            "spacing": {"en": "45x45 cm or 60x45 cm", "hi": "45x45 सेमी या 60x45 सेमी"},
            "varieties": {"en": ["Golden Acre", "Pride of India", "Pusa Mukta", "Green Express", "Quisto"], "hi": ["गोल्डन एकर", "प्राइड ऑफ इंडिया", "पूसा मुक्ता", "ग्रीन एक्सप्रेस", "क्विस्टो"]}
        },
        "irrigation": {
            "schedule": [
                {"stage": {"en": "After Transplanting", "hi": "रोपाई के बाद"}, "days": "0-3", "critical": True},
                {"stage": {"en": "Head Formation", "hi": "गोभी बनना"}, "days": "40-70", "critical": True}
            ],
            "total_water": {"en": "300-500 mm", "hi": "300-500 मिमी"},
            "method": {"en": "Regular light irrigation. Mulching helps conserve moisture.", "hi": "नियमित हल्की सिंचाई। मल्चिंग नमी बचाने में मदद करती है।"}
        },
        "fertilizer": {
            "basal": {"en": "150 kg N + 60 kg P₂O₅ + 60 kg K₂O per hectare.", "hi": "150 किग्रा N + 60 किग्रा P₂O₅ + 60 किग्रा K₂O प्रति हेक्टेयर।"},
            "top_dressing": [{"en": "1/2 N at transplanting, 1/4 N at 30 DAT, 1/4 N at head formation", "hi": "आधा N रोपाई पर, 1/4 N 30 दिन बाद, 1/4 N गोभी बनने पर"}],
            "micronutrients": {"en": "Boron @ 1 kg/ha + Molybdenum @ 0.5 kg/ha as basal.", "hi": "बोरॉन @ 1 किग्रा/हेक्टेयर + मोलिब्डेनम @ 0.5 किग्रा/हेक्टेयर बेसल में।"}
        },
        "common_diseases": ["cabbage_black_rot", "cabbage_clubroot", "cabbage_downy_mildew", "cabbage_alternaria_leaf_spot"],
        "common_pests": ["diamond_back_moth", "cabbage_butterfly", "aphid", "cabbage_head_borer"],
        "tips": {
            "en": [
                "Diamond back moth (DBM) is the #1 pest — use Spinosad",
                "Clubroot is devastating — maintain pH above 7.0 with lime",
                "Harvest when heads are firm and compact",
                "Black rot spreads through seeds — use hot water treatment",
                "Intercrop with onion or coriander to deter pests"
            ],
            "hi": [
                "डायमंड बैक मॉथ (DBM) #1 कीट — स्पिनोसैड का उपयोग करें",
                "क्लबरूट विनाशकारी — चूने से pH 7.0 से ऊपर रखें",
                "जब गोभी मजबूत और सघन हो तब काटें",
                "काला सड़न बीजों से फैलता है — गर्म पानी उपचार करें",
                "कीड़ों को रोकने के लिए प्याज या धनिया की अंतर-फसल लगाएं"
            ]
        }
    }
}


def get_crop(crop_name: str) -> dict | None:
    """Look up a crop by name or alias (case-insensitive)."""
    key = crop_name.lower().strip()
    if key in CROPS:
        return CROPS[key]

    # Search aliases / Hindi names
    aliases = {
        "गेहूं": "wheat", "gehun": "wheat",
        "चावल": "rice", "धान": "rice", "chawal": "rice", "dhan": "rice", "paddy": "rice",
        "मक्का": "maize", "makka": "maize", "corn": "maize",
        "कपास": "cotton", "kapas": "cotton",
        "गन्ना": "sugarcane", "ganna": "sugarcane",
        "टमाटर": "tomato", "tamatar": "tomato",
        "आलू": "potato", "aloo": "potato",
        "प्याज": "onion", "pyaz": "onion",
        "सरसों": "mustard", "sarson": "mustard", "rapeseed": "mustard",
        "चना": "chickpea", "gram": "chickpea", "chana": "chickpea",
        "सोयाबीन": "soybean", "soya": "soybean",
        "मूंगफली": "groundnut", "moongfali": "groundnut", "peanut": "groundnut",
        "मिर्च": "chilli", "mirch": "chilli", "chili": "chilli", "pepper": "chilli",
        "केला": "banana", "kela": "banana",
        "हल्दी": "turmeric", "haldi": "turmeric",
        "आम": "mango", "aam": "mango",
        "पत्तागोभी": "cabbage", "gobhi": "cabbage", "band gobhi": "cabbage",
    }

    if key in aliases:
        return CROPS[aliases[key]]

    # Fuzzy check: see if the key is contained in any crop name
    for crop_key, crop_data in CROPS.items():
        if key in crop_key or crop_key in key:
            return crop_data
        if key in crop_data["name"]["en"].lower() or key in crop_data["name"]["hi"]:
            return crop_data

    return None


def get_all_crop_names(language: str = "en") -> list[str]:
    """Return list of all crop names in the given language."""
    return [crop["name"][language] for crop in CROPS.values()]


def search_crops_by_season(season: str) -> list[dict]:
    """Find crops matching a season keyword (rabi, kharif, etc.)."""
    season_lower = season.lower()
    return [
        crop for crop in CROPS.values()
        if season_lower in crop["season"]["en"].lower()
    ]
