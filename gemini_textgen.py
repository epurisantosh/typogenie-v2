import os
from dotenv import load_dotenv
import google.generativeai as genai

# Try to load .env file with error handling
try:
    load_dotenv()
except UnicodeDecodeError:
    print("⚠️  Warning: .env file has encoding issues. Creating a new one.")
    # Create a new .env file with proper encoding
    with open('.env', 'w', encoding='utf-8') as f:
        f.write("GOOGLE_API_KEY=AIzaSyBhiDkIx9nfAc9FvA8_SSIKGqlzCRko3-8\n")
    load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

# Check if API key is available
if not API_KEY or API_KEY == "your_google_api_key_here":
    print("⚠️  Warning: Google API key not found!")
    print("Please create a .env file with your GOOGLE_API_KEY")
    print("Get your API key from: https://makersuite.google.com/app/apikey")

# Configure Gemini only if API key is available
if API_KEY and API_KEY != "your_google_api_key_here":
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')  # Updated model name
else:
    model = None

def generate_telugu_text(prompt):
    try:
        if not model:
            return "Error: Google API key not configured. Please add your API key to the .env file. | లోపం: Google API కీ కాన్ఫిగర్ చేయబడలేదు. దయచేసి మీ API కీని .env ఫైల్‌లో జోడించండి."
        
        # Create a more creative prompt for text generation
        creative_prompt = f"""
ఈ క్రింది ఆదేశం ఆధారంగా తెలుగులో సృజనాత్మకమైన, ఆకర్షణీయమైన వచనాన్ని రూపొందించండి:

ఆదేశం: {prompt}

దయచేసి:
- సృజనాత్మకమైన మరియు ఆకర్షణీయమైన భాషను ఉపయోగించండి
- తెలుగు సంస్కృతి మరియు భాషా శైలిని ప్రతిబింబించండి
- వివరణాత్మకమైన మరియు భావోద్వేగపూర్వకమైన వచనాన్ని రూపొందించండి
- కనీసం 3-4 వాక్యాలు రాయండి
"""
        
        response = model.generate_content(creative_prompt)
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "404" in error_msg and "gemini" in error_msg.lower():
            return "Error: Invalid API key or model not found. Please check your Google API key. | లోపం: చెల్లని API కీ లేదా మోడల్ కనుగొనబడలేదు. దయచేసి మీ Google API కీని తనిఖీ చేయండి."
        elif "API key" in error_msg.lower():
            return "Error: Invalid or missing API key. Please check your .env file. | లోపం: చెల్లని లేదా లేని API కీ. దయచేసి మీ .env ఫైల్‌ని తనిఖీ చేయండి."
        else:
            return f"Error: {error_msg} | లోపం: {error_msg}"