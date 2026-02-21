from flask import Flask, render_template, request
import os

from modules.disease import dummy_disease_detect
from modules.soil import soil_advice
from modules.crop import recommend_crop
from modules.weather import get_weather_summary

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

# ------------------ DISEASE ------------------
@app.route("/disease", methods=["GET", "POST"])
def disease():
    if request.method == "POST":
        file = request.files.get("image")
        if not file or file.filename == "":
            return render_template("disease.html", error="Please upload an image.")

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        result, conf = dummy_disease_detect(filepath)
        # img path web ke liye: static/uploads/xxx.jpg
        return render_template("disease_result.html", result=result, conf=conf, img=filepath)

    return render_template("disease.html")

# ------------------ SOIL ------------------
@app.route("/soil", methods=["GET", "POST"])
def soil():
    advice = None
    if request.method == "POST":
        n = float(request.form.get("n", 0) or 0)
        p = float(request.form.get("p", 0) or 0)
        k = float(request.form.get("k", 0) or 0)
        ph = float(request.form.get("ph", 7) or 7)
        advice = soil_advice(n, p, k, ph)

    return render_template("soil.html", advice=advice)

# ------------------ CROP ------------------
@app.route("/crop", methods=["GET", "POST"])
def crop():
    rec = None
    if request.method == "POST":
        season = (request.form.get("season") or "").strip()
        soil_type = (request.form.get("soil_type") or "").strip()
        irrigation = (request.form.get("irrigation") or "").strip()

        if not season or not soil_type or not irrigation:
            rec = ["Please fill all fields."]
        else:
            rec = recommend_crop(season, soil_type, irrigation)

    return render_template("crop.html", rec=rec)

# ------------------ WEATHER ------------------
@app.route("/weather", methods=["GET", "POST"])
def weather():
    summary = None
    if request.method == "POST":
        city = (request.form.get("city") or "").strip()
        summary = get_weather_summary(city)

    return render_template("weather.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)