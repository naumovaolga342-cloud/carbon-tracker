import os
from flask import Flask, render_template, request
from teachable_machine import TeachableMachine

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

model = TeachableMachine(
    model_path="models/model.h5",
    labels_file_path="labels.txt"
)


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

    return render_template("index.html", result=result_text)


if __name__ == "__main__":
    app.run(debug=True)
