from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple keyword-based emotion detection for a beginner-friendly project.
EMOTION_KEYWORDS = {
    "happy": ["happy", "joy", "excited", "great", "awesome", "good", "love", "wonderful", "amazing"],
    "sad": ["sad", "lonely", "unhappy", "cry", "down", "upset", "heartbroken", "depressed"],
    "angry": ["angry", "mad", "annoyed", "frustrated", "irritated", "hate"],
    "relaxed": ["calm", "relaxed", "peaceful", " शांत", "quiet", "chill", "comfortable"],
    "stressed": ["stress", "stressed", "worried", "anxious", "pressure", "tired", "overwhelmed"]
}

MUSIC = {
    "happy": [
        {"title": "Happy", "artist": "Pharrell Williams", "type": "Feel-good pop"},
        {"title": "Good Life", "artist": "OneRepublic", "type": "Upbeat pop"},
        {"title": "Can't Stop the Feeling!", "artist": "Justin Timberlake", "type": "Dance pop"}
    ],
    "sad": [
        {"title": "Here Comes the Sun", "artist": "The Beatles", "type": "Positive classic"},
        {"title": "Fix You", "artist": "Coldplay", "type": "Soft rock"},
        {"title": " ilahi", "artist": "Arijit Singh", "type": "Feel-good Hindi"}
    ],
    "angry": [
        {"title": "Weightless", "artist": "Marconi Union", "type": "Ambient"},
        {"title": "Kun Faya Kun", "artist": "A.R. Rahman", "type": "Sufi"},
        {"title": "Let It Be", "artist": "The Beatles", "type": "Classic rock"}
    ],
    "relaxed": [
        {"title": "Perfect", "artist": "Ed Sheeran", "type": "Acoustic pop"},
        {"title": " kasoor", "artist": "Prateek Kuhad", "type": "Indie acoustic"},
        {"title": "River Flows in You", "artist": "Yiruma", "type": "Piano"}
    ],
    "stressed": [
        {"title": "Weightless", "artist": "Marconi Union", "type": "Ambient"},
        {"title": "The Night We Met", "artist": "Lord Huron", "type": "Indie"},
        {"title": "Kun Faya Kun", "artist": "A.R. Rahman", "type": "Sufi"}
    ],
    "neutral": [
        {"title": "Count on Me", "artist": "Bruno Mars", "type": "Acoustic pop"},
        {"title": "Yellow", "artist": "Coldplay", "type": "Alternative"},
        {"title": "Safarnama", "artist": "Lucky Ali", "type": "Hindi travel"}
    ]
}

def detect_emotion(text):
    text = text.lower()
    scores = {emotion: sum(1 for word in words if word in text)
              for emotion, words in EMOTION_KEYWORDS.items()}
    best_emotion = max(scores, key=scores.get)
    return best_emotion if scores[best_emotion] > 0 else "neutral"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True) or {}
    user_text = data.get("text", "").strip()
    if not user_text:
        return jsonify({"error": "Please enter how you feel."}), 400

    emotion = detect_emotion(user_text)
    return jsonify({
        "emotion": emotion,
        "message": f"We detected a {emotion} mood based on your words.",
        "songs": MUSIC[emotion]
    })

if __name__ == "__main__":
    app.run(debug=True)
