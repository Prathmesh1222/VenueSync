# VenueSync - Agentic AI Event Assistant

VenueSync is an incredibly intelligent, lightweight AI routing assistant designed for massive scale physical spaces (convention centers, tech arenas, hackathons). It uses Agentic RAG combined with a dynamic event-state simulator to generate real-time navigational maps and provide highly contextual routing based on crowds, schedules, and active locations.

## 🚀 Key Features

*   **Intelligent Localized RAG**: Powered by Google's `gemini-flash-latest`, VenueSync contextually understands spatial data without requiring a massive vector database.
*   **Hybrid Dynamic Data (IoT Simulator)**: Built with an intricate background threading system that accurately mocks IoT Gateway congestion data (crowd density / wait times). Includes a plug-and-play architecture for live **Supabase** databases.
*   **Apple Glassmorphism UI**: Features a gorgeous iOS-style frosted glass UI overlaid with complex interactive semantic mapped SVGs allowing for real-time indoor navigation maps.
*   **Hands-Free Voice Dictation**: Seamless zero-latency `Web Speech API` integration enabling users to request directions via microphone voice-to-text.
*   **Super Lightweight**: Avoids heavy Javascript frameworks representing an entire web-client and Python Flask back-end inside a micro `< 1MB` footprint, perfect for mobile devices.

## 🛠 Tech Stack

*   **Backend**: Python, Flask, `google-generativeai`, Supabase, threading.
*   **Frontend**: Vanilla HTML5/CSS3 (Glassmorphism design), Native JS, Web Speech API, `marked.js`.
*   **Database Layers**: Local `venue_data.json` alongside live real-time variables pushed by `venue_state.py`.

## 📦 Getting Started

### 1. Install Requirements
Create a virtual environment and load the backend requirements:
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create a `.env` file in the root directory and add your Google Gemini Key:
```env
DEMO_PORT=5000
GEMINI_API_KEY=your_gemini_api_key_here

# (Optional) Supabase Credentials for Live Databases
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

### 3. Run the Server
Simply execute the main Flask runner. The system detects if Supabase is connected. If absent, it gracefully spins up the Local IoT Background Simulator.
```bash
python main.py
```

### 4. Open Application
Navigate to `http://localhost:5000` via any modern web browser.

## 🗺 Interactive Venue Mapping
VenueSync actively parses responses for navigation and projects intricately mapped SVGs utilizing custom markdown rendering hooks. Users can interact via Voice Dictation (`Mic Button`) or standard text queries, and click rendered Maps to view them fullscreen natively within the chat DOM.
