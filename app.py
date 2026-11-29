import os
import sqlite3
from flask import Flask, render_template, request
from teachable_machine import TeachableMachine
from db import init_db, add_report

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

model = TeachableMachine(
    model_path="models/model.h5",
    labels_file_path="labels.txt"
)

init_db()


@app.route("/", methods=["GET", "POST"])
def index():
    result_text = ""

    if request.method == "POST":
        photo = request.files.get("photo")

        if photo:
            path = os.path.join(app.config['UPLOAD_FOLDER'], photo.filename)
            photo.save(path)

            result = model.classify_image(path)
            result_text = result["class_name"]

            add_report(photo.filename, result_text)

    return render_template("index.html", result=result_text)


@app.route("/map")
def show_map():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT photo_name, category FROM reports')
    rows = cursor.fetchall()
    conn.close()

    reports = []
    for row in rows:
        reports.append({"photo_name": row[0], "category": row[1]})

    return render_template("map.html", reports=reports)


if __name__ == "__main__":
    app.run(debug=True)
