"""
The 36 Indian States and Union Territories this website covers. Each jurisdiction
gets its own isolated vector collection, so a query on one state's page can only
ever be answered using data fed in for that state.

`slug` is what's used internally (collection name, URL path).
`name` is what's shown on the website.
"""

STATES = [
    {"slug": "andhra-pradesh", "name": "Andhra Pradesh", "native_name": "ఆంధ్ర ప్రదేశ్", "primary_language": "Telugu", "native_language": "Telugu", "type": "State"},
    {"slug": "arunachal-pradesh", "name": "Arunachal Pradesh", "native_name": "Arunachal Pradesh", "primary_language": "English", "native_language": "Hindi", "type": "State"},
    {"slug": "assam", "name": "Assam", "native_name": "অসম", "primary_language": "Assamese", "native_language": "Assamese", "type": "State"},
    {"slug": "bihar", "name": "Bihar", "native_name": "बिहार", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "chhattisgarh", "name": "Chhattisgarh", "native_name": "छत्तीसगढ़", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "goa", "name": "Goa", "native_name": "गोंय", "primary_language": "Konkani", "native_language": "Konkani", "type": "State"},
    {"slug": "gujarat", "name": "Gujarat", "native_name": "ગુજરાત", "primary_language": "Gujarati", "native_language": "Gujarati", "type": "State"},
    {"slug": "haryana", "name": "Haryana", "native_name": "हरियाणा", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "himachal-pradesh", "name": "Himachal Pradesh", "native_name": "हिमाचल प्रदेश", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "jharkhand", "name": "Jharkhand", "native_name": "झारखंड", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "karnataka", "name": "Karnataka", "native_name": "ಕರ್ನಾಟಕ", "primary_language": "Kannada", "native_language": "Kannada", "type": "State"},
    {"slug": "kerala", "name": "Kerala", "native_name": "കേരളം", "primary_language": "Malayalam", "native_language": "Malayalam", "type": "State"},
    {"slug": "madhya-pradesh", "name": "Madhya Pradesh", "native_name": "मध्य प्रदेश", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "maharashtra", "name": "Maharashtra", "native_name": "महाराष्ट्र", "primary_language": "Marathi", "native_language": "Marathi", "type": "State"},
    {"slug": "manipur", "name": "Manipur", "native_name": "মণিপুর", "primary_language": "Manipuri", "native_language": "Manipuri", "type": "State"},
    {"slug": "meghalaya", "name": "Meghalaya", "native_name": "Meghalaya", "primary_language": "English", "native_language": "Khasi", "type": "State"},
    {"slug": "mizoram", "name": "Mizoram", "native_name": "Mizoram", "primary_language": "Mizo", "native_language": "Mizo", "type": "State"},
    {"slug": "nagaland", "name": "Nagaland", "native_name": "Nagaland", "primary_language": "English", "native_language": "English", "type": "State"},
    {"slug": "odisha", "name": "Odisha", "native_name": "ଓଡ଼ିଶା", "primary_language": "Odia", "native_language": "Odia", "type": "State"},
    {"slug": "punjab", "name": "Punjab", "native_name": "ਪੰਜਾਬ", "primary_language": "Punjabi", "native_language": "Punjabi", "type": "State"},
    {"slug": "rajasthan", "name": "Rajasthan", "native_name": "राजस्थान", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "sikkim", "name": "Sikkim", "native_name": "सिक्किम", "primary_language": "Nepali", "native_language": "Nepali", "type": "State"},
    {"slug": "tamil-nadu", "name": "Tamil Nadu", "native_name": "தமிழ்நாடு", "primary_language": "Tamil", "native_language": "Tamil", "type": "State"},
    {"slug": "telangana", "name": "Telangana", "native_name": "తెలంగాణ", "primary_language": "Telugu", "native_language": "Telugu", "type": "State"},
    {"slug": "tripura", "name": "Tripura", "native_name": "ত্রিপুরা", "primary_language": "Bengali", "native_language": "Bengali", "type": "State"},
    {"slug": "uttar-pradesh", "name": "Uttar Pradesh", "native_name": "उत्तर प्रदेश", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "uttarakhand", "name": "Uttarakhand", "native_name": "उत्तराखंड", "primary_language": "Hindi", "native_language": "Hindi", "type": "State"},
    {"slug": "west-bengal", "name": "West Bengal", "native_name": "পশ্চিমবঙ্গ", "primary_language": "Bengali", "native_language": "Bengali", "type": "State"},
    {"slug": "andaman-nicobar", "name": "Andaman & Nicobar Islands", "native_name": "अंडमान और निकोबार", "primary_language": "Hindi", "native_language": "Hindi", "type": "UT"},
    {"slug": "chandigarh", "name": "Chandigarh", "native_name": "ਚੰਡੀਗੜ੍ਹ / चंडीगढ़", "primary_language": "English", "native_language": "English", "type": "UT"},
    {"slug": "dadra-nagar-daman-diu", "name": "Dadra & Nagar Haveli & Daman & Diu", "native_name": "ગુજરાતી / हिन्दी", "primary_language": "Gujarati", "native_language": "Gujarati", "type": "UT"},
    {"slug": "delhi", "name": "Delhi (NCT)", "native_name": "दिल्ली", "primary_language": "Hindi", "native_language": "Hindi", "type": "UT"},
    {"slug": "jammu-and-kashmir", "name": "Jammu & Kashmir", "native_name": "جموں و کشمیر / डोगरी", "primary_language": "Kashmiri", "native_language": "Kashmiri", "type": "UT"},
    {"slug": "ladakh", "name": "Ladakh", "native_name": "ལ་དྭགས་", "primary_language": "Ladakhi", "native_language": "Ladakhi", "type": "UT"},
    {"slug": "lakshadweep", "name": "Lakshadweep", "native_name": "ലക്ഷദ്വീപ്", "primary_language": "Malayalam", "native_language": "Malayalam", "type": "UT"},
    {"slug": "puducherry", "name": "Puducherry", "native_name": "புதுச்சேரி", "primary_language": "Tamil", "native_language": "Tamil", "type": "UT"},
]
STATE_SLUGS = {s["slug"] for s in STATES}


def is_valid_state(slug: str) -> bool:
    return slug in STATE_SLUGS


def state_name(slug: str) -> str:
    for s in STATES:
        if s["slug"] == slug:
            return s["name"]
    return slug
