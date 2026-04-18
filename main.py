from flask import Flask, request, jsonify, render_template
from agent import get_routing_advice

app = Flask(__name__)

@app.route('/')
def index():
    """Serves the frontend chat interface."""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """
    API endpoint for the chat interface.
    Expects JSON: {"query": "user message"}
    Returns JSON: {"response": "agent advice"}
    """
    data = request.get_json()
    
    if not data or 'query' not in data:
        return jsonify({"error": "Missing 'query' in request body"}), 400
        
    user_query = data['query']
    
    # Process the intent using the Gemini agent
    advice = get_routing_advice(user_query)
    
    return jsonify({"response": advice})

if __name__ == '__main__':
    # Run the lightweight server
    app.run(host='0.0.0.0', port=5000, debug=True)
