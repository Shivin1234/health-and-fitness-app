from flask import Flask, render_template, request, jsonify
from flask_cors import CORS  # ✅ Import CORS

app = Flask(__name__)
CORS(app)  # ✅ Enable CORS for all routes

@app.route('/')
def index():
    return render_template('workout.html')  # Or use send_static_file if not in /templates

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '').lower()

    if "hello" in user_message or "hi" in user_message:
        bot_reply = "Hello! Welcome to Boostcamp Fitness 💪"
    elif "workout" in user_message:
        bot_reply = "You can view our workout plans in the Workout Plans section."
    elif "progress" in user_message:
        bot_reply = "You can track your fitness progress using the Progress Tracker."
    elif "calorie" in user_message or "diet" in user_message:
        bot_reply = "Use the Calorie Calculator to plan your diet efficiently."
    elif "premium" in user_message:
        bot_reply = "Explore Premium for exclusive workouts and features!"
    elif "bye" in user_message:
        bot_reply = "Goodbye! Stay strong and consistent 💪"
    else:
        bot_reply = "I'm BoostBot. Ask me anything about workouts, diet, or progress tracking."

    return jsonify({'reply': bot_reply})

if __name__ == '__main__':
    app.run(debug=True)

