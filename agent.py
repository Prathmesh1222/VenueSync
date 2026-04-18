import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Gemini
# The user needs to set GEMINI_API_KEY in their .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

from venue_state import get_live_venue_data

def load_venue_data():
    """Fetches the live venue data (simulated IoT or Supabase)"""
    return get_live_venue_data()

def fetch_google_calendar_schedule():
    """
    A clean stub simulating a Google Calendar API flow.
    In a full production version, this would use google-api-python-client 
    to fetch events via an authenticated service account or OAuth flow.
    """
    return [
        {
            "summary": "Opening Keynote: Future of AI",
            "location": "Main Stage",
            "start": "10:00 AM",
            "end": "11:30 AM"
        },
        {
            "summary": "Building Agentic Workflows",
            "location": "Breakout Room A",
            "start": "12:00 PM",
            "end": "01:00 PM"
        },
        {
            "summary": "Networking Lunch",
            "location": "Central Food Court",
            "start": "01:00 PM",
            "end": "02:00 PM"
        }
    ]

def get_routing_advice(user_query: str) -> str:
    """
    Core Intention Engine using Gemini.
    Stuffs the context (RAG via json + calendar) and returns routing advice.
    """
    venue_context = load_venue_data()
    calendar_context = fetch_google_calendar_schedule()
    
    system_instruction = f"""
You are VenueSync, an intelligent, concise, and helpful routing assistant for the Global Tech Arena.
Your primary goal is to guide attendees efficiently, taking into account current crowd densities,
booth locations, and the official event schedule.

Here is the real-time knowledge base (Venue Data):
{json.dumps(venue_context, indent=2)}

Here is the upcoming schedule (Google Calendar Stub):
{json.dumps(calendar_context, indent=2)}

Guidelines:
1. Be concise, direct, and conversational.
2. If the user asks for food or restrooms, always recommend the option with the LOWEST crowd density to save them time.
3. If they ask about sessions, refer to the schedule and tell them where to go.
4. If you don't know the answer, politely say you don't have that information.
5. Whenever you provide routing, directions, or location-based recommendations, you MUST output exactly this markdown at the end of your response: `![Venue Map](/static/maps/venue_map.svg)`
7. Do NOT output raw JSON or code unless explicitly asked contextually. Formulate natural language responses.
"""

    try:
        # We use a lightweight model suitable for routing logic.
        model = genai.GenerativeModel(
            model_name="gemini-flash-latest", 
            system_instruction=system_instruction
        )
        
        response = model.generate_content(user_query)
        return response.text
    except Exception as e:
        print(f"Error generating advice: {e}")
        return "I'm currently experiencing a connection issue with the venue services. Please try again in a moment."
