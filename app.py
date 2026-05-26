from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load model once at startup
with open("xgb_model.pkl", "rb") as f:
    model = pickle.load(f)

CATEGORIES = [
    "food_dining", "gas_transport", "grocery_net", "grocery_pos",
    "health_fitness", "home", "kids_pets", "misc_net", "misc_pos",
    "personal_care", "shopping_net", "shopping_pos", "travel", "entertainment"
]

STATES = [
    "AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN",
    "IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV",
    "NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN",
    "TX","UT","VT","VA","WA","WV","WI","WY"
]

@app.route("/")
def index():
    return render_template("index.html", categories=CATEGORIES, states=STATES)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        features = np.array([[
            int(data["category"]),
            float(data["amt"]),
            int(data["gender"]),
            int(data["city"]),
            int(data["state"]),
            int(data["zip"]),
            float(data["lat"]),
            float(data["long"]),
            int(data["city_pop"]),
            int(data["job"]),
            float(data["merch_lat"]),
            float(data["merch_long"]),
            int(data["trans_hour"]),
            int(data["age"]),
            int(data["trans_year"]),
            int(data["trans_month"]),
            int(data["trans_day"]),
            int(data["trans_minute"]),
            int(data["trans_day_of_week"]),
        ]])

        prob = model.predict_proba(features)[0][1]
        prediction = int(prob >= 0.5)

        return jsonify({
            "fraud": bool(prediction),
            "probability": round(float(prob) * 100, 2),
            "risk_level": "High" if prob >= 0.7 else "Medium" if prob >= 0.4 else "Low"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
