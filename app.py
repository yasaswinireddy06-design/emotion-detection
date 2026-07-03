from flask import Flask, render_template, request
from emotion_detector import detect_emotion
from recommendation import get_recommendation

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    emotion = detect_emotion()
    recommendation = get_recommendation(emotion)

    return render_template(
        "index.html",
        emotion=emotion,
        recommendation=recommendation
    )

if __name__ == "__main__":
    app.run(debug=True)