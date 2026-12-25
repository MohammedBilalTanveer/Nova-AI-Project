"""Shared multilingual phrase data for intent classification."""

YES_PHRASES_BY_LANGUAGE = {
    "en": ("yes", "yeah", "yep", "sure", "go ahead", "yes please"),
    "hi": ("हाँ", "हां", "हाँ जी", "हां जी", "ठीक है", "जी हाँ", "जी हां", "जी हाँ कर दीजिए", "जी हां कर दीजिए", "जी हाँ, कर दीजिए"),
    "hinglish": ("haan", "han", "ji", "haan karo", "theek hai"),
    "kn": ("ಹೌದು", "ಸರಿ", "ಹೌದು ಮಾಡಿ"),
    "ta": ("ஆம்", "ஆமாம்", "அப்படியே", "சரி", "ஆம் செய்யுங்கள்"),
    "te": ("అవును", "సరే", "హౌదు"),
}

NO_PHRASES_BY_LANGUAGE = {
    "en": ("no", "nope", "nah", "no thanks", "cancel that"),
    "hi": ("नहीं", "रहने दो"),
    "hinglish": ("nahi", "rehne do", "nahi karo"),
    "kn": ("ಇಲ್ಲ", "ಬೇಡ", "ರದ್ದು ಮಾಡಿ"),
    "ta": ("இல்லை", "வேண்டாம்", "கூடாது", "ரத்து செய்", "ரத்து", "ரத்து செய்யுங்கள்"),
    "te": ("కాదు", "వద్దు", "రద్దు చేయండి"),
}

QUESTION_WORDS_BY_LANGUAGE = {
    "en": ("what", "why", "how", "where", "when", "which", "who", "can"),
    "hi": ("क्या", "क्यों", "कैसे", "कहाँ", "कौन", "किसने", "कितना", "कितनी"),
    "hinglish": ("kya", "kyun", "kaise", "kahan", "kaun", "kab", "kitna"),
    "kn": ("ಏನು", "ಏಕೆ", "ಹೇಗೆ", "ಎಲ್ಲಿ", "ಯಾರು", "ಎಷ್ಟು"),
    "ta": ("ஏன்", "எப்படி", "எங்கே", "யார்", "எவ்வளவு", "என்ன", "என்றால் என்ன"),
    "te": ("ఏమి", "ఏంటి", "ఎవరు", "ఎందుకు", "ఎలా", "ఎక్కడ"),
}

QUESTION_PHRASES_BY_LANGUAGE = {
    "en": ("what", "why", "how", "where", "when", "which", "who", "tell me about", "explain", "what happens", "what will happen"),
    "hi": ("क्या", "क्यों", "कैसे", "कहाँ", "कौन", "के बारे में बताओ", "के बारे में बताइए"),
    "hinglish": ("kaise kaam karta", "kyun hoti", "kyun hota", "kya hota", "kya hota hai", "kya hoga", "toh kya hoga", "kahan se", "kitna ooncha", "kab bana", "kab bana tha", "ke baare mein batao"),
    "kn": ("ಏನು", "ಏಕೆ", "ಹೇಗೆ", "ಎಲ್ಲಿ", "ಯಾರು", "ಎಂದರೇನು", "ಬಗ್ಗೆ ಹೇಳಿ"),
    "ta": ("ஏன்", "எப்படி", "எங்கே", "யார்", "பற்றிச் சொல்லுங்கள்", "பற்றி சொல்லுங்கள்"),
    "te": ("ఎవరు", "ఏమి", "ఎందుకు", "ఎలా", "ఎక్కడ", "ఏంటి", "గురించి చెప్పండి"),
}

