"""
Module E — Multilingual Strings and Localization (Hindi, English, Marathi, Bengali, Telugu, Tamil).
Designed for low-literacy rural micro-entrepreneurs.
"""

from typing import Dict, Any

LANGUAGES = {
    "en": "English",
    "hi": "हिन्दी (Hindi)",
    "mr": "मराठी (Marathi)",
    "bn": "বাংলা (Bengali)",
    "te": "తెలుగు (Telugu)",
    "ta": "தமிழ் (Tamil)",
}

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "app_title": {
        "en": "Sahayak — Rural Micro-Entrepreneur Assistant",
        "hi": "सहायक — ग्रामीण सूक्ष्म उद्यमी सलाहकार",
        "mr": "सहायक — ग्रामीण सूक्ष्म उद्योजक मार्गदर्शक",
        "bn": "সহায়ক — গ্রামীণ ক্ষুদ্র উদ্যোক্তা পরামর্শক",
        "te": "సహాయక్ — గ్రామీణ సూక్ష్మ వ్యవస్థాపక సహాయకుడు",
        "ta": "சஹாயக் — கிராமப்புற சிறு வணிக உதவியாளர்",
    },
    "app_tagline": {
        "en": "Verified Government Scheme Guidance, Loan Eligibility & Profit Tracking",
        "hi": "सत्यापित सरकारी योजनाएं, ऋण पात्रता एवं लाभ ट्रैकिंग",
        "mr": "सत्यापित सरकारी योजना, कर्ज पात्रता व नफा ट्रॅकिंग",
        "bn": "যাচাইকৃত সরকারি প্রকল্প, ঋণ যোগ্যতা ও লাভ ট্র্যাকিং",
        "te": "ధృవీకరించబడిన ప్రభుత్వ పథకాలు, రుణ అర్హత మరియు లాభాల ట్రాకింగ్",
        "ta": "சரிபார்க்கப்பட்ட அரசு திட்டங்கள், கடன் தகுதி மற்றும் லாப கண்காணிப்பு",
    },
    "tab_advisor": {
        "en": "💬 Verified Scheme Advisor",
        "hi": "💬 सरकारी योजना सलाहकार",
        "mr": "💬 योजना सल्लागार",
        "bn": "💬 প্রকল্প পরামর্শদাতা",
        "te": "💬 పథకం సలహాదారు",
        "ta": "💬 திட்ட ஆலோசகர்",
    },
    "tab_matcher": {
        "en": "🎯 Hyper-Local Scheme Matcher",
        "hi": "🎯 योजना मैच करें (पात्रता)",
        "mr": "🎯 योजना मॅचर (पात्रता)",
        "bn": "🎯 উপযুক্ত প্রকল্প খুঁজুন",
        "te": "🎯 అర్హత పథకాల మ్యాచర్",
        "ta": "🎯 பொருத்தமான திட்டங்கள்",
    },
    "tab_calculators": {
        "en": "🧮 Financial Calculators",
        "hi": "🧮 व्यापार कैलकुलेटर",
        "mr": "🧮 आर्थिक कॅल्क्युलेटर",
        "bn": "🧮 ব্যবসায়িক ক্যালকুলেটর",
        "te": "🧮 ఆర్థిక కాలిక్యులేటర్లు",
        "ta": "🧮 நிதி கால்குலேட்டர்கள்",
    },
    "tab_profile": {
        "en": "📋 Business Profile & Summary",
        "hi": "📋 व्यापार प्रोफाइल एवं सारांश",
        "mr": "📋 व्यवसाय प्रोफाइल व अहवाल",
        "bn": "📋 প্রোফাইল ও সংক্ষিপ্তসার",
        "te": "📋 వ్యాపార ప్రొఫైల్ & సారాంశం",
        "ta": "📋 சுயவிவரம் மற்றும் சுருக்கம்",
    },
    "ask_question_placeholder": {
        "en": "Ask any question (e.g. Can a tailor get a Mudra loan? Documents for PMEGP?)...",
        "hi": "कोई भी प्रश्न पूछें (उदा. क्या दर्जी को मुद्रा लोन मिल सकता है? PMEGP के दस्तावेज?)...",
        "mr": "कोणताही प्रश्न विचारा (उदा. शिंप्याला मुद्रा कर्ज मिळू शकते का?)...",
        "bn": "যেকোনো প্রশ্ন জিজ্ঞাসা করুন (যেমন দর্জি কি মুদ্রা লোন পেতে পারে?)...",
        "te": "ఏదైనా ప్రశ్న అడగండి (ఉదా: టైలర్ ముద్రా లోన్ పొందవచ్చా?)...",
        "ta": "கேள்வி கேளுங்கள் (எ.கா: தையல்காரருக்கு முத்ரா கடன் கிடைக்குமா?)...",
    },
    "btn_ask": {
        "en": "Ask Advisor",
        "hi": "सलाहकार से पूछें",
        "mr": "सल्लागाराला विचारा",
        "bn": "জিজ্ঞাসা করুন",
        "te": "అడగండి",
        "ta": "கேளுங்கள்",
    },
    "btn_listen": {
        "en": "🔊 Listen to Answer",
        "hi": "🔊 उत्तर सुनें (आवाज़)",
        "mr": "🔊 उत्तर ऐका",
        "bn": "🔊 উত্তর শুনুন",
        "te": "🔊 సమాధానం వినండి",
        "ta": "🔊 பதிலைக் கேளுங்கள்",
    },
    "btn_voice_input": {
        "en": "🎤 Speak Query",
        "hi": "🎤 बोलकर पूछें",
        "mr": "🎤 बोलून विचारा",
        "bn": "🎤 কথা বলে জিজ্ঞাসা করুন",
        "te": "🎤 మాట్లాడండి",
        "ta": "🎤 பேசி கேளுங்கள்",
    },
    "source_citation": {
        "en": "Verified Official Source",
        "hi": "सत्यापित आधिकारिक स्रोत",
        "mr": "सत्यापित अधिकृत स्त्रोत",
        "bn": "যাচাইকৃত সরকারি উৎস",
        "te": "ధృవీకరించబడిన అధికారిక మూలం",
        "ta": "சரிபார்க்கப்பட்ட அதிகாரப்பூர்வ ஆதாரம்",
    },
    "circular_date": {
        "en": "Guideline / Circular Date",
        "hi": "परिपत्र / दिशानिर्देश तिथि",
        "mr": "परिपत्रक दिनांक",
        "bn": "পরিপত্র প্রকাশের তারিখ",
        "te": "సర్క్యులర్ తేదీ",
        "ta": "சுற்றறிக்கை தேதி",
    },
    "dont_know_fallback": {
        "en": "I don’t have verified information on this. Please check the official portal.",
        "hi": "मेरे पास इस पर सत्यापित जानकारी नहीं है। कृपया आधिकारिक पोर्टल देखें।",
        "mr": "माझ्याकडे याबद्दल सत्यापित माहिती नाही. कृपया अधिकृत पोर्टल तपासा.",
        "bn": "আমার কাছে এই বিষয়ে যাচাইকৃত তথ্য নেই। অনুগ্রহ করে অফিসিয়াল পোর্টাল দেখুন।",
        "te": "దీనిపై నా వద్ద ధృవీకరించబడిన సమాచారం లేదు. దయచేసి అధికారిక పోర్టల్ తనిఖీ చేయండి.",
        "ta": "இது தொடர்பான சரிபார்க்கப்பட்ட தகவல் என்னிடம் இல்லை. தயவுசெய்து அதிகாரப்பூர்வ போர்ட்டலை பார்க்கவும்.",
    },
    "quick_prompts_title": {
        "en": "💡 Quick Questions for Rural Entrepreneurs:",
        "hi": "💡 ग्रामीण उद्यमियों के लिए त्वरित प्रश्न:",
        "mr": "💡 ग्रामीण उद्योजकांसाठी उपयुक्त प्रश्न:",
        "bn": "💡 গ্রামীণ উদ্যোক্তাদের জন্য জরুরি প্রশ্ন:",
        "te": "💡 వ్యవస్థాపకుల కోసం సాధారణ ప్రశ్నలు:",
        "ta": "💡 கிராமப்புற தொழில்முனைவோருக்கான விரைவான கேள்விகள்:",
    },
    "quick_p1": {
        "en": "Can a tailor get a Mudra loan?",
        "hi": "क्या दर्जी को मुद्रा लोन मिल सकता है?",
        "mr": "शिंप्याला मुद्रा कर्ज मिळू शकते का?",
        "bn": "দর্জি কি মুদ্রা লোন পেতে পারে?",
        "te": "టైలర్‌కి ముద్రా రుణం లభిస్తుందా?",
        "ta": "தையல்காரருக்கு முத்ரா கடன் கிடைக்குமா?",
    },
    "quick_p2": {
        "en": "What documents are needed for PMEGP?",
        "hi": "PMEGP योजना के लिए कौन से दस्तावेज चाहिए?",
        "mr": "PMEGP योजनेसाठी कोणती कागदपत्रे लागतात?",
        "bn": "PMEGP এর জন্য কী কী নথি প্রয়োজন?",
        "te": "PMEGP కోసం అవసరమైన పత్రాలు ఏమిటి?",
        "ta": "PMEGP திட்டத்திற்கு என்ன ஆவணங்கள் தேவை?",
    },
    "quick_p3": {
        "en": "Which scheme suits a small poultry farm?",
        "hi": "छोटे पोल्ट्री फार्म (मुर्गी पालन) के लिए कौन सी योजना उपयुक्त है?",
        "mr": "लहान पोल्ट्री फार्मसाठी कोणती योजना योग्य आहे?",
        "bn": "ছোট পোল্ট্রি ফার্মের জন্য কোন স্কিমটি উপযুক্ত?",
        "te": "చిన్న పౌల్ట్రీ ఫారమ్‌కు ఏ పథకం అనుకూలంగా ఉంటుంది?",
        "ta": "சிறிய கோழி பண்ணைக்கு எந்த திட்டம் பொருத்தமானது?",
    },
    "quick_p4": {
        "en": "What is the subsidy for rural women in PMEGP?",
        "hi": "PMEGP में ग्रामीण महिलाओं को कितनी सब्सिडी मिलती है?",
        "mr": "PMEGP मध्ये ग्रामीण महिलांसाठी किती सबसिडी आहे?",
        "bn": "PMEGP-তে গ্রামীণ মহিলাদের জন্য কত ভর্তুকি আছে?",
        "te": "PMEGP లో గ్రామీణ మహిళలకు సబ్సిడీ ఎంత?",
        "ta": "PMEGP-ல் கிராமப்புற பெண்களுக்கு மானியம் எவ்வளவு?",
    },
    "quick_p5": {
        "en": "Can banks ask for collateral for loans under 10 Lakhs?",
        "hi": "क्या बैंक 10 लाख से कम के लोन पर गारंटी या गिरवी मांग सकते हैं?",
        "mr": "१० लाखांखालील कर्जासाठी बँक तारण मागू शकते का?",
        "bn": "১০ লাখের কম ঋণের জন্য ব্যাংক কি জামানত চাইতে পারে?",
        "te": "10 లక్షల లోపు రుణాల కోసం బ్యాంకులు హామీ అడగవచ్చా?",
        "ta": "10 லட்சத்திற்கு குறைவான கடனுக்கு வங்கிகள் அடமானம் கேட்கலாமா?",
    },
    "calc_profit_loss": {
        "en": "Profit / Loss Calculator",
        "hi": "लाभ / हानि कैलकुलेटर",
        "mr": "नफा / तोटा कॅल्क्युलेटर",
        "bn": "লাভ / ক্ষতি ক্যালকুলেটর",
        "te": "లాభం / నష్టం కాలిక్యులేటర్",
        "ta": "லாபம் / நஷ்டம் கால்குலேட்டர்",
    },
    "calc_breakeven": {
        "en": "Break-even Calculator",
        "hi": "ब्रेक-इवन (लागत वसूली) कैलकुलेटर",
        "mr": "ब्रेक-इव्हन कॅल्क्युलेटर",
        "bn": "ব্রেক-ইভেন ক্যালকুলেটর",
        "te": "బ్రేక్-ఈవెన్ కాలిక్యులేటర్",
        "ta": "பிரேக்-ஈவன் கால்குலேட்டர்",
    },
    "calc_emi_loan": {
        "en": "EMI & Safe Borrowing Capacity",
        "hi": "ईएमआई एवं सुरक्षित ऋण क्षमता",
        "mr": "ईएमआय व सुरक्षित कर्ज क्षमता",
        "bn": "ইএমআই ও নিরাপদ ঋণ যোগ্যতা",
        "te": "EMI & సురక్షిత రుణ సామర్థ్యం",
        "ta": "EMI மற்றும் பாதுகாப்பான கடன் திறன்",
    },
    "calc_pricing": {
        "en": "Smart Pricing & Margin Advisor",
        "hi": "उचित मूल्य एवं मार्जिन सलाहकार",
        "mr": "किंमत व नफा मार्जिन सल्लागार",
        "bn": "সঠিক মূল্য নির্ধারণ সহায়ক",
        "te": "ధర మరియు మార్జిన్ సలహాదారు",
        "ta": "விலை மற்றும் லாப வரம்பு வழிகாட்டி",
    },
    "calc_cashflow": {
        "en": "Monthly Cash-Flow Tracker",
        "hi": "मासिक नकदी प्रवाह (कैश-फ्लो) ट्रैकर",
        "mr": "मासिक कॅश-फ्लो ट्रॅकर",
        "bn": "মাসিক নগদ প্রবাহ ট্র্যাকার",
        "te": "నెలవారీ నగదు ప్రవాహం ట్రాకర్",
        "ta": "மாதாந்திர பணப்புழக்க கண்காணிப்பாளர்",
    },
    "calc_checklist": {
        "en": "Scheme Eligibility Checklist",
        "hi": "योजना पात्रता चेकलिस्ट",
        "mr": "योजना पात्रता चेकलिस्ट",
        "bn": "স্কিম যোগ্যতা চেকলিস্ট",
        "te": "పథకం అర్హత చెక్‌లిస్ట్",
        "ta": "திட்ட தகுதி சரிபார்ப்பு பட்டியல்",
    },
}


