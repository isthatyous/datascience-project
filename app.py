from flask import Flask, render_template, request, redirect, url_for, Response
from src.datascience.pipeline.prediction_pipeline import PredictionPipeline
import os
import numpy as np
import subprocess
import time
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# @app.route("/train", methods=["POST"])
# def train():
#     os.system("python main.py")
#     return redirect(url_for("predict"))

# Route to start training
@app.route("/train", methods=["POST"])
def train():
    return render_template("train.html")  # A page with log streaming

# SSE endpoint to stream logs
@app.route("/train_logs")
def train_logs():
    def generate():
        # Run your training script as a subprocess
        process = subprocess.Popen(
            ["python", "main.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
        )

        # Stream output line by line
        for line in iter(process.stdout.readline, ""):
            yield f"data: {line.strip()}\n\n"
            time.sleep(0.1)  # optional small delay

        process.stdout.close()
        process.wait()
        yield "data: TRAINING COMPLETED!\n\n"

    return Response(generate(), mimetype="text/event-stream")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None
    error = None
    

    if request.method == "POST":
        try:
            fixed_acidity = float(request.form["fixed_acidity"])
            volatile_acidity = float(request.form["volatile_acidity"])
            citric_acid = float(request.form["citric_acid"])
            residual_sugar = float(request.form["residual_sugar"])
            chlorides = float(request.form["chlorides"])
            free_sulfur_dioxide = float(request.form["free_sulfur_dioxide"])
            total_sulfur_dioxide = float(request.form["total_sulfur_dioxide"])
            density = float(request.form["density"])
            pH = float(request.form["ph"])
            sulphates = float(request.form["sulphates"])
            alcohol = float(request.form["alcohol"])

            data = np.array([
                fixed_acidity, volatile_acidity, citric_acid,
                residual_sugar, chlorides, free_sulfur_dioxide,
                total_sulfur_dioxide, density, pH,
                sulphates, alcohol
            ]).reshape(1, 11)

            pipeline = PredictionPipeline()
            prediction = pipeline.prediction(data)

        except Exception as e:
            error = str(e)
        

    return render_template(
    "index.html",
    prediction=prediction,
    error=error,
    show_predict=True
)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
