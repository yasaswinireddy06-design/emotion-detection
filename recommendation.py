def get_recommendation(emotion):

    recommendations = {
        "Happy": "You seem happy! Try solving advanced coding problems today.",
        "Sad": "Take a short break, relax, and then continue learning.",
        "Angry": "Practice deep breathing for 5 minutes before studying.",
        "Fear": "Start with simple topics to build your confidence.",
        "Surprise": "Explore a new AI or Python topic today.",
        "Neutral": "Continue your learning plan. You're doing great!"
    }

    return recommendations.get(emotion, "Keep learning and stay motivated!")