DISCOVERY_VERBS_BY_LANGUAGE = {
    "en": ("show", "show me", "tell me", "learn", "teach", "study", "visit", "explore", "take me", "go to", "let's go", "let us go", "open", "see", "understand"),
    "hi": ("चलो", "चलते", "ले चलो", "ले चलिए", "दिखाओ", "दिखाइए", "दिखा", "दिखा सकते", "बताओ", "बताइए", "सीखना", "सिखाइए", "समझना", "घूमते", "चलें", "जानना", "देखना", "करे", "करो", "करेगा"),
    "hinglish": ("le chalo", "chalo", "dikhao", "dikha sakte", "batao", "sikhao", "ghoom", "jaanna", "dekhna", "kholo", "chalte", "seekhna", "samajhna", "padhao", "padhaao", "dikha sakte ho"),
    "kn": ("ಕಲಿಯ", "ಕಲಿಸಿ", "ಕರೆದುಕೊಂಡು", "ತೋರಿಸು", "ತೋರಿಸಿ", "ನೋಡೋಣ", "ಹೋಗೋಣ", "ಹೋಗಿ", "ನೋಡಬೇಕು", "ತಿಳಿದುಕೊಳ್ಳಬೇಕು", "ತಿಳಿದುಕೊಳ್ಳಲು", "ಬಗ್ಗೆ ತಿಳಿದುಕೊಳ್ಳಬೇಕು"),
    "ta": ("போகலாம்", "காட்டு", "காட்டுங்கள்", "கற்றுக்கொள்ள", "சொல்லிக்கொடுங்கள்", "அழைத்துச் செல்லுங்கள்", "செல்லுங்கள்", "பார்க்க", "தெரிந்துகொள்ள வேண்டும்", "தெரிந்துகொள்ளவேண்டும்", "உள்ளே போகலாம்", "உள்ளே அழைத்துச் செல்லுங்கள்"),
    "te": ("చూపించు", "చూపండి", "చూపించండి", "నేర్చుకో", "నేర్పించు", "నేర్పించండి", "తీసుకెళ్లు", "తీసుకెళ్లండి", "వెళ్దాం", "చూద్దాం", "చూడాలి", "చెప్పండి", "తెలుసుకోవాలి", "గురించి నేర్పించండి", "గురించి తెలుసుకోవాలి"),
}

TOUR_WORDS_BY_LANGUAGE = {
    "en": ("tour", "guided"),
    "hi": ("सैर", "भ्रमण", "टूर"),
    "hinglish": ("tour", "guided"),
    "kn": ("ಪ್ರವಾಸ", "ಪರ್ಯಟನೆ", "ಪರ್ಯಟನ", "ಟೂರ್"),
    "ta": ("சுற்றுப்பயணம்", "பயணம்", "டூர்", "பயணத்தை", "பயண"),
    "te": ("పర్యటన", "పర్యట", "టూర్"),
}

POLITE_REQUEST_FORMS_BY_LANGUAGE = {
    "en": ("please", "could you", "would you", "can you"),
    "hi": ("क्या आप", "कृपया", "क्या आप मुझे"),
    "hinglish": ("please", "kya aap", "aap"),
    "kn": ("ದಯವಿಟ್ಟು", "ತಿಳಿದುಕೊಳ್ಳಬೇಕು", "ಬಗ್ಗೆ ತಿಳಿದುಕೊಳ್ಳಬೇಕು"),
    "ta": ("தயவுசெய்து", "என்னை"),
    "te": ("దయచేసి", "నన్ను", "గురించి నేర్పించండి", "గురించి తెలుసుకోవాలి"),
}

CONTROL_VERBS_BY_LANGUAGE = {
    "en": ("start", "stop", "enter", "go inside", "walk into", "inspect", "examine"),
    "hi": ("शुरू", "रोक", "प्रवेश", "अंदर जाओ", "देखो", "जांच"),
    "hinglish": ("shuru karo", "andar jao", "jao", "shuru"),
    "kn": ("ಪ್ರಾರಂಭಿಸಿ", "ಶುರು ಮಾಡಿ", "ಶುರು ಮಾಡು", "ನಿಲ್ಲಿಸಿ", "ಹೋಗಿ", "ಹೋಗೋಣ", "ಒಳಗೆ ಹೋಗೋಣ", "ಪರಿಶೀಲಿಸಿ", "ಪರೀಕ್ಷಿಸಿ"),
    "ta": ("தொடங்கு", "நிறுத்து", "போகலாம்", "உள்ளே போகலாம்", "உள்ளே அழைத்துச் செல்லுங்கள்", "ஆராயுங்கள்", "பரிசோதிக்கவும்"),
    "te": ("ప్రారంభించు", "ప్రారంభించండి", "మొదలుపెట్టండి", "ఆపు", "వెళ్ళు", "వెళ్దాం", "లోపలికి వెళ్దాం", "పరిశీలించండి", "పరీక్షించండి"),
}

