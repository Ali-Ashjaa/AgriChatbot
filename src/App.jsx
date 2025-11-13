import React, { useState, useEffect } from 'react';
import { 
  MessageCircle, 
  Camera, 
  Cloud, 
  TrendingUp, 
  BookOpen, 
  Settings,
  Send,
  Upload,
  Thermometer,
  Droplets,
  Wind,
  Eye,
  Star,
  ChevronDown,
  Languages,
  User,
  Bot,
  Loader,
  CheckCircle,
  AlertTriangle
} from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('chat');
  const [language, setLanguage] = useState('en');
  const [messages, setMessages] = useState([
    {
      id: '1',
      text: 'Hello! I\'m your AI agricultural assistant. How can I help you today?',
      sender: 'bot',
      timestamp: new Date()
    }
  ]);
  const [newMessage, setNewMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const [weatherData] = useState({
    location: 'Delhi, India',
    temperature: 28,
    humidity: 65,
    windSpeed: 12,
    visibility: 8,
    condition: 'Partly Cloudy'
  });

  const [marketPrices] = useState([
    { crop: 'Wheat', price: 2150, change: 2.5, market: 'Delhi Mandi' },
    { crop: 'Rice', price: 3200, change: -1.2, market: 'Punjab Mandi' },
    { crop: 'Sugarcane', price: 350, change: 1.8, market: 'UP Mandi' },
    { crop: 'Cotton', price: 5800, change: 3.2, market: 'Gujarat Mandi' }
  ]);

  const crops = [
    {
      name: language === 'en' ? 'Wheat' : 'गेहूं',
      season: language === 'en' ? 'Rabi' : 'रबी',
      sowingTime: language === 'en' ? 'October-December' : 'अक्टूबर-दिसंबर',
      harvestTime: language === 'en' ? 'March-April' : 'मार्च-अप्रैल',
      tips: language === 'en' 
        ? ['Ensure proper seed treatment', 'Maintain 20-25cm row spacing', 'Apply balanced fertilizers'] 
        : ['उचित बीज उपचार सुनिश्चित करें', '20-25 सेमी पंक्ति अंतराल बनाए रखें', 'संतुलित उर्वरक का प्रयोग करें']
    },
    {
      name: language === 'en' ? 'Rice' : 'चावल',
      season: language === 'en' ? 'Kharif' : 'खरीफ',
      sowingTime: language === 'en' ? 'June-July' : 'जून-जुलाई',
      harvestTime: language === 'en' ? 'October-November' : 'अक्टूबर-नवंबर',
      tips: language === 'en' 
        ? ['Maintain 2-5cm water level', 'Use certified seeds', 'Control weeds regularly'] 
        : ['2-5 सेमी पानी का स्तर बनाए रखें', 'प्रमाणित बीजों का उपयोग करें', 'नियमित रूप से खरपतवार नियंत्रण करें']
    }
  ];

  const handleSendMessage = async (message) => {
    if (!message.trim()) return;

    const userMessage = {
      id: Date.now().toString(),
      text: message,
      sender: 'user',
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setNewMessage('');
    setIsTyping(true);

    // Simulate bot response
    setTimeout(() => {
      const botResponse = getBotResponse(message);
      const botMessage = {
        id: (Date.now() + 1).toString(),
        text: botResponse,
        sender: 'bot',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, botMessage]);
      setIsTyping(false);
    }, 1500);
  };

  const getBotResponse = (userMessage) => {
    const lowerMessage = userMessage.toLowerCase();
    
    // Enhanced response system with context analysis
    const analyzeQuery = (message) => {
      const words = message.split(' ');
      const context = {
        crops: [],
        topics: [],
        actions: [],
        problems: [],
        timeframe: null,
        location: null
      };
      
      // Crop detection
      const cropKeywords = {
        wheat: ['wheat', 'गेहूं', 'gehun'],
        rice: ['rice', 'चावल', 'chawal', 'धान', 'dhan'],
        sugarcane: ['sugarcane', 'गन्ना', 'ganna'],
        cotton: ['cotton', 'कपास', 'kapas'],
        maize: ['maize', 'corn', 'मक्का', 'makka'],
        tomato: ['tomato', 'टमाटर', 'tamatar'],
        potato: ['potato', 'आलू', 'aloo'],
        onion: ['onion', 'प्याज', 'pyaz']
      };
      
      // Topic detection
      const topicKeywords = {
        planting: ['plant', 'sow', 'seed', 'बुवाई', 'बोना', 'लगाना'],
        fertilizer: ['fertilizer', 'nutrient', 'उर्वरक', 'खाद', 'manure'],
        irrigation: ['water', 'irrigation', 'पानी', 'सिंचाई'],
        pest: ['pest', 'insect', 'bug', 'कीट', 'कीड़े'],
        disease: ['disease', 'infection', 'रोग', 'बीमारी'],
        harvest: ['harvest', 'crop', 'कटाई', 'फसल'],
        soil: ['soil', 'land', 'मिट्टी', 'भूमि'],
        weather: ['weather', 'rain', 'temperature', 'मौसम', 'बारिश'],
        market: ['price', 'sell', 'market', 'कीमत', 'बेचना', 'मंडी']
      };
      
      // Problem detection
      const problemKeywords = {
        yellowing: ['yellow', 'yellowing', 'पीला', 'पीलापन'],
        wilting: ['wilt', 'wilting', 'मुरझाना', 'सूखना'],
        spots: ['spot', 'spots', 'धब्बे', 'दाग'],
        growth: ['slow', 'poor', 'growth', 'धीमी', 'वृद्धि'],
        yield: ['low', 'yield', 'production', 'कम', 'उत्पादन']
      };
      
      // Time detection
      const timeKeywords = {
        now: ['now', 'currently', 'अभी', 'वर्तमान'],
        season: ['season', 'मौसम', 'समय'],
        month: ['january', 'february', 'march', 'april', 'may', 'june', 
               'july', 'august', 'september', 'october', 'november', 'december',
               'जनवरी', 'फरवरी', 'मार्च', 'अप्रैल', 'मई', 'जून',
               'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर']
      };
      
      // Analyze message for context
      Object.entries(cropKeywords).forEach(([crop, keywords]) => {
        if (keywords.some(keyword => message.includes(keyword))) {
          context.crops.push(crop);
        }
      });
      
      Object.entries(topicKeywords).forEach(([topic, keywords]) => {
        if (keywords.some(keyword => message.includes(keyword))) {
          context.topics.push(topic);
        }
      });
      
      Object.entries(problemKeywords).forEach(([problem, keywords]) => {
        if (keywords.some(keyword => message.includes(keyword))) {
          context.problems.push(problem);
        }
      });
      
      return context;
    };
    
    const generatePersonalizedResponse = (context, originalMessage) => {
      const { crops, topics, problems } = context;
      
      // Generate crop-specific responses
      if (crops.length > 0 && topics.length > 0) {
        const crop = crops[0];
        const topic = topics[0];
        
        const cropAdvice = {
          wheat: {
            planting: language === 'en' 
              ? 'For wheat planting: Use certified seeds, plant in October-November, maintain 20-25cm row spacing, and ensure proper seed depth of 3-5cm. Apply 120kg DAP and 60kg Urea per hectare at sowing.'
              : 'गेहूं की बुवाई के लिए: प्रमाणित बीज का उपयोग करें, अक्टूबर-नवंबर में बुवाई करें, 20-25 सेमी पंक्ति अंतराल रखें, और 3-5 सेमी बीज की गहराई सुनिश्चित करें। बुवाई के समय 120 किग्रा DAP और 60 किग्रा यूरिया प्रति हेक्टेयर डालें।',
            fertilizer: language === 'en'
              ? 'Wheat fertilizer schedule: At sowing - 120kg DAP + 60kg Urea. After 20-25 days - 60kg Urea. At flowering - 40kg Urea. Also apply 20kg Zinc Sulphate if soil is deficient.'
              : 'गेहूं उर्वरक कार्यक्रम: बुवाई के समय - 120 किग्रा DAP + 60 किग्रा यूरिया। 20-25 दिन बाद - 60 किग्रा यूरिया। फूल आने पर - 40 किग्रा यूरिया। मिट्टी में कमी हो तो 20 किग्रा जिंक सल्फेट भी डालें।',
            irrigation: language === 'en'
              ? 'Wheat irrigation: First irrigation 20-25 days after sowing, second at tillering (40-45 days), third at jointing (60-65 days), fourth at flowering (80-85 days), and fifth at grain filling (100-105 days).'
              : 'गेहूं की सिंचाई: पहली सिंचाई बुवाई के 20-25 दिन बाद, दूसरी कल्ले निकलने पर (40-45 दिन), तीसरी गांठ बनने पर (60-65 दिन), चौथी फूल आने पर (80-85 दिन), और पांचवीं दाना भरने पर (100-105 दिन)।',
            disease: language === 'en'
              ? 'Common wheat diseases: Rust (apply Propiconazole), Bunt (seed treatment with Vitavax), Powdery Mildew (spray Sulfur). Ensure proper field sanitation and crop rotation.'
              : 'गेहूं के सामान्य रोग: रतुआ (प्रोपिकोनाजोल का छिड़काव), कंडुआ (वाइटावैक्स से बीज उपचार), चूर्णिल आसिता (सल्फर का छिड़काव)। उचित खेत की सफाई और फसल चक्र सुनिश्चित करें।'
          },
          rice: {
            planting: language === 'en'
              ? 'Rice planting: Prepare nursery in May, transplant in June-July when seedlings are 25-30 days old. Maintain 2-3 seedlings per hill with 20x15cm spacing. Keep 2-5cm water level.'
              : 'चावल की रोपाई: मई में नर्सरी तैयार करें, जून-जुलाई में 25-30 दिन पुराने पौधे रोपें। 20x15 सेमी अंतराल पर प्रति गड्ढे में 2-3 पौधे रोपें। 2-5 सेमी पानी का स्तर बनाए रखें।',
            fertilizer: language === 'en'
              ? 'Rice fertilizer: Apply 60kg N, 30kg P2O5, 30kg K2O per hectare. Split nitrogen: 1/2 at transplanting, 1/4 at tillering, 1/4 at panicle initiation. Apply zinc if deficient.'
              : 'चावल उर्वरक: 60 किग्रा नाइट्रोजन, 30 किग्रा फास्फोरस, 30 किग्रा पोटाश प्रति हेक्टेयर। नाइट्रोजन को बांटें: आधा रोपाई के समय, चौथाई कल्ले निकलने पर, चौथाई बाली निकलने पर। कमी हो तो जिंक डालें।',
            irrigation: language === 'en'
              ? 'Rice irrigation: Maintain 2-5cm standing water throughout growing season. Drain field 10 days before harvest. Use alternate wetting and drying to save water.'
              : 'चावल की सिंचाई: पूरे बढ़ने के मौसम में 2-5 सेमी खड़ा पानी बनाए रखें। कटाई से 10 दिन पहले खेत को सुखाएं। पानी बचाने के लिए बारी-बारी से गीला और सूखा करें।',
            disease: language === 'en'
              ? 'Rice diseases: Blast (spray Tricyclazole), Bacterial Blight (use resistant varieties), Sheath Blight (apply Validamycin). Maintain proper plant spacing for air circulation.'
              : 'चावल के रोग: ब्लास्ट (ट्राइसाइक्लाजोल का छिड़काव), जीवाणु झुलसा (प्रतिरोधी किस्में उगाएं), शीथ ब्लाइट (वैलिडामाइसिन डालें)। हवा के संचार के लिए उचित पौधे की दूरी रखें।'
          },
          tomato: {
            planting: language === 'en'
              ? 'Tomato planting: Start seeds in nursery, transplant after 4-5 weeks. Plant spacing 60x45cm. Provide support stakes. Plant in well-drained, fertile soil with pH 6.0-7.0.'
              : 'टमाटर की रोपाई: नर्सरी में बीज बोएं, 4-5 सप्ताह बाद रोपाई करें। 60x45 सेमी अंतराल रखें। सहारे की छड़ी लगाएं। अच्छी जल निकासी वाली उपजाऊ मिट्टी में 6.0-7.0 pH पर लगाएं।',
            fertilizer: language === 'en'
              ? 'Tomato fertilizer: Apply 150kg N, 100kg P2O5, 100kg K2O per hectare. Weekly liquid fertilizer during fruiting. Add calcium to prevent blossom end rot.'
              : 'टमाटर उर्वरक: 150 किग्रा नाइट्रोजन, 100 किग्रा फास्फोरस, 100 किग्रा पोटाश प्रति हेक्टेयर। फल लगने के दौरान साप्ताहिक तरल उर्वरक। फूल सड़न रोकने के लिए कैल्शियम डालें।',
            disease: language === 'en'
              ? 'Tomato diseases: Early Blight (spray Mancozeb), Late Blight (use Metalaxyl), Wilt (soil treatment with Trichoderma). Ensure good air circulation and avoid overhead watering.'
              : 'टमाटर के रोग: अर्ली ब्लाइट (मैंकोजेब का छिड़काव), लेट ब्लाइट (मेटालैक्सिल का उपयोग), मुरझाना (ट्राइकोडर्मा से मिट्टी का उपचार)। अच्छा हवा संचार सुनिश्चित करें और ऊपर से पानी देने से बचें।'
          }
        };
        
        if (cropAdvice[crop] && cropAdvice[crop][topic]) {
          return cropAdvice[crop][topic];
        }
      }
      
      // Handle problem-specific queries
      if (problems.length > 0 && crops.length > 0) {
        const problem = problems[0];
        const crop = crops[0];
        
        const problemSolutions = {
          yellowing: language === 'en'
            ? `Yellow leaves in ${crop} can indicate: 1) Nitrogen deficiency - apply urea, 2) Overwatering - improve drainage, 3) Iron deficiency - apply iron chelate, 4) Natural aging of lower leaves. Check soil moisture and nutrient levels.`
            : `${crop} में पीली पत्तियां हो सकती हैं: 1) नाइट्रोजन की कमी - यूरिया डालें, 2) अधिक पानी - जल निकासी सुधारें, 3) आयरन की कमी - आयरन चिलेट डालें, 4) निचली पत्तियों का प्राकृतिक बुढ़ापा। मिट्टी की नमी और पोषक तत्वों की जांच करें।`,
          wilting: language === 'en'
            ? `Wilting in ${crop} may be due to: 1) Water stress - check irrigation, 2) Root rot - improve drainage, 3) Bacterial wilt - use resistant varieties, 4) Pest damage - inspect for insects. Immediate action needed.`
            : `${crop} में मुरझाना हो सकता है: 1) पानी की कमी - सिंचाई की जांच करें, 2) जड़ सड़न - जल निकासी सुधारें, 3) जीवाणु मुरझाना - प्रतिरोधी किस्में उगाएं, 4) कीट नुकसान - कीड़ों की जांच करें। तत्काल कार्रवाई आवश्यक।`,
          spots: language === 'en'
            ? `Leaf spots on ${crop} suggest fungal disease. Treatment: 1) Remove affected leaves, 2) Spray copper fungicide, 3) Improve air circulation, 4) Avoid overhead watering, 5) Apply preventive fungicide spray.`
            : `${crop} पर पत्ती के धब्बे फंगल रोग का संकेत हैं। उपचार: 1) प्रभावित पत्तियां हटाएं, 2) कॉपर फंगीसाइड का छिड़काव करें, 3) हवा का संचार सुधारें, 4) ऊपर से पानी देने से बचें, 5) रोकथाम के लिए फंगीसाइड का छिड़काव करें।`
        };
        
        if (problemSolutions[problem]) {
          return problemSolutions[problem];
        }
      }
      
      // Handle general farming questions
      if (topics.includes('soil')) {
        return language === 'en'
          ? 'Soil health is crucial for good crops. Key practices: 1) Test soil pH and nutrients annually, 2) Add organic matter like compost, 3) Practice crop rotation, 4) Avoid over-tillage, 5) Use cover crops, 6) Maintain proper drainage. Healthy soil = healthy crops!'
          : 'अच्छी फसल के लिए मिट्टी का स्वास्थ्य महत्वपूर्ण है। मुख्य तरीके: 1) वार्षिक मिट्टी pH और पोषक तत्वों की जांच, 2) कंपोस्ट जैसे जैविक पदार्थ डालें, 3) फसल चक्र अपनाएं, 4) अधिक जुताई से बचें, 5) आवरण फसलें उगाएं, 6) उचित जल निकासी बनाए रखें। स्वस्थ मिट्टी = स्वस्थ फसल!';
      }
      
      if (topics.includes('pest')) {
        return language === 'en'
          ? 'Integrated Pest Management (IPM) approach: 1) Monitor fields regularly, 2) Use beneficial insects, 3) Crop rotation and resistant varieties, 4) Biological controls first, 5) Chemical pesticides as last resort, 6) Follow safety guidelines. Prevention is better than cure!'
          : 'एकीकृत कीट प्रबंधन (IPM) दृष्टिकोण: 1) नियमित रूप से खेतों की निगरानी करें, 2) लाभकारी कीड़ों का उपयोग करें, 3) फसल चक्र और प्रतिरोधी किस्में, 4) पहले जैविक नियंत्रण, 5) रासायनिक कीटनाशक अंतिम उपाय के रूप में, 6) सुरक्षा दिशानिर्देशों का पालन करें। रोकथाम इलाज से बेहतर है!';
      }
      
      return null;
    };
    
    // Analyze the user's query
    const context = analyzeQuery(lowerMessage);
    const personalizedResponse = generatePersonalizedResponse(context, lowerMessage);
    
    if (personalizedResponse) {
      return personalizedResponse;
    }
    
    if (language === 'hi') {
      if (lowerMessage.includes('मौसम') || lowerMessage.includes('weather')) {
        return `दिल्ली में आज का मौसम: ${weatherData.temperature}°C, ${weatherData.condition}। आर्द्रता ${weatherData.humidity}% है।`;
      }
      if (lowerMessage.includes('कीमत') || lowerMessage.includes('मंडी') || lowerMessage.includes('price')) {
        return 'आज की मंडी की कीमतें: गेहूं ₹2150/क्विंटल, चावल ₹3200/क्विंटल। अधिक जानकारी के लिए मार्केट सेक्शन देखें।';
      }
      if (lowerMessage.includes('गेहूं') || lowerMessage.includes('wheat')) {
        return 'गेहूं रबी की फसल है। बुवाई अक्टूबर-दिसंबर में और कटाई मार्च-अप्रैल में करें। उचित बीज उपचार और संतुलित उर्वरक का प्रयोग करें।';
      }
      if (lowerMessage.includes('चावल') || lowerMessage.includes('rice')) {
        return 'चावल खरीफ की फसल है। बुवाई जून-जुलाई में और कटाई अक्टूबर-नवंबर में करें। 2-5 सेमी पानी का स्तर बनाए रखें और प्रमाणित बीजों का उपयोग करें।';
      }
      if (lowerMessage.includes('रोग') || lowerMessage.includes('बीमारी') || lowerMessage.includes('disease')) {
        return 'रोग की पहचान के लिए, कृपया रोग पहचान सुविधा का उपयोग करके प्रभावित पौधे की तस्वीर अपलोड करें। मैं सामान्य रोगों की पहचान करने और उपचार सुझाने में मदद कर सकता हूं।';
      }
      if (lowerMessage.includes('उर्वरक') || lowerMessage.includes('खाद')) {
        return 'संतुलित उर्वरक का प्रयोग करें। नाइट्रोजन, फास्फोरस और पोटाश का सही अनुपात महत्वपूर्ण है। मिट्टी की जांच कराकर उर्वरक की मात्रा तय करें।';
      }
      if (lowerMessage.includes('पानी') || lowerMessage.includes('सिंचाई')) {
        return 'सिंचाई का समय और मात्रा फसल के अनुसार तय करें। ड्रिप सिंचाई से पानी की बचत होती है। सुबह या शाम के समय सिंचाई करना बेहतर होता है।';
      }
      return 'मैं आपकी मदद करने के लिए यहाँ हूँ। आप मुझसे फसल, मौसम, मंडी की कीमतें और कृषि तकनीकों के बारे में पूछ सकते हैं।';
    }

    if (lowerMessage.includes('weather')) {
      return `Today's weather in ${weatherData.location}: ${weatherData.temperature}°C, ${weatherData.condition}. Humidity is ${weatherData.humidity}%.`;
    }
    if (lowerMessage.includes('price') || lowerMessage.includes('market')) {
      return 'Current market prices: Wheat ₹2150/quintal, Rice ₹3200/quintal. Check the Market section for more details.';
    }
    if (lowerMessage.includes('wheat')) {
      return 'Wheat is a Rabi crop. Sow during October-December and harvest in March-April. Ensure proper seed treatment and use balanced fertilizers.';
    }
    if (lowerMessage.includes('rice')) {
      return 'Rice is a Kharif crop. Sow during June-July and harvest in October-November. Maintain 2-5cm water level and use certified seeds.';
    }
    if (lowerMessage.includes('disease') || lowerMessage.includes('pest')) {
      return 'For disease identification, please use the Disease Detection feature to upload an image of the affected plant. I can help identify common diseases and suggest treatments.';
    }
    if (lowerMessage.includes('fertilizer') || lowerMessage.includes('nutrient')) {
      return 'Use balanced fertilizers with proper NPK ratio. Conduct soil testing to determine exact nutrient requirements. Organic fertilizers like compost and vermicompost are also beneficial.';
    }
    if (lowerMessage.includes('irrigation') || lowerMessage.includes('water')) {
      return 'Proper irrigation timing is crucial. Use drip irrigation for water conservation. Water early morning or evening to reduce evaporation. Monitor soil moisture levels regularly.';
    }
    if (lowerMessage.includes('pest') || lowerMessage.includes('insect')) {
      return 'Integrated Pest Management (IPM) is recommended. Use biological controls, crop rotation, and resistant varieties. Apply pesticides only when necessary and follow safety guidelines.';
    }
    if (lowerMessage.includes('soil') || lowerMessage.includes('land')) {
      return 'Maintain soil health through organic matter addition, proper drainage, and crop rotation. Regular soil testing helps determine pH and nutrient levels for optimal crop growth.';
    }
    if (lowerMessage.includes('seed') || lowerMessage.includes('variety')) {
      return 'Use certified seeds from reliable sources. Choose varieties suitable for your region and climate. Proper seed treatment prevents diseases and improves germination rates.';
    }
    if (lowerMessage.includes('hello') || lowerMessage.includes('hi') || lowerMessage.includes('hey')) {
      return 'Hello! Welcome to AgriAssist AI. I\'m here to help you with all your farming questions. You can ask me about crops, weather, diseases, market prices, and farming techniques.';
    }
    if (lowerMessage.includes('help') || lowerMessage.includes('what can you do')) {
      return 'I can help you with: 🌾 Crop advice and best practices, 🌤️ Weather information, 💰 Market prices, 🔍 Disease identification, 💧 Irrigation guidance, 🌱 Fertilizer recommendations, and much more!';
    }

    return 'I\'m here to help you with farming advice. You can ask me about crops, weather, market prices, and agricultural techniques. Feel free to ask anything!';
  };

  const handleImageUpload = (event) => {
    const file = event.target.files?.[0];
    if (file) {
      setSelectedImage(file);
      const reader = new FileReader();
      reader.onload = (e) => {
        setImagePreview(e.target?.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const analyzeDisease = async () => {
    if (!selectedImage) return;

    setIsAnalyzing(true);

    // Simulate disease detection
    setTimeout(() => {
      const diseases = [
        { disease: 'Leaf Blight', confidence: 87, treatment: 'Apply copper-based fungicide. Ensure proper drainage and avoid overhead watering.' },
        { disease: 'Powdery Mildew', confidence: 92, treatment: 'Use sulfur-based fungicide. Improve air circulation and reduce humidity.' },
        { disease: 'Rust Disease', confidence: 78, treatment: 'Apply systemic fungicide. Remove affected leaves and ensure proper spacing.' }
      ];

      const result = diseases[Math.floor(Math.random() * diseases.length)];
      
      const message = {
        id: Date.now().toString(),
        text: `Disease detected: ${result.disease} (${result.confidence}% confidence)`,
        sender: 'bot',
        timestamp: new Date(),
        type: 'disease-result',
        imageUrl: imagePreview,
        diseaseResult: result
      };

      setMessages(prev => [...prev, message]);
      setIsAnalyzing(false);
      setSelectedImage(null);
      setImagePreview(null);
    }, 3000);
  };

  useEffect(() => {
    // Update bot's initial message when language changes
    setMessages([{
      id: '1',
      text: language === 'en' ? 'Hello! I\'m your AI agricultural assistant. How can I help you today?' : 'नमस्ते! मैं आपका AI कृषि सहायक हूं। आज मैं आपकी कैसे मदद कर सकता हूं?',
      sender: 'bot',
      timestamp: new Date()
    }]);
  }, [language]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-50">
      {/* Header */}
      <header className="bg-white shadow-lg border-b-4 border-green-500">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-3">
              <div className="bg-green-500 p-2 rounded-xl">
                <BookOpen className="h-8 w-8 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">
                  {language === 'en' ? 'AgriAssist AI' : 'कृषि सहायक AI'}
                </h1>
                <p className="text-sm text-gray-600">
                  {language === 'en' ? 'Your Intelligent Farming Companion' : 'आपका बुद्धिमान खेती साथी'}
                </p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              <button
                onClick={() => setLanguage(language === 'en' ? 'hi' : 'en')}
                className="flex items-center space-x-2 px-4 py-2 bg-green-100 text-green-700 rounded-lg hover:bg-green-200 transition-colors"
              >
                <Languages className="h-4 w-4" />
                <span className="font-medium">{language === 'en' ? 'हिंदी' : 'English'}</span>
              </button>
            </div>
          </div>
          
          {/* Navigation */}
          <nav className="flex space-x-1 pb-4">
            {[
              { id: 'chat', icon: MessageCircle, label: language === 'en' ? 'Chat' : 'चैट' },
              { id: 'disease', icon: Camera, label: language === 'en' ? 'Disease Detection' : 'रोग पहचान' },
              { id: 'weather', icon: Cloud, label: language === 'en' ? 'Weather' : 'मौसम' },
              { id: 'market', icon: TrendingUp, label: language === 'en' ? 'Market Prices' : 'मंडी भाव' },
              { id: 'knowledge', icon: BookOpen, label: language === 'en' ? 'Knowledge Base' : 'जानकारी' }
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center space-x-2 px-4 py-2 rounded-lg font-medium transition-all ${
                  activeTab === tab.id
                    ? 'bg-green-500 text-white shadow-lg'
                    : 'text-gray-600 hover:bg-green-100 hover:text-green-700'
                }`}
              >
                <tab.icon className="h-4 w-4" />
                <span>{tab.label}</span>
              </button>
            ))}
          </nav>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Chat Interface */}
        {activeTab === 'chat' && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            <div className="bg-gradient-to-r from-green-500 to-emerald-600 p-4">
              <h2 className="text-xl font-bold text-white flex items-center">
                <MessageCircle className="h-5 w-5 mr-2" />
                {language === 'en' ? 'AI Assistant Chat' : 'AI सहायक चैट'}
              </h2>
            </div>
            
            <div className="h-96 overflow-y-auto p-4 space-y-4">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div className={`flex items-start space-x-3 max-w-xs lg:max-w-md ${
                    message.sender === 'user' ? 'flex-row-reverse space-x-reverse' : ''
                  }`}>
                    <div className={`w-8 h-8 rounded-full flex items-center justify-center ${
                      message.sender === 'user' ? 'bg-blue-500' : 'bg-green-500'
                    }`}>
                      {message.sender === 'user' ? (
                        <User className="h-4 w-4 text-white" />
                      ) : (
                        <Bot className="h-4 w-4 text-white" />
                      )}
                    </div>
                    <div className={`p-3 rounded-2xl ${
                      message.sender === 'user'
                        ? 'bg-blue-500 text-white'
                        : 'bg-gray-100 text-gray-900'
                    }`}>
                      {message.type === 'disease-result' && message.diseaseResult && (
                        <div className="mb-3">
                          <img 
                            src={message.imageUrl} 
                            alt="Analyzed crop" 
                            className="w-full h-32 object-cover rounded-lg mb-2"
                          />
                          <div className="bg-white p-3 rounded-lg">
                            <div className="flex items-center justify-between mb-2">
                              <span className="font-semibold text-red-600">
                                {message.diseaseResult.disease}
                              </span>
                              <span className="text-sm bg-green-100 text-green-700 px-2 py-1 rounded">
                                {message.diseaseResult.confidence}% {language === 'en' ? 'confidence' : 'विश्वसनीयता'}
                              </span>
                            </div>
                            <p className="text-sm text-gray-700">
                              <strong>{language === 'en' ? 'Treatment:' : 'उपचार:'}</strong> {message.diseaseResult.treatment}
                            </p>
                          </div>
                        </div>
                      )}
                      <p className="text-sm">{message.text}</p>
                      <p className="text-xs mt-1 opacity-70">
                        {message.timestamp.toLocaleTimeString()}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
              
              {isTyping && (
                <div className="flex justify-start">
                  <div className="flex items-start space-x-3">
                    <div className="w-8 h-8 rounded-full bg-green-500 flex items-center justify-center">
                      <Bot className="h-4 w-4 text-white" />
                    </div>
                    <div className="bg-gray-100 p-3 rounded-2xl">
                      <div className="flex space-x-1">
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0ms'}}></div>
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '150ms'}}></div>
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '300ms'}}></div>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
            
            <div className="border-t p-4">
              <div className="flex space-x-2">
                <input
                  type="text"
                  value={newMessage}
                  onChange={(e) => setNewMessage(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSendMessage(newMessage)}
                  placeholder={language === 'en' ? 'Ask about crops, weather, diseases...' : 'फसल, मौसम, रोग के बारे में पूछें...'}
                  className="flex-1 p-3 border border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-green-500 focus:border-transparent"
                />
                <button
                  onClick={() => handleSendMessage(newMessage)}
                  className="bg-green-500 text-white p-3 rounded-xl hover:bg-green-600 transition-colors"
                >
                  <Send className="h-5 w-5" />
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Disease Detection */}
        {activeTab === 'disease' && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            <div className="bg-gradient-to-r from-red-500 to-pink-600 p-4">
              <h2 className="text-xl font-bold text-white flex items-center">
                <Camera className="h-5 w-5 mr-2" />
                {language === 'en' ? 'Plant Disease Detection' : 'पौधे का रोग पहचान'}
              </h2>
            </div>
            
            <div className="p-6">
              <div className="text-center">
                <div className="border-2 border-dashed border-gray-300 rounded-xl p-8 mb-4">
                  {imagePreview ? (
                    <div className="space-y-4">
                      <img 
                        src={imagePreview} 
                        alt="Selected crop" 
                        className="max-w-xs mx-auto rounded-lg shadow-md"
                      />
                      <div className="flex space-x-4 justify-center">
                        <button
                          onClick={analyzeDisease}
                          disabled={isAnalyzing}
                          className="bg-red-500 text-white px-6 py-3 rounded-lg hover:bg-red-600 transition-colors disabled:opacity-50 flex items-center space-x-2"
                        >
                          {isAnalyzing ? <Loader className="h-4 w-4 animate-spin" /> : <Camera className="h-4 w-4" />}
                          <span>{isAnalyzing ? (language === 'en' ? 'Analyzing...' : 'विश्लेषण हो रहा है...') : (language === 'en' ? 'Analyze Disease' : 'रोग का विश्लेषण करें')}</span>
                        </button>
                        <button
                          onClick={() => {
                            setImagePreview(null);
                            setSelectedImage(null);
                          }}
                          className="bg-gray-500 text-white px-6 py-3 rounded-lg hover:bg-gray-600 transition-colors"
                        >
                          {language === 'en' ? 'Clear' : 'साफ करें'}
                        </button>
                      </div>
                    </div>
                  ) : (
                    <div>
                      <Upload className="h-16 w-16 text-gray-400 mx-auto mb-4" />
                      <h3 className="text-lg font-semibold text-gray-900 mb-2">
                        {language === 'en' ? 'Upload Plant Image' : 'पौधे की तस्वीर अपलोड करें'}
                      </h3>
                      <p className="text-gray-600 mb-4">
                        {language === 'en' 
                          ? 'Take a clear photo of the affected plant leaves for disease identification' 
                          : 'रोग की पहचान के लिए प्रभावित पत्तियों की स्पष्ट तस्वीर लें'
                        }
                      </p>
                      <label className="bg-red-500 text-white px-6 py-3 rounded-lg hover:bg-red-600 transition-colors cursor-pointer inline-block">
                        <input
                          type="file"
                          accept="image/*"
                          onChange={handleImageUpload}
                          className="hidden"
                        />
                        {language === 'en' ? 'Choose Image' : 'तस्वीर चुनें'}
                      </label>
                    </div>
                  )}
                </div>
                
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
                  <div className="bg-green-50 p-4 rounded-xl">
                    <CheckCircle className="h-8 w-8 text-green-500 mx-auto mb-2" />
                    <h4 className="font-semibold text-gray-900 mb-1">
                      {language === 'en' ? 'Accurate Detection' : 'सटीक पहचान'}
                    </h4>
                    <p className="text-sm text-gray-600">
                      {language === 'en' ? 'AI-powered disease identification with 85%+ accuracy' : 'AI-आधारित रोग पहचान 85%+ सटीकता के साथ'}
                    </p>
                  </div>
                  
                  <div className="bg-blue-50 p-4 rounded-xl">
                    <BookOpen className="h-8 w-8 text-blue-500 mx-auto mb-2" />
                    <h4 className="font-semibold text-gray-900 mb-1">
                      {language === 'en' ? 'Treatment Advice' : 'उपचार सलाह'}
                    </h4>
                    <p className="text-sm text-gray-600">
                      {language === 'en' ? 'Get instant treatment recommendations' : 'तत्काल उपचार की सिफारिशें प्राप्त करें'}
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Weather */}
        {activeTab === 'weather' && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            <div className="bg-gradient-to-r from-blue-500 to-cyan-600 p-4">
              <h2 className="text-xl font-bold text-white flex items-center">
                <Cloud className="h-5 w-5 mr-2" />
                {language === 'en' ? 'Weather Information' : 'मौसम की जानकारी'}
              </h2>
            </div>
            
            <div className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                <div className="bg-gradient-to-br from-orange-400 to-orange-500 p-6 rounded-xl text-white">
                  <Thermometer className="h-8 w-8 mb-3" />
                  <h3 className="text-lg font-semibold mb-1">
                    {language === 'en' ? 'Temperature' : 'तापमान'}
                  </h3>
                  <p className="text-2xl font-bold">{weatherData.temperature}°C</p>
                </div>
                
                <div className="bg-gradient-to-br from-blue-400 to-blue-500 p-6 rounded-xl text-white">
                  <Droplets className="h-8 w-8 mb-3" />
                  <h3 className="text-lg font-semibold mb-1">
                    {language === 'en' ? 'Humidity' : 'आर्द्रता'}
                  </h3>
                  <p className="text-2xl font-bold">{weatherData.humidity}%</p>
                </div>
                
                <div className="bg-gradient-to-br from-green-400 to-green-500 p-6 rounded-xl text-white">
                  <Wind className="h-8 w-8 mb-3" />
                  <h3 className="text-lg font-semibold mb-1">
                    {language === 'en' ? 'Wind Speed' : 'हवा की गति'}
                  </h3>
                  <p className="text-2xl font-bold">{weatherData.windSpeed} km/h</p>
                </div>
                
                <div className="bg-gradient-to-br from-purple-400 to-purple-500 p-6 rounded-xl text-white">
                  <Eye className="h-8 w-8 mb-3" />
                  <h3 className="text-lg font-semibold mb-1">
                    {language === 'en' ? 'Visibility' : 'दृश्यता'}
                  </h3>
                  <p className="text-2xl font-bold">{weatherData.visibility} km</p>
                </div>
              </div>
              
              <div className="mt-6 bg-gray-50 p-4 rounded-xl">
                <h3 className="text-lg font-semibold mb-2 flex items-center">
                  <Cloud className="h-5 w-5 mr-2" />
                  {language === 'en' ? 'Current Condition' : 'वर्तमान स्थिति'}
                </h3>
                <p className="text-gray-700">{weatherData.condition}</p>
                <p className="text-sm text-gray-600 mt-2">
                  {language === 'en' 
                    ? `Location: ${weatherData.location}` 
                    : `स्थान: ${weatherData.location}`
                  }
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Market Prices */}
        {activeTab === 'market' && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            <div className="bg-gradient-to-r from-purple-500 to-indigo-600 p-4">
              <h2 className="text-xl font-bold text-white flex items-center">
                <TrendingUp className="h-5 w-5 mr-2" />
                {language === 'en' ? 'Market Prices' : 'मंडी के भाव'}
              </h2>
            </div>
            
            <div className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {marketPrices.map((item, index) => (
                  <div key={index} className="bg-gray-50 p-6 rounded-xl hover:shadow-lg transition-shadow">
                    <div className="flex justify-between items-start mb-4">
                      <div>
                        <h3 className="text-lg font-semibold text-gray-900">{item.crop}</h3>
                        <p className="text-sm text-gray-600">{item.market}</p>
                      </div>
                      <div className={`flex items-center space-x-1 px-3 py-1 rounded-full text-sm font-medium ${
                        item.change >= 0 ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
                      }`}>
                        <TrendingUp className={`h-4 w-4 ${item.change < 0 ? 'rotate-180' : ''}`} />
                        <span>{Math.abs(item.change)}%</span>
                      </div>
                    </div>
                    <div className="flex items-center justify-between">
                      <div>
                        <p className="text-2xl font-bold text-gray-900">₹{item.price}</p>
                        <p className="text-sm text-gray-600">
                          {language === 'en' ? 'per quintal' : 'प्रति क्विंटल'}
                        </p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
              
              <div className="mt-6 bg-yellow-50 border border-yellow-200 p-4 rounded-xl">
                <div className="flex items-start space-x-3">
                  <AlertTriangle className="h-5 w-5 text-yellow-600 mt-0.5" />
                  <div>
                    <h4 className="text-sm font-semibold text-yellow-800">
                      {language === 'en' ? 'Price Alert' : 'कीमत चेतावनी'}
                    </h4>
                    <p className="text-sm text-yellow-700">
                      {language === 'en' 
                        ? 'Prices are updated daily. Check with your local mandi for the most current rates.' 
                        : 'कीमतें प्रतिदिन अपडेट होती हैं। सबसे वर्तमान दरों के लिए अपनी स्थानीय मंडी से जांच करें।'
                      }
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Knowledge Base */}
        {activeTab === 'knowledge' && (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
            <div className="bg-gradient-to-r from-green-500 to-teal-600 p-4">
              <h2 className="text-xl font-bold text-white flex items-center">
                <BookOpen className="h-5 w-5 mr-2" />
                {language === 'en' ? 'Crop Knowledge Base' : 'फसल ज्ञान भंडार'}
              </h2>
            </div>
            
            <div className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {crops.map((crop, index) => (
                  <div key={index} className="border border-gray-200 rounded-xl p-6 hover:shadow-lg transition-shadow">
                    <div className="flex items-center justify-between mb-4">
                      <h3 className="text-xl font-bold text-gray-900">{crop.name}</h3>
                      <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm font-medium">
                        {crop.season}
                      </span>
                    </div>
                    
                    <div className="space-y-3 mb-4">
                      <div>
                        <p className="text-sm font-medium text-gray-700">
                          {language === 'en' ? 'Sowing Time:' : 'बुवाई का समय:'}
                        </p>
                        <p className="text-sm text-gray-600">{crop.sowingTime}</p>
                      </div>
                      
                      <div>
                        <p className="text-sm font-medium text-gray-700">
                          {language === 'en' ? 'Harvest Time:' : 'कटाई का समय:'}
                        </p>
                        <p className="text-sm text-gray-600">{crop.harvestTime}</p>
                      </div>
                    </div>
                    
                    <div>
                      <p className="text-sm font-medium text-gray-700 mb-2">
                        {language === 'en' ? 'Key Tips:' : 'मुख्य सुझाव:'}
                      </p>
                      <ul className="text-sm text-gray-600 space-y-1">
                        {crop.tips.map((tip, tipIndex) => (
                          <li key={tipIndex} className="flex items-start space-x-2">
                            <Star className="h-3 w-3 text-yellow-500 mt-1 flex-shrink-0" />
                            <span>{tip}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;