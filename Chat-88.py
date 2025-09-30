from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow requests from your frontend

def get_bot_response(user_input):
    user_input = user_input.lower()
    if user_input == 'quit':
        return "Goodbye! Have a great day!"
    elif user_input in ['hi', 'hello', 'hey']:
        return "Hello! Nice to meet you!"
    elif 'how are you' in user_input:
        return "I'm doing well, thank you for asking!"
    elif 'weather' in user_input:
        return "I'm sorry, I don't have access to weather information."
    elif 'name' in user_input:
        return "My name is ChatBot!"
    elif 'age' in user_input:
        return "I'm a computer program, so I don't have an age!"
    elif 'help' in user_input:
        return "I can chat about basic topics. Try asking about my name or how I'm doing!"
    else:
        return "I'm sorry, I don't understand that. Try asking something else!"

@app.route('/chat-88', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    bot_response = get_bot_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == "__main__":
    app.run(port=5000)