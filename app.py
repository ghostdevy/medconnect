from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os

basedir = os.path.abspath(os.path.dirname(__file__))
ml_app_dir = os.path.join(basedir, 'ml_app')

app = Flask(
    __name__,
    template_folder=os.path.join(ml_app_dir, 'templates'),
    static_folder=os.path.join(ml_app_dir, 'statics')
)

# Load models from ml_app directory
heart_model = joblib.load(os.path.join(ml_app_dir, "heartattack_model.pkl"))
obesity_model = joblib.load(os.path.join(ml_app_dir, "obesity_model.pkl"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict_heart", methods=["POST"])
def predict_heart():
    try:
        age = float(request.form["age"])
        glucose = float(request.form["glucose"])
        impulse = float(request.form["impulse"])
        pressure_high = float(request.form["pressure_high"])
        pressure_low = float(request.form["pressure_low"])
        troponin = float(request.form["troponin"])

        features = np.array(
            [[age, glucose, impulse, pressure_high, pressure_low, troponin]])

        prediction = heart_model.predict(features)[0]
        result_status = "Positive" if prediction == 1 else "Negative"

        return jsonify({
            "success": True,
            "result": f"Heart Disease Risk: {result_status}"
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/predict_obesity", methods=["POST"])
def predict_obesity():
    try:
        age = float(request.form["age"])
        gender = float(request.form["gender"])
        height_cm = float(request.form["height"])
        weight = float(request.form["weight"])

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        features = pd.DataFrame(
            [[age, height_cm, weight, bmi]],
            columns=["Age", "Height", "Weight", "BMI"]
        )

        prediction = obesity_model.predict(features)[0]

        return jsonify({
            "success": True,
            "result": f"Obesity Risk: {prediction}",
            "bmi": round(bmi, 2)
        })

    except Exception as e:
        print(f"Error in predict_obesity: {e}")  # Debug print
        return jsonify({"success": False, "error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)
