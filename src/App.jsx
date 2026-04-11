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

  const [weatherData, setWeatherData] = useState({
    location: 'Delhi, India',
    temperature: 28,
    humidity: 65,
    windSpeed: 12,
    visibility: 8,
    condition: 'Partly Cloudy'
  });

  const [marketPrices, setMarketPrices] = useState([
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

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message, language })
      });
      const data = await res.json();
      const botMessage = {
        id: (Date.now() + 1).toString(),
        text: data.response,
        sender: 'bot',
        timestamp: new Date(),
        suggestions: data.suggestions,
        recommended_pesticides: data.recommended_pesticides,
      };
      setMessages(prev => [...prev, botMessage]);
    } catch (err) {
      // Fallback: use old local response if backend is down
      const botMessage = {
        id: (Date.now() + 1).toString(),
        text: language === 'en'
          ? 'Sorry, I could not connect to the server. Please make sure the backend is running (python -m uvicorn server.main:app --port 8000).'
          : 'क्षमा करें, सर्वर से कनेक्ट नहीं हो सका। कृपया सुनिश्चित करें कि बैकएंड चल रहा है।',
        sender: 'bot',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, botMessage]);
    } finally {
      setIsTyping(false);
    }
  };

  // getBotResponse removed — now handled by /api/chat backend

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

    try {
      const formData = new FormData();
      formData.append('image', selectedImage);
      formData.append('language', language);

      const res = await fetch('/api/disease/detect', {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();

      if (data.predictions && data.predictions.length > 0) {
        const pred = data.predictions[0];
        const diseaseName = language === 'hi' ? pred.disease_name_display : pred.disease_name;
        const treatmentText = language === 'hi' ? pred.treatment_display : pred.treatment_display;
        const pestRecs = (pred.pesticides || []).map(p => `${p.name} (${p.brands?.join(', ')}) — ${p.dosage}`).join('\n  • ');

        const result = {
          disease: diseaseName,
          confidence: pred.confidence,
          treatment: treatmentText + (pestRecs ? `\n\n💊 ${language === 'hi' ? 'अनुशंसित दवाएं' : 'Recommended pesticides'}:\n  • ${pestRecs}` : ''),
        };

        const message = {
          id: Date.now().toString(),
          text: `${language === 'hi' ? 'रोग पहचाना गया' : 'Disease detected'}: ${result.disease} (${result.confidence}% ${language === 'hi' ? 'विश्वसनीयता' : 'confidence'})`,
          sender: 'bot',
          timestamp: new Date(),
          type: 'disease-result',
          imageUrl: imagePreview,
          diseaseResult: result,
        };

        setMessages(prev => [...prev, message]);
      }
    } catch (err) {
      const message = {
        id: Date.now().toString(),
        text: language === 'en'
          ? 'Could not connect to disease detection server. Please ensure the backend is running.'
          : 'रोग पहचान सर्वर से कनेक्ट नहीं हो सका। कृपया बैकएंड चल रहा है सुनिश्चित करें।',
        sender: 'bot',
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, message]);
    } finally {
      setIsAnalyzing(false);
      setSelectedImage(null);
      setImagePreview(null);
    }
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

  // Fetch weather data from backend
  useEffect(() => {
    fetch(`/api/weather?language=${language}`)
      .then(res => res.json())
      .then(data => {
        setWeatherData({
          location: data.location || 'Delhi, India',
          temperature: data.temperature || 28,
          humidity: data.humidity || 65,
          windSpeed: data.wind_speed || 12,
          visibility: data.visibility || 8,
          condition: data.condition || 'Partly Cloudy',
        });
      })
      .catch(() => {});
  }, [language]);

  // Fetch market prices from backend
  useEffect(() => {
    fetch(`/api/market/prices?language=${language}`)
      .then(res => res.json())
      .then(data => {
        if (data.prices) {
          setMarketPrices(data.prices.slice(0, 6).map(p => ({
            crop: p.crop,
            price: p.modal_price,
            change: p.change_pct,
            market: p.market,
          })));
        }
      })
      .catch(() => {});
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