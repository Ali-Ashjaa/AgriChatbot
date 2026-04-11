from __future__ import annotations

"""
Comprehensive Plant Disease Database
Covers 30+ diseases across major Indian crops with bilingual (EN/HI) data.
Each entry includes: symptoms, affected crops, causes, treatment, pesticides, and prevention.
"""

DISEASES = {
    # ── Wheat Diseases ───────────────────────────────────────
    "wheat_rust": {
        "name": {"en": "Wheat Rust (Yellow/Brown/Black)", "hi": "गेहूं का रतुआ (पीला/भूरा/काला)"},
        "type": "fungal",
        "affected_crops": ["wheat"],
        "causal_organism": "Puccinia striiformis (yellow), P. recondita (brown), P. graminis (black)",
        "symptoms": {
            "en": [
                "Yellow/orange/brown/black pustules on leaves and stems",
                "Pustules arranged in stripes (yellow rust) or scattered (brown rust)",
                "Premature drying of leaves",
                "Shrivelled and lightweight grains",
                "Reduced tillering in severe cases"
            ],
            "hi": [
                "पत्तियों और तनों पर पीले/नारंगी/भूरे/काले दाने",
                "दाने धारियों में (पीला रतुआ) या बिखरे हुए (भूरा रतुआ)",
                "पत्तियों का समय पूर्व सूखना",
                "सिकुड़े और हल्के दाने",
                "गंभीर मामलों में कल्लों में कमी"
            ]
        },
        "favorable_conditions": {
            "en": "Cool (10-15°C) and humid conditions favor yellow rust. Brown rust prefers 15-25°C. Black rust occurs at 25-30°C.",
            "hi": "ठंडी (10-15°C) और नम स्थितियां पीले रतुआ के अनुकूल। भूरा रतुआ 15-25°C पसंद करता है। काला रतुआ 25-30°C पर होता है।"
        },
        "treatment": {
            "chemical": [
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre water", "timing": "At first appearance of pustules"},
                {"pesticide": "tebuconazole_25ec", "dosage": "1 ml/litre water", "timing": "Repeat after 15 days if needed"},
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray at boot stage"}
            ],
            "organic": {
                "en": "Use resistant varieties (HD-2967, HD-3086). Remove alternate host weeds. Timely sowing reduces yellow rust.",
                "hi": "प्रतिरोधी किस्में (HD-2967, HD-3086) उगाएं। वैकल्पिक मेजबान खरपतवार हटाएं। समय पर बुवाई से पीला रतुआ कम होता है।"
            }
        },
        "prevention": {
            "en": [
                "Grow resistant varieties",
                "Timely sowing (before November 15)",
                "Avoid excessive nitrogen fertilization",
                "Seed treatment with fungicides",
                "Destroy crop residues after harvest"
            ],
            "hi": [
                "प्रतिरोधी किस्में उगाएं",
                "समय पर बुवाई (15 नवंबर से पहले)",
                "अत्यधिक नाइट्रोजन उर्वरक से बचें",
                "फफूंदनाशक से बीज उपचार",
                "कटाई के बाद फसल अवशेष नष्ट करें"
            ]
        },
        "severity": "high",
        "image_indicators": {
            "primary_color": "orange-yellow",
            "pattern": "pustules/stripes",
            "affected_parts": ["leaves", "stems"],
            "color_changes": ["yellow spots", "orange pustules", "brown lesions"]
        }
    },

    "wheat_bunt": {
        "name": {"en": "Wheat Bunt (Karnal Bunt)", "hi": "गेहूं का कंडुआ (करनाल बंट)"},
        "type": "fungal",
        "affected_crops": ["wheat"],
        "causal_organism": "Tilletia indica (Karnal bunt), T. caries (Common bunt)",
        "symptoms": {
            "en": [
                "Grains partially or fully replaced by dark mass of spores",
                "Fishy smell from affected grains",
                "Blackened grain tip in Karnal bunt",
                "Bunted grains are lighter and floatable in water"
            ],
            "hi": [
                "दाने आंशिक या पूर्णतः बीजाणुओं के काले पिंड से भर जाते हैं",
                "प्रभावित दानों से मछली जैसी गंध",
                "करनाल बंट में दाने का सिरा काला",
                "कंडुआ दाने हल्के और पानी में तैरने वाले होते हैं"
            ]
        },
        "favorable_conditions": {
            "en": "Cool (18-22°C), humid (>70% RH) conditions at heading stage.",
            "hi": "बाली निकलने की अवस्था में ठंडी (18-22°C), नम (>70% RH) स्थितियां।"
        },
        "treatment": {
            "chemical": [
                {"pesticide": "vitavax_power", "dosage": "2.5 g/kg seed", "timing": "Seed treatment before sowing"},
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre", "timing": "Spray at boot stage if risk is high"}
            ],
            "organic": {
                "en": "Solar seed treatment (spread seeds in sun for 4-6 hours). Use clean certified seeds.",
                "hi": "सौर बीज उपचार (4-6 घंटे धूप में फैलाएं)। स्वच्छ प्रमाणित बीज का उपयोग करें।"
            }
        },
        "prevention": {
            "en": ["Use certified, disease-free seeds", "Seed treatment with Vitavax Power", "Avoid seeds from infected areas", "Deep ploughing in summer"],
            "hi": ["प्रमाणित, रोग-मुक्त बीज का उपयोग करें", "वाइटावैक्स पावर से बीज उपचार", "संक्रमित क्षेत्रों के बीज से बचें", "गर्मियों में गहरी जुताई"]
        },
        "severity": "medium",
        "image_indicators": {
            "primary_color": "black-dark",
            "pattern": "grain discoloration",
            "affected_parts": ["grains", "ears"],
            "color_changes": ["black grain tips", "dark masses"]
        }
    },

    "wheat_powdery_mildew": {
        "name": {"en": "Wheat Powdery Mildew", "hi": "गेहूं का चूर्णिल आसिता"},
        "type": "fungal",
        "affected_crops": ["wheat"],
        "causal_organism": "Blumeria graminis f. sp. tritici",
        "symptoms": {
            "en": ["White powdery growth on upper leaf surface", "Grey-brown discoloration of older infections", "Reduced photosynthesis and stunted growth", "Premature leaf senescence"],
            "hi": ["पत्ती की ऊपरी सतह पर सफेद पाउडर जैसी वृद्धि", "पुराने संक्रमण का भूरा-स्लेटी रंग", "प्रकाश संश्लेषण में कमी और अवरुद्ध विकास", "पत्तियों का समय पूर्व बुढ़ापा"]
        },
        "favorable_conditions": {"en": "Moderate temperature (15-22°C) with high humidity. Dense crop canopy.", "hi": "मध्यम तापमान (15-22°C) उच्च आर्द्रता के साथ। घनी फसल छतरी।"},
        "treatment": {
            "chemical": [
                {"pesticide": "sulphur_80wp", "dosage": "3 g/litre water", "timing": "At first appearance"},
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre water", "timing": "If spreading rapidly"}
            ],
            "organic": {"en": "Neem oil 3ml/litre + liquid soap. Improve air circulation through proper spacing.", "hi": "नीम तेल 3 मिली/लीटर + तरल साबुन। उचित अंतराल से हवा संचार सुधारें।"}
        },
        "prevention": {
            "en": ["Use resistant varieties", "Avoid excessive nitrogen", "Maintain proper plant spacing", "Remove crop residues"],
            "hi": ["प्रतिरोधी किस्में उगाएं", "अत्यधिक नाइट्रोजन से बचें", "उचित पौधे की दूरी बनाए रखें", "फसल अवशेष हटाएं"]
        },
        "severity": "medium",
        "image_indicators": {"primary_color": "white-grey", "pattern": "powdery coating", "affected_parts": ["leaves", "stems"], "color_changes": ["white powder", "grey patches"]}
    },

    "wheat_leaf_blight": {
        "name": {"en": "Wheat Leaf Blight (Spot Blotch)", "hi": "गेहूं का पत्ती झुलसा"},
        "type": "fungal",
        "affected_crops": ["wheat"],
        "causal_organism": "Bipolaris sorokiniana",
        "symptoms": {
            "en": ["Small dark brown oval spots on leaves", "Spots enlarge and merge causing leaf blight", "Tan center with dark brown margin", "Black point on grain"],
            "hi": ["पत्तियों पर छोटे गहरे भूरे अंडाकार धब्बे", "धब्बे बड़े होकर मिल जाते हैं जिससे पत्ती झुलसा", "भूरे किनारे के साथ हल्का केंद्र", "दाने पर काला धब्बा"]
        },
        "favorable_conditions": {"en": "Warm (25-30°C) and humid conditions. Prevalent in Eastern Indo-Gangetic plains.", "hi": "गर्म (25-30°C) और नम स्थितियां। पूर्वी गंगा के मैदानों में प्रचलित।"},
        "treatment": {
            "chemical": [
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre water", "timing": "At first symptom appearance"},
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray"}
            ],
            "organic": {"en": "Trichoderma seed treatment. Balanced nutrition reduces susceptibility.", "hi": "ट्राइकोडर्मा से बीज उपचार। संतुलित पोषण संवेदनशीलता कम करता है।"}
        },
        "prevention": {"en": ["Use resistant varieties", "Seed treatment with Vitavax", "Balanced NPK nutrition", "Avoid late sowing"], "hi": ["प्रतिरोधी किस्में उगाएं", "वाइटावैक्स से बीज उपचार", "संतुलित NPK पोषण", "देर से बुवाई से बचें"]},
        "severity": "high",
        "image_indicators": {"primary_color": "brown", "pattern": "oval spots merging", "affected_parts": ["leaves"], "color_changes": ["dark brown spots", "tan centers", "leaf drying"]}
    },

    # ── Rice Diseases ───────────────────────────────────────
    "rice_blast": {
        "name": {"en": "Rice Blast", "hi": "धान का ब्लास्ट"},
        "type": "fungal",
        "affected_crops": ["rice"],
        "causal_organism": "Magnaporthe oryzae (Pyricularia oryzae)",
        "symptoms": {
            "en": [
                "Diamond/spindle-shaped spots on leaves with grey center and dark border",
                "Neck blast: infection at panicle base — causes chaffy grains",
                "Node blast: black lesions at nodes causing breakage",
                "Collar blast: lesion at leaf collar"
            ],
            "hi": [
                "पत्तियों पर भूरे किनारे और स्लेटी केंद्र वाले हीरे/तकले आकार के धब्बे",
                "गर्दन ब्लास्ट: बाली के आधार पर संक्रमण — खस्सी दाने",
                "गांठ ब्लास्ट: गांठों पर काले घाव जिससे टूटन",
                "कॉलर ब्लास्ट: पत्ती कॉलर पर घाव"
            ]
        },
        "favorable_conditions": {"en": "Cool nights (20-26°C), high humidity (>90%), prolonged leaf wetness, excess nitrogen.", "hi": "ठंडी रातें (20-26°C), उच्च आर्द्रता (>90%), लंबे समय तक पत्ती गीली, अत्यधिक नाइट्रोजन।"},
        "treatment": {
            "chemical": [
                {"pesticide": "tricyclazole_75wp", "dosage": "0.6 g/litre water", "timing": "Preventive at tillering, repeat at booting"},
                {"pesticide": "isoprothiolane_40ec", "dosage": "1.5 ml/litre water", "timing": "At first symptoms"},
                {"pesticide": "carbendazim_50wp", "dosage": "1 g/litre water", "timing": "At neck blast stage"}
            ],
            "organic": {"en": "Use resistant varieties (CO-51, Rasi). Silicon application improves resistance. Avoid excess N.", "hi": "प्रतिरोधी किस्में (CO-51, रासी) उगाएं। सिलिकॉन देने से प्रतिरोधक क्षमता बढ़ती है। अत्यधिक N से बचें।"}
        },
        "prevention": {
            "en": ["Use blast-resistant varieties", "Balanced N fertilization (avoid excess)", "Ensure proper spacing", "Seed treatment with Tricyclazole", "Upland rice is more susceptible — choose lowland varieties"],
            "hi": ["ब्लास्ट-प्रतिरोधी किस्में उगाएं", "संतुलित N उर्वरक (अत्यधिक से बचें)", "उचित अंतराल सुनिश्चित करें", "ट्राइसाइक्लाजोल से बीज उपचार", "ऊपरी भूमि धान अधिक संवेदनशील — तराई किस्में चुनें"]
        },
        "severity": "high",
        "image_indicators": {"primary_color": "grey-brown", "pattern": "diamond/spindle spots", "affected_parts": ["leaves", "neck", "nodes"], "color_changes": ["grey centers", "dark borders", "black nodes"]}
    },

    "rice_bacterial_blight": {
        "name": {"en": "Rice Bacterial Blight (BLB)", "hi": "धान का जीवाणु झुलसा"},
        "type": "bacterial",
        "affected_crops": ["rice"],
        "causal_organism": "Xanthomonas oryzae pv. oryzae",
        "symptoms": {
            "en": ["Water-soaked translucent lesions on leaf margins", "Lesions turn white then grey-yellow", "Bacterial ooze (milky droplets) on leaf surface in early morning", "Entire leaf dries from tip — 'kresek' symptom"],
            "hi": ["पत्ती के किनारों पर पानी सोखे पारदर्शी घाव", "घाव सफेद फिर स्लेटी-पीले हो जाते हैं", "सुबह पत्ती की सतह पर जीवाणु रिसाव (दूधिया बूंदें)", "पूरी पत्ती सिरे से सूखती है — 'क्रेसेक' लक्षण"]
        },
        "favorable_conditions": {"en": "High temperature (25-34°C), high humidity, strong winds, rainy weather, excess nitrogen.", "hi": "उच्च तापमान (25-34°C), उच्च आर्द्रता, तेज हवाएं, बारिश का मौसम, अत्यधिक नाइट्रोजन।"},
        "treatment": {
            "chemical": [
                {"pesticide": "streptomycin_sulphate", "dosage": "0.5 g/litre (streptocycline)", "timing": "At first symptom + repeat in 10 days"},
                {"pesticide": "copper_oxychloride_50wp", "dosage": "3 g/litre water", "timing": "As protective spray"}
            ],
            "organic": {"en": "Resistant varieties are the BEST control (IRBB-21, Improved Samba Mahsuri). Neem oil spray helps.", "hi": "प्रतिरोधी किस्में सबसे अच्छा नियंत्रण (IRBB-21, उन्नत सांबा महसूरी)। नीम तेल छिड़काव मदद करता है।"}
        },
        "prevention": {"en": ["Use resistant varieties — most effective method", "Balanced nitrogen — avoid excess", "Avoid clipping leaf tips during transplanting", "Drain field during kresek phase"], "hi": ["प्रतिरोधी किस्में उगाएं — सबसे प्रभावी तरीका", "संतुलित नाइट्रोजन — अत्यधिक से बचें", "रोपाई में पत्ती सिरे काटने से बचें", "क्रेसेक चरण में खेत से पानी निकालें"]},
        "severity": "high",
        "image_indicators": {"primary_color": "yellow-white", "pattern": "leaf margin lesions", "affected_parts": ["leaves"], "color_changes": ["watery margins", "white streaks", "grey-yellow drying"]}
    },

    "rice_sheath_blight": {
        "name": {"en": "Rice Sheath Blight", "hi": "धान का शीथ ब्लाइट"},
        "type": "fungal",
        "affected_crops": ["rice"],
        "causal_organism": "Rhizoctonia solani",
        "symptoms": {
            "en": ["Oval/irregular greenish-grey lesions on leaf sheath near water line", "Lesions enlarge with grey-white center and brown margin", "Sclerotia (tiny brown balls) form on lesions", "Severe cases: leaves die, panicle infection"],
            "hi": ["पानी की रेखा के पास पत्ती आवरण पर अंडाकार/अनियमित हरे-स्लेटी घाव", "घाव स्लेटी-सफेद केंद्र और भूरे किनारे के साथ बढ़ते हैं", "घावों पर स्क्लेरोशिया (छोटी भूरी गेंदें) बनती हैं", "गंभीर मामले: पत्तियां मरती हैं, बाली संक्रमण"]
        },
        "favorable_conditions": {"en": "High temperature (28-32°C), high humidity, dense planting, excess nitrogen, continuous flooding.", "hi": "उच्च तापमान (28-32°C), उच्च आर्द्रता, घनी रोपाई, अत्यधिक नाइट्रोजन, लगातार जलभराव।"},
        "treatment": {
            "chemical": [
                {"pesticide": "validamycin_3l", "dosage": "2.5 ml/litre water", "timing": "At early infection stage"},
                {"pesticide": "hexaconazole_5ec", "dosage": "2 ml/litre water", "timing": "Repeat after 15 days"},
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre water", "timing": "Alternative spray"}
            ],
            "organic": {"en": "Trichoderma harzianum soil application @ 2.5 kg/ha. Pseudomonas fluorescens seed treatment.", "hi": "ट्राइकोडर्मा हार्जियानम मिट्टी में @ 2.5 किग्रा/हेक्टेयर। स्यूडोमोनास फ्लोरेसेंस बीज उपचार।"}
        },
        "prevention": {"en": ["Avoid dense planting", "Balanced nitrogen management", "Remove sclerotia from field", "Drain excess water periodically"], "hi": ["घनी रोपाई से बचें", "संतुलित नाइट्रोजन प्रबंधन", "खेत से स्क्लेरोशिया हटाएं", "समय-समय पर अतिरिक्त पानी निकालें"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "grey-brown", "pattern": "sheath lesions near base", "affected_parts": ["sheath", "leaves"], "color_changes": ["greenish-grey lesions", "white centers"]}
    },

    "rice_brown_spot": {
        "name": {"en": "Rice Brown Spot", "hi": "धान का भूरा धब्बा"},
        "type": "fungal",
        "affected_crops": ["rice"],
        "causal_organism": "Bipolaris oryzae (Helminthosporium oryzae)",
        "symptoms": {
            "en": ["Oval brown spots on leaves with grey center", "Spots on glumes cause spotted grains", "Seedling blight in nursery", "Severe defoliation in advanced stages"],
            "hi": ["पत्तियों पर स्लेटी केंद्र वाले अंडाकार भूरे धब्बे", "भूसी पर धब्बे धब्बेदार दानों का कारण", "नर्सरी में पौध झुलसा", "उन्नत अवस्थाओं में गंभीर पत्ती गिरना"]
        },
        "favorable_conditions": {"en": "Nutrient-deficient soils (especially potassium and silicon), temperature 25-30°C, high humidity.", "hi": "पोषक तत्व-कमी वाली मिट्टी (विशेषकर पोटेशियम और सिलिकॉन), तापमान 25-30°C, उच्च आर्द्रता।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "At first appearance + repeat in 15 days"},
                {"pesticide": "iprodione_50wp", "dosage": "2 g/litre water", "timing": "Alternative to Mancozeb"}
            ],
            "organic": {"en": "Balanced nutrition is the best cure. Apply potash and silicon. Pseudomonas fluorescens seed treatment.", "hi": "संतुलित पोषण सबसे अच्छा उपाय है। पोटाश और सिलिकॉन दें। स्यूडोमोनास फ्लोरेसेंस बीज उपचार।"}
        },
        "prevention": {"en": ["Balanced fertilization (adequate K and Si)", "Use disease-free seeds", "Seed treatment with fungicide", "Improve soil health with organic matter"], "hi": ["संतुलित उर्वरक (पर्याप्त K और Si)", "रोग-मुक्त बीज का उपयोग", "फफूंदनाशक से बीज उपचार", "जैविक पदार्थ से मिट्टी स्वास्थ्य सुधारें"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "brown", "pattern": "oval spots grey center", "affected_parts": ["leaves", "grains"], "color_changes": ["brown ovals", "grey center", "spotted grains"]}
    },

    # ── Tomato Diseases ───────────────────────────────────────
    "tomato_early_blight": {
        "name": {"en": "Tomato Early Blight", "hi": "टमाटर का अर्ली ब्लाइट"},
        "type": "fungal",
        "affected_crops": ["tomato", "potato"],
        "causal_organism": "Alternaria solani",
        "symptoms": {
            "en": ["Dark brown circular spots with concentric rings (target-board pattern) on lower leaves first", "Yellow halo around spots", "Spots enlarge and merge causing defoliation", "Dark sunken lesions on fruits near stem end", "Stem canker near soil line"],
            "hi": ["पहले निचली पत्तियों पर गाढ़े भूरे गोल धब्बे संकेंद्रित वलयों (लक्ष्य-बोर्ड पैटर्न) के साथ", "धब्बों के चारों ओर पीला प्रभामंडल", "धब्बे बड़े होकर मिलते हैं जिससे पत्ती गिरना", "तने के सिरे के पास फलों पर गहरे धंसे घाव", "मिट्टी रेखा के पास तना व्रण"]
        },
        "favorable_conditions": {"en": "Warm (24-29°C), humid, alternating wet-dry conditions. Stressed or nutrient-deficient plants.", "hi": "गर्म (24-29°C), नम, बारी-बारी से गीली-सूखी स्थितियां। तनावग्रस्त या पोषक तत्व-कमी वाले पौधे।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray every 10-14 days"},
                {"pesticide": "chlorothalonil_75wp", "dosage": "2 g/litre water", "timing": "Alternative to Mancozeb"},
                {"pesticide": "azoxystrobin_23sc", "dosage": "1 ml/litre water", "timing": "At early infection stage"}
            ],
            "organic": {"en": "Trichoderma viride soil application. Neem oil 3ml/litre. Remove lower infected leaves promptly.", "hi": "ट्राइकोडर्मा विरिडे मिट्टी में डालें। नीम तेल 3 मिली/लीटर। निचली संक्रमित पत्तियां तुरंत हटाएं।"}
        },
        "prevention": {"en": ["Crop rotation (3-year cycle)", "Stake plants for air circulation", "Avoid overhead irrigation", "Mulching to prevent soil splash", "Remove lower leaves that touch ground"], "hi": ["फसल चक्र (3 साल का चक्र)", "हवा संचार के लिए पौधों को सहारा दें", "ऊपर से सिंचाई से बचें", "मिट्टी के छींटे रोकने के लिए मल्चिंग", "जमीन छूने वाली निचली पत्तियां हटाएं"]},
        "severity": "high",
        "image_indicators": {"primary_color": "dark-brown", "pattern": "concentric rings/target board", "affected_parts": ["leaves", "fruits", "stems"], "color_changes": ["brown rings", "yellow halos", "dark lesions"]}
    },

    "tomato_late_blight": {
        "name": {"en": "Tomato Late Blight", "hi": "टमाटर का लेट ब्लाइट"},
        "type": "oomycete",
        "affected_crops": ["tomato", "potato"],
        "causal_organism": "Phytophthora infestans",
        "symptoms": {
            "en": ["Large water-soaked dark green/brown patches on leaves", "White fuzzy fungal growth on underside of leaves (in humid conditions)", "Rapidly spreading — entire plant can collapse in days", "Firm dark brown lesions on fruits", "Stems show dark brown streaks"],
            "hi": ["पत्तियों पर बड़े पानी सोखे गहरे हरे/भूरे धब्बे", "पत्तियों के नीचे सफेद रोएंदार कवक वृद्धि (नम स्थितियों में)", "तेजी से फैलता है — पूरा पौधा दिनों में गिर सकता है", "फलों पर मजबूत गहरे भूरे घाव", "तनों पर गहरी भूरी धारियां"]
        },
        "favorable_conditions": {"en": "Cool (15-22°C), wet weather with persistent rainfall or fog. Devastates overnight.", "hi": "ठंडा (15-22°C), लगातार बारिश या कोहरे के साथ गीला मौसम। रात भर में तबाह करता है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "metalaxyl_mancozeb", "dosage": "2.5 g/litre water", "timing": "Preventive before expected wet weather"},
                {"pesticide": "cymoxanil_mancozeb", "dosage": "3 g/litre water", "timing": "At first symptoms — systemic + contact action"},
                {"pesticide": "dimethomorph_50wp", "dosage": "1 g/litre water", "timing": "For resistant strains"}
            ],
            "organic": {"en": "Copper-based sprays (Bordeaux mixture 1%). Remove and destroy infected plants immediately. Don't compost infected material.", "hi": "तांबा-आधारित छिड़काव (बोर्डो मिश्रण 1%)। संक्रमित पौधों को तुरंत हटाकर नष्ट करें। संक्रमित सामग्री की खाद न बनाएं।"}
        },
        "prevention": {"en": ["Use resistant varieties", "Avoid overhead irrigation", "Good air circulation", "Destroy infected plant material", "Preventive fungicide in rainy season"], "hi": ["प्रतिरोधी किस्में उगाएं", "ऊपर से सिंचाई से बचें", "अच्छा हवा संचार", "संक्रमित पौधा सामग्री नष्ट करें", "बारिश के मौसम में निवारक फफूंदनाशक"]},
        "severity": "critical",
        "image_indicators": {"primary_color": "dark-green-brown", "pattern": "large water-soaked patches", "affected_parts": ["leaves", "fruits", "stems"], "color_changes": ["water-soaked green", "brown collapse", "white fuzz underneath"]}
    },

    "tomato_bacterial_wilt": {
        "name": {"en": "Tomato Bacterial Wilt", "hi": "टमाटर का जीवाणु मुरझाना"},
        "type": "bacterial",
        "affected_crops": ["tomato", "potato", "chilli"],
        "causal_organism": "Ralstonia solanacearum",
        "symptoms": {
            "en": ["Sudden permanent wilting without yellowing", "Lower leaves wilt first, then entire plant", "Brown discoloration of vascular tissue (cut stem — brown ring visible)", "Bacterial ooze test: cut stem placed in water shows milky streaming"],
            "hi": ["बिना पीलेपन के अचानक स्थायी मुरझाना", "पहले निचली पत्तियां मुरझाती हैं, फिर पूरा पौधा", "संवहनी ऊतक का भूरा रंग (तना काटें — भूरा घेरा दिखता है)", "जीवाणु रिसाव परीक्षण: कटा तना पानी में रखने पर दूधिया धारा दिखाता है"]
        },
        "favorable_conditions": {"en": "Warm (28-35°C), moist soil, waterlogged conditions. Soil-borne pathogen.", "hi": "गर्म (28-35°C), नम मिट्टी, जलभराव वाली स्थितियां। मिट्टी जनित रोगकारक।"},
        "treatment": {
            "chemical": [
                {"pesticide": "streptomycin_sulphate", "dosage": "0.5 g/litre (streptocycline) soil drench", "timing": "At early wilting stage"},
                {"pesticide": "copper_oxychloride_50wp", "dosage": "3 g/litre soil drench", "timing": "Preventive application"}
            ],
            "organic": {"en": "Trichoderma viride + Pseudomonas fluorescens soil application. Grafting on resistant rootstock is most effective. Bio-fumigation with mustard cake.", "hi": "ट्राइकोडर्मा विरिडे + स्यूडोमोनास फ्लोरेसेंस मिट्टी में। प्रतिरोधी रूटस्टॉक पर ग्राफ्टिंग सबसे प्रभावी। सरसों की खली से जैव-धूमन।"}
        },
        "prevention": {"en": ["Crop rotation with non-solanaceous crops (at least 3 years)", "Improve drainage — avoid waterlogging", "Use resistant rootstock for grafting", "Add lime to raise soil pH above 7.0", "Solarize soil before planting"], "hi": ["गैर-सोलनेसी फसलों के साथ फसल चक्र (कम से कम 3 साल)", "जल निकासी सुधारें — जलभराव से बचें", "ग्राफ्टिंग के लिए प्रतिरोधी रूटस्टॉक उपयोग करें", "मिट्टी pH 7.0 से ऊपर करने के लिए चूना डालें", "रोपण से पहले मिट्टी का सौरीकरण करें"]},
        "severity": "critical",
        "image_indicators": {"primary_color": "green-wilted", "pattern": "wilting without discoloration", "affected_parts": ["whole plant", "stems"], "color_changes": ["green wilting", "brown vascular ring"]}
    },

    "tomato_leaf_curl_virus": {
        "name": {"en": "Tomato Leaf Curl Virus (ToLCV)", "hi": "टमाटर का पत्ती मरोड़ विषाणु"},
        "type": "viral",
        "affected_crops": ["tomato", "chilli"],
        "causal_organism": "Tomato leaf curl virus (Begomovirus, transmitted by whitefly)",
        "symptoms": {
            "en": ["Upward curling and cupping of leaves", "Leaves become leathery, thick, and crinkled", "Severe stunting of plant", "Flower drop, no fruit set", "Yellow margins on curled leaves"],
            "hi": ["पत्तियों का ऊपर की ओर मुड़ना और कप जैसा होना", "पत्तियां चमड़े जैसी, मोटी और सिकुड़ी हुई", "पौधे का गंभीर बौनापन", "फूल गिरना, फल न लगना", "मुड़ी पत्तियों पर पीले किनारे"]
        },
        "favorable_conditions": {"en": "High whitefly populations, warm (25-35°C) dry weather. Whitefly is the vector.", "hi": "अधिक सफेद मक्खी, गर्म (25-35°C) सूखा मौसम। सफेद मक्खी वाहक है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "imidacloprid_17_8sl", "dosage": "0.3 ml/litre water", "timing": "Spray for whitefly control every 10-15 days"},
                {"pesticide": "thiamethoxam_25wg", "dosage": "0.3 g/litre water", "timing": "Alternative — systemic action"}
            ],
            "organic": {"en": "Yellow sticky traps for whitefly monitoring. Neem oil 5ml/litre spray. Remove and destroy infected plants early. Grow resistant varieties.", "hi": "सफेद मक्खी निगरानी के लिए पीले चिपचिपे जाल। नीम तेल 5 मिली/लीटर छिड़काव। संक्रमित पौधे जल्दी हटाकर नष्ट करें। प्रतिरोधी किस्में उगाएं।"}
        },
        "prevention": {"en": ["Control whitefly vector — the only effective prevention", "Use ToLCV-resistant varieties", "Yellow sticky traps @ 12/acre", "Neem oil spray as whitefly repellent", "Avoid planting near old infected crops"], "hi": ["सफेद मक्खी वाहक नियंत्रित करें — एकमात्र प्रभावी रोकथाम", "ToLCV-प्रतिरोधी किस्में उगाएं", "पीले चिपचिपे जाल @ 12/एकड़", "सफेद मक्खी भगाने के लिए नीम तेल छिड़काव", "पुरानी संक्रमित फसलों के पास रोपण से बचें"]},
        "severity": "critical",
        "image_indicators": {"primary_color": "yellow-green", "pattern": "leaf curling upward", "affected_parts": ["leaves", "whole plant"], "color_changes": ["yellow margins", "leaf curling", "stunted growth"]}
    },

    # ── Potato Diseases ───────────────────────────────────────
    "potato_late_blight": {
        "name": {"en": "Potato Late Blight", "hi": "आलू का लेट ब्लाइट"},
        "type": "oomycete",
        "affected_crops": ["potato", "tomato"],
        "causal_organism": "Phytophthora infestans",
        "symptoms": {
            "en": ["Water-soaked dark spots on leaf tips and margins", "White mildew on leaf underside in humid conditions", "Rapidly spreads — field looks scorched within days", "Brown granular rot in tubers starting from skin"],
            "hi": ["पत्ती सिरों और किनारों पर पानी सोखे गहरे धब्बे", "नम स्थितियों में पत्ती के नीचे सफेद फफूंद", "तेजी से फैलता है — खेत दिनों में झुलसा दिखता है", "छिलके से शुरू होकर कंदों में भूरा दानेदार सड़न"]
        },
        "favorable_conditions": {"en": "Cool nights (10-15°C), foggy/misty weather, high humidity (>90%). Most destructive in December-January.", "hi": "ठंडी रातें (10-15°C), कोहरे/धुंध का मौसम, उच्च आर्द्रता (>90%)। दिसंबर-जनवरी में सबसे विनाशकारी।"},
        "treatment": {
            "chemical": [
                {"pesticide": "metalaxyl_mancozeb", "dosage": "2.5 g/litre water", "timing": "Preventive: spray before foggy weather starts"},
                {"pesticide": "cymoxanil_mancozeb", "dosage": "3 g/litre water", "timing": "Curative: at first symptoms"},
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Contact fungicide - every 7-10 days in season"}
            ],
            "organic": {"en": "Bordeaux mixture 1% spray. Use resistant varieties (Kufri Jyoti). Destroy infected haulms before harvest.", "hi": "बोर्डो मिश्रण 1% छिड़काव। प्रतिरोधी किस्में (कुफरी ज्योति) उगाएं। कटाई से पहले संक्रमित बेलें नष्ट करें।"}
        },
        "prevention": {"en": ["Spray preventively before foggy season", "Use resistant varieties", "Dehaulm 10-15 days before harvest", "Don't irrigate during foggy weather", "Destroy volunteer potato plants"], "hi": ["कोहरे के मौसम से पहले निवारक छिड़काव", "प्रतिरोधी किस्में उगाएं", "कटाई से 10-15 दिन पहले बेलें काटें", "कोहरे के मौसम में सिंचाई न करें", "स्वयंसेवी आलू पौधे नष्ट करें"]},
        "severity": "critical",
        "image_indicators": {"primary_color": "dark-brown-black", "pattern": "water-soaked spreading patches", "affected_parts": ["leaves", "tubers"], "color_changes": ["water-soaked dark", "white mildew", "brown rot"]}
    },

    # ── Cotton Diseases ───────────────────────────────────────
    "cotton_bacterial_blight": {
        "name": {"en": "Cotton Bacterial Blight (Angular Leaf Spot)", "hi": "कपास का जीवाणु झुलसा"},
        "type": "bacterial",
        "affected_crops": ["cotton"],
        "causal_organism": "Xanthomonas citri pv. malvacearum",
        "symptoms": {
            "en": ["Small water-soaked angular spots on leaves (limited by veins)", "Spots turn brown-black, coalesce", "Black arm: dark brown to black lesions on stems and branches", "Boll rot: water-soaked round spots on bolls"],
            "hi": ["पत्तियों पर छोटे पानी सोखे कोणीय धब्बे (शिराओं से सीमित)", "धब्बे भूरे-काले होकर मिल जाते हैं", "ब्लैक आर्म: तनों और शाखाओं पर गहरे भूरे से काले घाव", "बॉल रॉट: टिंडों पर पानी सोखे गोल धब्बे"]
        },
        "favorable_conditions": {"en": "Warm (30-35°C), humid, rainy weather with wind-driven rain.", "hi": "गर्म (30-35°C), नम, हवा से चलती बारिश के साथ बारिश का मौसम।"},
        "treatment": {
            "chemical": [
                {"pesticide": "streptomycin_sulphate", "dosage": "0.5 g/litre (streptocycline) + Copper oxychloride 3g/litre", "timing": "At first symptoms, repeat in 10 days"},
                {"pesticide": "copper_oxychloride_50wp", "dosage": "3 g/litre water", "timing": "Preventive spray in rainy season"}
            ],
            "organic": {"en": "Acid-delinted certified seed. Seed treatment with hot water (56°C, 30 min). Resistant varieties.", "hi": "अम्ल-रोएंविहीन प्रमाणित बीज। गर्म पानी से बीज उपचार (56°C, 30 मिनट)। प्रतिरोधी किस्में।"}
        },
        "prevention": {"en": ["Acid delinting of seeds", "Use certified disease-free seeds", "Seed treatment with copper or antibiotics", "Avoid working in wet fields", "Crop rotation"], "hi": ["बीजों का अम्ल रोएं हटाना", "प्रमाणित रोग-मुक्त बीज उपयोग", "तांबा या एंटीबायोटिक से बीज उपचार", "गीले खेतों में काम से बचें", "फसल चक्र"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "brown-black", "pattern": "angular spots between veins", "affected_parts": ["leaves", "stems", "bolls"], "color_changes": ["water-soaked angular", "brown-black spots", "dark stems"]}
    },

    "cotton_leaf_curl_virus": {
        "name": {"en": "Cotton Leaf Curl Virus (CLCuV)", "hi": "कपास का पत्ती मरोड़ विषाणु"},
        "type": "viral",
        "affected_crops": ["cotton"],
        "causal_organism": "Cotton leaf curl virus (Begomovirus, transmitted by whitefly)",
        "symptoms": {
            "en": ["Upward/downward curling of leaves", "Thickening of veins — enations (dark green pimple-like growths on leaf underside)", "Stunted growth with bushy appearance", "Drastically reduced boll formation"],
            "hi": ["पत्तियों का ऊपर/नीचे मुड़ना", "शिराओं का मोटा होना — एनेशन (पत्ती के नीचे गहरे हरे दाने जैसी वृद्धि)", "झाड़ीदार दिखावट के साथ बौनापन", "टिंडा बनने में भारी कमी"]
        },
        "favorable_conditions": {"en": "High whitefly population, warm (30-35°C) weather. Major threat in North India.", "hi": "अधिक सफेद मक्खी, गर्म (30-35°C) मौसम। उत्तर भारत में बड़ा खतरा।"},
        "treatment": {
            "chemical": [
                {"pesticide": "imidacloprid_17_8sl", "dosage": "0.3 ml/litre water", "timing": "For whitefly control — spray every 10-15 days"},
                {"pesticide": "thiamethoxam_25wg", "dosage": "0.3 g/litre water", "timing": "Alternate with Imidacloprid"}
            ],
            "organic": {"en": "Yellow sticky traps. Neem oil 5ml/litre. Remove infected plants. Use CLCuV-tolerant varieties.", "hi": "पीले चिपचिपे जाल। नीम तेल 5 मिली/लीटर। संक्रमित पौधे हटाएं। CLCuV-सहनशील किस्में उगाएं।"}
        },
        "prevention": {"en": ["Control whitefly vector", "Use CLCuV-tolerant varieties", "Timely sowing (avoid late planting)", "Yellow sticky traps", "Seed treatment with Imidacloprid"], "hi": ["सफेद मक्खी वाहक नियंत्रित करें", "CLCuV-सहनशील किस्में उगाएं", "समय पर बुवाई (देर से बुवाई से बचें)", "पीले चिपचिपे जाल", "इमिडाक्लोप्रिड से बीज उपचार"]},
        "severity": "critical",
        "image_indicators": {"primary_color": "dark-green", "pattern": "leaf curling with vein swelling", "affected_parts": ["leaves", "whole plant"], "color_changes": ["dark green", "vein thickening", "leaf curling"]}
    },

    # ── Sugarcane Diseases ───────────────────────────────────────
    "sugarcane_red_rot": {
        "name": {"en": "Sugarcane Red Rot", "hi": "गन्ने का लाल सड़न"},
        "type": "fungal",
        "affected_crops": ["sugarcane"],
        "causal_organism": "Colletotrichum falcatum",
        "symptoms": {
            "en": ["Yellowing and drying of upper leaves", "Split open cane: red discoloration of internal tissue with white patches", "Rotten smell from infected internodes", "Hollow internodes in advanced stages"],
            "hi": ["ऊपरी पत्तियों का पीला होना और सूखना", "गन्ना चीरने पर: सफेद धब्बों के साथ आंतरिक ऊतक का लाल रंग", "संक्रमित गांठों से सड़ी गंध", "उन्नत अवस्थाओं में खोखली गांठें"]
        },
        "favorable_conditions": {"en": "High humidity, waterlogging, temperature 25-30°C. Spread through infected seed canes.", "hi": "उच्च आर्द्रता, जलभराव, तापमान 25-30°C। संक्रमित बीज गन्ने से फैलता है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "carbendazim_50wp", "dosage": "2 g/litre — sett treatment for 30 min", "timing": "Before planting"},
                {"pesticide": "thiophanate_methyl_70wp", "dosage": "2 g/litre — sett dip", "timing": "Alternative treatment"}
            ],
            "organic": {"en": "Use disease-free seed canes from certified nurseries. Hot water treatment (50°C, 2 hours) of setts.", "hi": "प्रमाणित नर्सरी से रोग-मुक्त बीज गन्ना उपयोग करें। टुकड़ों का गर्म पानी उपचार (50°C, 2 घंटे)।"}
        },
        "prevention": {"en": ["Use disease-free seed canes", "Hot water treatment of setts", "Avoid waterlogging", "Crop rotation", "Use resistant varieties (Co-86032, CoJ-64)"], "hi": ["रोग-मुक्त बीज गन्ना उपयोग", "टुकड़ों का गर्म पानी उपचार", "जलभराव से बचें", "फसल चक्र", "प्रतिरोधी किस्में (Co-86032, CoJ-64) उगाएं"]},
        "severity": "high",
        "image_indicators": {"primary_color": "red-brown", "pattern": "internal red discoloration", "affected_parts": ["stems", "leaves"], "color_changes": ["red internal tissue", "white patches", "yellow leaves"]}
    },

    # ── Maize Diseases ───────────────────────────────────────
    "maize_leaf_blight": {
        "name": {"en": "Maize Northern Leaf Blight (Turcicum Blight)", "hi": "मक्का का उत्तरी पत्ती झुलसा"},
        "type": "fungal",
        "affected_crops": ["maize"],
        "causal_organism": "Exserohilum turcicum",
        "symptoms": {
            "en": ["Long (2-15 cm) elliptical cigar-shaped greyish-green lesions on leaves", "Lesions start on lower leaves and progress upward", "Severe infection covers entire leaf surface", "Reduced grain filling and ear rot"],
            "hi": ["पत्तियों पर लंबे (2-15 सेमी) अंडाकार सिगार-आकार के स्लेटी-हरे घाव", "घाव निचली पत्तियों से शुरू होकर ऊपर बढ़ते हैं", "गंभीर संक्रमण पूरी पत्ती सतह को ढकता है", "दाना भरने में कमी और बाली सड़न"]
        },
        "favorable_conditions": {"en": "Heavy dew, moderate temperature (18-27°C), cloudy weather. Rainy season.", "hi": "भारी ओस, मध्यम तापमान (18-27°C), बादल मौसम। बारिश का मौसम।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "At first symptoms, repeat in 10-15 days"},
                {"pesticide": "propiconazole_25ec", "dosage": "1 ml/litre water", "timing": "For systemic action"}
            ],
            "organic": {"en": "Remove lower infected leaves. Crop rotation. Use resistant hybrids.", "hi": "निचली संक्रमित पत्तियां हटाएं। फसल चक्र। प्रतिरोधी संकर उगाएं।"}
        },
        "prevention": {"en": ["Use resistant hybrids", "Crop rotation with non-host crops", "Destroy crop residues", "Balanced fertilization"], "hi": ["प्रतिरोधी संकर उगाएं", "गैर-मेजबान फसलों के साथ फसल चक्र", "फसल अवशेष नष्ट करें", "संतुलित उर्वरक"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "grey-green", "pattern": "long cigar-shaped lesions", "affected_parts": ["leaves"], "color_changes": ["grey-green elongated", "cigar shaped"]}
    },

    # ── Onion Diseases ───────────────────────────────────────
    "onion_purple_blotch": {
        "name": {"en": "Onion Purple Blotch", "hi": "प्याज का जामुनी धब्बा"},
        "type": "fungal",
        "affected_crops": ["onion"],
        "causal_organism": "Alternaria porri",
        "symptoms": {
            "en": ["Purple/dark brown elliptical lesions on leaves", "Concentric zones in lesions (target-board pattern)", "Lesions often with yellow border", "Severely affected leaves collapse from tip"],
            "hi": ["पत्तियों पर बैंगनी/गहरे भूरे अंडाकार घाव", "घावों में संकेंद्रित क्षेत्र (लक्ष्य-बोर्ड पैटर्न)", "घाव अक्सर पीले किनारे के साथ", "गंभीर रूप से प्रभावित पत्तियां सिरे से गिरती हैं"]
        },
        "favorable_conditions": {"en": "Warm (21-30°C), humid conditions with alternating wet-dry periods. Thrips damage predisposes.", "hi": "गर्म (21-30°C), बारी-बारी से गीले-सूखे समय के साथ नम स्थितियां। थ्रिप्स क्षति संक्रमण बढ़ाती है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water + sticker", "timing": "Preventive spray every 10-14 days"},
                {"pesticide": "tebuconazole_25ec", "dosage": "1 ml/litre water", "timing": "At first symptoms"},
                {"pesticide": "chlorothalonil_75wp", "dosage": "2 g/litre water", "timing": "Alternative spray"}
            ],
            "organic": {"en": "Trichoderma seed treatment. Neem oil 3ml/litre. Control thrips first — they create entry points.", "hi": "ट्राइकोडर्मा बीज उपचार। नीम तेल 3 मिली/लीटर। पहले थ्रिप्स नियंत्रित करें — वे प्रवेश बिंदु बनाते हैं।"}
        },
        "prevention": {"en": ["Control thrips — primary entry point for infection", "Good air circulation", "Avoid overhead irrigation", "Crop rotation (2-3 years)", "Remove crop debris"], "hi": ["थ्रिप्स नियंत्रित करें — संक्रमण का प्राथमिक प्रवेश बिंदु", "अच्छा हवा संचार", "ऊपर से सिंचाई से बचें", "फसल चक्र (2-3 साल)", "फसल मलबा हटाएं"]},
        "severity": "high",
        "image_indicators": {"primary_color": "purple-brown", "pattern": "elliptical with concentric rings", "affected_parts": ["leaves"], "color_changes": ["purple lesions", "yellow borders", "brown collapse"]}
    },

    # ── Mustard Diseases ───────────────────────────────────────
    "mustard_alternaria_blight": {
        "name": {"en": "Mustard Alternaria Blight", "hi": "सरसों का अल्टरनेरिया झुलसा"},
        "type": "fungal",
        "affected_crops": ["mustard"],
        "causal_organism": "Alternaria brassicae, A. brassicicola",
        "symptoms": {
            "en": ["Dark brown circular spots with concentric rings on leaves", "Spots on pods cause premature drying", "Siliqua (pod) infection leads to shrivelled seeds", "Dark canker on stem"],
            "hi": ["पत्तियों पर संकेंद्रित वलयों वाले गहरे भूरे गोल धब्बे", "फलियों पर धब्बे से समय पूर्व सूखना", "फली संक्रमण से सिकुड़े बीज", "तने पर गहरा व्रण"]
        },
        "favorable_conditions": {"en": "Warm (20-25°C), humid, rainy weather. Late-sown crops more susceptible.", "hi": "गर्म (20-25°C), नम, बारिश का मौसम। देर से बोई फसलें अधिक संवेदनशील।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "At first symptoms, repeat 3 sprays at 10-day intervals"},
                {"pesticide": "iprodione_50wp", "dosage": "2 g/litre water", "timing": "At pod formation stage"}
            ],
            "organic": {"en": "Trichoderma seed treatment. Timely sowing reduces disease pressure.", "hi": "ट्राइकोडर्मा से बीज उपचार। समय पर बुवाई से रोग दबाव कम होता है।"}
        },
        "prevention": {"en": ["Timely sowing (mid-October)", "Use resistant varieties", "Seed treatment", "Crop rotation", "Destroy crop residues"], "hi": ["समय पर बुवाई (मध्य अक्टूबर)", "प्रतिरोधी किस्में उगाएं", "बीज उपचार", "फसल चक्र", "फसल अवशेष नष्ट करें"]},
        "severity": "high",
        "image_indicators": {"primary_color": "dark-brown", "pattern": "concentric ring spots", "affected_parts": ["leaves", "pods", "stems"], "color_changes": ["brown concentric", "pod browning"]}
    },

    "mustard_white_rust": {
        "name": {"en": "Mustard White Rust", "hi": "सरसों का सफेद रतुआ"},
        "type": "oomycete",
        "affected_crops": ["mustard"],
        "causal_organism": "Albugo candida",
        "symptoms": {
            "en": ["White raised pustules (blisters) on leaf underside", "Corresponding yellow spots on upper surface", "Stag-head deformity: swollen, distorted inflorescence", "Sterile flowers, no seed set"],
            "hi": ["पत्ती के नीचे सफेद उभरे दाने (छाले)", "ऊपरी सतह पर संबंधित पीले धब्बे", "हिरन-सिर विकृति: सूजी, विकृत पुष्पक्रम", "बंजर फूल, बीज न बनना"]
        },
        "favorable_conditions": {"en": "Cool (12-22°C), humid, cloudy weather with morning dew.", "hi": "ठंडा (12-22°C), नम, सुबह की ओस के साथ बादल मौसम।"},
        "treatment": {
            "chemical": [
                {"pesticide": "metalaxyl_mancozeb", "dosage": "2.5 g/litre water", "timing": "At first symptoms + repeat in 15 days"},
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray"}
            ],
            "organic": {"en": "Remove and destroy stag-head formations early. Use resistant varieties.", "hi": "हिरन-सिर विकृतियां जल्दी हटाकर नष्ट करें। प्रतिरोधी किस्में उगाएं।"}
        },
        "prevention": {"en": ["Use resistant/tolerant varieties", "Seed treatment with Metalaxyl", "Timely sowing", "Destroy infected plant debris", "Remove stag-heads immediately"], "hi": ["प्रतिरोधी/सहनशील किस्में उगाएं", "मेटालैक्सिल से बीज उपचार", "समय पर बुवाई", "संक्रमित पौधा मलबा नष्ट करें", "हिरन-सिर तुरंत हटाएं"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "white-yellow", "pattern": "white blisters underside", "affected_parts": ["leaves", "inflorescence"], "color_changes": ["white blisters", "yellow upper", "stag-head"]}
    },

    # ── Additional General Diseases ───────────────────────────
    "fusarium_wilt_general": {
        "name": {"en": "Fusarium Wilt (General)", "hi": "फ्यूजेरियम उकठा (सामान्य)"},
        "type": "fungal",
        "affected_crops": ["tomato", "cotton", "chickpea", "banana", "chilli"],
        "causal_organism": "Fusarium oxysporum (various formae speciales)",
        "symptoms": {
            "en": ["Progressive wilting starting from lower leaves", "Yellowing of leaves on one side of plant", "Browning of vascular tissue (cut stem for diagnosis)", "Stunted growth, reduced yield"],
            "hi": ["निचली पत्तियों से शुरू होकर धीरे-धीरे मुरझाना", "पौधे के एक तरफ पत्तियों का पीला होना", "संवहनी ऊतक का भूरा होना (निदान के लिए तना काटें)", "बौनापन, उपज में कमी"]
        },
        "favorable_conditions": {"en": "Warm soil (24-28°C), acidic pH (<6.0), light sandy soils, monoculture.", "hi": "गर्म मिट्टी (24-28°C), अम्लीय pH (<6.0), हल्की बलुई मिट्टी, एकल फसल।"},
        "treatment": {
            "chemical": [
                {"pesticide": "carbendazim_50wp", "dosage": "2 g/litre — soil drench", "timing": "At early wilt symptoms"},
                {"pesticide": "thiophanate_methyl_70wp", "dosage": "1 g/litre — soil drench", "timing": "Alternative to Carbendazim"}
            ],
            "organic": {"en": "Trichoderma viride soil application @ 2.5 kg/ha. Pseudomonas fluorescens seed + soil treatment. Bio-fumigation with mustard.", "hi": "ट्राइकोडर्मा विरिडे मिट्टी में @ 2.5 किग्रा/हेक्टेयर। स्यूडोमोनास फ्लोरेसेंस बीज + मिट्टी उपचार। सरसों से जैव-धूमन।"}
        },
        "prevention": {"en": ["Crop rotation (4+ years with non-host)", "Raise soil pH with lime", "Use resistant varieties/rootstocks", "Soil solarization", "Trichoderma soil amendment"], "hi": ["फसल चक्र (4+ साल गैर-मेजबान के साथ)", "चूने से मिट्टी pH बढ़ाएं", "प्रतिरोधी किस्में/रूटस्टॉक उपयोग", "मिट्टी का सौरीकरण", "ट्राइकोडर्मा मिट्टी संशोधन"]},
        "severity": "high",
        "image_indicators": {"primary_color": "yellow-brown", "pattern": "one-sided wilting", "affected_parts": ["whole plant", "stems"], "color_changes": ["yellow one-sided", "brown vascular", "wilting"]}
    },

    "powdery_mildew_general": {
        "name": {"en": "Powdery Mildew (General)", "hi": "चूर्णिल आसिता (सामान्य)"},
        "type": "fungal",
        "affected_crops": ["wheat", "mango", "chilli", "pea", "cabbage"],
        "causal_organism": "Erysiphe spp., Oidium spp., Blumeria spp.",
        "symptoms": {
            "en": ["White powdery patches on leaf surfaces, stems, flowers", "Patches spread and merge covering entire leaf", "Affected leaves curl, distort and dry", "Reduced flowering and fruit set"],
            "hi": ["पत्ती की सतहों, तनों, फूलों पर सफेद पाउडर जैसे धब्बे", "धब्बे फैलकर पूरी पत्ती ढक लेते हैं", "प्रभावित पत्तियां मुड़ती, विकृत और सूखती हैं", "फूलने और फल लगने में कमी"]
        },
        "favorable_conditions": {"en": "Moderate temperature (15-28°C), dry weather with high humidity (not rain). Shade and poor air circulation.", "hi": "मध्यम तापमान (15-28°C), उच्च आर्द्रता के साथ सूखा मौसम (बारिश नहीं)। छाया और खराब हवा संचार।"},
        "treatment": {
            "chemical": [
                {"pesticide": "sulphur_80wp", "dosage": "3 g/litre water", "timing": "At first appearance, repeat every 10-14 days"},
                {"pesticide": "hexaconazole_5ec", "dosage": "2 ml/litre water", "timing": "For systemic action"},
                {"pesticide": "myclobutanil_10wp", "dosage": "1 g/litre water", "timing": "For resistant strains"}
            ],
            "organic": {"en": "Milk spray (1:9 with water). Baking soda 5g/litre + liquid soap. Neem oil 3ml/litre. Improve air circulation.", "hi": "दूध छिड़काव (1:9 पानी के साथ)। बेकिंग सोडा 5 ग्राम/लीटर + तरल साबुन। नीम तेल 3 मिली/लीटर। हवा संचार सुधारें।"}
        },
        "prevention": {"en": ["Good air circulation", "Avoid overcrowding", "Resistant varieties", "Morning watering (not evening)", "Remove infected plant parts promptly"], "hi": ["अच्छा हवा संचार", "भीड़ से बचें", "प्रतिरोधी किस्में", "सुबह पानी दें (शाम को नहीं)", "संक्रमित पौधों के हिस्से तुरंत हटाएं"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "white", "pattern": "powdery coating", "affected_parts": ["leaves", "stems", "flowers"], "color_changes": ["white powder", "leaf curling", "drying"]}
    },

    "root_rot_general": {
        "name": {"en": "Root Rot / Collar Rot (General)", "hi": "जड़ सड़न / कॉलर रॉट (सामान्य)"},
        "type": "fungal",
        "affected_crops": ["chickpea", "soybean", "groundnut", "chilli", "tomato"],
        "causal_organism": "Rhizoctonia solani, Sclerotium rolfsii, Macrophomina phaseolina",
        "symptoms": {
            "en": ["Seedling toppling (damping off in nursery)", "Brown/black lesion at stem base (collar region)", "Root system brown and decayed", "White fungal mycelium at collar region (Sclerotium)", "Sudden wilting of seedlings/young plants"],
            "hi": ["पौध गिरना (नर्सरी में डैम्पिंग ऑफ)", "तने के आधार (कॉलर क्षेत्र) पर भूरा/काला घाव", "जड़ प्रणाली भूरी और सड़ी", "कॉलर क्षेत्र पर सफेद कवक जालक (स्क्लेरोशियम)", "पौध/युवा पौधों का अचानक मुरझाना"]
        },
        "favorable_conditions": {"en": "Waterlogged soil, high temperature, poor drainage, dense planting.", "hi": "जलभराव मिट्टी, उच्च तापमान, खराब जल निकासी, घनी रोपाई।"},
        "treatment": {
            "chemical": [
                {"pesticide": "carbendazim_50wp", "dosage": "2 g/litre — soil drench around collar", "timing": "At early symptoms"},
                {"pesticide": "thiophanate_methyl_70wp", "dosage": "1 g/litre — soil drench", "timing": "Alternative"}
            ],
            "organic": {"en": "Trichoderma viride seed treatment @ 5g/kg + soil application @ 2.5 kg/ha. Bio-agents like Pseudomonas fluorescens.", "hi": "ट्राइकोडर्मा विरिडे बीज उपचार @ 5 ग्राम/किग्रा + मिट्टी में @ 2.5 किग्रा/हेक्टेयर। स्यूडोमोनास फ्लोरेसेंस जैसे जैव एजेंट।"}
        },
        "prevention": {"en": ["Improve drainage", "Seed treatment with fungicide + Trichoderma", "Avoid waterlogging", "Crop rotation", "Soil solarization in summer"], "hi": ["जल निकासी सुधारें", "फफूंदनाशक + ट्राइकोडर्मा से बीज उपचार", "जलभराव से बचें", "फसल चक्र", "गर्मियों में मिट्टी का सौरीकरण"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "brown-black", "pattern": "stem base lesion", "affected_parts": ["roots", "collar", "seedlings"], "color_changes": ["brown collar", "white mycelium", "root decay"]}
    },

    "downy_mildew_general": {
        "name": {"en": "Downy Mildew (General)", "hi": "मृदुल आसिता (सामान्य)"},
        "type": "oomycete",
        "affected_crops": ["maize", "onion", "mustard", "cabbage"],
        "causal_organism": "Peronospora spp., Plasmopara spp., Peronosclerospora spp.",
        "symptoms": {
            "en": ["Yellow to pale green patches on upper leaf surface", "White/grey/purple downy growth on lower leaf surface", "Leaf distortion and curling", "Systemic infection causes stunting (maize downy mildew)"],
            "hi": ["ऊपरी पत्ती सतह पर पीले से हल्के हरे धब्बे", "निचली पत्ती सतह पर सफेद/स्लेटी/बैंगनी रोएंदार वृद्धि", "पत्ती विकृति और मुड़ना", "प्रणालीगत संक्रमण से बौनापन (मक्के का मृदुल आसिता)"]
        },
        "favorable_conditions": {"en": "Cool (15-22°C), wet weather with heavy dew or drizzle. Occurs in winter/rainy season.", "hi": "ठंडा (15-22°C), भारी ओस या बूंदाबांदी के साथ गीला मौसम। सर्दी/बारिश के मौसम में होता है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "metalaxyl_mancozeb", "dosage": "2.5 g/litre water", "timing": "At first symptoms + repeat in 10-14 days"},
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray"}
            ],
            "organic": {"en": "Copper-based sprays (Bordeaux mixture). Improve air circulation. Remove infected leaves. Resistant varieties.", "hi": "तांबा-आधारित छिड़काव (बोर्डो मिश्रण)। हवा संचार सुधारें। संक्रमित पत्तियां हटाएं। प्रतिरोधी किस्में।"}
        },
        "prevention": {"en": ["Use resistant varieties", "Metalaxyl seed treatment", "Good drainage and air circulation", "Avoid overcrowding", "Destroy infected crop residues"], "hi": ["प्रतिरोधी किस्में उगाएं", "मेटालैक्सिल बीज उपचार", "अच्छी जल निकासी और हवा संचार", "भीड़ से बचें", "संक्रमित फसल अवशेष नष्ट करें"]},
        "severity": "medium",
        "image_indicators": {"primary_color": "yellow-green", "pattern": "downy growth underside", "affected_parts": ["leaves"], "color_changes": ["yellow upper", "white/grey underside", "curling"]}
    },

    "anthracnose_general": {
        "name": {"en": "Anthracnose (General)", "hi": "एन्थ्राक्नोज (सामान्य)"},
        "type": "fungal",
        "affected_crops": ["chilli", "mango", "banana", "tomato"],
        "causal_organism": "Colletotrichum spp.",
        "symptoms": {
            "en": ["Sunken circular lesions with dark margins on fruits", "Salmon/pink spore masses in lesions under humid conditions", "Die-back of twigs (mango)", "Fruit rot in chilli — called 'die-back' or 'fruit rot'"],
            "hi": ["फलों पर गहरे किनारों वाले धंसे गोल घाव", "नम स्थितियों में घावों में सैल्मन/गुलाबी बीजाणु समूह", "टहनी का सूखना (आम)", "मिर्च में फल सड़न — 'डाई-बैक' या 'फल सड़न' कहा जाता है"]
        },
        "favorable_conditions": {"en": "Warm (25-30°C), wet/humid weather. Rainy season. Spreads by rain splash.", "hi": "गर्म (25-30°C), गीला/नम मौसम। बारिश का मौसम। बारिश के छींटों से फैलता है।"},
        "treatment": {
            "chemical": [
                {"pesticide": "mancozeb_75wp", "dosage": "2.5 g/litre water", "timing": "Preventive spray starting at flowering"},
                {"pesticide": "carbendazim_50wp", "dosage": "1 g/litre water", "timing": "At first symptoms"},
                {"pesticide": "azoxystrobin_23sc", "dosage": "1 ml/litre water", "timing": "For resistant strains"}
            ],
            "organic": {"en": "Pre-harvest spray of Bordeaux mixture. Post-harvest hot water treatment (52°C, 10 min for mango). Trichoderma.", "hi": "कटाई पूर्व बोर्डो मिश्रण का छिड़काव। कटाई बाद गर्म पानी उपचार (52°C, 10 मिनट आम के लिए)। ट्राइकोडर्मा।"}
        },
        "prevention": {"en": ["Preventive sprays during flowering/fruiting", "Remove and destroy infected fruits", "Prune dead/infected twigs", "Avoid overhead irrigation", "Post-harvest treatment for fruits"], "hi": ["फूल/फल के दौरान निवारक छिड़काव", "संक्रमित फल हटाकर नष्ट करें", "मरी/संक्रमित टहनियां छांटें", "ऊपर से सिंचाई से बचें", "फलों का कटाई बाद उपचार"]},
        "severity": "high",
        "image_indicators": {"primary_color": "dark-brown-black", "pattern": "sunken lesions on fruits", "affected_parts": ["fruits", "twigs", "leaves"], "color_changes": ["sunken dark spots", "pink spores", "twig dieback"]}
    },
}


def get_disease(disease_id: str) -> dict | None:
    """Look up a disease by its ID."""
    return DISEASES.get(disease_id)


def search_diseases_by_crop(crop_name: str) -> list[dict]:
    """Find all diseases that affect a given crop."""
    crop_lower = crop_name.lower().strip()
    results = []
    for disease_id, disease in DISEASES.items():
        if crop_lower in [c.lower() for c in disease["affected_crops"]]:
            results.append({"id": disease_id, **disease})
    return results


def search_diseases_by_symptom(symptom_keywords: list[str], language: str = "en") -> list[dict]:
    """Find diseases matching symptom keywords."""
    results = []
    for disease_id, disease in DISEASES.items():
        symptoms_text = " ".join(disease["symptoms"][language]).lower()
        if any(kw.lower() in symptoms_text for kw in symptom_keywords):
            results.append({"id": disease_id, **disease})
    return results


def search_diseases_by_type(disease_type: str) -> list[dict]:
    """Find diseases by type (fungal, bacterial, viral, oomycete)."""
    return [
        {"id": did, **d}
        for did, d in DISEASES.items()
        if d["type"] == disease_type.lower()
    ]


def get_all_disease_names(language: str = "en") -> list[str]:
    """Return all disease names."""
    return [d["name"][language] for d in DISEASES.values()]
