// Shared regional language directory + 36 States & UTs for Sahayak.
// Sourced from official state language designations across India.

const ALL_STATES_AND_UTS = [
  { slug: "andhra-pradesh", name: "Andhra Pradesh", native_name: "ఆంధ్ర ప్రదేశ్", primary_language: "Telugu", type: "State" },
  { slug: "arunachal-pradesh", name: "Arunachal Pradesh", native_name: "Arunachal Pradesh", primary_language: "English", type: "State" },
  { slug: "assam", name: "Assam", native_name: "অসম", primary_language: "Assamese", type: "State" },
  { slug: "bihar", name: "Bihar", native_name: "बिहार", primary_language: "Hindi", type: "State" },
  { slug: "chhattisgarh", name: "Chhattisgarh", native_name: "छत्तीसगढ़", primary_language: "Hindi", type: "State" },
  { slug: "goa", name: "Goa", native_name: "गोंय", primary_language: "Konkani", type: "State" },
  { slug: "gujarat", name: "Gujarat", native_name: "ગુજરાત", primary_language: "Gujarati", type: "State" },
  { slug: "haryana", name: "Haryana", native_name: "हरियाणा", primary_language: "Hindi", type: "State" },
  { slug: "himachal-pradesh", name: "Himachal Pradesh", native_name: "हिमाचल प्रदेश", primary_language: "Hindi", type: "State" },
  { slug: "jharkhand", name: "Jharkhand", native_name: "झारखंड", primary_language: "Hindi", type: "State" },
  { slug: "karnataka", name: "Karnataka", native_name: "ಕರ್ನಾಟಕ", primary_language: "Kannada", type: "State" },
  { slug: "kerala", name: "Kerala", native_name: "കേരളം", primary_language: "Malayalam", type: "State" },
  { slug: "madhya-pradesh", name: "Madhya Pradesh", native_name: "मध्य प्रदेश", primary_language: "Hindi", type: "State" },
  { slug: "maharashtra", name: "Maharashtra", native_name: "महाराष्ट्र", primary_language: "Marathi", type: "State" },
  { slug: "manipur", name: "Manipur", native_name: "মণিপুর", primary_language: "Manipuri", type: "State" },
  { slug: "meghalaya", name: "Meghalaya", native_name: "Meghalaya", primary_language: "English", type: "State" },
  { slug: "mizoram", name: "Mizoram", native_name: "Mizoram", primary_language: "Mizo", type: "State" },
  { slug: "nagaland", name: "Nagaland", native_name: "Nagaland", primary_language: "English", type: "State" },
  { slug: "odisha", name: "Odisha", native_name: "ଓଡ଼ିଶା", primary_language: "Odia", type: "State" },
  { slug: "punjab", name: "Punjab", native_name: "ਪੰਜਾਬ", primary_language: "Punjabi", type: "State" },
  { slug: "rajasthan", name: "Rajasthan", native_name: "राजस्थान", primary_language: "Hindi", type: "State" },
  { slug: "sikkim", name: "Sikkim", native_name: "सिक्किम", primary_language: "Nepali", type: "State" },
  { slug: "tamil-nadu", name: "Tamil Nadu", native_name: "தமிழ்நாடு", primary_language: "Tamil", type: "State" },
  { slug: "telangana", name: "Telangana", native_name: "తెలంగాణ", primary_language: "Telugu", type: "State" },
  { slug: "tripura", name: "Tripura", native_name: "ত্রিপুরা", primary_language: "Bengali", type: "State" },
  { slug: "uttar-pradesh", name: "Uttar Pradesh", native_name: "उत्तर प्रदेश", primary_language: "Hindi", type: "State" },
  { slug: "uttarakhand", name: "Uttarakhand", native_name: "उत्तराखंड", primary_language: "Hindi", type: "State" },
  { slug: "west-bengal", name: "West Bengal", native_name: "পশ্চিমবঙ্গ", primary_language: "Bengali", type: "State" },
  { slug: "andaman-nicobar", name: "Andaman & Nicobar Islands", native_name: "अंडमान और निकोबार", primary_language: "Hindi", type: "UT" },
  { slug: "chandigarh", name: "Chandigarh", native_name: "ਚੰਡੀਗੜ੍ਹ / चंडीगढ़", primary_language: "English", type: "UT" },
  { slug: "dadra-nagar-daman-diu", name: "Dadra & Nagar Haveli & Daman & Diu", native_name: "ગુજરાતી / हिन्दी", primary_language: "Gujarati", type: "UT" },
  { slug: "delhi", name: "Delhi (NCT)", native_name: "दिल्ली", primary_language: "Hindi", type: "UT" },
  { slug: "jammu-and-kashmir", name: "Jammu & Kashmir", native_name: "جموں و کشمیر / डोगरी", primary_language: "Kashmiri", type: "UT" },
  { slug: "ladakh", name: "Ladakh", native_name: "ལ་དྭགས་", primary_language: "Ladakhi", type: "UT" },
  { slug: "lakshadweep", name: "Lakshadweep", native_name: "ലക്ഷദ്വീപ്", primary_language: "Malayalam", type: "UT" },
  { slug: "puducherry", name: "Puducherry", native_name: "புதுச்சேரி", primary_language: "Tamil", type: "UT" }
];