ACTION_VERBS_BY_LANGUAGE = {
    "en": ("start", "stop", "enter", "go inside", "walk into", "inspect", "examine"),
    "hi": ("शुरू", "रोक", "प्रवेश", "अंदर जाओ", "देखो", "जांच"),
    "hinglish": ("shuru karo", "andar jao", "jao", "shuru"),
    "kn": ("ಶುರು ಮಾಡಿ", "ಶುರು ಮಾಡು", "ಮಳೆ ಶುರು ಮಾಡಿ", "ಹೋಗೋಣ", "ಒಳಗೆ ಹೋಗೋಣ", "ಪರಿಶೀಲಿಸಿ", "ಪರೀಕ್ಷಿಸಿ"),
    "ta": ("போகலாம்", "உள்ளே போகலாம்", "அழைத்துச் செல்லுங்கள்", "ஆராயுங்கள்", "பரிசோதிக்கவும்"),
    "te": ("మొదలుపెట్టండి", "మొదలుపెట్టు", "లోపలికి వెళ్దాం", "పరిశీలించండి", "పరీక్షించండి"),
}

CONTROL_ACTION_PATTERNS = {
    "dholavira.season": (
        ("monsoon", ("monsoon", "barish", "baarish", "mausam", "बारिश", "ಮಾನ್ಸೂನ್", "மழைக்காலம்", "பருவமழை", "వర్షాకాలం", "ಮಳೆಗಾಲ"), ()),
        ("dry", ("dry", "सूखा", "ಒಣ", "வறண்ட", "పొడి"), ()),
    ),
    "giza.inspect": (
        ("pyramid", ("pyramid", "पिरामिड", "பிரமிடு", "పిరమిడ్", "ಪಿರಮಿಡ್"), ("inspect", "examine", "देखो", "जांच", "પરીક્ષણ", "ஆராயுங்கள்", "பரிசோதிக்கவும்", "పరిశీలించండి", "పరీక్షించండి", "ಪರಿಶೀಲಿಸಿ", "ಪರೀಕ್ಷಿಸಿ")),
        ("sphinx", ("sphinx", "स्फिंक्स", "ஸ்பிங்க்ஸ்", "స్ఫింక్స్", "ಸ್ಫಿಂಕ್ಸ್"), ("inspect", "examine", "देखो", "जांच", "ஆராயுங்கள்", "பரிசோதிக்கவும்", "పరిశీలించండి", "పరీక్షించండి", "ಪರಿಶೀಲಿಸಿ", "ಪರೀಕ್ಷಿಸಿ")),
        ("temple", ("temple", "मंदिर", "கோவில்", "దేవాలయం", "ದೇವಾಲಯ"), ("inspect", "examine", "देखो", "जांच", "ஆராயுங்கள்", "பரிசோதிக்கவும்", "పరిశీలించండి", "పరీక్షించండి", "ಪರಿಶೀಲಿಸಿ", "ಪರೀಕ್ಷಿಸಿ")),
    ),
    "geo.monsoon": (
        ("start", ("monsoon", "barish", "baarish", "rain", "वर्षा", "மழை", "వర్షం", "ಮಳೆ"), ("start", "शुरू", "shuru karo", "shuru", "தொடங்கு", "முதல்பெடு", "మొదలుపెట్టు", "మొదలుపెట్టండి", "ಶುರು ಮಾಡಿ", "ಶುರು ಮಾಡು", "ಶುರು", "ಶುರು ಮಾಡಿ")),
        ("stop", ("monsoon", "barish", "baarish", "rain", "वर्षा", "மழை", "వర్షం", "ಮಳೆ"), ("stop", "रोक", "நிறுத்து", "ఆపు", "ನಿಲ್ಲಿಸು")),
    ),
}

GIZA_ENTRY_PATTERNS = (
    ("pyramid", ("enter", "go inside", "walk into", "inside", "अंदर जाओ", "andar jao", "jao", "உள்ளே போகலாம்", "உள்ளே அழைத்துச் செல்லுங்கள்", "లోపలికి వెళ్దాం", "లోపలికి వెళ్ళు", "ಒಳಗೆ ಹೋಗೋಣ", "ಒಳಗೆ ಹೋಗಿ")),
)