STRINGS = {
    "en": {
        "title": "🌾 GramSahayak — Rural Micro-Entrepreneur Advisor",
        "tagline": "Verified government schemes + simple financial calculators.",
        "tab_chat": "💬 Scheme Advisor",
        "tab_calc": "🧮 Calculators",
        "tab_match": "🎯 Match Schemes",
        "ask": "Ask about Mudra, PMEGP, Stand-Up India, NABARD...",
        "sources": "Official sources cited:",
        "profit": "Profit / Loss",
        "emi": "Loan EMI",
        "eligibility": "Safe Loan Limit",
        "pricing": "Unit Pricing",
        "profile": "Your Business Profile",
        "results": "Recommended Schemes",
    },
    "hi": {
        "title": "🌾 ग्रामसहायक — ग्रामीण सूक्ष्म उद्यमी सलाहकार",
        "tagline": "सत्यापित सरकारी योजनाएं और आसान व्यापार कैलकुलेटर।",
        "tab_chat": "💬 योजना सलाहकार",
        "tab_calc": "🧮 कैलकुलेटर",
        "tab_match": "🎯 योजना ढूंढें",
        "ask": "मुद्रा, PMEGP, स्टैंड-अप इंडिया, नाबार्ड के बारे में पूछें...",
        "sources": "सत्यापित स्रोत:",
        "profit": "मुनाफ़ा / नुकसान",
        "emi": "मासिक किस्त (EMI)",
        "eligibility": "सुरक्षित ऋण सीमा",
        "pricing": "उत्पाद मूल्य निर्धारण",
        "profile": "व्यापार विवरण",
        "results": "आपके लिए योजनाएं",
    },
}


def t(key: str, lang: str = "en") -> str:
    """
    Returns localized string for given key and language code.
    Checks STRINGS first, then TRANSLATIONS, falling back to English.
    """
    lang = (lang or "en").lower()
    if lang in STRINGS and key in STRINGS[lang]:
        return STRINGS[lang][key]
    if "en" in STRINGS and key in STRINGS["en"]:
        return STRINGS["en"][key]

    entry = TRANSLATIONS.get(key)
    if entry:
        return entry.get(lang) or entry.get("en") or entry.get("hi") or key
    return key.replace("_", " ").title()