const STATE_LANGUAGE_MAP = {
  "andhra-pradesh": ["Telugu", "Urdu", "English"],
  "arunachal-pradesh": ["English", "Nyishi", "Hindi"],
  "assam": ["Assamese", "Bengali", "Bodo", "English"],
  "bihar": ["Hindi", "Maithili", "Bhojpuri", "Urdu"],
  "chhattisgarh": ["Hindi", "Chhattisgarhi"],
  "goa": ["Konkani", "Marathi", "English"],
  "gujarat": ["Gujarati", "Hindi"],
  "haryana": ["Hindi", "Punjabi"],
  "himachal-pradesh": ["Hindi", "Pahari"],
  "jharkhand": ["Hindi", "Santhali", "Khortha"],
  "karnataka": ["Kannada", "Telugu", "Tamil"],
  "kerala": ["Malayalam", "English"],
  "madhya-pradesh": ["Hindi", "Bundeli"],
  "maharashtra": ["Marathi", "Hindi"],
  "manipur": ["Meitei (Manipuri)", "English"],
  "meghalaya": ["English", "Khasi", "Garo"],
  "mizoram": ["Mizo", "English"],
  "nagaland": ["English", "Nagamese"],
  "odisha": ["Odia", "Hindi", "Sambalpuri"],
  "punjab": ["Punjabi", "Hindi"],
  "rajasthan": ["Hindi", "Rajasthani"],
  "sikkim": ["Nepali", "Sikkimese", "English"],
  "tamil-nadu": ["Tamil", "English"],
  "telangana": ["Telugu", "Urdu", "English"],
  "tripura": ["Bengali", "Kokborok", "English"],
  "uttar-pradesh": ["Hindi", "Urdu", "Bhojpuri"],
  "uttarakhand": ["Hindi", "Garhwali", "Kumaoni"],
  "west-bengal": ["Bengali", "English", "Hindi"],
  "andaman-nicobar": ["Hindi", "Bengali", "Tamil", "English"],
  "chandigarh": ["English", "Punjabi", "Hindi"],
  "dadra-nagar-daman-diu": ["Gujarati", "Hindi", "Marathi"],
  "delhi": ["Hindi", "Punjabi", "Urdu", "English"],
  "jammu-and-kashmir": ["Kashmiri", "Dogri", "Urdu", "Hindi"],
  "ladakh": ["Ladakhi", "Balti", "Hindi", "English"],
  "lakshadweep": ["Malayalam", "Jeseri", "English"],
  "puducherry": ["Tamil", "Malayalam", "Telugu", "French", "English"]
};

const LANGUAGE_CODE_MAP = {
  Telugu: "te-IN",
  Hindi: "hi-IN",
  Tamil: "ta-IN",
  Bengali: "bn-IN",
  Marathi: "mr-IN",
  Gujarati: "gu-IN",
  Kannada: "kn-IN",
  Malayalam: "ml-IN",
  Odia: "or-IN",
  Punjabi: "pa-IN",
  Assamese: "as-IN",
  Urdu: "ur-IN",
  English: "en-IN",
  Konkani: "kok-IN",
  Nepali: "ne-NP",
  "Meitei (Manipuri)": "mni-IN",
  Bodo: "brx-IN",
  Santali: "sat-IN",
  Santhali: "sat-IN",
  Maithili: "mai-IN",
  Dogri: "doi-IN",
  Kashmiri: "ks-IN",
  Ladakhi: "lbj-IN",
  Mizo: "lus-IN",
  French: "fr-FR"
};

function getLanguagesForState(slug, fallbackPrimary) {
  const list = STATE_LANGUAGE_MAP[slug]
    ? [...STATE_LANGUAGE_MAP[slug]]
    : fallbackPrimary
      ? [fallbackPrimary, "English"]
      : ["English", "Hindi"];

  if (!list.includes("English")) list.push("English");
  return list;
}

function getLanguageCode(language) {
  return LANGUAGE_CODE_MAP[language] || "en-IN";
}