YES_PHRASES = frozenset(phrase for phrases in YES_PHRASES_BY_LANGUAGE.values() for phrase in phrases)
NO_PHRASES = frozenset(phrase for phrases in NO_PHRASES_BY_LANGUAGE.values() for phrase in phrases)
QUESTION_WORDS = frozenset(word for words in QUESTION_WORDS_BY_LANGUAGE.values() for word in words)
QUESTION_PHRASES = tuple(phrase for phrases in QUESTION_PHRASES_BY_LANGUAGE.values() for phrase in phrases)
DISCOVERY_VERBS = tuple(phrase for phrases in DISCOVERY_VERBS_BY_LANGUAGE.values() for phrase in phrases)
TOUR_WORDS = tuple(phrase for phrases in TOUR_WORDS_BY_LANGUAGE.values() for phrase in phrases)
POLITE_REQUEST_FORMS = tuple(phrase for phrases in POLITE_REQUEST_FORMS_BY_LANGUAGE.values() for phrase in phrases)
CONTROL_VERBS = tuple(phrase for phrases in CONTROL_VERBS_BY_LANGUAGE.values() for phrase in phrases)

AFFIRMATIVE_CONFIRMATIONS = ("yes go ahead", "haan karo", "हाँ करो", "जी हाँ कर दीजिए", "go ahead")
NEGATIVE_CONFIRMATIONS = ("no thanks", "nahi karo", "cancel that")

TOUR_CONTROLS_BY_LANGUAGE = {
    "en": {"next": ("next", "next stop", "go forward"), "previous": ("previous", "previous stop", "go back"), "pause": ("pause tour", "stop the tour"), "resume": ("resume tour", "restart tour", "start the tour again"), "free_explore": ("free explore", "explore on my own")},
    "hi": {"next": ("आगे चलो", "अगला पड़ाव"), "previous": ("पीछे चलो", "पिछले पड़ाव"), "pause": ("टूर रोक", "यात्रा रोक"), "resume": ("टूर फिर से शुरू", "यात्रा फिर से शुरू"), "free_explore": ("खुद घूम", "मैं खुद घूम")},
    "hinglish": {"next": ("aage chalo", "agla stop"), "previous": ("pichhle stop par chalo", "peeche chalo"), "pause": ("tour roko", "tour rok do"), "resume": ("tour phir se shuru karo", "tour dobara shuru"), "free_explore": ("main khud ghoom", "khud ghoomna chahta hoon")},
    "kn": {"next": ("ಮುಂದುವರಿಸಿ", "ಮುಂದಿನ ಸ್ಥಳಕ್ಕೆ"), "previous": ("ಹಿಂದಿನ ಸ್ಥಳಕ್ಕೆ ಹೋಗಿ", "ಹಿಂದಕ್ಕೆ ಹೋಗಿ"), "pause": ("ಪ್ರವಾಸ ನಿಲ್ಲಿಸಿ", "ಪರ್ಯಟನೆ ನಿಲ್ಲಿಸಿ"), "resume": ("ಟೂರ್ ಮತ್ತೆ ಶುರು ಮಾಡಿ", "ಮತ್ತೆ ಮುಂದುವರಿಸಿ"), "free_explore": ("ನಾನೇ ಸುತ್ತಾಡಿ ನೋಡುತ್ತೇನೆ", "ನಾನೇ ಸುತ್ತಾಡುತ್ತೇನೆ")},
    "ta": {"next": ("அடுத்த இடத்துக்குப் போ", "அடுத்த இடத்திற்கு போ"), "previous": ("முந்தைய இடத்துக்குப் போ", "முந்தைய இடத்திற்கு போ"), "pause": ("பயணத்தை நிறுத்து", "பயணத்தை நிறுத்துங்கள்"), "resume": ("பயணத்தை மீண்டும் தொடங்கு", "பயணத்தை மீண்டும் தொடங்குங்கள்"), "free_explore": ("நானே சுற்றிப் பார்க்கிறேன்", "நானே சுற்றி பார்க்கிறேன்")},
    "te": {"next": ("ముందుకు వెళ్దాం", "తర్వాతి చోటుకు"), "previous": ("మునుపటి చోటుకు వెళ్దాం", "ముందటి చోటుకు"), "pause": ("పర్యటన ఆపండి", "పర్యటన ఆపు"), "resume": ("పర్యటన మళ్లీ మొదలుపెట్టండి", "పర్యటన మళ్లీ ప్రారంభించండి"), "free_explore": ("నేనే తిరిగి చూస్తాను", "నేనే చుట్టూ చూస్తాను")},
}
